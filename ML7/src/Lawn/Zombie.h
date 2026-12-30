#ifndef __ZOMBIE_H__
#define __ZOMBIE_H__

#include "GameObject.h"

enum AttachmentID;
enum ParticleEffect;
enum PlantID;
enum ReanimLoopType;
enum ReanimationID;
enum ReanimationType;
enum ZombieAttackType;







const int NUM_BACKUP_DANCERS = 4;
const int MAX_ZOMBIE_FOLLOWERS = 4;
const int ZOMBIE_WAVE_DEBUG = -1;
const int ZOMBIE_WAVE_CUTSCENE = -2;
const int ZOMBIE_WAVE_UI = -3;
const int ZOMBIE_WAVE_WINNER = -4;

#define NUM_BOBSLED_FOLLOWERS 3
#define NUM_BOSS_BUNGEES 3

// RENDER_GROUP_* 八个用 const int，不用宏：测试版 PDB 有记录（说明见 GameConstants.h）。这一组另外五个没有记录：DAMAGE_PER_EAT 写成宏，其余四个写成 const int、放在 Zombie.cpp 开头（都是推测）。

const int RENDER_GROUP_SHIELD = 1;
const int RENDER_GROUP_ARMS = 2;
const int RENDER_GROUP_OVER_SHIELD = 3;
const int RENDER_GROUP_BOSS_BACK_LEG = 4;
const int RENDER_GROUP_BOSS_FRONT_LEG = 5;
const int RENDER_GROUP_BOSS_BACK_ARM = 6;
const int RENDER_GROUP_BOSS_FIREBALL_ADDITIVE = 7;
const int RENDER_GROUP_BOSS_FIREBALL_TOP = 8;



#define DAMAGE_PER_EAT TICKS_BETWEEN_EATS
// 上游在这里有四个 constexpr const float（THOWN_ZOMBIE_GRAVITY、CHILLED_SPEED_FACTOR、CLIP_HEIGHT_LIMIT、CLIP_HEIGHT_OFF）；这里只有 CHILLED_SPEED_FACTOR，
//        另外三个与 BOSS_BALL_OFFSET_Y 定义在 Zombie.cpp（测试版 PDB：只有 Zombie.obj 有它们的 S_LDATA32）。
// CHILLED_SPEED_FACTOR 用 const float，不用宏。
//        测试版 PDB：Zombie.obj 的 S_LDATA32 在 6676FC，紧接在 THOWN_ZOMBIE_GRAVITY（667700）之前；另有 20 个模组是
//        S_CONSTANT（定义在头文件）。看来整体最佳化排具名常量时，用后面第一个放得下的项目填对齐留下的空位：
//        Zombie.obj 的五个常量在 1051 依次是 664A5C（0.4）、664E6C（0.05）、665410、665414、665418。
const float CHILLED_SPEED_FACTOR = 0.4f;
const int ZOMBIE_LIMP_SPEED_FACTOR = 2;
// [1051] 上游在这里定义 ZOMBIE_MINDCONTROLLED_COLOR；这里写在 Zombie.cpp（原版只有一份、一个初始化函数；见那里的说明）。

enum ZombieID { ZOMBIEID_NULL };

enum ZombieType
{
    ZOMBIE_INVALID = -1,
    ZOMBIE_NORMAL,
    ZOMBIE_FLAG,
    ZOMBIE_TRAFFIC_CONE,
    ZOMBIE_POLEVAULTER,
    ZOMBIE_PAIL,
    ZOMBIE_NEWSPAPER,
    ZOMBIE_DOOR,
    ZOMBIE_FOOTBALL,
    ZOMBIE_DANCER,
    ZOMBIE_BACKUP_DANCER,
    ZOMBIE_DUCKY_TUBE,
    ZOMBIE_SNORKEL,
    ZOMBIE_ZAMBONI,
    ZOMBIE_BOBSLED,
    ZOMBIE_DOLPHIN_RIDER,
    ZOMBIE_JACK_IN_THE_BOX,
    ZOMBIE_BALLOON,
    ZOMBIE_DIGGER,
    ZOMBIE_POGO,
    ZOMBIE_YETI,
    ZOMBIE_BUNGEE,
    ZOMBIE_LADDER,
    ZOMBIE_CATAPULT,
    ZOMBIE_GARGANTUAR,
    ZOMBIE_IMP,
    ZOMBIE_BOSS,
    ZOMBIE_PEA_HEAD,
    ZOMBIE_WALLNUT_HEAD,
    ZOMBIE_JALAPENO_HEAD,
    ZOMBIE_GATLING_HEAD,
    ZOMBIE_SQUASH_HEAD,
    ZOMBIE_TALLNUT_HEAD,
    ZOMBIE_REDEYE_GARGANTUAR,
    NUM_ZOMBIE_TYPES,
    ZOMBIE_CACHED_POLEVAULTER_WITH_POLE, 
    NUM_CACHED_ZOMBIE_TYPES
};

enum DamageFlags
{
    DAMAGE_BYPASSES_SHIELD = 0,
    DAMAGE_HITS_SHIELD_AND_BODY = 1,
    DAMAGE_FREEZE = 2,
    DAMAGE_DOESNT_CAUSE_FLASH = 3,
    DAMAGE_DOESNT_LEAVE_BODY = 4,
    DAMAGE_SPIKE = 5
};

enum DamageRangeFlags
{
    DAMAGES_GROUND,
    DAMAGES_FLYING,
    DAMAGES_SUBMERGED,
    DAMAGES_DOG,
    DAMAGES_OFF_GROUND,
    DAMAGES_DYING,
    DAMAGES_UNDERGROUND,
    DAMAGES_ONLY_MINDCONTROLLED
};

enum ZombiePhase
{
    PHASE_ZOMBIE_NORMAL,
    PHASE_ZOMBIE_DYING,
    PHASE_ZOMBIE_BURNED,
    PHASE_ZOMBIE_MOWERED,
    PHASE_BUNGEE_DIVING,
    PHASE_BUNGEE_DIVING_SCREAMING,
    PHASE_BUNGEE_AT_BOTTOM,
    PHASE_BUNGEE_GRABBING,
    PHASE_BUNGEE_RISING,
    PHASE_BUNGEE_HIT_OUCHY,
    PHASE_BUNGEE_CUTSCENE,
    PHASE_POLEVAULTER_PRE_VAULT,
    PHASE_POLEVAULTER_IN_VAULT,
    PHASE_POLEVAULTER_POST_VAULT,
    PHASE_RISING_FROM_GRAVE,
    PHASE_JACK_IN_THE_BOX_RUNNING,
    PHASE_JACK_IN_THE_BOX_POPPING,
    PHASE_BOBSLED_SLIDING,
    PHASE_BOBSLED_BOARDING,
    PHASE_BOBSLED_CRASHING,
    PHASE_POGO_BOUNCING,
    PHASE_POGO_HIGH_BOUNCE_1,
    PHASE_POGO_HIGH_BOUNCE_2,
    PHASE_POGO_HIGH_BOUNCE_3,
    PHASE_POGO_HIGH_BOUNCE_4,
    PHASE_POGO_HIGH_BOUNCE_5,
    PHASE_POGO_HIGH_BOUNCE_6,
    PHASE_POGO_FORWARD_BOUNCE_2,
    PHASE_POGO_FORWARD_BOUNCE_7,
    PHASE_NEWSPAPER_READING,
    PHASE_NEWSPAPER_MADDENING,
    PHASE_NEWSPAPER_MAD,
    PHASE_DIGGER_TUNNELING,
    PHASE_DIGGER_RISING,
    PHASE_DIGGER_TUNNELING_PAUSE_WITHOUT_AXE,
    PHASE_DIGGER_RISE_WITHOUT_AXE,
    PHASE_DIGGER_STUNNED,
    PHASE_DIGGER_WALKING,
    PHASE_DIGGER_WALKING_WITHOUT_AXE,
    PHASE_DIGGER_CUTSCENE,
    PHASE_DANCER_DANCING_IN,
    PHASE_DANCER_SNAPPING_FINGERS,
    PHASE_DANCER_SNAPPING_FINGERS_WITH_LIGHT,
    PHASE_DANCER_SNAPPING_FINGERS_HOLD,
    PHASE_DANCER_DANCING_LEFT,
    PHASE_DANCER_WALK_TO_RAISE,
    PHASE_DANCER_RAISE_LEFT_1,
    PHASE_DANCER_RAISE_RIGHT_1,
    PHASE_DANCER_RAISE_LEFT_2,
    PHASE_DANCER_RAISE_RIGHT_2,
    PHASE_DANCER_RISING,
    PHASE_DOLPHIN_WALKING,
    PHASE_DOLPHIN_INTO_POOL,
    PHASE_DOLPHIN_RIDING,
    PHASE_DOLPHIN_IN_JUMP,
    PHASE_DOLPHIN_WALKING_IN_POOL,
    PHASE_DOLPHIN_WALKING_WITHOUT_DOLPHIN,
    PHASE_SNORKEL_WALKING,
    PHASE_SNORKEL_INTO_POOL,
    PHASE_SNORKEL_WALKING_IN_POOL,
    PHASE_SNORKEL_UP_TO_EAT,
    PHASE_SNORKEL_EATING_IN_POOL,
    PHASE_SNORKEL_DOWN_FROM_EAT,
    PHASE_ZOMBIQUARIUM_ACCEL,
    PHASE_ZOMBIQUARIUM_DRIFT,
    PHASE_ZOMBIQUARIUM_BACK_AND_FORTH,
    PHASE_ZOMBIQUARIUM_BITE,
    PHASE_CATAPULT_LAUNCHING,
    PHASE_CATAPULT_RELOADING,
    PHASE_GARGANTUAR_THROWING,
    PHASE_GARGANTUAR_SMASHING,
    PHASE_IMP_GETTING_THROWN,
    PHASE_IMP_LANDING,
    PHASE_BALLOON_FLYING,
    PHASE_BALLOON_POPPING,
    PHASE_BALLOON_WALKING,
    PHASE_LADDER_CARRYING,
    PHASE_LADDER_PLACING,
    PHASE_BOSS_ENTER,
    PHASE_BOSS_IDLE,
    PHASE_BOSS_SPAWNING,
    PHASE_BOSS_STOMPING,
    PHASE_BOSS_BUNGEES_ENTER,
    PHASE_BOSS_BUNGEES_DROP,
    PHASE_BOSS_BUNGEES_LEAVE,
    PHASE_BOSS_DROP_RV,
    PHASE_BOSS_HEAD_ENTER,
    PHASE_BOSS_HEAD_IDLE_BEFORE_SPIT,
    PHASE_BOSS_HEAD_IDLE_AFTER_SPIT,
    PHASE_BOSS_HEAD_SPIT,
    PHASE_BOSS_HEAD_LEAVE,
    PHASE_YETI_RUNNING,
    PHASE_SQUASH_PRE_LAUNCH,
    PHASE_SQUASH_RISING,
    PHASE_SQUASH_FALLING,
    PHASE_SQUASH_DONE_FALLING
};

enum ZombieHeight
{
    HEIGHT_ZOMBIE_NORMAL = 0,
    HEIGHT_IN_TO_POOL = 1,
    HEIGHT_OUT_OF_POOL = 2,
    HEIGHT_DRAGGED_UNDER = 3,
    HEIGHT_UP_TO_HIGH_GROUND = 4,
    HEIGHT_DOWN_OFF_HIGH_GROUND = 5,
    HEIGHT_UP_LADDER = 6,
    HEIGHT_FALLING = 7,
    HEIGHT_IN_TO_CHIMNEY = 8,
    HEIGHT_GETTING_BUNGEE_DROPPED = 9,
    HEIGHT_ZOMBIQUARIUM = 10
};

enum ShieldType
{
    SHIELDTYPE_NONE,
    SHIELDTYPE_DOOR,
    SHIELDTYPE_NEWSPAPER,
    SHIELDTYPE_LADDER
};

enum HelmType
{
    HELMTYPE_NONE = 0,
    HELMTYPE_TRAFFIC_CONE = 1,
    HELMTYPE_PAIL = 2,
    HELMTYPE_FOOTBALL = 3,
    HELMTYPE_DIGGER = 4,
    HELMTYPE_REDEYES = 5,
    HELMTYPE_HEADBAND = 6,
    HELMTYPE_BOBSLED = 7,
    HELMTYPE_WALLNUT = 8,
    HELMTYPE_TALLNUT = 9
};

enum BossPart
{
    BOSS_PART_BACK_LEG = 0,
    BOSS_PART_FRONT_LEG = 1,
    BOSS_PART_MAIN = 2,
    BOSS_PART_BACK_ARM = 3,
    BOSS_PART_FIREBALL = 4
};

enum ZombieParts
{
    PART_BODY,
    PART_HEAD,
    PART_HEAD_EATING,
    PART_TONGUE,
    PART_ARM,
    PART_HAIR,
    PART_HEAD_YUCKY,
    PART_ARM_PICKAXE,
    PART_ARM_POLEVAULT,
    PART_ARM_LEASH,
    PART_ARM_FLAG,
    PART_POGO,
    PART_DIGGER
};

class ZombieDrawPosition
{
public:
    int                             mHeadX;
    int                             mHeadY;
    int                             mArmY;
    float                           mBodyY;
    float                           mImageOffsetX;
    float                           mImageOffsetY;
    float                           mClipHeight;
};

class Plant;
class Reanimation;
class TodParticleSystem;
class Zombie : public GameObject
{
public:

public:
	ZombieType			            mZombieType;                                //+0x24
	ZombiePhase			            mZombiePhase;                               //+0x28
	float				            mPosX;                                      //+0x2C
	float				            mPosY;                                      //+0x30
	float				            mVelX;                                      //+0x34
    int                             mAnimCounter;                               //+0x38
    int                             mGroanCounter;                              //+0x3C
    int                             mAnimTicksPerFrame;                         //+0x40
    int                             mAnimFrames;                                //+0x44
    int                             mFrame;                                     //+0x48
    int                             mPrevFrame;                                 //+0x4C
    bool                            mVariant;                                   //+0x50
    bool                            mIsEating;                                  //+0x51
    int                             mJustGotShotCounter;                        //+0x54
    int                             mShieldJustGotShotCounter;                  //+0x58
    int                             mShieldRecoilCounter;                       //+0x5C
    int                             mZombieAge;                                 //+0x60
    ZombieHeight                    mZombieHeight;                              //+0x64
    int                             mPhaseCounter;                              //+0x68
    int                             mFromWave;                                  //+0x6C
    bool                            mDroppedLoot;                               //+0x70
    int                             mZombieFade;                                //+0x74
    bool                            mFlatTires;                                 //+0x78
    int                             mUseLadderCol;                              //+0x7C
    int                             mTargetCol;                                 //+0x80
    float                           mAltitude;                                  //+0x84
    bool                            mHitUmbrella;                               //+0x88
    Rect                            mZombieRect;                                //+0x8C
    Rect                            mZombieAttackRect;                          //+0x9C
    int                             mChilledCounter;                            //+0xAC
    int                             mButteredCounter;                           //+0xB0
    int                             mIceTrapCounter;                            //+0xB4
    bool                            mMindControlled;                            //+0xB8
    bool                            mBlowingAway;                               //+0xB9
    bool                            mHasHead;                                   //+0xBA
    bool                            mHasArm;                                    //+0xBB
    bool                            mHasObject;                                 //+0xBC
    bool                            mInPool;                                    //+0xBD
    bool                            mOnHighGround;                              //+0xBE
    bool                            mYuckyFace;                                 //+0xBF
    int                             mYuckyFaceCounter;                          //+0xC0
    HelmType                        mHelmType;                                  //+0xC4
    int                             mBodyHealth;                                //+0xC8
    int                             mBodyMaxHealth;                             //+0xCC
    int                             mHelmHealth;                                //+0xD0
    int                             mHelmMaxHealth;                             //+0xD4
    ShieldType                      mShieldType;                                //+0xD8
    int                             mShieldHealth;                              //+0xDC
    int                             mShieldMaxHealth;                           //+0xE0
    int                             mFlyingHealth;                              //+0xE4
    int                             mFlyingMaxHealth;                           //+0xE8
    bool                            mDead;                                      //+0xEC
    ZombieID                        mRelatedZombieID;                           //+0xF0
    ZombieID                        mFollowerZombieID[MAX_ZOMBIE_FOLLOWERS];    //+0xF4
    bool                            mPlayingSong;                               //+0x104
    int                             mParticleOffsetX;                           //+0x108
    int                             mParticleOffsetY;                           //+0x10C
    AttachmentID                    mAttachmentID;                              //+0x110
    int                             mSummonCounter;                             //+0x114
    ReanimationID                   mBodyReanimID;                              //+0x118
    float                           mScaleZombie;                               //+0x11C
    float                           mVelZ;                                      //+0x120
    float                           mOrginalAnimRate;                          //+0x124
    PlantID                         mTargetPlantID;                             //+0x128
    int                             mBossMode;                                  //+0x12C
    int                             mTargetRow;                                 //+0x130
    int                             mBossBungeeCounter;                         //+0x134
    int                             mBossStompCounter;                          //+0x138
    int                             mBossHeadCounter;                           //+0x13C
    ReanimationID                   mBossFireBallReanimID;                      //+0x140
    ReanimationID                   mSpecialHeadReanimID;                       //+0x144
    int                             mFireballRow;                               //+0x148
    bool                            mIsFireBall;                                //+0x14C
    ReanimationID                   mMoweredReanimID;                           //+0x150
    int                             mLastPortalX;                               //+0x154

public:
    Zombie();

    void                            ZombieInitialize(int theRow, ZombieType theType, bool theVariant, Zombie* theParentZombie, int theFromWave);
    ~Zombie();
    void                            Animate();
    void                            CheckIfPreyCaught();
    void                            EatZombie(Zombie* theZombie);
    void                            EatPlant(Plant* thePlant);
    void                            Update();
    void                            DieNoLoot();
    /*inline*/ void                 DieWithLoot();
    void                            Draw(Graphics* g);
    void                            DrawZombie(Graphics* g, ZombieDrawPosition& theDrawPos);
    void                            DrawZombieWithParts(Graphics* g, ZombieDrawPosition& theDrawPos);  // theDrawPos 照测试版 PDB 没有 const
    void                            DrawZombiePart(Graphics* g, Image* theImage, int theFrame, int theRow, ZombieDrawPosition& theDrawPos);  // theDrawPos 照测试版 PDB 没有 const
    void                            DrawBungeeCord(Graphics* g, int theOffsetX, int theOffsetY);
    void                            TakeDamage(int theDamage, unsigned int theDamageFlags);
    /*inline*/ void                 SetRow(int theRow);
    float                           GetPosYBasedOnRow(int theRow);
    void                            ApplyChill(bool theIsIceTrap);
    void                            UpdateZombieBungee();
    void                            BungeeLanding();
    bool                            EffectedByDamage(unsigned int theDamageRangeFlags);
    void                            PickRandomSpeed();
    void                            UpdateZombiePolevaulter();
    void                            UpdateZombieDolphinRider();
    void                            PickBungeeZombieTarget(int theColumn);
    int                             CountBungeesTargetingSunFlowers();
    Plant*                          FindPlantTarget(ZombieAttackType theAttackType);
    void                            CheckSquish(ZombieAttackType theAttackType);
    void                            RiseFromGrave(int theCol, int theRow);
    void                            UpdateZombieRiseFromGrave();
    void                            UpdateDamageStates(unsigned int theDamageFlags);
    void                            UpdateZombiePool();
    void                            CheckForPool();
    void                            GetDrawPos(ZombieDrawPosition& theDrawPos);
    void                            UpdateZombieHighGround();
    void                            CheckForHighGround();
    bool                            IsOnHighGround();
    void                            DropLoot();
    bool                            TrySpawnLevelAward();
    /*inline*/ void                 StartZombieSound();
    void                            StopZombieSound();
    void                            UpdateZombieJackInTheBox();
    void                            DrawZombieHead(Graphics* g, ZombieDrawPosition& theDrawPos, int theFrame);  // theDrawPos 照测试版 PDB 没有 const
    void                            UpdateZombiePosition();
    Rect                            GetZombieRect();
    Rect                            GetZombieAttackRect();
    void                            UpdateZombieWalking();
    void                            UpdateZombieBobsled();
    void                            BobsledCrash();
    Plant*                          IsStandingOnSpikeweed();
    void                            CheckForZombieStep();
    void                            CountExpectedMowers();
    /*inline*/ void                 OverrideParticleColor(TodParticleSystem* aParticle);
    /*inline*/ void                 OverrideParticleScale(TodParticleSystem* aParticle);
    void                            PoolSplash(bool theInToPoolSound);
    void                            UpdateZombieFlyer();
    void                            UpdateZombiePogo();
    void                            UpdateZombieNewspaper();
    void                            LandFlyer(unsigned int theDamageFlags);
    void                            UpdateZombieDigger();
    bool                            IsWalkingBackwards();
    TodParticleSystem*              AddAttachedParticle(int thePosX, int thePosY, ParticleEffect theEffect);
    void                            PogoBreak(unsigned int theDamageFlags);
    void                            UpdateZombieFalling();
    void                            UpdateZombieDancer();
    ZombieID                        SummonBackupDancer(int theRow, int thePosX);
    void                            SummonBackupDancers();
    int                             GetDancerFrame();
    void                            BungeeStealTarget();
    void                            BungeeLiftTarget();
    void                            UpdateYuckyFace();
    void                            DrawIceTrap(Graphics* g, ZombieDrawPosition& theDrawPos, bool theFront);
    void                            HitIceTrap();
    int                             GetHelmDamageIndex();
    int                             GetShieldDamageIndex();
    void                            DrawReanim(Graphics* g, ZombieDrawPosition& theDrawPos, int theBaseRenderGroup);
    void                            UpdatePlaying();
    bool                            NeedsMoreBackupDancers();
    void                            ConvertToNormalZombie();
    void                            UpdateDancerWalking();
    void                            StartEating();
    void                            StopEating();
    void                            UpdateAnimSpeed();
    /*inline*/ void                 ReanimShowPrefix(const char* theTrackPrefix, int theRenderGroup);
    void                            PlayDeathAnim(unsigned int theDamageFlags);
    void                            UpdateDeath();
    void                            DrawShadow(Graphics* g);
    bool                            HasShadow();
    Reanimation*                    LoadReanim(ReanimationType theReanimationType);
    /*inline*/ int                  TakeFlyingDamage(int theDamage, unsigned int theDamageFlags);
    int                             TakeShieldDamage(int theDamage, unsigned int theDamageFlags);
    int                             TakeHelmDamage(int theDamage, unsigned int theDamageFlags);
    void                            TakeBodyDamage(int theDamage, unsigned int theDamageFlags);
    void                            AttachShield();
    void                            DetachShield();
    void                            UpdateReanim();
    void                            GetTrackPosition(const char* theTrackName, float& thePosX, float& thePosY);
    void                            LoadPlainZombieReanim();
    void                            ShowDoorArms(bool theShow);
    /*inline*/ void                 ReanimShowTrack(const char* theTrackName, int theRenderGroup);
    /*inline*/ void                 PlayZombieAppearSound();
    void                            StartMindControlled();
    bool                            IsFlying();
    void                            DropHead(unsigned int theDamageFlags);
    bool                            CanTargetPlant(Plant* thePlant, ZombieAttackType theAttackType);
    void                            UpdateZombieCatapult();
    Plant*                          FindCatapultTarget();
    void                            ZombieCatapultFire(Plant* thePlant);
    void                            UpdateClimbingLadder();
    void                            UpdateZombieGargantuar();
    int                             GetBodyDamageIndex();
    void                            ApplyBurn();
    void                            UpdateBurn();
    bool                            ZombieNotWalking();
    Zombie*                         FindZombieTarget();
    /*inline*/ void                 PlayZombieReanim(const char* theTrackName, ReanimLoopType theLoopType, int theBlendTime, float theAnimRate);
    void                            UpdateZombieBackupDancer();
    ZombiePhase                     GetDancerPhase();
    bool                            IsMovingAtChilledSpeed();
    void                            StartWalkAnim(int theBlendTime);
    Reanimation*                    AddAttachedReanim(int thePosX, int thePosY, ReanimationType theReanimType);
    void                            DragUnder();
    static /*inline*/ void          SetupDoorArms(Reanimation* aReanim, bool theShow);
    static void                     SetupReanimLayers(Reanimation* aReanim, ZombieType theZombieType);
    /*inline*/ bool                 IsOnBoard();
    void                            DrawButter(Graphics* g, ZombieDrawPosition& theDrawPos);
    bool                            IsImmobilizied();
    void                            ApplyButter();
    float                           ZombieTargetLeadX(float theTime);
    void                            UpdateZombieImp();
    void                            SquishAllInSquare(int theX, int theY, ZombieAttackType theAttackType);
    void                            RemoveIceTrap();
    bool                            IsBouncingPogo();
    int                             GetBobsledPosition();
    void                            DrawBobsledReanim(Graphics* g, ZombieDrawPosition& theDrawPos, bool theBeforeZombie);
    void                            BobsledDie();
    void                            BobsledBurn();
    bool                            IsBobsledTeamWithSled();
    bool                            CanBeFrozen();
    bool                            CanBeChilled();
    void                            UpdateZombieSnorkel();
    void                            ReanimIgnoreClipRect(const char* theTrackName, bool theIgnoreClipRect);
    void                            SetAnimRate(float theAnimRate);
    void                            ApplyAnimRate(float theAnimRate);
    /*inline*/ bool                 IsDeadOrDying();
    void                            DrawDancerReanim(Graphics* g, ZombieDrawPosition& theDrawPos);
    void                            DrawBungeeReanim(Graphics* g, ZombieDrawPosition& theDrawPos);
    void                            DrawBungeeTarget(Graphics* g);
    void                            BungeeDie();
    void                            ZamboniDeath(unsigned int theDamageFlags);
    void                            CatapultDeath(unsigned int theDamageFlags);
    bool                            SetupDrawZombieWon(Graphics* g);
    void                            WalkIntoHouse();
    void                            UpdateZamboni();
    void                            UpdateZombieChimney();
    void                            UpdateLadder();
    void                            DropArm(unsigned int theDamageFlags);
    bool                            CanLoseBodyParts();
    void                            DropHelm(unsigned int theDamageFlags);
    void                            DropShield(unsigned int theDamageFlags);
    void                            ReanimReenableClipping();
    void                            UpdateBoss();
    void                            BossPlayIdle();
    void                            BossRVLanding();
    void                            BossStompContact();
    bool                            BossAreBungeesDone();
    void                            BossBungeeSpawn();
    void                            BossSpawnAttack();
    void                            BossBungeeAttack();
    void                            BossRVAttack();
    void                            BossSpawnContact();
    void                            BossBungeeLeave();
    void                            BossStompAttack();
    bool                            BossCanStompRow(int theRow);
    void                            BossDie();
    void                            BossHeadAttack();
    void                            BossHeadSpitContact();
    void                            BossHeadSpit();
    void                            UpdateBossFireball();
    void                            BossDestroyFireball();
    void                            BossDestroyIceballInRow(int theRow);
    void                            DiggerLoseAxe();
    void                            BungeeDropZombie(Zombie* theDroppedZombie, int theGridX, int theGridY);
    void                            ShowYuckyFace(bool theShow);
    void                            AnimateChewSound();
    void                            AnimateChewEffect();
    void                            UpdateActions();
    void                            CheckForBoardEdge();
    void                            UpdateYeti();
    void                            DrawBossPart(Graphics* g, BossPart theBossPart);
    void                            BossSetupReanim();
    void                            MowDown();
    void                            UpdateMowered();
    void                            DropFlag();
    void                            DropPole();
    void                            DrawBossBackArm(Graphics* g, ZombieDrawPosition& theDrawPos);
    static void                     PreloadZombieResources(ZombieType theZombieType);
    void                            BossStartDeath();
    void                            RemoveColdEffects();
    void                            BossHeadSpitEffect();
    void                            DrawBossFireBall(Graphics* g, ZombieDrawPosition& theDrawPos);
    void                            UpdateZombiePeaHead();
    void                            UpdateZombieJalapenoHead();
    void                            ApplyBossSmokeParticles(bool theEnable);
    void                            UpdateZombiquarium();
    bool                            ZombiquariumFindClosestBrain();
    void                            UpdateZombieGatlingHead();
    void                            UpdateZombieSquashHead();
    bool                            IsTanglekelpTarget();
    bool                            HasYuckyFaceImage();
    bool                            IsTangleKelpTarget();
    bool                            IsFireResistant();
    /*inline*/ void                 EnableMustache(bool theEnableMustache);
    /*inline*/ void                 EnableFuture(bool theEnableFuture);
    /*inline*/ void                 EnableDance(bool theEnableDance);
    void                            BungeeDropPlant();
    void                            RemoveButter();
    void                            BalloonPropellerHatSpin(bool theSpinning);
    void                            DoDaisies();
    void                            SetupWaterTrack(const char* theTrackName);
#ifdef DO_FIX_BUGS
    void                            BurnRow(int theRow);
#endif

    // 上游这里有 IsZombotany；测试版的 Zombie 类别没有这个成员，测试版的 Board.obj（没有整体最佳化）在 ZombieHitTest（40EA10）直接写出六个比较，所以这里在使用处写出条件
};

class ZombieDefinition
{
public:
    ZombieType                      mZombieType;
    ReanimationType                 mReanimationType;
    int                             mZombieValue;
    int                             mStartingLevel;
    int                             mFirstAllowedWave;
    int                             mPickWeight;
    const SexyChar*                 mZombieName;
};

/*inline*/ const ZombieDefinition&      GetZombieDefinition(ZombieType theZombieType);  // 原为 ZombieDefinition&；测试版 51D910 传回 const&
bool                                    ZombieTypeCanGoOnHighGround(ZombieType theZombieType);
bool                                    ZombieTypeCanGoInPool(ZombieType theZombieType);

#endif