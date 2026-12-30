#ifndef __POOLEFFECT_H__
#define __POOLEFFECT_H__

#include "../../GameConstants.h"



namespace Sexy
{
	class MemoryImage;
	class Graphics;
};

class LawnApp;
class PoolEffect
{
public:
	unsigned char*		mCausticGrayscaleImage;
	Sexy::MemoryImage*	mCausticImage;
	LawnApp*			mApp;
	int					mPoolCounter;

public:
	void				PoolEffectInitialize();
	void				PoolEffectDispose();
	void				PoolEffectDraw(Sexy::Graphics* g, bool theIsNight);
	void				UpdateWaterEffect(Sexy::Graphics* g);
	unsigned char		BilinearLookupFixedPoint(unsigned int u, unsigned int v);
	unsigned char		BilinearLookup(float u, float v);  // commented out in the upstream (as "unsigned int"); unsigned char (float, float) in the beta's class record.  The body in PoolEffect.cpp is inferred
	void				PoolEffectUpdate();
};

#endif
