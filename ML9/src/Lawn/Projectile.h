#ifndef __PROJECTILE_H__
#define __PROJECTILE_H__

#include "../GameConstants.h"
#include "GameObject.h"

enum AttachmentID;
enum ZombieID;

enum ProjectileType
{
    PROJECTILE_PEA = 0,   // 豌豆
    PROJECTILE_SNOWPEA = 1,   // 冰豌豆
    PROJECTILE_CABBAGE = 2,   // 卷心菜
    PROJECTILE_MELON = 3,   // 西瓜
    PROJECTILE_PUFF = 4,   // 孢子
    PROJECTILE_WINTERMELON = 5,   // 冰瓜
    PROJECTILE_FIREBALL = 6,   // 火豌豆
    PROJECTILE_STAR = 7,   // 星星
    PROJECTILE_SPIKE = 8,   // 尖刺
    PROJECTILE_BASKETBALL = 9,   // 篮球
    PROJECTILE_KERNEL = 10,  // 玉米粒
    PROJECTILE_COBBIG = 11,  // 玉米加农炮
    PROJECTILE_BUTTER = 12,  // 黄油
    PROJECTILE_ZOMBIE_PEA = 13,  // 僵尸豌豆
    NUM_PROJECTILES = 14
};

enum ProjectileMotion
{
    MOTION_STRAIGHT = 0,  // 水平向右
    MOTION_LOBBED = 1,  // 抛物线
    MOTION_THREEPEATER = 2,  // 偏转向右
    MOTION_BEE = 3,  // 
    MOTION_BEE_BACKWARDS = 4,  // 
    MOTION_PUFF = 5,  // 水平向右（一段时间后消失）
    MOTION_BACKWARDS = 6,  // 水平向左
    MOTION_STAR = 7,  // 斜向运动
    MOTION_FLOAT_OVER = 8,  // 缓慢漂浮向右（无碰撞）
    MOTION_HOMING = 9   // 追踪
};

class Plant;
class Zombie;
class ProjectileDefinition;
namespace Sexy
{
    class Graphics;
};
using namespace Sexy;

class Projectile : public GameObject
{
public:
    int                     mFrame;                 //+0x24
    int                     mNumFrames;             //+0x28
    int                     mAnimCounter;           //+0x2C
    float                   mPosX;                  //+0x30
    float                   mPosY;                  //+0x34
    float                   mPosZ;                  //+0x38
    float                   mVelX;                  //+0x3C
    float                   mVelY;                  //+0x40
    float                   mVelZ;                  //+0x44
    float                   mAccZ;                  //+0x48
    float                   mShadowY;               //+0x4C
    bool                    mDead;                  //+0x50
    int                     mAnimTicksPerFrame;     //+0x54
    ProjectileMotion        mMotionType;            //+0x58
    ProjectileType          mProjectileType;        //+0x5C
    int                     mProjectileAge;         //+0x60
    int                     mClickBackoffCounter;   //+0x64
    float                   mRotation;              //+0x68
    float                   mRotationSpeed;         //+0x6C
    bool                    mOnHighGround;          //+0x70
    int                     mDamageRangeFlags;      //+0x74
    int                     mHitTorchwoodGridX;     //+0x78
    AttachmentID            mAttachmentID;          //+0x7C
    float                   mCobTargetX;            //+0x80
    int                     mCobTargetRow;          //+0x84
    ZombieID                mTargetZombieID;        //+0x88
    int                     mLastPortalX;           //+0x8C

public:

    void                    ProjectileInitialize(int theX, int theY, int theRenderOrder, int theRow, ProjectileType theProjectileType);
    // no user-declared constructor (implicit, as in the beta: its map has ??1Projectile but no ??0Projectile; see Projectile.cpp)
    ~Projectile();
    void                    Update();
    void                    Draw(Graphics* g);
    void                    DrawShadow(Graphics* g);
    void                    Die();
    void                    DoImpact(Zombie* theZombie);
    void                    UpdateMotion();
    void                    CheckForCollision();
    Zombie*                 FindCollisionTarget();
    void                    UpdateLobMotion();
    void                    CheckForHighGround();
    bool                    CantHitHighGround();
    void                    DoSplashDamage(Zombie* theZombie);
    const ProjectileDefinition& GetProjectileDef();  // ProjectileDefinition& in the upstream; beta 467A10 returns const& (see Projectile.cpp)
    unsigned int            GetDamageFlags(Zombie* theZombie/* = NULL*/);
    Rect                    GetProjectileRect();
    void                    UpdateNormalMotion();
    Plant*                  FindCollisionTargetPlant();
    void                    ConvertToFireball(int aGridX);
    void                    ConvertToPea(int aGridX);
    bool                    IsSplashDamage(Zombie* theZombie/* = NULL*/);
    void                    PlayImpactSound(Zombie* theZombie);
    bool                    IsZombieHitBySplash(Zombie* theZombie);
    bool                    PeaAboutToHitTorchwood();

};

#endif
