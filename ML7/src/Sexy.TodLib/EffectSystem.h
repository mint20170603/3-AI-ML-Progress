#ifndef __EFFECTSYSTEM_H__
#define __EFFECTSYSTEM_H__

#include "../SexyAppFramework/TriVertex.h"
#include "../SexyAppFramework/SexyMatrix.h"
#include "DataArray.h"
#include "../SexyAppFramework/Color.h"
#include "../GameConstants.h"

const int MAX_TRIANGLES_PER_DRAW = 256;
using namespace Sexy;


class TodTriVertex
{
public:
    float                       x;
    float                       y;
    float                       u;
    float                       v;
    unsigned long               color;
};

class TodTriangleGroup
{
public:
    Image*                      mImage;
    TriVertex                   mVertArray[MAX_TRIANGLES_PER_DRAW][3];
    int                         mTriangleCount;
    int                         mDrawMode;

    TodTriangleGroup();
    void                        DrawGroup(Graphics* g);
    void                        AddTriangle(Graphics* g, Image* theImage, const SexyMatrix3& theMatrix, const Rect& theClipRect, const Color& theColor, int theDrawMode, const Rect& theSrcRect);
};

extern bool gTodTriangleDrawAdditive;  //0x6A9EF5


class Reanimation;
class TodParticleHolder;
class TrailHolder;
class ReanimationHolder;
class AttachmentHolder;
class EffectSystem
{
public:
    EffectSystem();  // inline here in the upstream; the beta defines it in EffectSystem.cpp lines 18-23 (530780)
    ~EffectSystem();  // inline here in the upstream; the beta defines it in EffectSystem.cpp lines 26-27 (empty, folded at 50F280)

    void                        EffectSystemInitialize();
    void                        EffectSystemDispose();
    void                        EffectSystemFreeAll();
    void                        ProcessDeleteQueue();
    void                        Update();

public:
    TodParticleHolder*          mParticleHolder;
    TrailHolder*                mTrailHolder;
    ReanimationHolder*          mReanimationHolder;
    AttachmentHolder*           mAttachmentHolder;
};
extern EffectSystem* gEffectSystem;  //[0x6A9EB8]

#endif
