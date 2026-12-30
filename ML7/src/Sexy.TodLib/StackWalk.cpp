#include "Precompile.h"
#include "StackWalk.h"
#include <time.h>
#include <dbghelp.h>

enum
{
	STACKWALK_MAX_NAMELEN = 1024,
	MAX_STACK_WALK_STRING_SIZE = 1024
};

typedef BOOL (__stdcall * MINIDUMPWRITEDUMP)(HANDLE, DWORD, HANDLE, MINIDUMP_TYPE, PMINIDUMP_EXCEPTION_INFORMATION, PMINIDUMP_USER_STREAM_INFORMATION, PMINIDUMP_CALLBACK_INFORMATION);
typedef BOOL (__stdcall * SYMGETLINEFROMADDR)(HANDLE, DWORD, PDWORD, PIMAGEHLP_LINE);
typedef BOOL (__stdcall * SYMINITIALIZEPROC)(HANDLE, LPSTR, BOOL);
typedef DWORD (__stdcall * SYMSETOPTIONSPROC)(DWORD);
typedef BOOL (__stdcall * SYMCLEANUPPROC)(HANDLE);
typedef LPCSTR (__stdcall * UNDECORATESYMBOLNAMEPROC)(LPCSTR, LPSTR, DWORD, DWORD);
typedef BOOL (__stdcall * STACKWALKPROC)
           ( DWORD, HANDLE, HANDLE, LPSTACKFRAME, LPVOID,
            PREAD_PROCESS_MEMORY_ROUTINE,PFUNCTION_TABLE_ACCESS_ROUTINE,
            PGET_MODULE_BASE_ROUTINE, PTRANSLATE_ADDRESS_ROUTINE);
typedef LPVOID (__stdcall * SYMFUNCTIONTABLEACCESSPROC)(HANDLE, DWORD);
typedef DWORD (__stdcall * SYMGETMODULEBASEPROC)(HANDLE, DWORD);
typedef BOOL (__stdcall * SYMGETSYMFROMADDRPROC)(HANDLE, DWORD, PDWORD, PIMAGEHLP_SYMBOL);
#if defined(_DEBUG) || defined(BETA_BUILD)  // .data of 1051 has no room for these variables, gDebugDataFolder is not there either
HMODULE						gDbgHelpModule = NULL;
SYMINITIALIZEPROC			gSymInitialize;
SYMSETOPTIONSPROC			gSymSetOptions;
UNDECORATESYMBOLNAMEPROC	gUnDecorateSymbolName;
SYMCLEANUPPROC				gSymCleanup;
STACKWALKPROC				gStackWalk;
SYMFUNCTIONTABLEACCESSPROC	gSymFunctionTableAccess;
SYMGETMODULEBASEPROC		gSymGetModuleBase;
SYMGETSYMFROMADDRPROC		gSymGetSymFromAddr;
SYMGETLINEFROMADDR			gSymGetLineFromAddr;
MINIDUMPWRITEDUMP			gMiniDumpWriteDump = NULL;


bool StackWalkInitialize()
{
	if (gDbgHelpModule)
	{
		return true;
	}




	gDbgHelpModule = LoadLibraryA("DBGHELP.DLL");

	if (!gDbgHelpModule)
	{
		return false;
	}

	gMiniDumpWriteDump = (MINIDUMPWRITEDUMP)GetProcAddress(gDbgHelpModule, "MiniDumpWriteDump");
	gSymInitialize = (SYMINITIALIZEPROC)GetProcAddress(gDbgHelpModule, "SymInitialize");
	gSymSetOptions = (SYMSETOPTIONSPROC)GetProcAddress(gDbgHelpModule, "SymSetOptions");
	gSymCleanup = (SYMCLEANUPPROC)GetProcAddress(gDbgHelpModule, "SymCleanup");
	gUnDecorateSymbolName = (UNDECORATESYMBOLNAMEPROC)GetProcAddress(gDbgHelpModule, "UnDecorateSymbolName");
	gStackWalk = (STACKWALKPROC)GetProcAddress(gDbgHelpModule, "StackWalk");
	gSymFunctionTableAccess = (SYMFUNCTIONTABLEACCESSPROC)GetProcAddress(gDbgHelpModule, "SymFunctionTableAccess");
	gSymGetModuleBase = (SYMGETMODULEBASEPROC)GetProcAddress(gDbgHelpModule, "SymGetModuleBase");
	gSymGetSymFromAddr = (SYMGETSYMFROMADDRPROC)GetProcAddress(gDbgHelpModule, "SymGetSymFromAddr");
	gSymGetLineFromAddr = (SYMGETLINEFROMADDR)GetProcAddress(gDbgHelpModule, "SymGetLineFromAddr");

	return true;
}

static void sStackWalkTraceOrLog(bool theLogInsteadOfTrace, bool theUseExcelFormat, const char* theFormat, ...)
{
	char aBuffer[MAX_STACK_WALK_STRING_SIZE];
	char* aText = aBuffer;


	if (!theUseExcelFormat)
	{

		strcpy(aBuffer, "  ");
		aText += 2;
	}
	va_list argList;
	va_start(argList, theFormat);
	TodVsnprintfEnsureNewLine(aText, MAX_STACK_WALK_STRING_SIZE, theFormat, argList);
	va_end(argList);

	if (theUseExcelFormat)
	{

		int aLength = strlen(aBuffer);
		if (aLength > 1)
		{
			aBuffer[aLength - 1] = ',';
		}
	}

	if (theLogInsteadOfTrace)
	{
		TodLogString(aBuffer);
	}
	else
	{
		OutputDebugStringA(aBuffer);
	}
}

void StackWalkShowMiniStack(StackWalkMiniStack* theMiniStack, bool theLogInsteadOfTrace, bool theUseExcelFormat)
{
	HANDLE aProcess = GetCurrentProcess();

	if (!StackWalkInitialize())
	{
		TodTraceAndLog("StackWalkInitialize failed");
		return;
	}

	if (!gSymInitialize(aProcess, NULL, TRUE))
	{
		DWORD anError = GetLastError();
		sStackWalkTraceOrLog(theLogInsteadOfTrace, theUseExcelFormat, "SymInitialize failed code %d", anError);
	}

	for (int i = 0; i < STACKWALK_MINI_STACK_FRAMES; i++)
	{
		DWORD anAddr = theMiniStack->mFrame[i];

		DWORD aOffsetFromSmybol;
		char aBuffer[sizeof(IMAGEHLP_SYMBOL) + STACKWALK_MAX_NAMELEN];
		IMAGEHLP_SYMBOL* aSymbol = (IMAGEHLP_SYMBOL*)aBuffer;

		memset(aBuffer, 0, sizeof(aBuffer));
		aSymbol->SizeOfStruct = sizeof(IMAGEHLP_SYMBOL);
		aSymbol->MaxNameLength = STACKWALK_MAX_NAMELEN;

		if (!gSymGetSymFromAddr(aProcess, anAddr, &aOffsetFromSmybol, aSymbol))
		{
			DWORD anError = GetLastError();
			sStackWalkTraceOrLog(theLogInsteadOfTrace, theUseExcelFormat, "unknown symbol addr 0x%x error %d", anAddr, anError);
			continue;
		}

		char aUndName[STACKWALK_MAX_NAMELEN] = "";
		gUnDecorateSymbolName(aSymbol->Name, aUndName, STACKWALK_MAX_NAMELEN, UNDNAME_NAME_ONLY);

		IMAGEHLP_LINE aLine;
		memset(&aLine, 0, sizeof(aLine));
		aLine.SizeOfStruct = sizeof(IMAGEHLP_LINE);
		DWORD aDisplacement;

		if (!gSymGetLineFromAddr(aProcess, anAddr, &aDisplacement, &aLine))
		{
			DWORD anError = GetLastError();
			sStackWalkTraceOrLog(theLogInsteadOfTrace, theUseExcelFormat, "unknown file addr 0x%x error %d", anAddr, anError);
			continue;
		}

		sStackWalkTraceOrLog(theLogInsteadOfTrace, theUseExcelFormat, "%s(%d): %s", aLine.FileName, aLine.LineNumber, aSymbol->Name);
	}

	if (!theUseExcelFormat)
	{
		sStackWalkTraceOrLog(theLogInsteadOfTrace, theUseExcelFormat, "\n");
	}

	gSymCleanup(aProcess);
}













static void sStackWalkCaptureMiniStackContext(StackWalkMiniStack* theMiniStack, CONTEXT& theContext, int theSkipFrames)
{
	if (!StackWalkInitialize())
	{
		TodTraceAndLog("StackWalkInitialize failed");
		return;
	}

	theMiniStack->mFrameCount = 0;

	HANDLE aProcess = GetCurrentProcess();
	HANDLE aThread = GetCurrentThread();



	STACKFRAME aStackFrame;
	memset(&aStackFrame, 0, sizeof(aStackFrame));
	aStackFrame.AddrPC.Offset = theContext.Eip;
	aStackFrame.AddrPC.Mode = AddrModeFlat;
	aStackFrame.AddrFrame.Offset = theContext.Ebp;
	aStackFrame.AddrFrame.Mode = AddrModeFlat;
	aStackFrame.AddrStack.Offset = theContext.Esp;
	aStackFrame.AddrStack.Mode = AddrModeFlat;

	for (int i = 0; i < theSkipFrames + STACKWALK_MINI_STACK_FRAMES; i++)
	{





		BOOL aResult = gStackWalk(IMAGE_FILE_MACHINE_I386, aProcess, aThread,
			&aStackFrame, &theContext,
			NULL,
			gSymFunctionTableAccess, gSymGetModuleBase,
			NULL);

		if (!aResult)
		{
			break;
		}

		if (i >= theSkipFrames)
		{
			theMiniStack->mFrame[theMiniStack->mFrameCount] = aStackFrame.AddrPC.Offset;
			theMiniStack->mFrameCount++;
		}
	}
}







































void StackWalkLogExceptionStack(LPEXCEPTION_POINTERS theExceptionInfo)
{
	StackWalkMiniStack aMiniStack;
	sStackWalkCaptureMiniStackContext(&aMiniStack, *theExceptionInfo->ContextRecord, 0);
	StackWalkShowMiniStack(&aMiniStack, true, false);
}


























































void MiniDump(LPEXCEPTION_POINTERS pExceptionInfo, const char* theName)
{
	if (!StackWalkInitialize())
	{
		TodTraceAndLog("StackWalkInitialize failed");
		return;
	}

	char aDumpFileName[MAX_PATH];
	sprintf(aDumpFileName, "%sGameMiniDump_%s.dmp", gDebugDataFolder, theName);


	HANDLE hFile = CreateFileA(aDumpFileName,
		GENERIC_WRITE,
		FILE_SHARE_WRITE,
		NULL,
		CREATE_ALWAYS,
		FILE_ATTRIBUTE_NORMAL,
		NULL);

	if (hFile == INVALID_HANDLE_VALUE)
	{
		TodTraceAndLog("Failed to create dump file '%s' (error %d)", aDumpFileName, GetLastError());
		return;
	}

	MINIDUMP_EXCEPTION_INFORMATION ExInfo;

	ExInfo.ThreadId = GetCurrentThreadId();
	ExInfo.ExceptionPointers = pExceptionInfo;
	ExInfo.ClientPointers = NULL;

	if (gMiniDumpWriteDump(GetCurrentProcess(), GetCurrentProcessId(), hFile, MiniDumpNormal, &ExInfo, NULL, NULL))
	{
		TodTraceAndLog("Saved minidump file '%s'.", aDumpFileName);
	}
	else
	{
		TodTraceAndLog("Failed to write dump file '%s' (error %d)", aDumpFileName, GetLastError());
	}

	CloseHandle(hFile);
}
#endif
