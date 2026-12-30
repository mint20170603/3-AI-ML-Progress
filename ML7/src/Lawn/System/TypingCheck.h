#ifndef __TYPINGCHECK_H__
#define __TYPINGCHECK_H__

#include <string>
#include "../../SexyAppFramework/KeyCodes.h"

class TypingCheck
{
protected:
	std::string		mPhrase;
	std::string		mRecentTyping;

public:
	TypingCheck();  // inline here in the upstream; the beta defines it in TypingCheck.cpp lines 10-11 (518280), before the other constructor
	TypingCheck(const std::string& thePhrase);

	void			SetPhrase(const std::string& thePhrase);
	/*inline*/ void	AddKeyCode(Sexy::KeyCode theCode);
	void			AddChar(char theChar);
	bool			Check(char theChar);  // class records of both betas; no code in any version, nothing calls it
	bool			Check(Sexy::KeyCode theCode);
};

#endif
