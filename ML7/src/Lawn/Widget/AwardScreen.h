#ifndef __AWARDSCREEN_H__
#define __AWARDSCREEN_H__

#include "../../SexyAppFramework/Widget.h"
#include "../../GameConstants.h"
using namespace Sexy;

enum AwardType
{
    AWARD_FOR_LEVEL,
    AWARD_CREDITS_ZOMBIE_NOTE,
    AWARD_HELP_ZOMBIENOTE,
    AWARD_ACHIEVEMENTONLY,
    AWARD_PRECREDITS_ZOMBIENOTE,
};

// moved from LawnApp.h: in both betas the complete record comes with the first module that opens AwardScreen.h (1029 NewOptionsDialog, 1014 LawnApp)
class LevelStats
{
public:
	LevelStats();  // was inline: the beta defines it in AwardScreen.cpp, lines 492-494 (4064F0)
	void							Reset();  // was inline: the beta defines it in AwardScreen.cpp, lines 497-499 (4060F0)

public:
	int								mUnusedLawnMowers;
};

class LawnApp;
class GameButton;
class AwardScreen : public Widget
{
public:
	GameButton*			mStartButton;		//+0x88
	GameButton*			mMenuButton;		//+0x8C
	LawnApp*			mApp;				//+0x90
	int					mFadeInCounter;		//+0x94
	AwardType			mAwardType;			//+0x98

public:
	AwardScreen(LawnApp* theApp, AwardType theAwardType);
	virtual ~AwardScreen();

	/*inline*/ bool		IsPaperNote();
	virtual void		Update();
	virtual void		Draw(Graphics* g);
	virtual void		Resize(int theX, int theY, int theWidth, int theHeight);  // inline here in the upstream; defined in AwardScreen.cpp (beta lines 176-177)
	virtual void		AddedToManager(WidgetManager* theWidgetManager);  // inline here in the upstream; defined in AwardScreen.cpp (beta lines 482-483)
	virtual void		RemovedFromManager(WidgetManager* theWidgetManager);  // inline here in the upstream; defined in AwardScreen.cpp (beta lines 487-488)
	virtual void		KeyChar(char theChar);
	virtual void		MouseUp(int x, int y, int theClickCount);
	virtual void		MouseDown(int x, int y, int theClickCount);
	void				DrawAwardSeed(Graphics* g);
	void				DrawBottom(Graphics* g, const SexyString& theTitle, const SexyString& theAward, const SexyString& theMessage);
	void				StartButtonPressed();
};

#endif
