#pragma once

#include "../SexyAppFramework/Rect.h"
#include "../GameConstants.h"

namespace Sexy
{
    class Graphics;
}
using namespace Sexy;

enum RenderLayer
{
    RENDER_LAYER_UI_BOTTOM      = 100000,
    RENDER_LAYER_GROUND         = 200000,
    RENDER_LAYER_LAWN           = 300000,
    RENDER_LAYER_TOP            = 400000,
    RENDER_LAYER_FOG            = 500000,
    RENDER_LAYER_COIN_BANK      = 600000,
    RENDER_LAYER_UI_TOP         = 700000,
    RENDER_LAYER_ABOVE_UI       = 800000,
    RENDER_LAYER_SCREEN_FADE    = 900000,
    RENDER_LAYER_ROW_OFFSET     = 10000,
    RENDER_LAYER_GRAVE_STONE    = RENDER_LAYER_LAWN + 1000,
    RENDER_LAYER_PLANT          = RENDER_LAYER_LAWN + 2000,
    RENDER_LAYER_ZOMBIE         = RENDER_LAYER_LAWN + 3000,
    RENDER_LAYER_BOSS           = RENDER_LAYER_LAWN + 4000,
    RENDER_LAYER_PROJECTILE     = RENDER_LAYER_LAWN + 5000,
    RENDER_LAYER_LAWN_MOWER     = RENDER_LAYER_LAWN + 6000,
    RENDER_LAYER_PARTICLE       = RENDER_LAYER_LAWN + 7000
};

enum FogLayers  // from the PDB of the beta (LF_ENUM 0x6A7F); the code still writes numbers
{
    FOG_LAYER_FOG = 0,
    FOG_LAYER_PLANTERN_SHINE = 1,
    FOG_LAYER_COIN = 2,
    FOG_LAYER_RAIN = 3
};

enum GraveStoneLayers  // from the PDB of the beta (LF_ENUM 0x1070); the code still writes numbers
{
    GRAVESTONE_LAYER_BRAIN = 0,
    GRAVESTONE_LAYER_SQUIRREL = 1,
    GRAVESTONE_LAYER_DOOR2 = 2,
    GRAVESTONE_LAYER_STONES = 3,
    GRAVESTONE_LAYER_DOOR1 = 4,
    GRAVESTONE_LAYER_DAISIES = 5,
    GRAVESTONE_LAYER_BOSS_FIREBALL = 6,
    GRAVESTONE_LAYER_BUNGEE = 7,
    GRAVESTONE_LAYER_SQUISHED_PLANT = 8,
    GRAVESTONE_LAYER_RAKE = 9
};

class LawnApp;
class Board;

class GameObject
{
public:
	LawnApp*                        mApp;
	Board*                          mBoard;
    int                             mX;
    int                             mY;
    int                             mWidth;
    int                             mHeight;
    bool                            mVisible;
    int                             mRow;
    int                             mRenderOrder;

public:
    /*inline*/                      GameObject();
    /*inline*/ bool                 BeginDraw(Graphics* g);
    /*inline*/ void                 EndDraw(Graphics* g);
    /*inline*/ void                 MakeParentGraphicsFrame(Graphics* g);
};
