#ifndef __SEEDPACKET_H__
#define __SEEDPACKET_H__

#include "GameObject.h"

enum SeedType;

const int SEEDBANK_MAX = 10;



class HitResult;
class SeedPacket : public GameObject
{
public:
    int                 mRefreshCounter;                            //+0x24
    int                 mRefreshTime;                               //+0x28
    int                 mIndex;                                     //+0x2C
    int                 mOffsetX;                                   //+0x30
    SeedType            mPacketType;                                //+0x34
    SeedType            mImitaterType;                              //+0x38
    int                 mSlotMachineCountDown;                      //+0x3C
    SeedType            mSlotMachiningNextSeed;                     //+0x40
    float               mSlotMachiningPosition;                     //+0x44
    bool                mActive;                                    //+0x48
    bool                mRefreshing;                                //+0x49
    int                 mTimesUsed;                                 //+0x4C

public:
    SeedPacket();

    void                Update();
    void                Draw(Graphics* g);
    void                MouseDown(int x, int y, int theClickCount);
    bool                MouseHitTest(int theX, int theY, HitResult* theHitResult);
    void                Deactivate();
    void                Activate();
    void                PickNextSlotMachineSeed();
    /*inline*/ void     SlotMachineStart();
    void                WasPlanted();
    void                FlashIfReady();
    bool                CanPickUp();
    void                SetPacketType(SeedType theSeedType, SeedType theImitaterType);
};

class SeedBank : public GameObject
{
public:
    int				    mNumPackets;                    //+0x24
    SeedPacket		    mSeedPackets[SEEDBANK_MAX];     //+0x28
    int				    mCutSceneDarken;                //+0x348
    int				    mConveyorBeltCounter;           //+0x34C

public:
    SeedBank();

    void			    Draw(Graphics* g);
    bool			    MouseHitTest(int x, int y, HitResult* theHitResult);
    void		        Move(int x, int y);  // inline here in the upstream: beta 483850 is an out-of-line SeedBank::Move (seedpacket.cpp:1056) with 4 call sites in CutScene.obj
    bool			    ContainsPoint(int theX, int theY);
    int				    GetNumSeedsOnConveyorBelt();
    void			    AddSeed(SeedType theSeedType, bool thePlaceOnLeft = false);
    void			    RemoveSeed(int theIndex);
    /*inline*/ int		CountOfTypeOnConveyorBelt(SeedType aSeedType);
    void			    UpdateConveyorBelt();
    void			    UpdateWidth();
    void			    RefreshAllPackets();
};

void				    SeedPacketDrawSeed(Graphics* g, float x, float y, SeedType theSeedType, SeedType theImitaterType, float theOffsetX, float theOffsetY, float theScale);
void				    DrawSeedPacket(Graphics* g, float x, float y, SeedType theSeedType, SeedType theImitaterType, float thePercentDark, int theGrayness, bool theDrawCost, bool theUseCurrentCost);


#endif