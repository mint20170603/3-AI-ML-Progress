#ifndef __STACKWALK_H__
#define __STACKWALK_H__
enum
{
	STACKWALK_MINI_STACK_FRAMES = 12
};

class StackWalkMiniStack
{
public:
	int				mFrameCount;
	DWORD			mFrame[STACKWALK_MINI_STACK_FRAMES];
};

bool				StackWalkInitialize();
void				StackWalkShowMiniStack(StackWalkMiniStack* theMiniStack, bool theLogInsteadOfTrace, bool theUseExcelFormat);
void				StackWalkLogExceptionStack(LPEXCEPTION_POINTERS theExceptionInfo);
void				MiniDump(LPEXCEPTION_POINTERS pExceptionInfo, const char* theName);

#endif
