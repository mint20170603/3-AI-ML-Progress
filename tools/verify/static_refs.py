"""Offline check of references from code to locations outside the code section.

usage, from any folder: python -I -B -X utf8 tools/verify/static_refs.py

There are no options.  The tool always measures the archived baseline image and repeats the recorded decisions in
data/references/.  These name their places in the original, so they hold for every build.  docs/verification.md explains the
five stages.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import bisect
import csv
import io
import itertools
import re
import struct
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import repo
import original_db
from pe import PE
from fpair_starts import partition


def inventory(exe, orig, mp, dn, do, special):
    X,Y=PE(str(exe)),PE(str(orig))
    H=lambda n:'%06X'%n
    def rw(img,a,n=4):
        if img.image_base<=a and a+n<=img.image_base+img.size_headers:
            return img.data[a-img.image_base:a-img.image_base+n]
        sec=img.section_of_va(a)
        if not sec:return None
        p=a-img.image_base-sec.vaddr
        if p+n>sec.vsize:return None
        r=sec.raw_off
        return img.data[r+p:r+min(sec.raw_size,p+n)].ljust(n,b'\0')
    def word(img,a):
        v=rw(img,a)
        return int.from_bytes(v,'little') if v else None
    def section(img,a):
        if img.image_base<=a<img.image_base+img.size_headers:return 'hdr'
        sec=img.section_of_va(a)
        if not sec:return 'bad'
        if a>=img.image_base+sec.vaddr+sec.vsize:return 'gap'
        if a>=img.image_base+sec.vaddr+sec.raw_size:return 'bss'
        return sec.name
    def relocations(pe):
        base=pe.image_base
        loc,count=pe.dirs[5]
        cur=base+loc;end=cur+count
        while cur<end:
            page,sz=struct.unpack('<II',rw(pe,cur,8))
            assert 8<=sz<=end-cur
            for (mark,) in struct.iter_unpack('<H',rw(pe,cur+8,sz-8)):
                if not mark:continue
                assert mark >> 12 == 3
                yield base+page+(mark&4095)
            cur+=sz
        assert cur==end
    relocs=set(relocations(X));rel_o=set(relocations(Y))
    impX,impY=X.imports(),Y.imports()
    names=defaultdict(list)
    for i0,l0 in enumerate(mp.read_text(encoding='utf-8-sig',errors='replace').splitlines(),1):
        m=re.match(r'\s+[\da-f]+:\w+\s+(\S+)\s+([a-fA-F0-9]{8})\s+(.*)',l0)
        if m:names[int(m[2],16)].append((m[1],i0,m[3]))
    symbols=sorted(names)
    def near(v):
        i=bisect.bisect_right(symbols,v)
        return symbols[i-1] if i else 0
    def name(v):
        return names[v][0][0] if v in names else '-'

    # Recompute the partitions. No saved function pairs enter this pass.
    N, O, cn, co, L, R = partition(X, Y, mp, dn, relocs)
    clsN=defaultdict(list);clsO=defaultdict(list)
    for v,z in cn.items():clsN[z].append(v)
    for v,z in co.items():clsO[z].append(v)
    for d in (clsN,clsO):
        for v in d.values():v.sort()
    points=sorted(N);qpoints=sorted(O)

    p0 = {x:y for k in clsN for x,y in zip(clsN[k],clsO[k],strict=True)}
    E=sorted((a,h,v) for a,h,t,v in L[2])
    assert all(t=='a' for a,h,t,v in L[2]+R[2])
    assert {a+h for a,h,v in E}=={v for v in relocs if section(X,v)=='.text' and section(X,word(X,v))!='.text'}
    assert len(L[2])==len(R[2])==len(E)
    rows=[(a,p0[a],h,v,word(Y,p0[a]+h),len(clsO[cn[a]])) for a,h,v in E]
    forward=defaultdict(set);back=defaultdict(set)
    for a,o,h,v,t,u in rows:
     if u==1:forward[v].add(t);back[t].add(v)
    conf={row for row in rows if row[5]==1 and (len(forward[row[3]])>1 or len(back[row[4]])>1)}
    def dis(path,sites):
        # Keep both instruction texts and their file line numbers. Never infer a width from a row
        # in which the four bytes are split, do not use a substring of a larger number.
        out={}; it=iter(sorted(set(sites)));cur=next(it,None)
        pat=re.compile(rb'^\s*([0-9a-f]+):')
        prev=None
        with path.open('rb') as f:
            for n,line in enumerate(f,1):
                z=pat.match(line)
                if not z:continue
                addr=int(z[1],16)
                while cur is not None and cur<addr:
                    assert prev and prev[0]<=cur
                    s,i,raw=prev
                    op=' '.join(raw.partition(b'\t')[2].decode('ascii','replace').split()).split(' <')[0]
                    out[cur]=(s,i,op if cur+4<=addr else '?')
                    cur=next(it,None)
                if cur is None:break
                prev=(addr,n,line)
        assert cur is None
        return out
    DX=dis(dn,[a+h for a,o,h,v,t,u in rows])
    DY=dis(do,[o+h for a,o,h,v,t,u in rows])
    def inst(q,v):
        p,n,op=q
        return re.sub(r'(?<!\w)0x%x\b'%v,'VA',op,count=1)
    def access(row):
        a,o,h,v,t,u=row
        i=DX[a+h];j=DY[o+h]
        s=inst(i,v)
        if i[0]-a!=j[0]-o or s!=inst(j,t) or 'VA' not in s:return '?'
        return s
    widths={'byte':1,'word':2,'dword':4,'qword':8,'tbyte':10,'xmmword':16}
    def exactWidth(s):
        m=re.search(r'\b(byte|word|dword|qword|tbyte|xmmword) ptr \[VA\]',s)
        return widths[m[1]] if m and not s.startswith('lea ') else 0
    def tclass(v):
     s=section(X,v)
     if v in impX:return 'iat'
     if v in names: nm=name(v)
     else:return s+' unlabelled'
     if nm.startswith('??_C@'):return 'string'
     if nm.startswith(('__real@','__xmm@')):return 'constant'
     if nm.startswith('??_7'):return 'vftable'
     if nm.startswith('??_R'):return 'RTTI'
     return s+' other'

    targets={(a,h):sorted({word(Y,p+h) for p in clsO[cn[a]]}) for a,h,v in E}
    assert {(o,h,t)for a,o,h,v,t,u in rows}=={(a,h,v)for a,h,kind,v in R[2]}
    def hasone(candidates):
        return len(set(candidates))==1
    def tag(img,p):
        return img.section_of_va(p).name if img.section_of_va(p) else section(img,p)
    def samekind(u,v):
        return tag(X,u)==tag(Y,v)
    def signature(edges,classes):
        by=defaultdict(Counter)
        for a,h,m,v in edges:by[v][classes[a],h]+=1
        return by
    SX,SY=signature(L[2],cn),signature(R[2],co)
    def unique_pair(v,t):
        return forward.get(v)=={t} and back.get(t)=={v} and SX[v]==SY[t]
    def independent(v,t,cls):
        return unique_pair(v,t) and any(c!=cls and len(clsN[c])==1 for c,h in SX[v])
    def pointer_free(v,n):
        return not any(q in relocs for q in range(v-3,v+n))
    def samebytes(v,t,n):
        z=rw(X,v,n)
        return n>0 and samekind(v,t) and z is not None and z==rw(Y,t,n)
    def plain(v,t,n):
        return samebytes(v,t,n) and pointer_free(v,n)
    def digest(data):
        if not isinstance(data,bytes):data=repr(data).encode('utf8')
        return sha256(data).hexdigest()
    def stringlen(nm):
        # MSVC encoded byte count after the element kind, including terminator(s)
        m=re.match(r'^\?\?_C@_([01])(\d|[A-P]+@)',nm)
        if not m:return 0,0
        s=m[2]
        n=int(s)+1 if s.isdigit() else int(''.join('%x'%(ord(k)-65) for k in s[:-1]),16)
        return n,1+int(m[1])
    def constlen(nm):
        m=re.fullmatch(r'__(real|xmm)@([0-9a-fA-F]+)',nm)
        return len(m[2])//2 if m and len(m[2]) in (8,16,32) else 0
    def ascode(img,t):
        ps,blocks,classes=(points,N,cn) if img is X else (qpoints,O,co)
        i=bisect.bisect_right(ps,t)-1
        if i<0:return None
        a=ps[i]
        return (classes[a],t-a) if t-a<len(blocks[a][0]) else None

    class Unsupported(Exception):pass
    def need(z):
        if not z:raise Unsupported
    class Read:
        def __init__(self,img):
            self.i=img
            self.amb=[];self.dest=[];self.seen={};self.code_count=0;self.regions=[]
        def get(self,v,n,kind,offsets=()):
            need(n>0 and tag(self.i,v)==kind)
            r=rw(self.i,v,n)
            need(r and len(r)==n)
            if self.i is X:
                need({q-v for q in range(v-3,v+n) if q in relocs}==set(offsets))
            self.regions.append((v,n))
            return r
        def rec(self,v,n,ptr,kind='.rdata'):
            need(1<=n<=4096)
            z=rw(self.i,v,n*4)
            need(z and len(z)==n*4)
            a=struct.unpack('<%dI'%n,z)
            self.get(v,n*4,kind,[4*p for p in ptr if a[p]])
            return a
        def code(self,p):
            if not p:return None
            e=ascode(self.i,p)
            need(e is not None)
            self.code_count+=1
            self.dest.append((p-e[1],e[1]))
            if len(clsO[e[0]])!=1:self.amb.append(e)
            return e
        def slots(self,v):
            out=[]
            for p in range(v,v+4*1024,4):
                t=word(self.i,p)
                if t is None or tag(self.i,t)!='.text':break
                self.rec(p,1,[0])
                out.append(self.code(t))
            need(0<len(out)<1024)
            return tuple(out)
        def typedesc(self,v):
            need(v)
            vt,spare=self.rec(v,2,[0],'.data')
            need(not spare and vt)
            s=bytearray()
            for j in range(2048):
                val=rw(self.i,v+8+j,1)
                need(val)
                s+=val
                if val==b'\0':break
            need(s.startswith(b'.') and s.endswith(b'\0'))
            self.get(v+8,len(s),'.data')
            return (self.slots(vt),spare,bytes(s))
        def vtable(self,v):
            # Require x86 CompleteObjectLocator, hierarchy, base descriptors and slot run.
            col,=self.rec(v-4,1,[0])
            need(col)
            sign,adj,cd,td,cl=self.rec(col,5,[3,4])
            need(sign==0)
            ty=self.typedesc(td)
            hierarchy=self.hierarchy(cl)
            need(ty==hierarchy[-1][0][0])
            return (sign,adj,cd,ty,hierarchy,self.slots(v))
        def hierarchy(self,cl):
            if cl in self.seen:return ('ref',self.seen[cl])
            self.seen[cl]=len(self.seen)
            sig,att,n,ba=self.rec(cl,4,[3])
            need(sig==0 and 1<=n<=1024)
            bases=[]
            for d in self.rec(ba,n,range(n)):
                ty,nc,m,p,q,fl=self.rec(d,6,[0])
                sub=None
                if fl&0x40:
                    nested,=self.rec(d+24,1,[0])
                    need(nested)
                    sub=self.hierarchy(nested)
                bases.append((self.typedesc(ty),nc,m,p,q,fl,sub))
            return (sig,att,tuple(bases))
        def funcinfo(self,v):
            magic,m,uw,n,tr,ni,ip,es,flags=self.rec(v,9,[2,4,6,7])
            need(magic==0x19930522 and m<=4096 and n<=512 and not (ni or ip or es))
            need(bool(m)==bool(uw) and bool(n)==bool(tr))
            unwind=[];tries=[]
            for k in range(m):
                s,p=self.rec(uw+8*k,2,[1])
                unwind.append((s,self.code(p)))
            for k in range(n):
                l,h,ch,num,hh=self.rec(tr+20*k,5,[4])
                need(1<=num<=64 and hh)
                handlers=[]
                for i in range(num):
                    adj,t,disp,addr=self.rec(hh+16*i,4,[1,3])
                    need(addr)
                    handlers.append((adj,self.typedesc(t) if t else None,disp,self.code(addr)))
                tries.append((l,h,ch,tuple(handlers)))
            return (magic,m,n,ni,ip,es,flags,tuple(unwind),tuple(tries))
        def throw(self,v):
            attr,unw,fwd,ca=self.rec(v,4,[1,2,3])
            need(ca and not fwd)
            n,=self.rec(ca,1,[])
            need(0<n<=256)
            cs=[]
            for p in self.rec(ca+4,n,range(n)):
                props,typ,m,d,z,sz,copy=self.rec(p,7,[1,6])
                cs.append((props,self.typedesc(typ),m,d,z,sz,self.code(copy)))
            return (attr,self.code(unw),fwd,tuple(cs))
    def structured(mode,v,t):
        p=Read(X);q=Read(Y)
        try:
            l=getattr(p,mode)(v);r=getattr(q,mode)(t)
        except Unsupported:return ('unsupported','-')
        if l!=r:return ('different',digest(l)+'/'+digest(r))
        info='fields=%d;multi=%d;regions=%d;sha256=%s'%(p.code_count,len(p.amb),len(p.regions),digest(l))
        return ('multi' if p.amb else 'ok',info)
    def form(v):
        if tclass(v)=='vftable':return 'vtable'
        if name(v).startswith('??_R0'):return 'typedesc'
        if re.match(r'^__TI\d+\?',name(v)):return 'throw'
        if section(X,v)=='.rdata' and word(X,v)==0x19930522:return 'funcinfo'
    def header(img,v,s):
        a=img.image_base
        e=word(img,a+60)
        if not e or rw(img,a,2)!=b'MZ' or rw(img,a+e)!=b'PE\0\0':return None
        off=v-a
        if s in ('push VA','sub eax, VA') and off==0:return ('ImageBase',a)
        if s=='cmp word ptr [VA], 0x5a4d' and off==0:return ('MZ',rw(img,a,2))
        if s=='mov eax, dword ptr [VA]' and off==60:return ('e_lfanew',e)
        if '[eax + VA]' in s and off in (0,24,116,232):
            what,n={0:('PE',4),24:('PE32',2),116:('NumberOfRvaAndSizes',4),232:('dir14.rva',4)}[off]
            if not s.startswith('cmp '+('word' if n==2 else 'dword')+' ptr'):return None
            if off==232 and word(img,a+e+116)<=14:return None
            if section(img,a+e+off+n-1)=='hdr':return (what,rw(img,a+e+off,n))
    def literal(v,t):
        n,width=stringlen(name(v))
        if n and n%width==0 and n>=width and section(X,v)=='.rdata' and plain(v,t,n) and rw(X,v+n-width,width)==bytes(width):
            return n
        return 0
    def constant(v,t,s):
        n=constlen(name(v))
        if n and n==exactWidth(s) and section(X,v)=='.rdata' and plain(v,t,n) and int.from_bytes(rw(X,v,n),'little')==int(name(v).split('@')[-1],16):return n
        return 0
    def imported(v,t,s):
        return exactWidth(s)==4 and v in impX and t in impY and impX[v]==impY[t]

    def consistent(links):
        l={};r={}
        for a,t in links:
            if l.setdefault(a,t)!=t or r.setdefault(t,a)!=a:return False
        return True
    def checkgraph(m):
        if set(m)!=set(N) or set(m.values())!=set(O):return False
        return all(N[a]==O[t] and cn[a]==co[t] and
            [(h,k,m[b],d) for h,k,b,d in L[0].get(a,())]==R[0].get(t,[]) for a,t in m.items())
    def demands(mode,v,t):
        l=Read(X);r=Read(Y)
        assert getattr(l,mode)(v)==getattr(r,mode)(t)
        for (a,i),(o,j) in zip(l.dest,r.dest,strict=True):
            assert i==j and cn[a]==co[o]
            yield a,o
    def assign():
        # Only use embedded code slots from structures whose *source* target was already fixed.
        edges=[]
        for a,o,h,v,t,u in rows:
            f=form(v)
            if not f or not hasone(targets[a,h]) or structured(f,v,t)[0] not in ('ok','multi'):continue
            for s,d in demands(f,v,t):edges.append((a+h,f,s,d))
        links=[(p,q)for _,_,p,q in edges]
        assert consistent(links)
        locked=dict(links)
        m=dict(locked)
        for cid,group in clsN.items():
            used={m[a] for a in group if a in m}
            m.update(zip([a for a in group if a not in m],[t for t in clsO[cid] if t not in used],strict=True))
        assert checkgraph(m)
        return m,locked,edges
    mapping,pins,pinrows=assign()
    resolved=[(a,mapping[a],h,v,word(Y,mapping[a]+h),u) for a,o,h,v,t,u in rows]
    def basis(a,h,u):
        if u==1:return 'single'
        if hasone(targets[a,h]):return 'consensus'
        if a in pins:return 'nested'
        return 'ambiguous'
    def stable_struct(f,v,t):
        state,info=structured(f,v,t)
        if state=='multi' and all(mapping[s]==d for s,d in demands(f,v,t)):return 'ok',info
        return state,info

    byspan=defaultdict(list)
    for r in resolved:byspan[r[0]].append(r)
    def seq(img,p,op):
        d=bytes.fromhex(op)
        return rw(img,p,len(d))==d
    def twin(r,delta,op):
        a,o,h,v,t,u=r
        return all(seq(img,s+h+delta,op) for img,s in ((X,a),(Y,o)))
    def companions(r,s,direction):
        a,o,h,v,t,u=r
        return sorted((p for p in byspan[a] if (p[2]-h)*direction>0 and access(p)==s),
                      key=lambda p:abs(p[2]-h))
    def related(r,s,delta):
        return next((p for p in byspan[r[0]] if access(p)==s and
                     p[3]-r[3]==p[4]-r[4]==delta),None)
    def loopsize(b,end,step):
        i,j=b[3:5];v,t=end[3:5]
        n=v-i
        return n if n>0 and n==t-j and n%step==0 else 0
    def days():
        vals=[-1]
        for x in [31,29,31,30,31,30,31,31,30,31,30,31]:vals.append(vals[-1]+x)
        return struct.pack('<13i',*vals)
    def result(role,v,t,n,note,ok=True):
        need(samebytes(v,t,n))
        return role,v,t,n,digest(rw(X,v,n)),note,ok
    def window(img,start,site):
        # ADD EAX,-w; CMP EAX,limit; JA; MOVZX; JMP [table+4*EAX].
        need(seq(img,site-25,'83c0') and seq(img,site-22,'3d') and seq(img,site-17,'77'))
        need(seq(img,site-15,'0fb680') and seq(img,site-8,'ff2485') and seq(img,site-1,'b8'))
        count=256-rw(img,site-23,1)[0]
        idx=word(img,site-12);jtab=word(img,site-5)
        need(word(img,jtab+4*rw(img,idx,1)[0])==site-1)
        need(start<=idx and start<=jtab and 0<count<=word(img,site-21))
        need(word(img,jtab+4*rw(img,idx+count,1)[0])==site+5)
        return 4*count
    def backjump(r,base):
        a,o,h,v,t,u=r
        for d,m,s,k in L[0][a]:
            if h<d and m=='r' and s==a and base[2]+4<=k<h and twin(r,d-h-2,'0f8c'):
                return d
        return None
    def one_case(r):
        a,o,h,v,t,u=r
        s=access(r)
        need(u==1)
        if s=='mov eax, VA':
            p=companions(r,s,1)[0]
            n=window(X,a,a+h)
            need(n==window(Y,o,o+h)==loopsize(r,p,4) and twin(r,4,'c3b8') and p[2]==h+6)
            need(plain(v,t,n))
            return result('RETURN',v,t,n,'Two returns with spacing determined by the first argument count')
        if s in ('cmp eax, VA','cmp ecx, VA'):
            eax=s=='cmp eax, VA'
            p=companions(r,s.replace('cmp','mov'),-1)[0]
            step=8 if eax else 32
            n=loopsize(p,r,step);i,j=p[3:5]
            need(n)
            if eax:
                d=backjump(r,p)
                need(d and twin(r,-1,'3d') and twin(r,-14,'83c008') and twin(r,4,'dc48f8'))
                need(all(rw(img,src+h+4,d-h-6).count(bytes.fromhex('dc48f8'))==n//step
                         for img,src in ((X,a),(Y,o))))
                need(plain(i,j,n))
            else:
                need(twin(r,-11,'890c0283c12083c20481f9') and twin(r,4,'7c'))
                # Compare raw FILE records including initialized pointers. Check their common alias and zero-fill.
                offsets=[k for k in range(-3,n) if i+k in relocs]
                need(offsets==[0,8] and word(X,i)==word(X,i+8) and samebytes(i,j,n))
                ptr=word(X,i)
                need(section(X,ptr)==section(Y,ptr)=='bss' and samebytes(ptr,ptr,1))
            return result('END'+str(step),i,j,n,'Exclusive bound, stride %d, count %d'%(step,n//step))
        if s=='movsx ebx, word ptr [esi + eax + VA]':
            p=related(r,'mov edx, VA',2);q=related(r,s,2)
            end=companions(r,'cmp edx, VA',1)[0]
            need(p and q and p[2]<h<q[2]<end[2] and twin(p,-3,'8bf3ba') and twin(p,4,'8d4304f7de0fbf6afe'))
            need(twin(end,-11,'83c20883c11083c00881fa') and twin(end,4,'7c'))
            n=loopsize(p,end,8)
            need(n and plain(v,t,n))
            return result('INDEX16',v,t,n,'Four word fields within an eight-byte record')
        if s=='mov edi, VA':
            p=companions(r,'cmp edi, VA',1)[0]
            need(twin(p,-19,'83c10183c60483f9108946fc7cde83c71081ff'))
            need(twin(p,4,'7c') and twin(r,26,'0fb6140f'))
            n=loopsize(r,p,16)
            need(n and plain(v,t,n))
            return result('INDEX8',v,t,n,'Inner byte index 0..15, outer stride 16')
        if s=='push dword ptr [VA]':
            need(twin(r,-2,'ff35'))
            if v not in relocs:
                need(plain(v,t,4))
                return result('PUSH4',v,t,4,'Immediate value 0x%08X'%word(X,v))
            need(twin(r,-7,'68') and twin(r,4,'8d85') and twin(r,10,'50e8'))
            n=word(X,a+h-6);i,j=word(X,v),word(Y,t)
            need(n==word(Y,o+h-6) and n%2==0 and plain(i,j,n))
            return result('PUSH_PTR',i,j,n,'Pointer in a slot, first push gives length')
        if s in ('mov esi, dword ptr [eax + VA]','mov esi, dword ptr [4*esi + VA]'):
            need('4*esi' in s or twin(r,-7,'8bc6c1e0028bb0'))
            p=related(r,'mov eax, dword ptr [eax + VA]',4)
            need(p and plain(v+4,t+4,len(days())) and rw(X,v+4,len(days()))==days())
            if plain(v,t,4):
                return result('BIAS',v,t,4+len(days()),'Biased index, all slots from 0 on equal')
            return result('BIAS',v+4,t+4,len(days()),
                'Biased index, slot 0 differs: %d/%d, reachability unknown'%(word(X,v),word(Y,t)),False)
        raise Unsupported
    # The code around these references shows which bytes they stand for.  Which of them are in conflict depends on the build.
    cases={r:one_case(r) for r in rows if r[1]+r[2] in special}
    assert {r[1]+r[2]:z[0] for r,z in cases.items()}==special

    YES, NO, UNK = "supported", "disproved", "open"
    reasons = {
        "SOURCE": "No independent unique source",
        "ACCESS": "Operand width or role unclear",
        "BIAS": "Missing reachable range for biased index",
        "LAYOUT": "Unverified structure or boundary",
        "STRUCT": "Unverified structure identity",
        "ALIAS": "No independent writable identity",
        "POINTER": "Unresolved embedded pointer",
        "INDEX": "Missing index bounds or stride",
        "LIMIT": "Missing loop boundary proof",
        "ADDRESS": "Missing extent or use",
        "FORMAT": "Incompatible region or type",
        "CONFLICT": "Several targets for one, without a reviewed range",
    }
    def verified(rule,n,info):return YES,rule,n,info,''
    def uncertain(rule,info='-',n=0):return UNK,rule,n,info,reasons[rule]
    def denied(rule,n,info):return NO,rule,n,info,'Unequal values for a direct read of known width'
    def find_width(r):
        s=access(r)
        if s!='?':return s,exactWidth(s)
        # Special form, two separately relocated operands. Confirm both slots, including mapped code destination.
        a,o,h,v,t,u=r
        if h==4 and twin(r,-4,'83ec') and twin(r,-1,'a1'):return 'mov eax, dword ptr [VA]',4
        if h>=6 and twin(r,-6,'c705') and a+h-4 in relocs:return 'mov dword ptr [OTHER], VA',0
        if not (h>=2 and twin(r,-2,'c705') and a+h+4 in relocs):return '?',0
        if any(x[2]==h+4 for x in byspan[a]):return 'mov dword ptr [VA], OTHER',4
        p,q=word(X,a+h+4),word(Y,o+h+4)
        if ascode(X,p) and ascode(X,p)==ascode(Y,q) and any(
            d==h+4 and m=='a' and mapping[b]+k==q for d,m,b,k in L[0][a]):
            return 'mov dword ptr [VA], CODE',4
        return '?',0
    def direct_witness(r,n):
        a,o,h,v,t,u=r
        if not independent(v,t,cn[a]):return None
        for z,d in sorted(SX[v]):
            if z==cn[a] or len(clsN[z])!=1:continue
            p=clsN[z][0];q=clsO[z][0]
            if word(Y,q+d)==t and find_width((p,q,d,v,t,1))[1]==n:return p+d,q+d
        return None
    def cell(v,t,n,rule,info):
        if not pointer_free(v,n):return uncertain('POINTER',info,n)
        if not samekind(v,t) or rw(X,v,n) is None or rw(Y,t,n) is None:return uncertain('FORMAT',info,n)
        info+=';hex='+rw(X,v,n).hex()+'/'+rw(Y,t,n).hex()
        if rw(X,v,n)!=rw(Y,t,n):return denied(rule,n,info)
        return verified(rule,n,info)
    def code_or_literal(v,t):
        if v not in relocs:return None
        i,j=word(X,v),word(Y,t)
        if literal(i,j):return 'string='+H(i)+'/'+H(j)+';n='+str(literal(i,j))
        s=ascode(X,i)
        if s is not None and s==ascode(Y,j) and mapping[i-s[1]]==j-s[1] and (len(clsN[s[0]])==1 or i-s[1] in pins):
            return 'code='+H(i)+'/'+H(j)+';class+offset='+str(s)
        return None
    def hdr_proof(r,s):
        a,o,h,v,t,u=r
        if '[eax + VA]' in s:
            loads=companions(r,'mov eax, dword ptr [VA]',-1)
            if not loads or loads[0][3:5]!=(X.image_base+60,Y.image_base+60):return None
        x=header(X,v,s);y=header(Y,t,s)
        if x and y and x==y:return str(x)
    def match_range(r,x,y,n,offset):
        return r[3]==x+offset and r[4]==y+offset and 0<=offset<=n+2
    def extra_fields():
        # Companion sites used to establish the interval are checked at their own addends.
        z={}
        for r,(rule,x,y,n,sha,note,ok) in cases.items():
            if rule in ('END8','END32'):
                fields=[(companions(r,access(r).replace('cmp','mov'),-1)[0],0)]
            elif rule=='INDEX16':
                fields=[(related(r,'mov edx, VA',2),2),(related(r,access(r),2),2),
                        (companions(r,'cmp edx, VA',1)[0],n+2)]
            elif rule=='INDEX8':fields=[(companions(r,'cmp edi, VA',1)[0],n)]
            else:continue
            for row,delta in fields:
                assert ok and match_range(row,x,y,n,delta) and row not in cases and row not in z
                z[row]=verified('COMPANION',n,'parent='+H(r[0]+r[2])+';delta='+str(delta)+';'+sha)
        return z
    related_checks=extra_fields()
    def judge(r):
        a,o,h,v,t,u=r
        if basis(a,h,u)=='ambiguous':return uncertain('SOURCE','candidate_VAs='+str(len(targets[a,h])))
        if not samekind(v,t):return uncertain('FORMAT')
        if r in related_checks:return related_checks[r]
        if r in cases:
            role,x,y,n,sha,note,ok=cases[r]
            info=H(x)+'/'+H(y)+';'+sha+';'+note
            return verified(role,n,info) if ok else uncertain(role,info,n)
        if r in conf:return uncertain('CONFLICT')
        s,n=find_width(r)
        if tag(X,v)=='hdr':
            z=hdr_proof(r,s)
            return verified('HEADER',0,z) if z else uncertain('FORMAT')
        if v in impX:
            if imported(v,t,s):return verified('IAT',4,str(impX[v]))
            if n==4 and t in impY:return denied('IAT',4,str((impX[v],impY[t])))
            return uncertain('FORMAT')
        if tclass(v)=='string':
            z=literal(v,t)
            if z:return verified('STRING',z,'unit='+str(stringlen(name(v))[1])+';'+digest(rw(X,v,z)))
            return uncertain('FORMAT')
        if tclass(v)=='constant':
            z=constant(v,t,s)
            if z:return verified('REAL',z,rw(X,v,z).hex())
            return uncertain('FORMAT')
        f=form(v)
        if f:
            state,info=stable_struct(f,v,t)
            if state=='ok':return verified(f.upper(),0,info)
            return uncertain('LAYOUT' if state=='unsupported' else 'STRUCT',f+';'+info)
        if s=='?':return uncertain('ACCESS')
        if n:
            if tag(X,v)=='.rdata':return cell(v,t,n,'READONLY','direct')
            if tag(X,v)=='.data':
                pair=direct_witness(r,n)
                if not pair:return uncertain('ALIAS','initial='+rw(X,v,n).hex()+'/'+rw(Y,t,n).hex(),n)
                info='independent='+H(pair[0])+'/'+H(pair[1])
                if n==4 and (z:=code_or_literal(v,t)):return verified('PTR',4,info+';'+z)
                return cell(v,t,n,'WRITABLE',info)
        if s.startswith('cmp ') and not re.search(r'\[[^]]*VA',s):return uncertain('LIMIT')
        if re.search(r'\[[^]]*VA',s):return uncertain('INDEX')
        return uncertain('ADDRESS')
    results={r:judge(r) for r in resolved}

    assert len(results) == len({a+h for a,o,h,v,t,u in results}) == len({o+h for a,o,h,v,t,u in results}) == len(E)
    assert {(o,h,t) for a,o,h,v,t,u in results} == {(p,h,v) for p,h,m,v in R[2]}
    assert all(word(X,a+h)==v and word(Y,o+h)==t for a,o,h,v,t,u in results)
    assert checkgraph(mapping) and all(mapping[a]==o for _,_,a,o in pinrows)
    return results, X, Y, rw, word, relocs, mapping, N, O, cn, co, basis


# The reviewed evidence.  Its tables name every place in the original, so they hold for every build.  They are read only after
# recomputing the independent inventory and all of its initial classifications.
EVIDENCE = {
    "decisions": "362ee06eb4df49127790da9714dc2500d5be997572a5e14f341b71a29ac7ee3d",
    "regions": "7723f190273ffe563a04cc09c6fa5546517a1e3a822c62225282b5f589ebd7c6",
    "slots": "abb073d94ec1938d5a2641b332822e74e9daeb81e886d895e111c7560ab66853",
    "paths": "5116687346bc2b10254d633e7da333d86c44304024beebd0e1d6dec17a9acd4a",
    "uses": "3497c681dcb4905826d8443020771b2d1a679a314f2e8d391da85a46589cbd22",
    "cases": "a202cf803426fe6e205a6f1fa0aa72049972ab61b31d4a34ecf30088dbfe8ab5",
}
STAGES = ("typed", "tables", "bounded", "conditional")


def evidence(root, name):
    data = (root / (name+".tsv")).read_bytes()
    if sha256(data).hexdigest() != EVIDENCE[name]:
        raise ValueError("Unexpected review data: " + name)
    return list(csv.DictReader(io.StringIO(data.decode("ascii")), delimiter="\t"))


def encode(head, rows):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(head.split())
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def number(s):
    return int(s, 16)


def verify(first, root):
    results, X, Y, rw, word, relocs, mapping, N, O, cn, co, basis = first
    back = {o:a for a,o in mapping.items()}
    entries = {"product": sorted(N), "original": sorted(O)}
    records = {o+h: (a,o,h,v,t,u,decision) for (a,o,h,v,t,u),decision in results.items()}

    def code(img, v):
        section = img.section_of_va(v)
        return section is not None and section.name == ".text"

    def partner(y):
        """The place in the product of an address in the code of the original"""
        o = entries["original"][bisect.bisect_right(entries["original"], y)-1]
        assert o <= y < o+len(O[o][0])
        return back[o]+y-o

    def same_code(x, y):
        a = entries["product"][bisect.bisect_right(entries["product"], x)-1]
        return a <= x < a+len(N[a][0]) and mapping[a]+x-a == y

    def counts(label, decisions):
        stats = Counter(decisions.values())
        assert set(stats) <= {"supported", "disproved", "open"}
        return label, len(decisions), stats["supported"], stats["disproved"], stats["open"]

    def follow(site, rows):
        """Finds the regions of one structure in the product: {start in the original: (start in the product, bytes)}.

        The reference itself leads to the first one, and its pointers lead to the others.  An array goes on behind the part that
        a pointer names.  Every region must have the bytes of the original, except for its pointers.  The table lists their offsets
        and says whether they lead to code or to data, and the product must have relocations there and nowhere else in the region.
        """
        v, t = records[site][3:5]
        known, found, todo, links = {t:v, t-4:v-4}, {}, {}, set()
        for r in rows:
            y, n = number(r["start"]), int(r["bytes"])
            assert sha256(rw(Y,y,n)).hexdigest() == r["sha256"]
            assert todo.setdefault(y, (n, r["pointers"])) == (n, r["pointers"])
        while todo:
            ready = [y for y in todo if y in known]
            if not ready:
                ends = {y+n:x+n for y,(x,n) in found.items()}
                ready = [min(y for y in todo if y in ends)]
                known[ready[0]] = ends[ready[0]]
            for y in ready:
                x, (n, listed) = known[y], todo.pop(y)
                left, right = bytearray(rw(X,x,n)), bytearray(rw(Y,y,n))
                pointers = {int(p[:-1]):p[-1] for p in listed.split(",")} if listed != "-" else {}
                assert {k for k in range(-3,n) if x+k in relocs} == set(pointers)
                for k, kind in pointers.items():
                    p, q = word(X,x+k), word(Y,y+k)
                    assert code(X,p) == code(Y,q) == (kind == "c")
                    if kind == "c":
                        assert same_code(p, q)
                    else:
                        assert known.setdefault(q, p) == p
                        links.add((p, q))
                    left[k:k+4] = right[k:k+4] = bytes(4)
                assert left == right
                found[y] = x, n
        # Every pointer to data must lead into a region of this structure.
        assert all(any(y <= q < y+n and p-q == x-y for y,(x,n) in found.items()) for p,q in links)
        return found

    state = {i: r[-1][0] for i,r in records.items()}
    report = [counts("independent", state)]
    changes = evidence(root, "decisions")
    selected = {number(r["site"]):r for r in changes}
    assert len(selected) == len(changes) == 215
    for site, row in selected.items():
        decision = records[site][-1]
        assert records[site][4] == number(row["target"])
        # A structure can be easier to read in another build.  Its evidence must hold there as well.
        assert decision[:2] == ("open",row["prior"]) or decision[0] == "supported" and row["stage"] == "typed"

    # Re-read both typed regions and all ordered code slots. Repeated slots
    # in a structure are allowed, as the same address can be visited twice.
    typed = defaultdict(list)
    for r in evidence(root, "regions"):
        assert selected[number(r["site"])]["stage"] == "typed"
        typed[number(r["site"])].append(r)
    regions = {site:follow(site, rows) for site,rows in typed.items()}

    paths = set()
    for r in evidence(root, "paths"):
        site = number(r["site"])
        a,o,h,v,t,u,d = records[site]
        assert selected[site]["stage"] == "typed"
        ry,sy,ly,vy,ey = (number(r[k]) for k in ("root","structure","slot","via","edge"))
        rx = partner(ry)
        sx = word(X,rx)
        lx = sx+ly-sy
        vx = word(X,lx)
        assert rx in relocs and lx in relocs and same_code(vx, vy)
        assert (vx+ey-vy in relocs) == (r["kind"] != "r")
        for image,root_site,obj,slot,via,edge,start in ((X,rx,sx,lx,vx,vx+ey-vy,a), (Y,ry,sy,ly,vy,ey,o)):
            assert word(image,root_site) == obj and word(image,slot) == via
            dest = word(image,edge)
            if r["kind"] == "r":
                dest = (dest+edge+4) % (1 << 32)
            assert dest == start
        paths.add(site)

    slots = defaultdict(list)
    tables = {records[site][4]:records[site][3] for site,row in selected.items() if row["stage"] == "tables"}
    for r in evidence(root, "slots"):
        key, y, o, add = number(r["key"]), number(r["slot"]), number(r["entry"]), int(r["addend"])
        if r["stage"] == "typed":
            start = max(s for s in regions[key] if s <= y)
            x, n = regions[key][start]
            assert y+4 <= start+n
            x += y-start
        else:
            x = tables[key]+y-key
        a = back[o]
        assert x in relocs and mapping[a] == o and cn[a] == co[o]
        assert word(X,x) == a+add and word(Y,y) == o+add
        slots[r["stage"],key].append((x,y))

    uses = defaultdict(list)
    for r in evidence(root, "uses"):
        partner(number(r["use"]))
        uses[number(r["site"])].append(r)
    ranges = Counter()
    verdicts = Counter()
    for stage in STAGES:
        for i,r in selected.items():
            if r["stage"] != stage:
                continue
            a,o,h,v,t,u,d = records[i]
            assert state[i] == d[0]
            n = int(r["count"])
            if stage == "typed":
                assert regions[i] and len(slots[stage,i]) == n
                assert d[1] != "SOURCE" or i in paths
            elif stage == "tables":
                assert slots[stage,t] == [(v+4*j,t+4*j) for j in range(n)]
                assert word(X,a+h) == v and word(Y,i) == t
            else:
                # Review supplied the bounds. Recheck contents for every touched
                # byte, including zero-filled virtual storage, on both sides.
                offsets = set()
                for use in uses.pop(i):
                    delta,width,stride,count = (int(use[k]) for k in ("delta","width","stride","count"))
                    assert width > 0 and count > 0
                    for j in range(count):
                        z = delta+j*stride
                        left = rw(X,v+z,width)
                        assert left is not None and left == rw(Y,t+z,width)
                        assert not any(k in relocs for k in range(v+z-3,v+z+width))
                        offsets.update(range(z,z+width))
                assert len(offsets) == n
                if r["identity"] == "WR_DIRECT":
                    covered = set()
                    for key in r["anchors"].split(","):
                        p,q,k,x,y,size,prior = records[number(key)]
                        assert size == 1 and p != a and x-v == y-t
                        assert prior[1] in ("WRITABLE","ALIAS") and prior[2] == 4
                        covered.update(range(x-v,x-v+4))
                    assert offsets <= covered
                else:
                    assert r["identity"] == "RO_VALUE"
                    assert all(not (im.section_of_va(address).chars & 0x80000000)
                               for im,address in ((X,v),(Y,t)))
                if stage == "conditional":
                    assert i == 0x60615E and t == 0x65AF44 and offsets == set(range(512))
                ranges[stage] += n
                verdicts[r["review"]] += 1
            state[i] = "supported"
        report.append(counts(stage, state))
        assert report[-1][3] == 0
    assert not uses and ranges == {"bounded":45115,"conditional":512}
    assert verdicts == {"both":48,"reviewed":37,"P4":1}

    ledger = []
    for i in sorted(records, key=lambda i: records[i][0]+records[i][2]):
        a,o,h,v,t,u,d = records[i]
        status,rule,width,proof,missing = d
        extra = selected.get(i,{})
        ledger.append((f"{a+h:X}",f"{i:X}",f"{v:X}",f"{t:X}",basis(a,h,u),
                       status,rule,width,proof,missing,extra.get("stage","-"),
                       extra.get("rule",rule),state[i],extra.get("review","-")))
    return {
        "counts.tsv": encode("stage total supported disproved open", report),
        "references.tsv": encode("site peer product_target original_target pairing initial initial_rule "
                                 "initial_bytes initial_evidence initial_gap stage final_rule final review", ledger)
    }


def main():
    if repo.arguments(__doc__, 0):
        raise SystemExit(__doc__)
    if not __debug__:
        raise SystemExit("Use python -I -B -X utf8 tools/verify/static_refs.py without -O")
    product, original, link_map = (repo.archived(k) for k in ("base_exe","original_exe","base_map"))
    folder = repo.new_work_dir("static-refs")
    dn, do = folder / "base.dis", folder / "original.dis"
    original_db.objdump(product, dn, True)
    original_db.objdump(original, do, False)
    root = repo.need("static_data")
    first = inventory(product, original, link_map, dn, do, {number(r["site"]):r["rule"] for r in evidence(root, "cases")})
    outputs = verify(first, root)
    for name, value in outputs.items():
        path = folder / name
        with path.open("xb") as stream:
            if stream.write(value) != len(value):
                raise OSError("short write")
        if path.read_bytes() != value:
            raise OSError("read-back mismatch")
    report = outputs["counts.tsv"].decode()
    print(report, end="")
    print("The final row assumes P4. Without that assumption, %s remain open." % report.split("\n")[-3].split("\t")[-1])
    if sha256(outputs["references.tsv"]).hexdigest() != repo.recorded("references"):
        raise SystemExit("The results are not the recorded ones: " + repo.show(folder))
    print("PASS", repo.show(folder))


if __name__ == "__main__":
    repo.run(main)
