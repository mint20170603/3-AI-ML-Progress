#ifndef __STORESCREEN_H__
#define __STORESCREEN_H__

#include "../../SexyAppFramework/ButtonListener.h"
#include "../../SexyAppFramework/Widget.h"
#include "../../SexyAppFramework/Dialog.h"
#include "../System/PlayerInfo.h"
#include "../../Sexy.TodLib/DataArray.h"
#include "../../GameConstants.h"

enum StoreItem
{
    STORE_ITEM_PLANT_GATLINGPEA,
    STORE_ITEM_PLANT_TWINSUNFLOWER,
    STORE_ITEM_PLANT_GLOOMSHROOM,
    STORE_ITEM_PLANT_CATTAIL,
    STORE_ITEM_PLANT_WINTERMELON,
    STORE_ITEM_PLANT_GOLD_MAGNET,
    STORE_ITEM_PLANT_SPIKEROCK,
    STORE_ITEM_PLANT_COBCANNON,
    STORE_ITEM_PLANT_IMITATER,
    STORE_ITEM_BONUS_LAWN_MOWER,
    STORE_ITEM_POTTED_MARIGOLD_1,
    STORE_ITEM_POTTED_MARIGOLD_2,
    STORE_ITEM_POTTED_MARIGOLD_3,
    STORE_ITEM_GOLD_WATERINGCAN,
    STORE_ITEM_FERTILIZER,
    STORE_ITEM_BUG_SPRAY,
    STORE_ITEM_PHONOGRAPH,
    STORE_ITEM_GARDENING_GLOVE,
    STORE_ITEM_MUSHROOM_GARDEN,
    STORE_ITEM_WHEEL_BARROW,
    STORE_ITEM_STINKY_THE_SNAIL,
    STORE_ITEM_PACKET_UPGRADE,
    STORE_ITEM_POOL_CLEANER,
    STORE_ITEM_ROOF_CLEANER,
    STORE_ITEM_RAKE,
    STORE_ITEM_AQUARIUM_GARDEN,
    STORE_ITEM_CHOCOLATE,
    STORE_ITEM_TREE_OF_WISDOM,
    STORE_ITEM_TREE_FOOD,
    STORE_ITEM_FIRSTAID,
    STORE_ITEM_PVZ,
    STORE_ITEM_INVALID = -1
};

const int PURCHASE_COUNT_OFFSET = 1000;
using namespace std;
using namespace Sexy;

#define MAX_PAGE_SPOTS 8

enum StorePage
{
    STORE_PAGE_SLOT_UPGRADES = 0,
    STORE_PAGE_PLANT_UPGRADES = 1,
    STORE_PAGE_ZEN1 = 2,
    STORE_PAGE_ZEN2 = 3,
    NUM_STORE_PAGES = 4
};

class Coin;
class LawnApp;
class NewLawnButton;
typedef DataArray<Coin> CoinDataArray;
class StoreScreen : public Dialog
{
public:
	LawnApp*					mApp;                           //+0x150
	NewLawnButton*				mBackButton;                    //+0x154
	NewLawnButton*				mPrevButton;                    //+0x158
	NewLawnButton*				mNextButton;                    //+0x15C
    Widget*                     mOverlayWidget;                 //+0x160
	int                         mStoreTime;                     //+0x164
	string                      mBubbleText;                    //+0x168
    int                         mBubbleCountDown;               //+0x184
    bool                        mBubbleClickToContinue;         //+0x188
    int                         mAmbientSpeechCountDown;        //+0x18C
    int                         mPreviousAmbientSpeechIndex;    //+0x190
    StorePage                  mPage;                          //+0x194
    StoreItem                   mMouseOverItem;                 //+0x198
    int                         mHatchTimer;                    //+0x19C
    bool                        mHatchOpen;                     //+0x1A0
    int                         mShakeX;                        //+0x1A4
    int                         mShakeY;                        //+0x1A8
    int                         mStartDialog;                   //+0x1AC
    bool                        mEasyBuyingCheat;               //+0x1B0
    bool                        mWaitForDialog;                 //+0x1B1
    PottedPlant                 mPottedPlantSpecs;              //+0x1B8
    CoinDataArray               mCoins;                         //+0x210
    bool                        mDrawnOnce;                     //+0x22C
    bool                        mGoToTreeNow;                   //+0x22D
    bool                        mPurchasedFullVersion;          //+0x22E
    bool                        mTrialLockedWhenStoreOpened;    //+0x22F

public:
    StoreScreen(LawnApp* theApp);
    virtual ~StoreScreen();
    virtual void                Update();
    virtual void                Draw(Graphics* g);
    virtual void                AddedToManager(WidgetManager* theWidgetManager);
    virtual void                RemovedFromManager(WidgetManager* theWidgetManager);
    virtual void                ButtonPress(int theId);
    virtual void                ButtonDepress(int theId);
    virtual void                KeyChar(char theChar);
    virtual void                MouseDown(int x, int y, int theClickCount);
    /*inline*/ void             SetBubbleText(int theCrazyDaveMessage, int theTime, bool theClickToContinue);
    /*inline*/ void             GetStorePosition(int theSpotIndex, int& thePosX, int& thePosY);  // an ordinary member function after the beta PDB (static in the upstream)

    /*inline*/ StoreItem        GetStoreItemType(int theSpotIndex);
    bool                        IsFullVersionOnly(StoreItem theStoreItem);
    void                        UpdateMouse();
    bool                        IsItemUnavailable(StoreItem theStoreItem);
    bool                        IsItemSoldOut(StoreItem theStoreItem);
    static /*inline*/ int		GetItemCost(StoreItem theStoreItem);
    /*inline*/ bool             CanAffordItem(StoreItem theStoreItem);
    void                        PurchaseItem(StoreItem theItemType);
    void                        DrawItem(Graphics* g, int theItemPosition, StoreItem theItemType);
    /*inline*/ void             EnableButtons(bool theEnable);
    void                        SetupForIntro(int theDialogIndex);
    /*inline*/ bool             CanInteractWithButtons();
    /*inline*/ bool             IsPottedPlant(StoreItem theStoreItem);  // static in the upstream; beta 485E40 is a non-static member (?IsPottedPlant@StoreScreen@@QAE_NW4StoreItem@@@Z)
    void                        DrawItemIcon(Graphics* g, int theItemPosition, StoreItem theItemType, bool theIsForHighlight);
    void                        AdvanceCrazyDaveDialog();
    bool                        IsComingSoon(StoreItem theStoreItem);
    void                        StorePreLoad();
    /*inline*/ bool             IsPageShown(StorePage thePage);
    virtual void                DrawOverlay(Graphics* g);
};

// class StoreScreenOverlay is defined in StoreScreen.cpp (in the upstream here), with its functions inside the class
// (beta PDB: StoreScreenOverlay::Draw is marked inline and has a one-line record at storescreen.cpp line 42).


#endif
