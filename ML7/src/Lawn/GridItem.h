#ifndef __GRIDITEM_H__
#define __GRIDITEM_H__

#include "Board.h"
#include "../GameConstants.h"

enum ParticleSystemID;
enum ReanimationID;
enum SeedType;
enum ZombieType;

enum GridItemType
{
    GRIDITEM_NONE = 0,
    GRIDITEM_GRAVESTONE = 1,
    GRIDITEM_CRATER = 2,
    GRIDITEM_LADDER = 3,
    GRIDITEM_PORTAL_CIRCLE = 4,
    GRIDITEM_PORTAL_SQUARE = 5,
    GRIDITEM_BRAIN = 6,
    GRIDITEM_SCARY_POT = 7,
    GRIDITEM_SQUIRREL = 8,
    GRIDITEM_ZEN_TOOL = 9,
    GRIDITEM_STINKY = 10,
    GRIDITEM_RAKE = 11,
    GRIDITEM_IZOMBIE_BRAIN = 12
};

enum GridItemState
{
    GRIDITEM_STATE_NORMAL = 0,
    GRIDITEM_STATE_GRAVESTONE_SPECIAL = 1,
    GRIDITEM_STATE_PORTAL_CLOSED = 2,
    GRIDITEM_STATE_SCARY_POT_QUESTION = 3,
    GRIDITEM_STATE_SCARY_POT_LEAF = 4,
    GRIDITEM_STATE_SCARY_POT_ZOMBIE = 5,
    GRIDITEM_STATE_SQUIRREL_WAITING = 6,
    GRIDITEM_STATE_SQUIRREL_PEEKING = 7,
    GRIDITEM_STATE_SQUIRREL_RUNNING_UP = 8,
    GRIDITEM_STATE_SQUIRREL_RUNNING_DOWN = 9,
    GRIDITEM_STATE_SQUIRREL_RUNNING_LEFT = 10,
    GRIDITEM_STATE_SQUIRREL_RUNNING_RIGHT = 11,
    GRIDITEM_STATE_SQUIRREL_CAUGHT = 12,
    GRIDITEM_STATE_SQUIRREL_ZOMBIE = 13,
    GRIDITEM_STATE_ZEN_TOOL_WATERING_CAN = 14,
    GRIDITEM_STATE_ZEN_TOOL_FERTILIZER = 15,
    GRIDITEM_STATE_ZEN_TOOL_BUG_SPRAY = 16,
    GRIDITEM_STATE_ZEN_TOOL_PHONOGRAPH = 17,
    GRIDITEM_STATE_ZEN_TOOL_GOLD_WATERING_CAN = 18,
    GRIDITEM_STINKY_WALKING_LEFT = 19,
    GRIDITEM_STINKY_TURNING_LEFT = 20,
    GRIDITEM_STINKY_WALKING_RIGHT = 21,
    GRIDITEM_STINKY_TURNING_RIGHT = 22,
    GRIDITEM_STINKY_SLEEPING = 23,
    GRIDITEM_STINKY_FALLING_ASLEEP = 24,
    GRIDITEM_STINKY_WAKING_UP = 25,
    GRIDITEM_STATE_RAKE_ATTRACTING = 26,
    GRIDITEM_STATE_RAKE_WAITING = 27,
    GRIDITEM_STATE_RAKE_TRIGGERED = 28,
    GRIDITEM_STATE_BRAIN_SQUISHED = 29
};

enum ScaryPotType
{
    SCARYPOT_NONE = 0,
    SCARYPOT_SEED = 1,
    SCARYPOT_ZOMBIE = 2,
    SCARYPOT_SUN = 3
};

const int NUM_MOTION_TRAIL_FRAMES = 12;  // a macro in the upstream; 'const int' of the same name and value in the beta's PDB (globals stream)

class LawnApp;
class Board;
class Zombie;
namespace Sexy
{
	class Graphics;
};

class MotionTrailFrame
{
public:
	float					mPosX;
	float					mPosY;
	float					mAnimTime;
};

class GridItem
{
public:
	LawnApp*				mApp;											//+0x0
	Board*					mBoard;											//+0x4
	GridItemType			mGridItemType;									//+0x8
	GridItemState			mGridItemState;									//+0xC
	int						mGridX;											//+0x10
	int						mGridY;											//+0x14
	int						mGridItemCounter;								//+0x18
	int						mRenderOrder;									//+0x1C
	bool					mDead;											//+0x20
	float					mPosX;											//+0x24
	float					mPosY;											//+0x28
	float					mGoalX;											//+0x2C
	float					mGoalY;											//+0x30
	ReanimationID			mGridItemReanimID;								//+0x34
	ParticleSystemID		mGridItemParticleID;							//+0x38
	ZombieType				mZombieType;									//+0x3C
	SeedType				mSeedType;										//+0x40
	ScaryPotType			mScaryPotType;									//+0x44
	bool					mHighlighted;									//+0x48
	int						mTransparentCounter;							//+0x4C
	int						mSunCount;										//+0x50
	MotionTrailFrame		mMotionTrailFrames[NUM_MOTION_TRAIL_FRAMES];	//+0x54
	int						mMotionTrailCount;								//+0xE4

public:
	GridItem();

	void					DrawLadder(Sexy::Graphics* g);
	void					DrawCrater(Sexy::Graphics* g);
	void					DrawGraveStone(Sexy::Graphics* g);
	void					GridItemDie();
	void					AddGraveStoneParticles();
	void					DrawGridItem(Sexy::Graphics* g);
	void					DrawGridItemOverlay(Sexy::Graphics* g);
	void					OpenPortal();
	void					Update();
	void					ClosePortal();
	void					DrawScaryPot(Sexy::Graphics* g);
	void					UpdateScaryPot();
	void					UpdatePortal();
	void					DrawSquirrel(Sexy::Graphics* g);
	void					UpdateRake();
	Zombie*					RakeFindZombie();
	void					DrawIZombieBrain(Sexy::Graphics* g);
	void					UpdateBrain();
	void					DrawStinky(Sexy::Graphics* g);
	// The upstream has IsOpenPortal() here.  The beta's class GridItem has no such member, and the beta's Challenge.obj
	//        (built without LTCG) has the test written inline (Challenge::GetPortalAt 4224E0); so it is written at the callers
};

#endif
