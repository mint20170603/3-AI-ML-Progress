#include "PakInterface.h"
#include <windows.h>
#include <direct.h>

typedef unsigned char uchar;
typedef unsigned short ushort;
typedef unsigned long ulong;

enum
{
	FILEFLAGS_END = 0x80
};

// [1051] 原为 PakInterface* gPakInterface = new PakInterface();（不会解构）。原版是静态物件（0x75B410：650660 建构，651000 在程式结束时解构）加一个指向它的指标：
// 测试版 map 有 ?gPakInterface@@3PAVPakInterface@@A（6AC500，值是物件的位址 76599C），1051 的 69CC24 存着 75B410
static PakInterface gPakInterfaceStat;  // 名字照测试版 map 的 ??__EgPakInterfaceStat@@YAXXZ／??__FgPakInterfaceStat@@YAXXZ（sexyappframework:PakInterface.obj；没有这个物件的公开符号，所以写成 static）
PakInterface* gPakInterface = &gPakInterfaceStat;

static std::string StringToUpper(const std::string& theString)
{
	std::string aString;

	for (unsigned i = 0; i < theString.length(); i++)
		aString += toupper(theString[i]);

	return aString;
} int UnusedEPakInterface0001() { return UnusedEPakInterface0001() * 3 + 1; } int UnusedEPakInterface0002() { return UnusedEPakInterface0002() * 3 + 1; } int UnusedEPakInterface0003() { return UnusedEPakInterface0003() * 3 + 1; } int UnusedEPakInterface0004() { return UnusedEPakInterface0004() * 3 + 1; } int UnusedEPakInterface0005() { return UnusedEPakInterface0005() * 3 + 1; } int UnusedEPakInterface0006() { return UnusedEPakInterface0006() * 3 + 1; } int UnusedEPakInterface0007() { return UnusedEPakInterface0007() * 3 + 1; } int UnusedEPakInterface0008() { return UnusedEPakInterface0008() * 3 + 1; }

PakInterface::PakInterface()
{
	if (GetPakPtr() == NULL)
		*gPakInterfaceP = this;
} int UnusedEPakInterface0009() { return UnusedEPakInterface0009() * 3 + 1; }

PakInterface::~PakInterface()
{
}

bool PakInterface::AddPakFile(const std::string& theFileName)
{
	HANDLE aFileHandle = CreateFile(theFileName.c_str(), GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING, 0, NULL);
	int aFileSize;

	if (aFileHandle == INVALID_HANDLE_VALUE)
	{
		// [1051] 原为直接 return false。原版 0x5D7D90 打不开档案时，改从执行档本身的 "PAK" 资源载入
		HMODULE aModule = GetModuleHandle(NULL);
		HRSRC aResInfo = FindResource(aModule, theFileName.c_str(), "PAK");
		if (aResInfo == NULL)
			return false;

		aFileSize = SizeofResource(aModule, aResInfo);
		HGLOBAL aResData = LoadResource(aModule, aResInfo);
		if (aResData == NULL)
			return false;

		void* aResPtr = LockResource(aResData);
		if (aResPtr == NULL)
			return false;

		mPakCollectionList.push_back(PakCollection());
		PakCollection* aResCollection = &mPakCollectionList.back();
		aResCollection->mFileHandle = NULL;
		aResCollection->mMappingHandle = NULL;
		aResCollection->mDataPtr = aResPtr;
	}
	else
	{
		aFileSize = GetFileSize(aFileHandle, 0);

		HANDLE aFileMapping = CreateFileMapping(aFileHandle, NULL, PAGE_READONLY, 0, aFileSize, NULL);
		if (aFileMapping == NULL)
		{
			CloseHandle(aFileHandle);
			return false;
		}

		void* aPtr = MapViewOfFile(aFileMapping, FILE_MAP_READ, 0, 0, aFileSize);
		if (aPtr == NULL)
		{
			CloseHandle(aFileMapping);
			CloseHandle(aFileHandle);
			return false;
		}

		mPakCollectionList.push_back(PakCollection());
		PakCollection* aFileCollection = &mPakCollectionList.back();
		aFileCollection->mFileHandle = aFileHandle;
		aFileCollection->mMappingHandle = aFileMapping;
		aFileCollection->mDataPtr = aPtr;
	}

	PakCollection* aPakCollection = &mPakCollectionList.back();  // [1051] 两条路之后都重新取串列最后一项
	
	PakRecordMap::iterator aRecordItr = mPakRecordMap.insert(PakRecordMap::value_type(StringToUpper(theFileName), PakRecord())).first;
	PakRecord* aPakRecord = &(aRecordItr->second);
	aPakRecord->mCollection = aPakCollection;
	aPakRecord->mFileName = theFileName;
	aPakRecord->mStartPos = 0;
	aPakRecord->mSize = aFileSize;
	
	PFILE* aFP = FOpen(theFileName.c_str(), "rb");
	if (aFP == NULL)
		return false;

	ulong aMagic = 0;
	FRead(&aMagic, sizeof(ulong), 1, aFP);
	if (aMagic != 0xBAC04AC0)
	{
		FClose(aFP);
		return false;
	}

	ulong aVersion = 0;
	FRead(&aVersion, sizeof(ulong), 1, aFP);
	if (aVersion > 0)
	{
		FClose(aFP);
		return false;
	}

	int aPos = 0;

	for (;;)
	{
		uchar aFlags = 0;
		int aCount = FRead(&aFlags, 1, 1, aFP);
		if ((aFlags & FILEFLAGS_END) || (aCount == 0))
			break;

		uchar aNameWidth = 0;
		char aName[256];
		FRead(&aNameWidth, 1, 1, aFP);
		FRead(aName, 1, aNameWidth, aFP);
		aName[aNameWidth] = 0;

		int aSrcSize = 0;
		FRead(&aSrcSize, sizeof(int), 1, aFP);
		FILETIME aFileTime;
		FRead(&aFileTime, sizeof(FILETIME), 1, aFP);

		PakRecordMap::iterator aRecordItr = mPakRecordMap.insert(PakRecordMap::value_type(StringToUpper(aName), PakRecord())).first;
		PakRecord* aPakRecord = &(aRecordItr->second);
		aPakRecord->mCollection = aPakCollection;
		aPakRecord->mFileName = aName;
		aPakRecord->mStartPos = aPos;
		aPakRecord->mSize = aSrcSize;
		aPakRecord->mFileTime = aFileTime;

		aPos += aSrcSize;
	}

	int anOffset = FTell(aFP);

	// Now fix file starts
	aRecordItr = mPakRecordMap.begin();
	while (aRecordItr != mPakRecordMap.end())
	{
		PakRecord* aPakRecord = &(aRecordItr->second);
		if (aPakRecord->mCollection == aPakCollection)
			aPakRecord->mStartPos += anOffset;
		++aRecordItr;
	}

	FClose(aFP);

	return true;
}

//0x5D84D0
static void FixFileName(const char* theFileName, char* theUpperName)
{
	// 检测路径是否为从盘符开始的绝对路径
	if ((theFileName[0] != 0) && (theFileName[1] == ':'))
	{
		char aDir[256];
		getcwd(aDir, 256);  // 取得当前工作路径
		int aLen = strlen(aDir);
		aDir[aLen++] = '\\';
		aDir[aLen] = 0;

		// 判断 theFileName 文件是否位于当前目录下
		if (strnicmp(aDir, theFileName, aLen) == 0)
			theFileName += aLen;  // 若是，则跳过从盘符到当前目录的部分，转化为相对路径
	}

	bool lastSlash = false;
	const char* aSrc = theFileName;
	char* aDest = theUpperName;

	for (;;)
	{
		char c = *(aSrc++);

		if ((c == '\\') || (c == '/'))
		{
			// 统一转为右斜杠，且多个斜杠的情况下只保留一个
			if (!lastSlash)
				*(aDest++) = '\\';
			lastSlash = true;
		}
		else if ((c == '.') && (lastSlash) && (*aSrc == '.'))
		{
			// We have a '/..' on our hands
			aDest--;
			while ((aDest > theUpperName + 1) && (*(aDest-1) != '\\'))  // 回退到上一层目录
				--aDest;
			aSrc++;
			// 此处将形如“a\b\..\c”的路径简化为“a\c”
		}
		else
		{
			*(aDest++) = toupper((uchar) c);
			if (c == 0)
				break;
			lastSlash = false;				
		}
	}
} int UnusedEPakInterface0010() { return UnusedEPakInterface0010() * 3 + 1; } int UnusedEPakInterface0011() { return UnusedEPakInterface0011() * 3 + 1; } int UnusedEPakInterface0012() { return 0x12345678; } int UnusedEPakInterface0013() { return 0x12345678; }

//0x5D85C0
PFILE* PakInterface::FOpen(const char* theFileName, const char* anAccess)
{
	if ((stricmp(anAccess, "r") == 0) || (stricmp(anAccess, "rb") == 0) || (stricmp(anAccess, "rt") == 0))
	{
		char anUpperName[256];
		FixFileName(theFileName, anUpperName);
		
		PakRecordMap::iterator anItr = mPakRecordMap.find(anUpperName);
		if (anItr != mPakRecordMap.end())
		{			
			PFILE* aPFP = new PFILE;
			aPFP->mRecord = &anItr->second;
			aPFP->mPos = 0;
			aPFP->mFP = NULL;
			return aPFP;
		}
	}

	FILE* aFP = fopen(theFileName, anAccess);
	if (aFP == NULL)
		return NULL;
	PFILE* aPFP = new PFILE;
	aPFP->mRecord = NULL;
	aPFP->mPos = 0;
	aPFP->mFP = aFP;
	return aPFP;
}

//0x5D8780
int PakInterface::FClose(PFILE* theFile)
{
	if (theFile->mRecord == NULL)
		fclose(theFile->mFP);
	delete theFile;
	return 0;
} int UnusedEPakInterface0014() { return UnusedEPakInterface0014() * 3 + 1; } int UnusedEPakInterface0015() { return UnusedEPakInterface0015() * 3 + 1; } int UnusedEPakInterface0016() { return 0x12345678; }

//0x5D87B0
int PakInterface::FSeek(PFILE* theFile, long theOffset, int theOrigin)
{
	if (theFile->mRecord != NULL)
	{
		if (theOrigin == SEEK_SET)
			theFile->mPos = theOffset;
		else if (theOrigin == SEEK_END)
			theFile->mPos = theFile->mRecord->mSize - theOffset;
		else if (theOrigin == SEEK_CUR)
			theFile->mPos += theOffset;

		// 当前指针位置不能超过整个文件的大小，且不能小于 0
		theFile->mPos = max(min(theFile->mPos, theFile->mRecord->mSize), 0);
		return 0;
	}
	else
		return fseek(theFile->mFP, theOffset, theOrigin);
} int UnusedEPakInterface0017() { return UnusedEPakInterface0017() * 3 + 1; } int UnusedEPakInterface0018() { return UnusedEPakInterface0018() * 3 + 1; } int UnusedEPakInterface0019() { return UnusedEPakInterface0019() * 3 + 1; } int UnusedEPakInterface0020() { return 0x12345678; }

//0x5D8830
int PakInterface::FTell(PFILE* theFile)
{
	if (theFile->mRecord != NULL)
		return theFile->mPos;
	else
		return ftell(theFile->mFP);	
} int UnusedEPakInterface0021() { return UnusedEPakInterface0021() * 3 + 1; } int UnusedEPakInterface0022() { return UnusedEPakInterface0022() * 3 + 1; } int UnusedEPakInterface0023() { return 0x12345678; } int UnusedEPakInterface0024() { return 0x12345678; } int UnusedEPakInterface0025() { return 0x12345678; }

//0x5D8850
size_t PakInterface::FRead(void* thePtr, int theElemSize, int theCount, PFILE* theFile)
{
	if (theFile->mRecord != NULL)
	{
		// 实际读取的字节数不能超过当前资源文件剩余可读取的字节数
		int aSizeBytes = min(theElemSize*theCount, theFile->mRecord->mSize - theFile->mPos);

		// 取得在整个 pak 中开始读取的位置的指针
		uchar* src = (uchar*) theFile->mRecord->mCollection->mDataPtr + theFile->mRecord->mStartPos + theFile->mPos;
		uchar* dest = (uchar*) thePtr;
		for (int i = 0; i < aSizeBytes; i++)
			*(dest++) = (*src++) ^ 0xF7; // 'Decrypt'
		theFile->mPos += aSizeBytes;  // 读取完成后，移动当前读取位置的指针
		return aSizeBytes / theElemSize;  // 返回实际读取的项数
	}
	
	return fread(thePtr, theElemSize, theCount, theFile->mFP);	
} int UnusedEPakInterface0026() { return UnusedEPakInterface0026() * 3 + 1; } int UnusedEPakInterface0027() { return UnusedEPakInterface0027() * 3 + 1; }

int PakInterface::FGetC(PFILE* theFile)
{
	if (theFile->mRecord != NULL)
	{
		for (;;)
		{
			if (theFile->mPos >= theFile->mRecord->mSize)
				return EOF;		
			char aChar = *((char*) theFile->mRecord->mCollection->mDataPtr + theFile->mRecord->mStartPos + theFile->mPos++) ^ 0xF7;
			if (aChar != '\r')
				return (uchar) aChar;
		}
	}

	return fgetc(theFile->mFP);
}

int PakInterface::UnGetC(int theChar, PFILE* theFile)
{
	if (theFile->mRecord != NULL)
	{
		// This won't work if we're not pushing the same chars back in the stream
		theFile->mPos = max(theFile->mPos - 1, 0);
		return theChar;
	}

	return ungetc(theChar, theFile->mFP);
}

char* PakInterface::FGetS(char* thePtr, int theSize, PFILE* theFile)
{
	if (theFile->mRecord != NULL)
	{
		int anIdx = 0;
		while (anIdx < theSize)
		{
			if (theFile->mPos >= theFile->mRecord->mSize)
			{
				if (anIdx == 0)
					return NULL;
				break;
			}
			char aChar = *((char*) theFile->mRecord->mCollection->mDataPtr + theFile->mRecord->mStartPos + theFile->mPos++) ^ 0xF7;
			if (aChar != '\r')
				thePtr[anIdx++] = aChar;
			if (aChar == '\n')
				break;
		}
		thePtr[anIdx] = 0;
		return thePtr;
	}

	return fgets(thePtr, theSize, theFile->mFP);
} int UnusedEPakInterface0028() { return UnusedEPakInterface0028() * 3 + 1; } int UnusedEPakInterface0029() { return UnusedEPakInterface0029() * 3 + 1; } int UnusedEPakInterface0030() { return UnusedEPakInterface0030() * 3 + 1; }

int PakInterface::FEof(PFILE* theFile)
{
	if (theFile->mRecord != NULL)
		return theFile->mPos >= theFile->mRecord->mSize;
	else
		return feof(theFile->mFP);
} void UnusedEPakInterface0031() {} int UnusedEPakInterface0032() { return 0x12345678; }

bool PakInterface::PFindNext(PFindData* theFindData, LPWIN32_FIND_DATA lpFindFileData)
{
	PakRecordMap::iterator anItr;
	if (theFindData->mLastFind.size() == 0)
		anItr = mPakRecordMap.begin();
	else
	{
		anItr = mPakRecordMap.find(theFindData->mLastFind);
		if (anItr != mPakRecordMap.end())
			anItr++;
	}

	while (anItr != mPakRecordMap.end())
	{
		const char* aFileName = anItr->first.c_str();
		PakRecord* aPakRecord = &anItr->second;

		int aStarPos = (int) theFindData->mFindCriteria.find('*');
		if (aStarPos != -1)
		{
			if (strncmp(theFindData->mFindCriteria.c_str(), aFileName, aStarPos) == 0)
			{				
				// First part matches
				const char* anEndData = theFindData->mFindCriteria.c_str() + aStarPos + 1;
				if ((*anEndData == 0) || (strcmp(anEndData, ".*") == 0) ||								
					(strcmp(theFindData->mFindCriteria.c_str() + aStarPos + 1, 
					aFileName + strlen(aFileName) - (theFindData->mFindCriteria.length() - aStarPos) + 1) == 0))
				{
					// Matches before and after star
					memset(lpFindFileData, 0, sizeof(lpFindFileData));
					
					int aLastSlashPos = (int) anItr->second.mFileName.rfind('\\');
					if (aLastSlashPos == -1)
						strcpy(lpFindFileData->cFileName, anItr->second.mFileName.c_str());
					else
						strcpy(lpFindFileData->cFileName, anItr->second.mFileName.c_str() + aLastSlashPos + 1);

					const char* aEndStr = aFileName + strlen(aFileName) - (theFindData->mFindCriteria.length() - aStarPos) + 1;
					if (strchr(aEndStr, '\\') != NULL)
						lpFindFileData->dwFileAttributes |= FILE_ATTRIBUTE_DIRECTORY;

					lpFindFileData->nFileSizeLow = aPakRecord->mSize;
					lpFindFileData->ftCreationTime = aPakRecord->mFileTime;
					lpFindFileData->ftLastWriteTime = aPakRecord->mFileTime;
					lpFindFileData->ftLastAccessTime = aPakRecord->mFileTime;
					theFindData->mLastFind = aFileName;

					return true;
				}
			}
		}

		++anItr;
	}

	return false;
}

HANDLE PakInterface::FindFirstFile(LPCTSTR lpFileName, LPWIN32_FIND_DATA lpFindFileData)
{
	PFindData* aFindData = new PFindData;

	char anUpperName[256];
	FixFileName(lpFileName, anUpperName);
	aFindData->mFindCriteria = anUpperName;
	aFindData->mWHandle = INVALID_HANDLE_VALUE;

	if (PFindNext(aFindData, lpFindFileData))
		return (HANDLE) aFindData;

	aFindData->mWHandle = ::FindFirstFile(aFindData->mFindCriteria.c_str(), lpFindFileData);
	if (aFindData->mWHandle != INVALID_HANDLE_VALUE)
		return (HANDLE) aFindData;

	delete aFindData;
	return INVALID_HANDLE_VALUE;
}

BOOL PakInterface::FindNextFile(HANDLE hFindFile, LPWIN32_FIND_DATA lpFindFileData)
{
	PFindData* aFindData = (PFindData*) hFindFile;

	if (aFindData->mWHandle == INVALID_HANDLE_VALUE)
	{
		if (PFindNext(aFindData, lpFindFileData))
			return TRUE;

		aFindData->mWHandle = ::FindFirstFile(aFindData->mFindCriteria.c_str(), lpFindFileData);
		return (aFindData->mWHandle != INVALID_HANDLE_VALUE);			
	}
	
	return ::FindNextFile(aFindData->mWHandle, lpFindFileData);
}

BOOL PakInterface::FindClose(HANDLE hFindFile)
{
	PFindData* aFindData = (PFindData*) hFindFile;

	if (aFindData->mWHandle != INVALID_HANDLE_VALUE)
		::FindClose(aFindData->mWHandle);

	delete aFindData;
	return TRUE;
}

extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable243[])() = { UnusedEPakInterface0001 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable438[])() = { UnusedEPakInterface0002 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable3094[])() = { UnusedEPakInterface0003 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable3472[])() = { UnusedEPakInterface0004 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable3756[])() = { UnusedEPakInterface0005 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable4998[])() = { UnusedEPakInterface0006 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable5406[])() = { UnusedEPakInterface0007 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable6250[])() = { UnusedEPakInterface0008 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable6388[])() = { UnusedEPakInterface0009 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable7722[])() = { UnusedEPakInterface0010 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable8624[])() = { UnusedEPakInterface0011 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable8729[])() = { UnusedEPakInterface0012 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable9160[])() = { UnusedEPakInterface0013 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable9752[])() = { UnusedEPakInterface0014 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable9998[])() = { UnusedEPakInterface0015 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable12379[])() = { UnusedEPakInterface0016 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable14881[])() = { UnusedEPakInterface0017 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable15395[])() = { UnusedEPakInterface0018 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable18699[])() = { UnusedEPakInterface0019 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable19418[])() = { UnusedEPakInterface0020 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable20395[])() = { UnusedEPakInterface0021 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable21329[])() = { UnusedEPakInterface0022 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable23120[])() = { UnusedEPakInterface0023 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable23452[])() = { UnusedEPakInterface0024 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable24077[])() = { UnusedEPakInterface0025 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable24188[])() = { UnusedEPakInterface0026 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable24352[])() = { UnusedEPakInterface0027 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable24817[])() = { UnusedEPakInterface0028 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable26281[])() = { UnusedEPakInterface0029 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable27829[])() = { UnusedEPakInterface0030 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable28617[])() = { (int (*)())UnusedEPakInterface0031 };
extern __declspec(selectany) int (*const gUnusedEPakInterfaceTable29503[])() = { UnusedEPakInterface0032 };
