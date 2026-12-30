#ifndef __CHALLENGESCREEN_H__
#define __CHALLENGESCREEN_H__

#include "../../SexyAppFramework/ButtonListener.h"
#include "../../SexyAppFramework/Widget.h"
#include "../../LawnApp.h"
#include "../../GameConstants.h"

namespace Sexy
{
    class ButtonWidget;
}
using namespace Sexy;

const int NUM_TROPHIES_SURVIVAL = 10;
const int NUM_TROPHIES_CHALLENGE = 20;
const int NUM_TROPHIES_PUZZLE = 18;

enum ChallengePage
{
    CHALLENGE_PAGE_SURVIVAL = 0,
    CHALLENGE_PAGE_CHALLENGE = 1,
    CHALLENGE_PAGE_LIMBO = 2,
    CHALLENGE_PAGE_PUZZLE = 3,
    MAX_CHALLANGE_PAGES = 4
};

enum UnlockingState
{
    UNLOCKING_OFF,
    UNLOCKING_SHAKING,
    UNLOCKING_FADING
};

class LawnApp;
class ToolTipWidget;
class NewLawnButton;

class ChallengeDefinition
{
public:
    GameMode                    mChallengeMode;
    int                         mChallengeIconIndex;
    ChallengePage               mPage;
    int                         mRow;
    int                         mCol;
    const SexyChar*             mChallengeName;
};

const int SURVIVAL_NORMAL_FLAGS = 5;
const int SURVIVAL_HARD_FLAGS = 10;
const int LAST_STAND_FLAGS = 5;

class ChallengeScreen : public Widget, public ButtonListener
{
public:
    NewLawnButton*              mBackButton;                                //+0x8C
    ButtonWidget*               mPageButton[MAX_CHALLANGE_PAGES];           //+0x90
    ButtonWidget*               mChallengeButton[NUM_CHALLENGE_MODES];     //+0xA0
    LawnApp*                    mApp;                                       //+0x1C0
    ToolTipWidget*              mToolTip;                                   //+0x1C4
    ChallengePage               mPageIndex;                                 //+0x1C8
    bool                        mCheatEnableChallenges;                     //+0x1CC
    UnlockingState              mUnlockState;                               //+0x1D0
    int                         mUnlockStateCounter;                        //+0x1D4
    int                         mUnlockChallengeIndex;                      //+0x1D8
    float                       mLockShakeX;                                //+0x1DC
    float                       mLockShakeY;                                //+0x1E0

public:
    ChallengeScreen(LawnApp* theApp, ChallengePage thePage);
    virtual ~ChallengeScreen();
    virtual void                Update();
    virtual void                Draw(Graphics* g);
    virtual void                AddedToManager(WidgetManager* theWidgetManager);
    virtual void                RemovedFromManager(WidgetManager* theWidgetManager);
    virtual void                ButtonPress(int theId);
    virtual void                ButtonDepress(int theId);
    virtual void                KeyChar(char theChar);
    void                        DrawButton(Graphics* g, int aChallengeIndex);
    void                        UpdateButtons();
    /*inline*/ bool             ShowPageButtons();
    int                         MoreTrophiesNeeded(int aChallengeIndex);
    void                        UpdateToolTip();
    int                         AccomplishmentsNeeded(int aChallengeIndex);

    /*inline*/ bool             IsScaryPotterLevel(GameMode theGameMode);
    /*inline*/ bool             IsIZombieLevel(GameMode theGameMode);
    void                        SetUnlockChallengeIndex(ChallengePage thePage, bool aIsIZombie = false);
};

extern ChallengeDefinition gChallengeDefs[];

const ChallengeDefinition& GetChallengeDefinition(int theChallengeMode);  // ChallengeDefinition& in the upstream; beta 42D8A0 returns const& (see ChallengeScreen.cpp)
bool ChallengeModeRecordsTime(GameMode theGameMode);  // not in the upstream: beta 42D940 (ChallengeScreen.obj) has this standalone function (see ChallengeScreen.cpp)

#endif