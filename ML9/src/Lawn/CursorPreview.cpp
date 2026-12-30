#include "Precompile.h"  // 空行照测试版 0.9.9.1029 的行号表排：机器码与测试版相同的函数（构造函数）每一句都在测试版的行上；Draw 的机器码与测试版不同（第 100 行直接取 mPottedPlant，测试版第 101 行呼叫 GetPottedPlantByIndex），句子也不在测试版的行上。增删行不影响 1051
// 上游写在 CursorObject.cpp 里。原版有 CursorPreview.cpp：测试版 PDB 的 CursorPreview.obj（437DB0～437F00）；1051 的 438D50～438EB0 在 CursorObject（438640～438820）与 CutScene（4390E0）之间，符合档名的字母序；下面的 #include 都在测试版 CursorPreview.obj 的来源档清单里
#include "../LawnApp.h"
#include "System/PlayerInfo.h"
#include "../SexyAppFramework/Font.h"
#include "../SexyAppFramework/MemoryImage.h"
#include "../SexyAppFramework/MTRand.h"
#include "Board.h"
#include "Plant.h"
#include "ZenGarden.h"
#include "CursorObject.h"
#include "CursorPreview.h"
#include "../Resources.h"
#include "../SexyAppFramework/WidgetManager.h"
#include "../SexyAppFramework/memmgr.h"  // 测试版这个单元的来源档清单有 memmgr.h；位置是推测的（放在引入区最后）







//0x438D50
CursorPreview::CursorPreview()
{
    mX = 0;  // [1051] 原为 mGridX、mGridY、mVisible 写在 mWidth、mHeight 之前。原版 438D86～438D98 依次写 mX、mY、mWidth、mHeight、mGridX、mGridY、mVisible
    mY = 0;
    mWidth = 80;
    mHeight = 80;
    mGridX = 0;
    mGridY = 0;
    mVisible = false;
}

void CursorPreview::Update()  //0x438DA0
{
    if (mApp->mGameScene != GameScenes::SCENE_PLAYING)
    {
        mVisible = false;
        return;
    }

    if (!mApp->mWidgetManager->mMouseIn)  // [1051] 原为 && !mBoard->mCutScene->IsInShovelTutorial()；原版看的是鼠标是否在视窗内
    {
        mVisible = false;
        return;
    }

    SeedType aSeedType = mBoard->GetSeedTypeInCursor();

    int aMouseX = mApp->mWidgetManager->mLastMouseX;
    int aMouseY = mApp->mWidgetManager->mLastMouseY;

    mGridX = mBoard->PlantingPixelToGridX(aMouseX, aMouseY, aSeedType);
    mGridY = mBoard->PlantingPixelToGridY(aMouseX, aMouseY, aSeedType);


    if (mGridX < 0 || mGridX >= GRIDSIZEX || mGridY < 0 || mGridY >= MAX_GRIDSIZEY)  // [1051] 原为 <=
    {
        mVisible = false;
    }
    else if (mBoard->IsPlantInCursor() &&
        mBoard->CanPlantAt(mGridX, mGridY, aSeedType) == PlantingReason::PLANTING_OK)
    {
        mX = mBoard->GridToPixelX(mGridX, mGridY);
        mY = mBoard->GridToPixelY(mGridX, mGridY);
        mVisible = true;
    }
    else if (mBoard->mCursorObject->mCursorType == CursorType::CURSOR_TYPE_WHEEELBARROW &&
        mApp->mZenGarden->GetPottedPlantInWheelbarrow() &&
        mBoard->CanPlantAt(mGridX, mGridY, aSeedType) == PlantingReason::PLANTING_OK)
    {
        mX = mBoard->GridToPixelX(mGridX, mGridY);
        mY = mBoard->GridToPixelY(mGridX, mGridY);
        mVisible = true;
    }
    else
    {
        mVisible = false;
    }
}
// [1051] 原为 85.0f * (y - mGridY) + PlantDrawHeightOffset(…) 一个运算式。原版先把高度偏移存进 float（439070 fstp [esp+1Ch]），
//        再 43908A fild / 439091 fmul [85.0] / 439097 fadd [esp+1Ch] / 43909B fstp [esp+1Ch]
//0x438EB0
void CursorPreview::Draw(Graphics* g)
{
    SeedType aSeedType = mBoard->GetSeedTypeInCursor();

    if (aSeedType == SeedType::SEED_NONE)
    {
        return;
    }

    g->SetColorizeImages(true);
    g->SetColor(Color(255, 255, 255, 100));

    PottedPlant* aPottedPlant = NULL;

    if (mBoard->mCursorObject->mCursorType == CursorType::CURSOR_TYPE_WHEEELBARROW ||
        mBoard->mCursorObject->mCursorType == CursorType::CURSOR_TYPE_PLANT_FROM_WHEEL_BARROW)
    {
        aPottedPlant = mApp->mZenGarden->GetPottedPlantInWheelbarrow();
    }
    else if (mBoard->mCursorObject->mCursorType == CursorType::CURSOR_TYPE_PLANT_FROM_GLOVE)
    {
        Plant* aPlant = mBoard->mPlants.DataArrayGet((unsigned int)mBoard->mCursorObject->mGlovePlantID);
        aPottedPlant = mApp->GetPottedPlantByIndex(aPlant->mPottedPlantIndex);
    }

    if (aPottedPlant)
    {
        bool aDrawPot = true;
        if (mBoard->mBackground == BackgroundType::BACKGROUND_MUSHROOM_GARDEN ||
            mBoard->mBackground == BackgroundType::BACKGROUND_ZOMBIQUARIUM)
        {
            aDrawPot = false;
        }
        mApp->mZenGarden->DrawPottedPlant(g, 0.0f, 0.0f, aPottedPlant, 1.0f, aDrawPot);  // 1051 loads this 0.0 before the tests of the cursor type (438EF8 fldz) and drops it in the other branch (438FAA): an early load of the constant as in Challenge::InitLevel, not a variable
    }
    else if (mApp->IsIZombieLevel())
    {
        float aOffsetY = PlantDrawHeightOffset(mBoard, NULL, aSeedType, mGridX, mGridY);

        if (aSeedType == SeedType::SEED_ZOMBIE_GARGANTUAR)
        {
            aOffsetY -= 30.0f;
        }
        aOffsetY -= 78.0f;
        Plant::DrawSeedType(g, mBoard->mCursorObject->mType, mBoard->mCursorObject->mImitaterType, DrawVariation::VARIATION_NORMAL, -49.0f, aOffsetY);
    }
    else
    {
        float aOffsetY = PlantDrawHeightOffset(mBoard, NULL, aSeedType, mGridX, mGridY);
        Plant::DrawSeedType(g, mBoard->mCursorObject->mType, mBoard->mCursorObject->mImitaterType, DrawVariation::VARIATION_NORMAL, 0.0f, aOffsetY);
    }

    if (mApp->mGameMode == GameMode::GAMEMODE_CHALLENGE_COLUMN)
    {
        for (int y = 0; y < MAX_GRIDSIZEY; y++)
        {
            if (y == mGridY)
            {
                continue;
            }

            if (mBoard->CanPlantAt(mGridX, y, aSeedType) != PlantingReason::PLANTING_OK)
            {
                continue;
            }

            float aOffsetY = PlantDrawHeightOffset(mBoard, NULL, aSeedType, mGridX, y);
            aOffsetY += 85.0f * (y - mGridY);
            Plant::DrawSeedType(g, mBoard->mCursorObject->mType, mBoard->mCursorObject->mImitaterType, DrawVariation::VARIATION_NORMAL, 0.0f, aOffsetY);
        }
    }

    g->SetColorizeImages(false);
}
