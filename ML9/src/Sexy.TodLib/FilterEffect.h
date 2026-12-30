#ifndef __FILTEREFFECT_H__
#define __FILTEREFFECT_H__

#include "../GameConstants.h"

enum FilterEffect
{
    FILTER_EFFECT_NONE = -1,
    FILTER_EFFECT_WASHED_OUT,
    FILTER_EFFECT_LESS_WASHED_OUT,
    FILTER_EFFECT_WHITE,
    NUM_FILTER_EFFECTS
};

namespace Sexy
{
    class Image;
}
using namespace Sexy;

// FilterImageMap and gFilterMap stand in FilterEffect.cpp: only FilterEffect.obj of the betas records them, and behind Rect and GraphicsStateList, which this file (the first
// include of FilterEffect.cpp) cannot know.  The betas have at most 14 names here (hash places of the files), so the five functions that only FilterEffect.cpp uses are not declared
void                FilterEffectInitForApp();
void                FilterEffectDisposeForApp();
Image*              FilterEffectGetImage(Image* theImage, FilterEffect theFilterEffect);

#endif
