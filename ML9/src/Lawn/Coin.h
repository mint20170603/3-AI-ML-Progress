#ifndef __COIN_H__
#define __COIN_H__

#include "GameObject.h"
#include "System/PlayerInfo.h"

enum AttachmentID;
enum SeedType;

enum CoinID { COINID_NULL };

enum CoinType
{
    COIN_NONE,
    COIN_SILVER,
    COIN_GOLD,
    COIN_DIAMOND,
    COIN_SUN,
    COIN_SMALLSUN,
    COIN_LARGESUN,
    COIN_FINAL_SEED_PACKET,
    COIN_TROPHY,
    COIN_SHOVEL,
    COIN_ALMANAC,
    COIN_CARKEYS,
    COIN_VASE,
    COIN_WATERING_CAN,
    COIN_TACO,
    COIN_NOTE,
    COIN_USABLE_SEED_PACKET,
    COIN_PRESENT_PLANT,
    COIN_AWARD_MONEY_BAG,
    COIN_AWARD_PRESENT,
    COIN_AWARD_BAG_DIAMOND,
    COIN_AWARD_SILVER_SUNFLOWER,
    COIN_AWARD_GOLD_SUNFLOWER,
    COIN_CHOCOLATE,
    COIN_AWARD_CHOCOLATE,
    COIN_PRESENT_MINIGAMES,
    COIN_PRESENT_PUZZLE_MODE,
    COIN_PRESENT_SURVIVAL_MODE,
};

enum CoinMotion
{
    COIN_MOTION_FROM_SKY = 0,
    COIN_MOTION_FROM_SKY_SLOW = 1,
    COIN_MOTION_FROM_PLANT = 2,
    COIN_MOTION_COIN = 3,
    COIN_MOTION_LAWNMOWER_COIN = 4,
    COIN_MOTION_FROM_PRESENT = 5,
    COIN_MOTION_FROM_BOSS = 6
};

class HitResult;
namespace Sexy
{
    class Graphics;
}
using namespace Sexy;

class Coin : public GameObject
{
public:
    float                   mPosX;                  //+0x24
    float                   mPosY;                  //+0x28
    float                   mVelX;                  //+0x2C
    float                   mVelY;                  //+0x30
    float                   mScale;                 //+0x34
    bool                    mDead;                  //+0x38
    int                     mFadeCount;             //+0x3C
    float                   mCollectX;              //+0x40
    float                   mCollectY;              //+0x44
    int                     mGroundY;               //+0x48
    int                     mCoinAge;               //+0x4C
    bool                    mIsBeingCollected;      //+0x50
    int                     mDisappearCounter;      //+0x54
    CoinType                mType;                  //+0x58
    CoinMotion              mCoinMotion;            //+0x5C
    AttachmentID            mAttachmentID;          //+0x60
    float                   mCollectionDistance;    //+0x64
    SeedType                mUsableSeedType;        //+0x68
    PottedPlant             mPottedPlantSpec;       //+0x70
    bool                    mNeedsBouncyArrow;      //+0xC8
    bool                    mHasBouncyArrow;        //+0xC9
    bool                    mHitGround;             //+0xCA
    int                     mTimesDropped;          //+0xCC

public:

    void                    CoinInitialize(int theX, int theY, CoinType theCoinType, CoinMotion theCoinMotion);
    // no user-declared constructor (implicit, as in the beta: its map has ??1Coin but no ??0Coin; see Coin.cpp)
    ~Coin();
    void                    MouseDown(int x, int y, int theClickCount);
    bool                    MouseHitTest(int theX, int theY, HitResult* theHitResult);
    void                    Die();
    void                    StartFade();
    void                    Update();
    void                    Draw(Graphics* g);
    void                    Collect();
    /*inline*/ int          GetSunValue();
    static /*inline*/ int   GetCoinValue(CoinType theType);
    void                    UpdateFade();
    void                    UpdateFall();
    void                    ScoreCoin();
    void                    UpdateCollected();
    Color                   GetColor();
    /*inline*/ bool         IsMoney();

    static /*inline*/ bool  IsMoney(CoinType theType);
    /*inline*/ bool         IsSun();
    float                   GetSunScale();
    inline bool             IsOnGround() { return false; }
    SeedType                GetFinalSeedPacketType();
    bool                    IsLevelAward();
    bool                    CoinGetsBouncyArrow();
    void                    FanOutCoins(CoinType theCoinType, int theNumCoins);
    int                     GetDisappearTime();
    void                    DroppedUsableSeed();
    void                    PlayCollectSound();
    void                    TryAutoCollectAfterLevelAward();
    bool                    IsPresentWithAdvice();
    void                    PlayGroundSound();
    void                    PlayLaunchSound();
};

#endif
