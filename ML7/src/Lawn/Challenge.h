#ifndef __CHALLENGE_H__
#define __CHALLENGE_H__

#include "Board.h"
#include "../GameConstants.h"
#include "../SexyAppFramework/Common.h"
#include "../SexyAppFramework/Rect.h"
#include "../SexyAppFramework/Color.h"

enum FilterEffect;
enum GridItemState;
enum PlantingReason;
enum ReanimationID;
enum ScaryPotType;
enum SeedType;
enum ZombieType;

namespace Sexy
{
	class Graphics;
}
using namespace Sexy;

#define BEGHOULED_MAX_GRIDSIZEX 8
#define BEGHOULED_MAX_GRIDSIZEY 5
#define MAX_PICK_GRID_SIZE 50

// 以下五个用 const int，不用宏：测试版 PDB 有记录（说明见 GameConstants.h）。MAX_PORTALS 没有记录，写成宏（推测）。
const int BEGHOULED_WINNING_SCORE = 75;
const int NUM_SQUIRRELS = 7;
const int SLOT_MACHINE_WINNING_SCORE = 2000;
const int ZOMBIQUARIUM_WINNING_SCORE = 1000;
const int IZOMBIE_WINNING_SCORE = 5;
#define MAX_PORTALS 4

enum ChallengeState
{
    STATECHALLENGE_NORMAL,
    STATECHALLENGE_BEGHOULED_MOVING,
    STATECHALLENGE_BEGHOULED_FALLING,
    STATECHALLENGE_BEGHOULED_NO_MATCHES,
    STATECHALLENGE_SLOT_MACHINE_ROLLING,
    STATECHALLENGE_STORM_FLASH_1,
    STATECHALLENGE_STORM_FLASH_2,
    STATECHALLENGE_STORM_FLASH_3,
    STATECHALLENGE_ZEN_FADING,
    STATECHALLENGE_SCARY_POTTER_MALLETING,
    STATECHALLENGE_LAST_STAND_ONSLAUGHT,
    STATECHALLENGE_TREE_JUST_GREW,
    STATECHALLENGE_TREE_GIVE_WISDOM,
    STATECHALLENGE_TREE_WAITING_TO_BABBLE,
    STATECHALLENGE_TREE_BABBLING
};

enum BeghouledUpgrade
{
    BEGHOULED_UPGRADE_REPEATER,
    BEGHOULED_UPGRADE_FUMESHROOM,
    BEGHOULED_UPGRADE_TALLNUT,
    NUM_BEGHOULED_UPGRADES
};

const int NUM_TREE_CLOUDS = 6;

using namespace Sexy;

class LawnApp;
class Board;
class Plant;
class Zombie;
class GridItem;
class SeedPacket;
class HitResult;
class TodWeightedGridArray;
class BeghouledBoardState;

class Challenge
{
public:
	LawnApp*				mApp;                                               //+0x0
	Board*					mBoard;                                             //+0x4
	bool                    mBeghouledMouseCapture;                             //+0x8  [1051] 原宣告成 int；依位址注解与二进制的读法实际是 bool
    int                     mBeghouledMouseDownX;                               //+0xC
    int                     mBeghouledMouseDownY;                               //+0x10
    bool                    mBeghouledEated[9][6];                              //+0x14  [1051] 原宣告成 int（0x420DB0 读的是 *(char*)(this + 0x14 + x*6 + y)）
    bool                    mBeghouledPurcasedUpgrade[NUM_BEGHOULED_UPGRADES];  //+0x4A  [1051] 原为 int；宣告成 bool 时 sizeof(Challenge) 才是 0xBC
    int                     mBeghouledMatchesThisMove;                          //+0x50
    ChallengeState          mChallengeState;                                    //+0x54
    int                     mChallengeStateCounter;                             //+0x58
    int                     mConveyorBeltCounter;                               //+0x5C
    int                     mChallengeScore;                                    //+0x60
    bool                    mShowBowlingLine;                                   //+0x64
    SeedType                mLastConveyorSeedType;                              //+0x68
    int                     mSurvivalStage;                                     //+0x6C
    int                     mSlotMachineRollCount;                              //+0x70
    ReanimationID           mReanimChallenge;                                   //+0x74
    ReanimationID           mReanimCloud[NUM_TREE_CLOUDS];                                   //+0x78
    int                     mCloudCounter[NUM_TREE_CLOUDS];                                  //+0x90
    int                     mChallengeGridX;                                    //+0xA8
    int                     mChallengeGridY;                                    //+0xAC
    int                     mScaryPotterPots;                                   //+0xB0
    int                     mRainCounter;                                       //+0xB4
    int                     mTreeOfWisdomTalkIndex;                             //+0xB8

public:
    Challenge();

    void                    StartLevel();
    void                    BeghouledPopulateBoard();
    void                    LoadBeghouledBoardState(BeghouledBoardState* theState);
    SeedType                BeghouledPickSeed(int theGridX, int theGridY, BeghouledBoardState* theBoardState, bool theAllowMatches);
    bool                    BeghouledBoardHasMatch(BeghouledBoardState* theBoardState);
    /*inline*/ SeedType     BeghouledGetPlantAt(int theGridX, int theGridY, BeghouledBoardState* theBoardState);
    int                     BeghouledVerticalMatchLength(int x, int y, BeghouledBoardState* theBoardState);
    int                     BeghouledHorizontalMatchLength(int x, int y, BeghouledBoardState* theBoardState);
    /*inline*/ void         BeghouledDragStart(int x, int y);
    void                    BeghouledDragUpdate(int x, int y);
    inline void             BeghouledDragCancel() { mBeghouledMouseCapture = false; }
    bool                    MouseMove(int x, int y);
    bool                    MouseDown(int x, int y, int theClickCount, HitResult* theHitResult);
    bool                    MouseUp(int x, int y);
    void                    ClearCursor();
    void                    BeghouledRemoveHorizontalMatch(int x, int y, BeghouledBoardState* theBoardState);
    void                    BeghouledRemoveVerticalMatch(int x, int y, BeghouledBoardState* theBoardState);
    void                    BeghouledRemoveMatches(BeghouledBoardState* theBoardState);
    void                    Update();
    void                    UpdateBeghouled();
    bool                    UpdateBeghouledPlant(Plant* thePlant);
    void                    BeghouledFallIntoSquare(int x, int y, BeghouledBoardState* theBoardState);
    void                    BeghouledMakePlantsFall(BeghouledBoardState* theBoardState);
    void                    ZombieAtePlant(Zombie* theZombie, Plant* thePlant);
    void                    DrawBackdrop(Graphics* g);
    void                    DrawArtChallenge(Graphics* g);
    void                    CheckForCompleteArtChallenge(int theGridX, int theGridY);
    /*inline*/ SeedType     GetArtChallengeSeed(int theGridX, int theGridY);
    void                    PlantAdded(Plant* thePlant);
    PlantingReason          CanPlantAt(int theGridX, int theGridY, SeedType theType);
    void                    DrawBeghouled(Graphics* g);
    bool                    BeghouledIsValidMove(int x1, int y1, int x2, int y2, BeghouledBoardState* theBoardState);
    bool                    BeghouledCheckForPossibleMoves(BeghouledBoardState* theBoardState);
    void                    BeghouledCheckStuckState();
    void                    InitZombieWavesSurvival();
    /*inline*/ void         InitZombieWavesFromList(ZombieType* theZombieList, int theListLength);
    void                    InitZombieWaves();
    /*inline*/ Rect         ShotMachineGetHandleRect();
    void                    UpdateSlotMachine();
    void                    DrawSlotMachine(Graphics* g);
    bool                    UpdateToolTip(int x, int y);
    void                    WhackAZombieSpawning();
    bool                   UpdateZombieSpawning();
    void                    BeghouledClearCrater(int theCount);
    void                    MouseDownWhackAZombie(int x, int y);
    void                    DrawStormNight(Graphics* g);
    void                    UpdateStormyNight();
    void                    InitLevel();
    void                    SpawnZombieWave();
    void                    GraveDangerSpawnRandomGrave();
    void                    GraveDangerSpawnGraveAt(int x, int y);
    void                    SpawnLevelAward(int theGridX, int theGridY);
    void                    BeghouledScore(int x, int y, int theNumPlants, bool theIsHorizontal);  // [1051] 原为 int theIsHorizontal（原版 420FE5 cmp byte ptr）
    void                    DrawStormFlash(Graphics* g, int theTime, int theMaxAmount);
    void                    UpdateRainingSeeds();
    /*inline*/ void         PlayBossEnter();
    void                    UpdateConveyorBelt();
    void                    PortalStart();
    void                    UpdatePortalCombat();
    GridItem*               GetOtherPortal(GridItem* thePortal);
    void                    UpdatePortal(GridItem* thePortal);
    float                   PortalCombatRowSpawnWeight(int theGridY);
    bool                    CanTargetZombieWithPortals(Plant* thePlant, Zombie* theZombie);
    GridItem*               GetPortalToRight(int theGridX, int theGridY);
    GridItem*               GetPortalAt(int theGridX, int theGridY);
    void                    MoveAPortal();
    int                     GetPortalDistanceToMower(int theGridY);
    GridItem*               GetPortalToLeft(int theGridX, int theGridY);
    void                    BeghouledPacketClicked(SeedPacket* theSeedPacket);
    void                    BeghouledShuffle();
    /*inline*/ bool         BeghouledCanClearCrater();
    void                    BeghouledUpdateCraters();
    Zombie*                 ZombiquariumSpawnSnorkle();
    void                    ZombiquariumPacketClicked(SeedPacket* theSeedPacket);
    void                    ZombiquariumMouseDown(int x, int y);
    void                    ZombiquariumDropBrain(int x, int y);
    void                    ZombiquariumUpdate();
    /*inline*/ void         ShovelAddWallnuts();
    void                    ScaryPotterPlacePot(ScaryPotType theScaryPotType, ZombieType theZombieType, SeedType theSeedType, int theCount, TodWeightedGridArray* theGridArray, int theGridArrayCount);
    void                    ScaryPotterStart();
    void                    ScaryPotterUpdate();
    void                    ScaryPotterOpenPot(GridItem* theScaryPot);
    void                    ScaryPotterJackExplode(int aPosX, int aPosY);
    bool                    ScaryPotterIsCompleted();
    void                    ScaryPotterChangePotType(GridItemState thePotType, int theCount);
    void                    ScaryPotterPopulate();
    /*inline*/ void         ScaryPotterDontPlaceInCol(int theCol, TodWeightedGridArray* theGridArray, int theGridArrayCount);
    void                    ScaryPotterFillColumnWithPlant(int theCol, SeedType theSeedType, TodWeightedGridArray* theGridArray, int theGridArrayCount);
    void                    PuzzleNextStageClear();
    void                    ScaryPotterMalletPot(GridItem* theScaryPot);
    static ZombieType       IZombieSeedTypeToZombieType(SeedType theSeedType);
    static /*inline*/ bool  IsZombieSeedType(SeedType theSeedType);
    void                    IZombieMouseDownWithZombie(int x, int y, int theClickCount);
    void                    IZombieStart();
    void                    IZombiePlacePlants(SeedType theSeedType, int theCount, int theGridY = -1);
    void                    IZombieUpdate();
    void                    IZombieDrawPlant(Graphics* g, Plant* thePlant);
    void                    IZombieSetPlantFilterEffect(Plant* thePlant, FilterEffect theFilterEffect);
    /*inline*/ int          ScaryPotterCountSunInPot(GridItem* theScaryPot);
    int                     ScaryPotterCountPots();
    void                    IZombieInitLevel();
    void                    DrawRain(Graphics* g);
    void                    DrawWeather(Graphics* g);
    void                    SquirrelUpdate();
    /*inline*/ int          SquirrelCountUncaught();
    void                    SquirrelStart();
    void                    SquirrelFound(GridItem* theSquirrel);
    void                    SquirrelPeek(GridItem* theSquirrel);
    void                    SquirrelChew(GridItem* theSquirrel);
    void                    SquirrelUpdateOne(GridItem* theSquirrel);
    void                    IZombieSetupPlant(Plant* thePlant);
    void                    UpdateRain();
    bool                    IZombieEatBrain(Zombie* theZombie);
    GridItem*               IZombieGetBrainTarget(Zombie* theZombie);
    /*inline*/ void         IZombiePlacePlantInSquare(SeedType theSeedType, int theGridX, int theGridY = -1);
    void                    AdvanceCrazyDaveDialog();
    void                    BeghouledFlashPlant(int x, int y, int theSwap1X, int theSwap1Y, int theSwap2X, int theSwap2Y);
    void                    BeghouledFlashAMatch();
    bool                    BeghouledFlashFromBoardState(BeghouledBoardState* theBoardState, int theSwap1X, int theSwap1Y, int theSwap2X, int theSwap2Y);
    void                    IZombiePlantDropRemainingSun(Plant* thePlant);
    void                    IZombieSquishBrain(GridItem* theBrain);
    void                    IZombieScoreBrain(GridItem* theBrain);
    void                    LastStandUpate();
    void                    WhackAZombiePlaceGraves(int theGraveCount);
    bool                    BeghouledTwistSquareFromMouse(int theMouseX, int theMouseY, int& theGridX, int& theGridY);
    bool                    BeghouledTwistValidMove(int theGridX, int theGridY, BeghouledBoardState* theBoardState);
    void                    BeghouledTwistMouseDown(int x, int y);
    bool                    BeghouledTwistMoveCausesMatch(int theGridX, int theGridY, BeghouledBoardState* theBoardState);
    bool                    BeghouledTwistFlashMatch(BeghouledBoardState* theBoardState, int theGridX, int theGridY);
    /*inline*/ void         BeghouledCancelMatchFlashing();
    void                    BeghouledStartFalling(ChallengeState theChallengeState);
    void                    BeghouledFillHoles(BeghouledBoardState* theBoardState, bool theAllowMatches);
    /*inline*/ void         BeghouledMakeStartBoard();
    void                    BeghouledCreatePlants(BeghouledBoardState* theOldBoardState, BeghouledBoardState* theNewBoardState);
    void                    PuzzlePhaseComplete(int theGridX, int theGridY);
    /*inline*/ bool         PuzzleIsAwardStage();
    void                    IZombiePlaceZombie(ZombieType theZombieType, int theGridX, int theGridY);
    void                    WhackAZombieUpdate();
    void                    LastStandCompletedStage();
    void                    TreeOfWisdomUpdate();
    void                    TreeOfWisdomFertilize();
    void                    TreeOfWisdomInit();
    /*inline*/ bool         TreeOfWisdomMouseOn(int theX, int theY);
    /*inline*/ int          TreeOfWisdomGetSize();
    void                    TreeOfWisdomDraw(Graphics* g);
    /*inline*/ void         TreeOfWisdomNextGarden();
    /*inline*/ void         TreeOfWisdomToolUpdate(GridItem* theZenTool);
    void                    TreeOfWisdomOpenStore();
    void                    TreeOfWisdomLeave();
    void                    TreeOfWisdomGrow();
    /*inline*/ void         TreeOfWisdomTool(int aMouseX, int aMouseY);
    bool                    TreeOfWisdomHitTest(int theX, int theY, HitResult* theHitResult);
    void                    TreeOfWisdomBabble();
    void                    TreeOfWisdomGiveWisdom();
    void                    TreeOfWisdomSayRepeat();
    bool                    TreeOfWisdomCanFeed();


};

class ZombieAllowedLevels
{
public:
    ZombieType                      mZombieType;
    int                             mAllowedOnLevel[50];
};

#endif
