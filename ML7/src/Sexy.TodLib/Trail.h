#ifndef __TRAIL_H__
#define __TRAIL_H__

// the order of the betas: places of the files in the lists of Trail.obj, 1014 and 1029.  TriVertex.h is not included here: it stands behind TodCommon.h there
#include "../SexyAppFramework/SharedImage.h"
#include "../SexyAppFramework/Color.h"
#include "Definition.h"
#include "DataArray.h"
#include "../SexyAppFramework/SexyVector.h"

namespace Sexy
{
	class Graphics;
};
using namespace Sexy;

enum TrailType;

enum TrailFlags
{
	TRAIL_FLAG_LOOPS = 0
};

enum TrailTracks
{
	TRACK_WIDTH_OVER_LENGTH,
	TRACK_WIDTH_OVER_TIME,
	TRACK_ALPHA_OVER_LENGTH,
	TRACK_ALPHA_OVER_TIME,
	NUM_TRAIL_TRACKS
};

const int MAX_TRAIL_POINTS = 20;

class TrailParams
{
public:
	TrailType				mTrailType;
	const char*				mTrailFileName;
};

class TrailDefinition
{
public:
	TrailDefinition();
	~TrailDefinition();

public:
	Image*					mImage;
	int						mMaxPoints;
	float					mMinPointDistance;
	int						mTrailFlags;
	FloatParameterTrack		mTrailDuration;
	FloatParameterTrack		mWidthOverLength;
	FloatParameterTrack		mWidthOverTime;
	FloatParameterTrack		mAlphaOverLength;
	FloatParameterTrack		mAlphaOverTime;
};
bool						TrailLoadADef(TrailDefinition* theTrailDef, const char* theTrailFileName);
void						TrailLoadDefinitions(TrailParams* theTrailParamArray, int theTrailParamArraySize);
void						TrailFreeDefinitions();

extern TrailDefinition* gTrailDefArray;  //[0x6A9F24]

// #################################################################################################### //

class TrailPoint
{
public:
	SexyVector2				aPos;

};

class TrailHolder;

class Trail
{
public:
	TrailPoint				mTrailPoints[MAX_TRAIL_POINTS];		//+0x0
	int						mNumTrailPoints;		//+0xA0
	bool					mDead;					//+0xA4
	int						mRenderOrder;			//+0xA8
	int						mTrailAge;				//+0xAC
	int						mTrailDuration;			//+0xB0
	TrailDefinition*		mDefinition;			//+0xB4
	TrailHolder*			mTrailHolder;			//+0xB8
	float					mTrailInterp[NUM_TRAIL_TRACKS];		//+0xBC
	SexyVector2				mTrailCenter;			//+0xCC
	bool					mIsAttachment;			//+0xD4
	Color					mColorOverride;			//+0xD8

public:
	Trail();

	void					Update();
	void					Draw(Graphics* g);
	void					AddPoint(float x, float y);
	bool					GetNormalAtPoint(int nIndex, SexyVector2& theNormal);
};

typedef DataArray<Trail> TrailDataArray;  // recorded in the beta (S_UDT of the 7 modules that see this file)

class TrailHolder
{
public:
	TrailHolder();  // inline here in the upstream; the beta defines it in Trail.cpp lines 352-353 (folded at 46E4D0)
	~TrailHolder();  // inline here in the upstream; the beta defines it in Trail.cpp lines 356-358 (517EB0)

	void					InitializeHolder();
	void					DisposeHolder();
	Trail*					AllocTrail(int theRenderOrder, TrailType theTrailType);
	Trail*					AllocTrailFromDef(int theRenderOrder, TrailDefinition* theDefinition);

public:
	TrailDataArray			mTrails;
};

#endif
