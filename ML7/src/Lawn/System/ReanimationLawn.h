#ifndef __REANIMATORCACHE_H__
#define __REANIMATORCACHE_H__

#include "../Plant.h"
#include "../../GameConstants.h"
#include "../../Sexy.TodLib/TodList.h"
#include "../Zombie.h"

enum ReanimationType;

namespace Sexy
{
    class Graphics;
    class MemoryImage;
};
using namespace Sexy;

class LawnApp;
enum LawnMowerType
{
    LAWNMOWER_LAWN,
    LAWNMOWER_POOL,
    LAWNMOWER_ROOF,
    LAWNMOWER_SUPER_MOWER,
    NUM_MOWER_TYPES
};

class ReanimCacheImageVariation
{
public:
    SeedType                mSeedType;
    DrawVariation           mDrawVariation;
    MemoryImage*            mImage;
};
typedef TodList<ReanimCacheImageVariation> ReanimCacheImageVariationList;  // the beta's name (S_UDT, 11 modules); was ImageVariationList

class Reanimation;
class ReanimatorCache
{
public:
	MemoryImage*			mPlantImages[SeedType::NUM_SEED_TYPES];
    ReanimCacheImageVariationList mImageVariationList;
    MemoryImage*            mLawnMowers[LawnMowerType::NUM_MOWER_TYPES];
    MemoryImage*            mZombieImages[ZombieType::NUM_CACHED_ZOMBIE_TYPES];
    LawnApp*                mApp;

public:
    //ReanimatorCache() { ReanimatorCacheInitialize(); }
    //~ReanimatorCache() { ReanimatorCacheDispose(); }

    void                    ReanimatorCacheInitialize();
    void                    ReanimatorCacheDispose();
    void                    DrawCachedPlant(Graphics* g, float thePosX, float thePosY, SeedType theSeedType, DrawVariation theDrawVariation);
    void                    DrawCachedMower(Graphics* g, float thePosX, float thePosY, LawnMowerType theMowerType);
    void                    DrawCachedZombie(Graphics* g, float thePosX, float thePosY, ZombieType theZombieType);
    MemoryImage*            MakeBlankMemoryImage(int theWidth, int theHeight);
    MemoryImage*            MakeCachedPlantFrame(SeedType theSeedType, DrawVariation theDrawVariation);
    MemoryImage*            MakeCachedMowerFrame(LawnMowerType theMowerType);
    MemoryImage*            MakeCachedZombieFrame(ZombieType theZombieType);
    /*inline*/ void         GetPlantImageSize(SeedType theSeedType, int& theOffsetX, int& theOffsetY, int& theWidth, int& theHeight);
    void                    DrawReanimatorFrame(Graphics* g, float thePosX, float thePosY, ReanimationType theReanimationType, const char* theTrackName, DrawVariation theDrawVariation);
    void                    UpdateReanimationForVariation(Reanimation* theReanim, DrawVariation theDrawVariation);
};

#endif
