#ifndef __SEEDCHOOSERSCREEN_H__
#define __SEEDCHOOSERSCREEN_H__

#include "../../SexyAppFramework/Widget.h"
#include "../Plant.h"
#include "../../GameConstants.h"

enum SeedType;

using namespace Sexy;

enum ChosenSeedState
{
    SEED_FLYING_TO_BANK = 0,
    SEED_IN_BANK = 1,
    SEED_FLYING_TO_CHOOSER = 2,
    SEED_IN_CHOOSER = 3,
    SEED_PACKET_HIDDEN = 4
};

enum SeedChooserState
{
    CHOOSE_NORMAL = 0,
    CHOOSE_VIEW_LAWN = 1
};

class Board;
class LawnApp;
class GameButton;
class ToolTipWidget;
class TodWeightedArray;
namespace Sexy
{
    class MTRand;
}

class ChosenSeed
{
public:
    int                     mX;                                //+0x0
    int                     mY;                                //+0x4
    int                     mTimeStartMotion;                  //+0x8
    int                     mTimeEndMotion;                    //+0xC
    int                     mStartX;                           //+0x10
    int                     mStartY;                           //+0x14
    int                     mEndX;                             //+0x18
    int                     mEndY;                             //+0x1C
    SeedType                mSeedType;                         //+0x20
    ChosenSeedState         mSeedState;                        //+0x24
    int                     mSeedIndexInBank;                  //+0x28
    bool                    mRefreshing;                       //+0x2C
    int                     mRefreshCounter;                   //+0x30
    SeedType                mImitaterType;                     //+0x34
    bool                    mCrazyDavePicked;                  //+0x38
};

class SeedChooserScreen : public Widget
{
public:
    GameButton*             mStartButton;                       //+0x88
    GameButton*             mRandomButton;                      //+0x8C
    GameButton*             mViewLawnButton;                    //+0x90
    GameButton*             mStoreButton;                       //+0x94
    GameButton*             mAlmanacButton;                     //+0x98
    GameButton*             mMenuButton;                        //+0x9C
    GameButton*             mImitaterButton;                    //+0xA0
    ChosenSeed              mChosenSeeds[NUM_SEED_TYPES];       //+0xA4
    LawnApp*                mApp;                               //+0xD10
    Board*                  mBoard;                             //+0xD14
    int                     mNumSeedsToChoose;                  //+0xD18
    int                     mSeedChooserAge;                    //+0xD1C
    int                     mSeedsInFlight;                     //+0xD20
    int                     mSeedsInBank;                       //+0xD24
    ToolTipWidget*          mToolTip;                           //+0xD28
    int                     mToolTipSeed;                       //+0xD2C
    int                     mLastMouseX;                        //+0xD30
    int                     mLastMouseY;                        //+0xD34
    SeedChooserState        mChooseState;                       //+0xD38
    int                     mViewLawnTime;                      //+0xD3C

public:
    SeedChooserScreen();
    // [1051] 原为 ~SeedChooserScreen();——原版 4844D0 开头是 push -1 / push 642288h / mov eax,fs:[0]，
    // this 用 ecx 传（4844E5 push ecx / 4844E8 mov edi,ecx / 4844EA mov [esp+8],edi）。声明里写了
    // virtual 关键字的解构函数 LTCG 才维持 ecx（小型 LTCG 实验），所以推测原版这里写了 virtual。
    virtual ~SeedChooserScreen();
    virtual void            Update();
    virtual void            Draw(Graphics* g);
    virtual void            ButtonPress(int theId);  // [1051] 原版虚表在这里有一个空的虚函数（0x42FB50）；名字在测试版 PDB 的类别记录 SeedChooserScreen 里
    virtual void            ButtonDepress(int theId);
    virtual void            MouseDown(int x, int y, int theClickCount);
    virtual void            MouseUp(int x, int y, int theClickCount);
    virtual void            KeyChar(SexyChar theChar);
    virtual void            KeyDown(KeyCode theKey);
    void                    GetSeedPositionInChooser(int theIndex, int& x, int& y);
    /*inline*/ void         GetSeedPositionInBank(int theIndex, int& x, int& y);
    SeedType                SeedHitTest(int x, int y);
    void                    ClickedSeedInChooser(ChosenSeed& theChosenSeed);
    void                    ClickedSeedInBank(ChosenSeed& theChosenSeed);
    SeedType                FindSeedInBank(int theIndexInBank);
    /*inline*/ void         EnableStartButton(bool theEnabled);
    /*inline*/ void         RemoveToolTip();
    void                    ShowToolTip();
    /*inline*/ unsigned int SeedNotRecommendedToPick(SeedType theSeedType);
    /*inline*/ bool         SeedNotAllowedToPick(SeedType theSeedType);
    /*inline*/ bool         SeedNotAllowedDuringTrial(SeedType theSeedType);
    void                    CloseSeedChooser();
    /*inline*/ bool         PickedPlantType(SeedType theSeedType);
    void                    OnStartButton();
    /*inline*/ bool         DisplayRepickWarningDialog(const SexyChar* theMessage);
    void                    UpdateViewLawn();
    /*inline*/ void         CancelLawnView();
    void                    LandFlyingSeed(ChosenSeed& theChosenSeed);
    void                    UpdateCursor();
    bool                    FlyProtectionCurrentlyPlanted();
    bool                    FlyersAreComing();
    void                    UpdateAfterPurchase();
    void                    UpdateImitaterButton();
    void                    CrazyDavePickSeeds();

    /*inline*/ int          PickFromWeightedArrayUsingSpecialRandSeed(const TodWeightedArray* theArray, int theCount, MTRand& theLevelRNG);  // 原为 static、不带 const；测试版 47F740 是普通的成员函数、const TodWeightedArray*
    bool                    CheckSeedUpgrade(SeedType theSeedTypeTo, SeedType theSeedTypeFrom);
    void                    PickRandomSeeds();
    bool                    Has7Rows();
};

#endif
