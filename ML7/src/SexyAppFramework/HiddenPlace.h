#ifndef __HIDDENPLACE_H__
#define __HIDDENPLACE_H__
// ours, without a source, see research/r464-ml7/README.md
// All names of a namespace stand at one place in an object's table of names.  P gives the place, and the N + 1 members take two numbers each.
#define HIDDEN_PLACE(P, N) namespace Hidden##P { template<int I> struct T { static void* x; }; \
	template<int I> void* T<I>::x = &T<I ? I - 1 : 0>::x; template struct T<N>; }
#endif
