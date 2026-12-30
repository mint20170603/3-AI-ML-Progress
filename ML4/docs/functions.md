# ML4 的函数地址

先在这里把 ML4 的地址换成 1051 的，再到[函数表（1051）](../../docs/address-tables/functions.md)查参数、返回值和说明。这张表按 ML4 的地址排列，共 6,231 个函数；地址和大小都是十六进制。

除了里面引用的地址以外，每个函数的机器码都和 1051 相同，大小也相同；其中 428 个连位置也相同。这里说的 ML4 是第 464 轮的成品，程序文件的 SHA-256 是 `31bc898185d80e7ec3c9774724e976f81ee3b3d19d74aa34aef587d945e16611`。

地址不是某一行的起点时：

- 找它前面最近的一行，确认距离小于那一行的大小，再把同样的距离加到那一行的 1051 地址上。
- 距离不小于大小的，是函数之间的空隙、函数放在别处的片段，或异常处理的代码，这张表没有列。
- 有 8 个运行库函数里面还有另一个入口，后面的入口另有一行，所以这几行的大小会超过下一行的起点：`_ceil`、`__ftol2_sse`、`__CIpow`、`__CIlog10`、`_floor`、`__CIcos`、`__CIsin`、`__check_overflow_exit`。地址在后面那个入口之后时，两行算出来的结果相同。

## 全部函数

| ML4 地址 | 大小 | 1051 地址 | 函数 |
|---|---:|---|---|
| 401000 | F | 401000 | `Sexy::ButtonListener::ButtonPress` |
| 401010 | 862 | 401010 | `AlmanacDialog::AlmanacDialog` |
| 401880 | 1E | 401880 | `` AlmanacDialog::`scalar deleting destructor' `` |
| 4018A0 | C1 | 4018A0 | `AlmanacDialog::~AlmanacDialog` |
| 401970 | 9E | 401970 | `AlmanacDialog::ClearPlantsAndZombies` |
| 401A10 | 18 | 401A10 | `AlmanacDialog::RemovedFromManager` |
| 401A30 | F0 | 401A30 | `AlmanacDialog::SetupPlant` |
| 401B20 | 4A | 401B20 | `Plant::Plant` |
| 401B70 | 6A | 401B70 | `AlmanacDialog::SetupZombie` |
| 401BE0 | 145 | 401BE0 | `AlmanacDialog::SetPage` |
| 401D30 | 140 | 401D30 | `AlmanacDialog::Update` |
| 401E70 | 1E4 | 401E70 | `AlmanacDialog::DrawIndex` |
| 402060 | B93 | 402060 | `AlmanacDialog::DrawPlants` |
| 402C00 | C0F | 402C00 | `AlmanacDialog::DrawZombies` |
| 403810 | 126 | 403810 | `AlmanacDialog::Draw` |
| 403940 | CF | 403940 | `AlmanacDialog::SeedHitTest` |
| 403A10 | 116 | 403A10 | `AlmanacDialog::ZombieIsShown` |
| 403B30 | 77 | 403B30 | `AlmanacDialog::ZombieHasDescription` |
| 403BB0 | A1 | 403BB0 | `AlmanacDialog::ZombieHitTest` |
| 403C60 | 9E | 403C60 | `AlmanacDialog::MouseUp` |
| 403D00 | 11F | 403D00 | `AlmanacDialog::MouseDown` |
| 403E20 | DA | 403E20 | `std::string::assign` |
| 403F00 | 83 | 403F00 | `std::string::erase` |
| 403F90 | 21 | 403F90 | `std::_Traits_helper::move_s<std::char_traits<char>>` |
| 403FC0 | BC | 403FC0 | `std::string::_Grow` |
| 404080 | 73 | 404080 | `std::string::_Copy` |
| 4041C0 | 53 | 4041C0 | `std::_Allocate<char>` |
| 404220 | 24 | 404220 | `` std::bad_alloc::`scalar deleting destructor' `` |
| 404250 | B | 404250 | `std::bad_alloc::~bad_alloc` |
| 404260 | 19 | 404260 | `std::bad_alloc::bad_alloc` |
| 404280 | 4A | 404280 | `std::string::_Tidy` |
| 4042D0 | E | 4042D0 | `std::string::c_str` |
| 4042E0 | 1F | 4042E0 | `std::string::_Eos` |
| 404300 | 27 | 404300 | `std::string::assign` |
| 404330 | C1 | 404330 | `std::string::assign` |
| 404400 | 12 | 404400 | `std::string::string` |
| 404420 | 26 | 404420 | `std::string::~string` |
| 404450 | 3B | 404450 | `std::string::string` |
| 404490 | 16D | 404490 | `Attachment::Update` |
| 404610 | 15E | 404610 | `Attachment::SetPosition` |
| 404780 | 108 | 404780 | `Attachment::OverrideColor` |
| 404890 | 1A8 | 404890 | `Attachment::PropogateColor` |
| 404A40 | D7 | 404A40 | `Attachment::OverrideScale` |
| 404B20 | 52 | 404B20 | `Attachment::CrossFade` |
| 404B80 | 17D | 404B80 | `Attachment::SetMatrix` |
| 404D10 | 157 | 404D10 | `Attachment::Draw` |
| 404E80 | 123 | 404E80 | `Attachment::Detach` |
| 404FC0 | 145 | 404FC0 | `Attachment::AttachmentDie` |
| 405120 | 86 | 405120 | `AttachmentHolder::~AttachmentHolder` |
| 4051B0 | 49 | 4051B0 | `AttachmentUpdateAndSetMatrix` |
| 405200 | 63 | 405200 | `AttachmentUpdateAndMove` |
| 405270 | 82 | 405270 | `AttachmentReanimTypeDie` |
| 405300 | 99 | 405300 | `AttachmentDetachCrossFadeParticleType` |
| 4053A0 | 38 | 4053A0 | `AttachmentDraw` |
| 4053E0 | 44 | 4053E0 | `AttachmentDie` |
| 405430 | 44 | 405430 | `AttachmentDetach` |
| 405480 | 78 | 405480 | `FindReanimAttachment` |
| 405500 | 38 | 405500 | `FindFirstAttachment` |
| 405540 | 81 | 405540 | `CreateEffectAttachment` |
| 4055D0 | 28 | 4055D0 | `AttachReanim` |
| 405600 | 2C | 405600 | `AttachParticle` |
| 405630 | 2E | 405630 | `DataArray<Attachment>::~DataArray<Attachment>` |
| 405660 | 94 | 405660 | `DataArray<Attachment>::DataArrayAlloc` |
| 405700 | 78 | 405700 | `DataArray<Attachment>::DataArrayFreeAll` |
| 405780 | C9D | 405780 | `AwardScreen::AwardScreen` |
| 406420 | 1E | 406420 | `` AwardScreen::`scalar deleting destructor' `` |
| 406440 | 76 | 406440 | `AwardScreen::~AwardScreen` |
| 4064C0 | 1C1 | 4064D0 | `AwardScreen::DrawBottom` |
| 406690 | 222 | 4066A0 | `AwardScreen::DrawAwardSeed` |
| 4068C0 | DC5 | 4068D0 | `AwardScreen::Draw` |
| 407690 | 9C | 4076A0 | `AwardScreen::Update` |
| 407730 | 5 | 407740 | `AwardScreen::AddedToManager` |
| 407740 | 5 | 407750 | `AwardScreen::RemovedFromManager` |
| 407750 | 1C | 407760 | `AwardScreen::KeyChar` |
| 407770 | 26A | 407780 | `AwardScreen::StartButtonPressed` |
| 4079E0 | 71 | 4079F0 | `AwardScreen::MouseDown` |
| 407A60 | 62 | 407A70 | `AwardScreen::MouseUp` |
| 407AD0 | 27 | 407AE0 | `FloatRoundToInt` |
| 407B00 | 36 | 407B10 | `Distance2D` |
| 407B40 | B1E | 407B50 | `Board::Board` |
| 408660 | 1E | 408670 | `` Board::`scalar deleting destructor' `` |
| 408680 | 36D | 408690 | `Board::~Board` |
| 4089F0 | 62 | 408A00 | `ToolTipWidget::~ToolTipWidget` |
| 408A60 | 81 | 408A70 | `Board::DisposeBoard` |
| 408AF0 | 58 | 408B00 | `Board::AreEnemyZombiesOnScreen` |
| 408B50 | 82 | 408B60 | `Board::CountZombiesOnScreen` |
| 408BE0 | 3D | 408BF0 | `Board::CountUntriggerLawnMowers` |
| 408C20 | 16C | 408C30 | `Board::TryToSaveGame` |
| 408D90 | 33 | 408DA0 | `Board::NeedSaveGame` |
| 408DD0 | 54 | 408DE0 | `Board::LoadGame` |
| 408E30 | 47 | 408E40 | `Board::GetGridItemAt` |
| 408E80 | 3C | 408E90 | `Board::GetRake` |
| 408EC0 | 67 | 408ED0 | `Board::CanAddGraveStoneAt` |
| 408F30 | 34 | 408F40 | `Board::AddALadder` |
| 408F70 | 34 | 408F80 | `Board::AddACrater` |
| 408FB0 | 8A | 408FC0 | `Board::AddGraveStones` |
| 409040 | 30 | 409050 | `Board::GetNumWavesPerFlag` |
| 409070 | 6A | 409080 | `Board::IsFlagWave` |
| 4090E0 | 74 | 4090F0 | `ZombiePickerInitForWave` |
| 409160 | CE | 409170 | `ZombiePickerInit` |
| 409230 | 4C | 409240 | `Board::PutZombieInWave` |
| 409280 | 48 | 409290 | `Board::PutInMissingZombies` |
| 4092D0 | E30 | 4092E0 | `Board::PickZombieWaves` |
| 40A100 | 4E | 40A110 | `Board::GetLevelRandSeed` |
| 40A150 | 3E6 | 40A160 | `Board::LoadBackgroundImages` |
| 40A540 | 548 | 40A550 | `Board::PickBackground` |
| 40AB00 | 98 | 40AB10 | `Board::InitZombieWavesForLevel` |
| 40ABA0 | F7 | 40ABB0 | `Board::InitZombieWaves` |
| 40ACA0 | A1 | 40ACB0 | `Board::FreezeEffectsForCutscene` |
| 40AD50 | 10F | 40AD60 | `Board::InitSurvivalStage` |
| 40AE60 | 85 | 40AE70 | `Board::GetShovelButtonRect` |
| 40AEF0 | 8F | 40AF00 | `Board::GetZenButtonRect` |
| 40AF80 | A2C | 40AF90 | `Board::InitLevel` |
| 40B9B0 | 2AA | 40B9C0 | `Board::PlaceRake` |
| 40BC60 | BE | 40BC70 | `Board::InitLawnMowers` |
| 40BD20 | C8 | 40BD30 | `Board::ChooseSeedsOnCurrentLevel` |
| 40BDF0 | 10F | 40BE00 | `Board::StartLevel` |
| 40BF00 | 48 | 40BF10 | `Board::GetBottomLawnMower` |
| 40BF50 | 351 | 40BF60 | `Board::UpdateLevelEndSequence` |
| 40C2B0 | 11A | 40C2C0 | `Board::CompleteEndLevelSequenceForSaving` |
| 40C3D0 | 624 | 40C3E0 | `Board::FadeOutLevel` |
| 40CA00 | 38 | 40CA10 | `Board::DisplayAdviceAgain` |
| 40CA40 | 51 | 40CA50 | `Board::ClearAdviceImmediately` |
| 40CAA0 | 57 | 40CAB0 | `Board::ClearAdvice` |
| 40CB00 | 1CD | 40CB10 | `Board::AddCoin` |
| 40CCD0 | 28 | 40CCE0 | `Board::IsPlantInCursor` |
| 40CD00 | 64 | 40CD10 | `Board::GetSeedTypeInCursor` |
| 40CD70 | 76 | 40CD80 | `Board::RefreshSeedPacketFromCursor` |
| 40CDF0 | 1A | 40CE00 | `Board::IsPoolSquare` |
| 40CE10 | 35 | 40CE20 | `Board::NewPlant` |
| 40CE50 | 2B6 | 40CE60 | `Board::DoPlantingEffects` |
| 40D110 | 80 | 40D120 | `Board::AddPlant` |
| 40D190 | 7C | 40D1A0 | `Board::GetPumpkinAt` |
| 40D210 | 7C | 40D220 | `Board::GetFlowerPotAt` |
| 40D290 | FF | 40D2A0 | `Board::GetPlantsOnLawn` |
| 40D390 | 42 | 40D3A0 | `Board::CountSunFlowers` |
| 40D3E0 | 35 | 40D3F0 | `Board::CountPlantByType` |
| 40D420 | BD | 40D430 | `Board::CountEmptyPotsOrLilies` |
| 40D4E0 | 60 | 40D4F0 | `Board::IsValidCobCannonSpotHelper` |
| 40D540 | 6C | 40D550 | `Board::IsValidCobCannonSpot` |
| 40D5B0 | 56 | 40D5C0 | `Board::HasValidCobCannonSpot` |
| 40D610 | 36 | 40D620 | `Board::AddProjectile` |
| 40D650 | 82 | 40D660 | `Board::CanZombieSpawnOnLevel` |
| 40D6E0 | 7B | 40D6F0 | `Board::GetIntroducedZombieType` |
| 40D760 | 12A | 40D770 | `Board::PickGraveRisingZombieType` |
| 40D890 | 278 | 40D8A0 | `Board::PickZombieType` |
| 40DB10 | 127 | 40DB20 | `Board::RowCanHaveZombieType` |
| 40DC40 | 13D | 40DC50 | `Board::PickRowForNewZombie` |
| 40DD80 | 26 | 40DD90 | `Board::CanAddBobSled` |
| 40DDB0 | D3 | 40DDC0 | `Board::AddZombieInRow` |
| 40DE90 | 56 | 40DEA0 | `Board::RemoveAllZombies` |
| 40DEF0 | 6F | 40DF00 | `Board::RemoveZombiesForRepick` |
| 40DF60 | 41 | 40DF70 | `Board::RemoveCutsceneZombies` |
| 40DFB0 | 54 | 40DFC0 | `Board::IsIceAt` |
| 40E010 | 500 | 40E020 | `Board::CanPlantAt` |
| 40E510 | 238 | 40E520 | `Board::UpdateCursor` |
| 40E750 | 18 | 40E760 | `Board::MouseMove` |
| 40E770 | FE | 40E780 | `Board::ZombieHitTest` |
| 40E870 | BA | 40E880 | `Board::IsPlantInGoldWateringCanRange` |
| 40E930 | 167 | 40E940 | `Board::HighlightPlantsForMouse` |
| 40EAA0 | 447 | 40EAB0 | `Board::UpdateMousePosition` |
| 40EEF0 | D68 | 40EF00 | `Board::UpdateToolTip` |
| 40FC60 | BD | 40FC70 | `Board::MouseDownCobcannonFire` |
| 40FD20 | 123D | 40FD30 | `Board::MouseDownWithPlant` |
| 410F60 | 21 | 410F70 | `Board::ToolHitTest` |
| 410F90 | 74 | 410FA0 | `Board::TutorialArrowShow` |
| 411010 | 3B | 411020 | `Board::TutorialArrowRemove` |
| 411050 | 217 | 411060 | `Board::MouseDownWithTool` |
| 411270 | 1E2 | 411280 | `Board::SpecialPlantHitTest` |
| 411460 | 2B9 | 411470 | `Board::MouseHitTestPlant` |
| 411720 | 4DC | 411730 | `Board::MouseHitTest` |
| 411C00 | 301 | 411C10 | `Board::PickUpTool` |
| 411F10 | 40E | 411F20 | `Board::MouseDown` |
| 412320 | 157 | 412330 | `Board::ClearCursor` |
| 412480 | AE | 412490 | `Board::CanInteractWithBoardButtons` |
| 412530 | 25F | 412540 | `Board::MouseUp` |
| 412790 | AF | 4127A0 | `Board::Pause` |
| 412840 | 36 | 412850 | `Board::GetGraveStoneCount` |
| 412880 | 5D | 412890 | `Board::PickSpecialGraveStone` |
| 4128E0 | 19E | 4128F0 | `Board::SpawnZombiesFromPool` |
| 412A80 | CA | 412A90 | `Board::SetupBungeeDrop` |
| 412B50 | CD | 412B60 | `Board::BungeeDropZombie` |
| 412C20 | AE | 412C30 | `Board::SpawnZombiesFromSky` |
| 412CD0 | 150 | 412CE0 | `Board::SpawnZombiesFromGraves` |
| 412E20 | AA | 412E30 | `Board::TotalZombiesHealthInWave` |
| 412ED0 | 1EA | 412EE0 | `Board::SpawnZombieWave` |
| 4130C0 | 141 | 4130D0 | `Board::UpdateGameObjects` |
| 413210 | 3C | 413220 | `Board::StopAllZombieSounds` |
| 413250 | B8 | 413260 | `Board::GetSurvivalFlagsCompleted` |
| 413310 | 61 | 413320 | `Board::SurvivalSaveScore` |
| 413380 | 66 | 413390 | `Board::PuzzleSaveStreak` |
| 4133F0 | 4CC | 413400 | `Board::ZombiesWon` |
| 4138C0 | 48 | 4138D0 | `Board::IsFinalScaryPotterStage` |
| 413910 | B5 | 413920 | `Board::IsFinalSurvivalStage` |
| 4139D0 | 2A | 4139E0 | `Board::IsSurvivalStageWithRepick` |
| 413A00 | 21 | 413A10 | `Board::IsLastStandStageWithRepick` |
| 413A30 | 21 | 413A40 | `Board::HasLevelAwardDropped` |
| 413A60 | 184 | 413A70 | `Board::UpdateSunSpawning` |
| 413BF0 | F6 | 413C00 | `Board::NextWaveComing` |
| 413CF0 | 3FE | 413D00 | `Board::UpdateZombieSpawning` |
| 4140F0 | 170 | 414100 | `Board::UpdateIce` |
| 414260 | 266 | 414270 | `Board::UpdateProgressMeter` |
| 4144D0 | 7C5 | 4144E0 | `Board::UpdateTutorial` |
| 414CA0 | C66 | 414CB0 | `Board::SetTutorialState` |
| 415910 | 41C | 415920 | `Board::UpdateGame` |
| 415D30 | 33D | 415D40 | `Board::Update` |
| 416070 | 8D | 416080 | `Board::UpdateLayers` |
| 416100 | 2B | 416110 | `Board::RowCanHaveZombies` |
| 416130 | 142 | 416140 | `Board::DrawIce` |
| 416280 | 3D4 | 416290 | `Board::DrawBackdrop` |
| 416680 | 2A | 416690 | `RenderItemSortFunc` |
| 4166B0 | 1B8 | 4166C0 | `Board::AddBossRenderItem` |
| 416870 | AD6 | 416880 | `Board::DrawGameObjects` |
| 4173B0 | 8B | 4173C0 | `Board::HasProgressMeter` |
| 417440 | B0 | 417450 | `Board::ProgressMeterHasFlags` |
| 4174F0 | 771 | 417500 | `Board::DrawProgressMeter` |
| 417C70 | 70 | 417C80 | `Board::DrawHouseDoorBottom` |
| 417CE0 | A5 | 417CF0 | `Board::DrawHouseDoorTop` |
| 417D90 | 523 | 417DA0 | `Board::DrawLevel` |
| 4182C0 | 22D | 4182D0 | `Board::DrawZenWheelBarrowButton` |
| 4184F0 | 666 | 418500 | `Board::DrawZenButtons` |
| 418B60 | F5 | 418B70 | `Board::DrawShovel` |
| 418C60 | E57 | 418C70 | `Board::DrawDebugText` |
| 419AD0 | 3C2 | 419AE0 | `Board::DrawDebugObjectRects` |
| 419EA0 | AE | 419EB0 | `Board::DrawFadeOut` |
| 419F50 | 13C | 419F60 | `Board::DrawTopRightUI` |
| 41A090 | 1FB | 41A0A0 | `Board::DrawUIBottom` |
| 41A290 | 18C | 41A2A0 | `Board::DrawUICoinBank` |
| 41A420 | 19D | 41A430 | `Board::ClearFogAroundPlant` |
| 41A5C0 | 15D | 41A5D0 | `Board::UpdateFog` |
| 41A720 | 2D0 | 41A730 | `Board::DrawFog` |
| 41A9F0 | 3E | 41AA00 | `Board::IsScaryPotterDaveTalking` |
| 41AA30 | 2A2 | 41AA40 | `Board::DrawUITop` |
| 41ACE0 | 161 | 41ACF0 | `Board::Draw` |
| 41AE50 | 9F | 41AE60 | `Board::SetMustacheMode` |
| 41AEF0 | 5E | 41AF00 | `Board::SetFutureMode` |
| 41AF50 | 6E | 41AF60 | `Board::SetPinataMode` |
| 41AFC0 | F5 | 41AFD0 | `Board::SetDanceMode` |
| 41B0C0 | F5 | 41B0D0 | `Board::SetSuperMowerMode` |
| 41B1C0 | 64D | 41B1D0 | `Board::DoTypingCheck` |
| 41B810 | 129 | 41B820 | `Board::KeyDown` |
| 41B940 | C | 41B950 | `Board::KeyChar` |
| 41B950 | 1F | 41B960 | `Board::AddSunMoney` |
| 41B970 | 6F | 41B980 | `Board::CountSunBeingCollected` |
| 41B9E0 | 6F | 41B9F0 | `Board::CountCoinsBeingCollected` |
| 41BA50 | 45 | 41BA60 | `Board::TakeSunMoney` |
| 41BAA0 | 15 | 41BAB0 | `Board::CanTakeSunMoney` |
| 41BAC0 | 37E | 41BAD0 | `Board::ProcessDeleteQueue` |
| 41BE40 | 82 | 41BE50 | `Board::HasConveyorBeltSeedBank` |
| 41BED0 | 124 | 41BEE0 | `Board::GetNumSeedsInBank` |
| 41C000 | 25 | 41C010 | `Board::StageIsNight` |
| 41C030 | 70 | 41C040 | `Board::StageHasGraveStones` |
| 41C0A0 | 16 | 41C0B0 | `Board::StageHasRoof` |
| 41C0C0 | 16 | 41C0D0 | `Board::StageHasPool` |
| 41C0E0 | 72 | 41C0F0 | `Board::StageHasZombieWalkInFromRight` |
| 41C160 | 41 | 41C170 | `Board::StageHasFog` |
| 41C1B0 | 46 | 41C1C0 | `Board::LeftFogColumn` |
| 41C200 | 79 | 41C210 | `Board::GetSeedPacketPositionX` |
| 41C280 | 35 | 41C290 | `Board::GetSeedBankExtraWidth` |
| 41C2C0 | 45 | 41C2D0 | `Board::PlantingPixelToGridX` |
| 41C310 | 191 | 41C320 | `Board::PlantingPixelToGridY` |
| 41C4B0 | 66 | 41C4C0 | `Board::PixelToGridX` |
| 41C520 | 1F | 41C530 | `Board::PixelToGridXKeepOnBoard` |
| 41C540 | F8 | 41C550 | `Board::PixelToGridY` |
| 41C640 | 2C | 41C650 | `Board::PixelToGridYKeepOnBoard` |
| 41C670 | 3F | 41C680 | `Board::GridToPixelX` |
| 41C6B0 | 79 | 41C6C0 | `Board::GetPosYBasedOnRow` |
| 41C730 | AF | 41C740 | `Board::GridToPixelY` |
| 41C7E0 | 2F | 41C7F0 | `Board::ZombieTryToGet` |
| 41C810 | 2F | 41C820 | `GetRectOverlap` |
| 41C840 | 93 | 41C850 | `GetCircleRectOverlap` |
| 41C8E0 | 5A | 41C8F0 | `Board::IterateZombies` |
| 41C940 | 5A | 41C950 | `Board::IteratePlants` |
| 41C9A0 | 57 | 41C9B0 | `Board::IterateProjectiles` |
| 41CA00 | 57 | 41CA10 | `Board::IterateCoins` |
| 41CA60 | 54 | 41CA70 | `Board::IterateLawnMowers` |
| 41CAC0 | 57 | 41CAD0 | `Board::IterateGridItems` |
| 41CB20 | 52 | 41CB30 | `Board::IterateParticles` |
| 41CB80 | 5A | 41CB90 | `Board::IterateReanimations` |
| 41CBE0 | 65 | 41CBF0 | `Board::KillAllPlantsInRadius` |
| 41CC50 | 105 | 41CC60 | `Board::SeedNotRecommendedForLevel` |
| 41CD60 | 35 | 41CD70 | `Board::CountCoinByType` |
| 41CDA0 | 509 | 41CDB0 | `Board::DropLootPiece` |
| 41D2B0 | 53 | 41D2C0 | `Board::CanDropLoot` |
| 41D310 | 69 | 41D320 | `Board::BungeeIsTargetingCell` |
| 41D380 | 3C | 41D390 | `Board::GetBossZombie` |
| 41D3C0 | 79 | 41D3D0 | `Board::FindUmbrellaPlant` |
| 41D440 | 1D3 | 41D450 | `Board::DoFwoosh` |
| 41D620 | 100 | 41D630 | `Board::UpdateFwoosh` |
| 41D720 | 91 | 41D730 | `Board::UpdateGridItems` |
| 41D7C0 | C5 | 41D7D0 | `Board::PlantingRequirementsMet` |
| 41D890 | 16C | 41D8A0 | `Board::KillAllZombiesInRadius` |
| 41DA00 | 35 | 41DA10 | `Board::GetNumWavesPerSurvivalStage` |
| 41DA40 | 40 | 41DA50 | `Board::RemoveParticleByType` |
| 41DA80 | 49 | 41DA90 | `Board::PlantUsesAcceleratedPricing` |
| 41DAD0 | 58 | 41DAE0 | `Board::GetCurrentPlantCost` |
| 41DB30 | FD | 41DB40 | `Board::CanUseGameObject` |
| 41DC30 | 2A | 41DC40 | `Sexy::TRect<int>::Contains` |
| 41DC60 | FB | 41DC70 | `std::string::append` |
| 41DD60 | 2E | 41DD70 | `DataArray<Zombie>::~DataArray<Zombie>` |
| 41DD90 | 74 | 41DDA0 | `DataArray<Zombie>::DataArrayAlloc` |
| 41DE10 | 28 | 41DE20 | `DataArray<Zombie>::DataArrayTryToGet` |
| 41DE40 | 2C | 41DE50 | `DataArray<Plant>::~DataArray<Plant>` |
| 41DE70 | 76 | 41DE80 | `DataArray<Plant>::DataArrayAlloc` |
| 41DEF0 | 28 | 41DF00 | `DataArray<Plant>::DataArrayTryToGet` |
| 41DF20 | 2E | 41DF30 | `DataArray<Projectile>::~DataArray<Projectile>` |
| 41DF50 | A2 | 41DF60 | `DataArray<Projectile>::DataArrayAlloc` |
| 41E000 | 2E | 41E010 | `DataArray<Coin>::~DataArray<Coin>` |
| 41E030 | A2 | 41E040 | `DataArray<Coin>::DataArrayAlloc` |
| 41E0E0 | 2C | 41E0F0 | `DataArray<LawnMower>::~DataArray<LawnMower>` |
| 41E110 | 61 | 41E120 | `DataArray<LawnMower>::DataArrayAlloc` |
| 41E180 | 2C | 41E190 | `DataArray<GridItem>::~DataArray<GridItem>` |
| 41E1B0 | 74 | 41E1C0 | `DataArray<GridItem>::DataArrayAlloc` |
| 41E230 | 42 | 41E240 | `DataArray<Reanimation>::IterateNext` |
| 41E280 | A5 | 41E290 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |
| 41E330 | 93 | 41E340 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |
| 41E3D0 | ED | 41E3E0 | `std::string::append` |
| 41E4C0 | B7 | 41E4D0 | `DataArray<Zombie>::DataArrayFreeAll` |
| 41E580 | 70 | 41E590 | `DataArray<Plant>::DataArrayFreeAll` |
| 41E5F0 | AB | 41E600 | `DataArray<Projectile>::DataArrayFreeAll` |
| 41E6A0 | AB | 41E6B0 | `DataArray<Coin>::DataArrayFreeAll` |
| 41E750 | 65 | 41E760 | `DataArray<LawnMower>::DataArrayFreeAll` |
| 41E7C0 | 70 | 41E7D0 | `DataArray<GridItem>::DataArrayFreeAll` |
| 41E830 | 140 | 41E840 | `std::_Sort<RenderItem*, int, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41E970 | 2B6 | 41E980 | `std::_Unguarded_partition<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EC30 | 8E | 41EC40 | `std::_Insertion_sort<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41ECC0 | AF | 41ECD0 | `std::_Median<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41ED70 | 65 | 41ED80 | `std::_Make_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EDE0 | 8C | 41EDF0 | `std::_Sort_heap<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EE70 | 8E | 41EE80 | `std::_Med3<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EF00 | A9 | 41EF10 | `std::_Adjust_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EFB0 | 81 | 41EFC0 | `std::_Push_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41F040 | 109 | 41F050 | `std::_Rotate<RenderItem*, int, RenderItem>` |
| 41F150 | 25 | 41F160 | `std::string::string` |
| 41F180 | 1D | 41F190 | `sin` |
| 41F1A0 | 165 | 41F1B0 | `Challenge::Challenge` |
| 41F310 | 5C | 41F320 | `Challenge::LoadBeghouledBoardState` |
| 41F370 | 35C | 41F380 | `Challenge::InitLevel` |
| 41F6D0 | A65 | 41F6E0 | `Challenge::StartLevel` |
| 420140 | 36 | 420150 | `Challenge::BeghouledTwistValidMove` |
| 420180 | 8A | 420190 | `Challenge::BeghouledTwistMoveCausesMatch` |
| 420210 | 5E | 420220 | `Challenge::BeghouledTwistSquareFromMouse` |
| 420270 | 3E1 | 420280 | `Challenge::BeghouledTwistMouseDown` |
| 420660 | 6A | 420670 | `Challenge::BeghouledStartFalling` |
| 4206D0 | 75 | 4206E0 | `Challenge::BeghouledIsValidMove` |
| 420750 | 2EA | 420760 | `Challenge::BeghouledDragUpdate` |
| 420A40 | 107 | 420A50 | `Challenge::BeghouledRemoveHorizontalMatch` |
| 420B50 | F8 | 420B60 | `Challenge::BeghouledRemoveVerticalMatch` |
| 420C50 | EF | 420C60 | `Challenge::BeghouledFallIntoSquare` |
| 420D40 | 52 | 420D50 | `Challenge::BeghouledMakePlantsFall` |
| 420DA0 | 5D | 420DB0 | `Challenge::BeghouledUpdateCraters` |
| 420E00 | DC | 420E10 | `Challenge::BeghouledClearCrater` |
| 420EE0 | 53C | 420EF0 | `Challenge::BeghouledScore` |
| 421420 | 83 | 421430 | `Challenge::BeghouledRemoveMatches` |
| 4214B0 | 60 | 4214C0 | `Challenge::BeghouledHorizontalMatchLength` |
| 421510 | 6B | 421520 | `Challenge::BeghouledVerticalMatchLength` |
| 421580 | 4A | 421590 | `Challenge::BeghouledBoardHasMatch` |
| 4215D0 | DD | 4215E0 | `Challenge::BeghouledPickSeed` |
| 4216D0 | 64 | 4216E0 | `Challenge::BeghouledFillHoles` |
| 421740 | BA | 421750 | `Challenge::BeghouledCreatePlants` |
| 421800 | 75 | 421810 | `Challenge::BeghouledPopulateBoard` |
| 421880 | 81 | 421890 | `Challenge::BeghouledCheckForPossibleMoves` |
| 421910 | 8D | 421920 | `Challenge::MouseMove` |
| 4219A0 | 159 | 4219B0 | `Challenge::UpdateToolTip` |
| 421B00 | 2F2 | 421B10 | `Challenge::MouseDownWhackAZombie` |
| 421E00 | F8 | 421E10 | `Challenge::AdvanceCrazyDaveDialog` |
| 421F00 | 29F | 421F10 | `Challenge::MouseDown` |
| 4221A0 | 29 | 4221B0 | `Challenge::ShotMachineGetHandleRect` |
| 4221D0 | AA | 4221E0 | `Challenge::MouseUp` |
| 422280 | 5F | 422290 | `Challenge::ClearCursor` |
| 4222E0 | 186 | 4222F0 | `Challenge::UpdateBeghouledPlant` |
| 422470 | 8F | 422480 | `Challenge::BeghouledFlashPlant` |
| 422500 | 258 | 422510 | `Challenge::BeghouledTwistFlashMatch` |
| 422760 | 169 | 422770 | `Challenge::BeghouledFlashFromBoardState` |
| 4228D0 | 4D | 4228E0 | `Challenge::BeghouledCancelMatchFlashing` |
| 422920 | BE | 422930 | `Challenge::BeghouledFlashAMatch` |
| 4229E0 | 2DA | 4229F0 | `Challenge::UpdateBeghouled` |
| 422CC0 | 7C1 | 422CD0 | `Challenge::UpdateConveyorBelt` |
| 423490 | 1C7 | 4234A0 | `Challenge::UpdateRainingSeeds` |
| 423660 | 188 | 423670 | `Challenge::UpdateStormyNight` |
| 4237F0 | CB1 | 423800 | `Challenge::UpdateSlotMachine` |
| 4244B0 | C5 | 4244C0 | `Challenge::BeghouledCheckStuckState` |
| 424580 | 11F | 424590 | `Challenge::ZombieAtePlant` |
| 4246A0 | 33D | 4246B0 | `Challenge::Update` |
| 4249E0 | 47 | 4249F0 | `Challenge::GetArtChallengeSeed` |
| 424A30 | 245 | 424A40 | `Challenge::SpawnLevelAward` |
| 424C80 | 14C | 424C90 | `Challenge::CheckForCompleteArtChallenge` |
| 424DD0 | 1C9 | 424DE0 | `Challenge::DrawArtChallenge` |
| 424FA0 | 22E | 424FB0 | `Challenge::DrawBeghouled` |
| 4251D0 | 117 | 4251E0 | `Challenge::DrawSlotMachine` |
| 4252F0 | 15A | 425300 | `Challenge::DrawBackdrop` |
| 425450 | EC | 425460 | `Challenge::PlantAdded` |
| 425540 | 13A | 425550 | `Challenge::CanPlantAt` |
| 425680 | 1B0 | 425690 | `Challenge::InitZombieWavesSurvival` |
| 425830 | 553 | 425840 | `Challenge::InitZombieWaves` |
| 425D90 | 250 | 425DA0 | `Challenge::WhackAZombiePlaceGraves` |
| 425FE0 | 58F | 425FF0 | `Challenge::WhackAZombieSpawning` |
| 426570 | 9A | 426580 | `Challenge::UpdateZombieSpawning` |
| 426610 | 96 | 426620 | `Challenge::GraveDangerSpawnGraveAt` |
| 4266B0 | 184 | 4266C0 | `Challenge::GraveDangerSpawnRandomGrave` |
| 426840 | 1C9 | 426850 | `Challenge::SpawnZombieWave` |
| 426A10 | F5 | 426A20 | `Challenge::DrawStormFlash` |
| 426B10 | 67 | 426B20 | `Challenge::DrawWeather` |
| 426B80 | 2FF | 426B90 | `Challenge::DrawRain` |
| 426E80 | D0 | 426E90 | `Challenge::DrawStormNight` |
| 426F50 | 57 | 426F60 | `Challenge::PlayBossEnter` |
| 426FB0 | DE | 426FC0 | `Challenge::PortalStart` |
| 427090 | 311 | 4270A0 | `Challenge::UpdatePortal` |
| 4273B0 | 45 | 4273C0 | `Challenge::GetOtherPortal` |
| 427400 | 58 | 427410 | `Challenge::GetPortalAt` |
| 427460 | 16D | 427470 | `Challenge::MoveAPortal` |
| 4275D0 | 213 | 4275E0 | `Challenge::UpdatePortalCombat` |
| 4277F0 | 6A | 427800 | `Challenge::PortalCombatRowSpawnWeight` |
| 427860 | 6A | 427870 | `Challenge::GetPortalToLeft` |
| 4278D0 | 8C | 4278E0 | `Challenge::GetPortalDistanceToMower` |
| 427960 | 6A | 427970 | `Challenge::GetPortalToRight` |
| 4279D0 | 7A | 4279E0 | `Challenge::CanTargetZombieWithPortals` |
| 427A50 | 204 | 427A60 | `Challenge::BeghouledPacketClicked` |
| 427C60 | 8A | 427C70 | `Challenge::BeghouledShuffle` |
| 427CF0 | 26 | 427D00 | `Challenge::BeghouledCanClearCrater` |
| 427D20 | 91 | 427D30 | `Challenge::ZombiquariumSpawnSnorkle` |
| 427DC0 | 18B | 427DD0 | `Challenge::ZombiquariumPacketClicked` |
| 427F50 | A1 | 427F60 | `Challenge::ZombiquariumDropBrain` |
| 428000 | 8A | 428010 | `Challenge::ZombiquariumMouseDown` |
| 428090 | 46E | 4280A0 | `Challenge::ZombiquariumUpdate` |
| 428500 | 2B | 428510 | `Challenge::ShovelAddWallnuts` |
| 428530 | D6 | 428540 | `Challenge::ScaryPotterPlacePot` |
| 428610 | CB | 428620 | `Challenge::ScaryPotterChangePotType` |
| 4286E0 | E0B | 4286F0 | `Challenge::ScaryPotterPopulate` |
| 4294F0 | 195 | 429500 | `Challenge::ScaryPotterStart` |
| 429690 | 4F | 4296A0 | `Challenge::ScaryPotterIsCompleted` |
| 4296E0 | 6A | 4296F0 | `Challenge::ScaryPotterUpdate` |
| 429750 | 171 | 429760 | `Challenge::ScaryPotterMalletPot` |
| 4298D0 | 43 | 4298E0 | `Challenge::ScaryPotterCountPots` |
| 429920 | 46 | 429930 | `Challenge::PuzzleIsAwardStage` |
| 429970 | 13D | 429980 | `Challenge::PuzzlePhaseComplete` |
| 429AB0 | 2E4 | 429AC0 | `Challenge::ScaryPotterOpenPot` |
| 429DA0 | 9A | 429DB0 | `Challenge::ScaryPotterJackExplode` |
| 429E40 | 1EE | 429E50 | `Challenge::PuzzleNextStageClear` |
| 42A030 | A2 | 42A040 | `Challenge::IZombieSeedTypeToZombieType` |
| 42A0E0 | 11D | 42A0F0 | `Challenge::IZombiePlaceZombie` |
| 42A200 | 31F | 42A210 | `Challenge::IZombieMouseDownWithZombie` |
| 42A520 | 12E | 42A530 | `Challenge::IZombieSetupPlant` |
| 42A650 | 52 | 42A660 | `Challenge::IZombiePlacePlantInSquare` |
| 42A6B0 | 1CC | 42A6C0 | `Challenge::IZombiePlacePlants` |
| 42A880 | 9FD | 42A890 | `Challenge::IZombieInitLevel` |
| 42B280 | A3 | 42B290 | `Challenge::IZombieStart` |
| 42B330 | 1EE | 42B340 | `Challenge::IZombieUpdate` |
| 42B520 | 51 | 42B530 | `Challenge::IsZombieSeedType` |
| 42B580 | 100 | 42B590 | `Challenge::IZombieSetPlantFilterEffect` |
| 42B680 | 17A | 42B690 | `Challenge::IZombieDrawPlant` |
| 42B800 | 93 | 42B810 | `Challenge::IZombieGetBrainTarget` |
| 42B8A0 | B8 | 42B8B0 | `Challenge::IZombieScoreBrain` |
| 42B960 | 5B | 42B970 | `Challenge::IZombieEatBrain` |
| 42B9C0 | 54 | 42B9D0 | `Challenge::IZombiePlantDropRemainingSun` |
| 42BA20 | 8B | 42BA30 | `Challenge::IZombieSquishBrain` |
| 42BAB0 | 50 | 42BAC0 | `Challenge::SquirrelCountUncaught` |
| 42BB00 | 19F | 42BB10 | `Challenge::SquirrelStart` |
| 42BCA0 | 15C | 42BCB0 | `Challenge::SquirrelChew` |
| 42BE00 | 389 | 42BE10 | `Challenge::SquirrelFound` |
| 42C1A0 | 10B | 42C1B0 | `Challenge::SquirrelUpdateOne` |
| 42C2B0 | 7D | 42C2C0 | `Challenge::SquirrelUpdate` |
| 42C330 | 27F | 42C340 | `Challenge::UpdateRain` |
| 42C5B0 | 12B | 42C5C0 | `Challenge::LastStandUpate` |
| 42C6E0 | 2B8 | 42C6F0 | `Challenge::LastStandCompletedStage` |
| 42C9A0 | 80 | 42C9B0 | `Challenge::WhackAZombieUpdate` |
| 42CA20 | 4AE | 42CA30 | `Challenge::TreeOfWisdomDraw` |
| 42CED0 | 30B | 42CEE0 | `Challenge::TreeOfWisdomInit` |
| 42D1E0 | 166 | 42D1F0 | `Challenge::TreeOfWisdomGrow` |
| 42D350 | 116 | 42D360 | `Challenge::TreeOfWisdomFertilize` |
| 42D470 | A6 | 42D480 | `Challenge::TreeOfWisdomBabble` |
| 42D520 | 82 | 42D530 | `Challenge::TreeOfWisdomGiveWisdom` |
| 42D5B0 | BB | 42D5C0 | `Challenge::TreeOfWisdomSayRepeat` |
| 42D670 | 160 | 42D680 | `Challenge::TreeOfWisdomUpdate` |
| 42D7D0 | 48 | 42D7E0 | `Challenge::TreeOfWisdomLeave` |
| 42D820 | 8D | 42D830 | `Challenge::TreeOfWisdomNextGarden` |
| 42D8B0 | DE | 42D8C0 | `Challenge::TreeOfWisdomOpenStore` |
| 42D990 | 40 | 42D9A0 | `Challenge::TreeOfWisdomTool` |
| 42D9D0 | A2 | 42D9E0 | `Challenge::TreeOfWisdomHitTest` |
| 42DA80 | 48 | 42DA90 | `Challenge::TreeOfWisdomCanFeed` |
| 42DAD0 | 793 | 42DAE0 | `ChallengeScreen::ChallengeScreen` |
| 42E270 | 1E | 42E280 | `` ChallengeScreen::`scalar deleting destructor' `` |
| 42E290 | 11C | 42E2A0 | `ChallengeScreen::~ChallengeScreen` |
| 42E3B0 | 71 | 42E3C0 | `ChallengeScreen::SetUnlockChallengeIndex` |
| 42E430 | 299 | 42E440 | `ChallengeScreen::MoreTrophiesNeeded` |
| 42E6D0 | 24 | 42E6E0 | `ChallengeScreen::ShowPageButtons` |
| 42E700 | 186 | 42E710 | `ChallengeScreen::UpdateButtons` |
| 42E890 | 7A | 42E8A0 | `ChallengeScreen::AccomplishmentsNeeded` |
| 42E910 | 83D | 42E920 | `ChallengeScreen::DrawButton` |
| 42F150 | 3AD | 42F160 | `ChallengeScreen::Draw` |
| 42F500 | 122 | 42F510 | `ChallengeScreen::Update` |
| 42F630 | 6A | 42F640 | `ChallengeScreen::AddedToManager` |
| 42F6A0 | 6A | 42F6B0 | `ChallengeScreen::RemovedFromManager` |
| 42F710 | 1A | 42F720 | `ChallengeScreen::ButtonPress` |
| 42F730 | A0 | 42F740 | `ChallengeScreen::ButtonDepress` |
| 42F7D0 | 36B | 42F7E0 | `ChallengeScreen::UpdateToolTip` |
| 42FB40 | 27 | 42FB60 | `std::string::substr` |
| 42FB70 | 21 | 42FB90 | `std::vector<Sexy::Color>::operator[]` |
| 42FBA0 | 3 | 4566F0 | `Sexy::EditListener::EditWidgetText` |
| 42FBB0 | 5 | 42FBC0 | `Sexy::EditListener::AllowKey` |
| 42FBC0 | 38A | 42FBD0 | `CheatDialog::ApplyCheat` |
| 42FF50 | 9E6 | 42FF60 | `Coin::CoinInitialize` |
| 430960 | 18 | 430970 | `Coin::IsMoney` |
| 430980 | 18 | 430990 | `Coin::IsSun` |
| 4309A0 | 18 | 4309B0 | `Coin::IsPresentWithAdvice` |
| 4309C0 | E5 | 4309D0 | `Coin::ScoreCoin` |
| 430AB0 | 37D | 430AC0 | `Coin::UpdateFall` |
| 430E30 | 6BA | 430E40 | `Coin::UpdateCollected` |
| 4314F0 | 1E4 | 431500 | `Coin::Update` |
| 4316E0 | D8 | 4316F0 | `Coin::GetColor` |
| 4317C0 | 36 | 4317D0 | `Coin::GetFinalSeedPacketType` |
| 431800 | 71A | 431810 | `Coin::Draw` |
| 431F20 | C5 | 431F30 | `Coin::FanOutCoins` |
| 431FF0 | 51 | 432000 | `Coin::TryAutoCollectAfterLevelAward` |
| 432050 | 939 | 432060 | `Coin::Collect` |
| 432990 | 2A | 4329A0 | `Coin::GetSunValue` |
| 4329C0 | 22 | 4329D0 | `Coin::GetCoinValue` |
| 4329F0 | 84 | 432A00 | `Coin::PlayLaunchSound` |
| 432A80 | 63 | 432A90 | `Coin::PlayGroundSound` |
| 432AF0 | FB | 432B00 | `Coin::PlayCollectSound` |
| 432BF0 | 1CF | 432C00 | `Coin::MouseDown` |
| 432DC0 | 4A | 432DD0 | `Coin::Die` |
| 432E10 | 15E | 432E20 | `Coin::MouseHitTest` |
| 432F70 | 54 | 432F80 | `Coin::IsLevelAward` |
| 432FD0 | 61 | 432FE0 | `Coin::CoinGetsBouncyArrow` |
| 433040 | 74 | 433050 | `Coin::GetDisappearTime` |
| 4330C0 | 2FC | 4330D0 | `ContinueDialog::ContinueDialog` |
| 4333C0 | 1E | 4333D0 | `` ContinueDialog::`scalar deleting destructor' `` |
| 4333E0 | 78 | 4333F0 | `ContinueDialog::~ContinueDialog` |
| 433460 | 9B | 433480 | `ContinueDialog::Resize` |
| 433500 | 69 | 433520 | `ContinueDialog::AddedToManager` |
| 433570 | 31 | 433590 | `ContinueDialog::RemovedFromManager` |
| 4335B0 | E5 | 4335D0 | `ContinueDialog::RestartLoopingSounds` |
| 4336A0 | 3A9 | 4336C0 | `ContinueDialog::ButtonDepress` |
| 433A50 | 3B0 | 433A70 | `CreditScreen::CreditScreen` |
| 433E00 | 1E | 433E20 | `` CreditScreen::`scalar deleting destructor' `` |
| 433E20 | 9E | 433E40 | `CreditScreen::~CreditScreen` |
| 433EC0 | 41 | 433EE0 | `CreditScreen::AddedToManager` |
| 433F10 | 41 | 433F30 | `CreditScreen::RemovedFromManager` |
| 433F60 | CE5 | 433F80 | `CreditScreen::PreLoadCredits` |
| 434C50 | E7 | 434C70 | `CreditScreen::GetTiming` |
| 434D40 | 1B1 | 434D60 | `CreditScreen::PlayReanim` |
| 434F00 | 2B6 | 434F20 | `DrawDisco` |
| 4351C0 | 2F8 | 4351E0 | `CreditScreen::DrawFogEffect` |
| 4354C0 | 6A | 4354E0 | `CreditScreen::DrawOverlay` |
| 435530 | 532 | 435550 | `CreditScreen::DrawFinalCredits` |
| 435A70 | CA | 435A90 | `DrawReanimToPreload` |
| 435B40 | DDE | 435B60 | `CreditScreen::Draw` |
| 436920 | E4 | 436940 | `CreditScreen::UpdateBlink` |
| 436A10 | 1A4 | 436A30 | `CreditScreen::Update` |
| 436BC0 | 1335 | 436BE0 | `CreditScreen::UpdateMovie` |
| 437F00 | 94 | 437F20 | `CreditScreen::TurnOffTongues` |
| 437FA0 | 43 | 437FC0 | `TodsHackyUnprotectedPerfTimer::SetStartTime` |
| 437FF0 | 419 | 438010 | `CreditScreen::JumpToFrame` |
| 438410 | FB | 438430 | `CreditScreen::PauseCredits` |
| 438510 | 28 | 438530 | `CreditScreen::KeyDown` |
| 438540 | 3 | 42FB50 | `ChallengeScreen::KeyChar` |
| 438550 | 3D | 438560 | `CreditScreen::ButtonPress` |
| 438590 | 9B | 4385A0 | `CreditScreen::ButtonDepress` |
| 438630 | 133 | 438640 | `CursorObject::CursorObject` |
| 438770 | 98 | 438780 | `CursorObject::Update` |
| 438810 | 52D | 438820 | `CursorObject::Draw` |
| 438D40 | 4C | 438D50 | `CursorPreview::CursorPreview` |
| 438D90 | 10B | 438DA0 | `CursorPreview::Update` |
| 438EA0 | 228 | 438EB0 | `CursorPreview::Draw` |
| 4390D0 | 52 | 4390E0 | `CutScene::CutScene` |
| 439130 | 286 | 439140 | `CutScene::PlaceAZombie` |
| 4393C0 | CF | 4393D0 | `CutScene::CanZombieGoInGridSpot` |
| 439490 | E9 | 4394A0 | `CutScene::FindPlaceForStreetZombies` |
| 439580 | A1 | 439590 | `CutScene::FindAndPlaceZombie` |
| 439630 | AF3 | 439640 | `CutScene::PreloadResources` |
| 43A130 | 54B | 43A140 | `CutScene::PlaceStreetZombies` |
| 43A680 | 79 | 43A690 | `CutScene::PlaceLawnItems` |
| 43A700 | 30 | 43A710 | `CutScene::IsSurvivalRepick` |
| 43A730 | 61 | 43A740 | `CutScene::IsNonScrollingCutscene` |
| 43A7A0 | 61 | 43A7B0 | `CutScene::IsScrolledLeftAtStart` |
| 43A810 | 62 | 43A820 | `CutScene::CanGetPacketUpgrade` |
| 43A880 | 62 | 43A890 | `CutScene::CanGetSecondPacketUpgrade` |
| 43A8F0 | A95 | 43A900 | `CutScene::StartLevelIntro` |
| 43B390 | 19 | 43B3A0 | `CutScene::IsBeforePreloading` |
| 43B3B0 | 2D6 | 43B3C0 | `CutScene::CancelIntro` |
| 43B690 | 45 | 43B6A0 | `CutScene::AddGraveStoneParticles` |
| 43B6E0 | D2 | 43B6F0 | `CutScene::AddFlowerPots` |
| 43B7C0 | 96E | 43B7D0 | `CutScene::AnimateBoard` |
| 43C130 | 9F | 43C140 | `CutScene::ShowShovel` |
| 43C1D0 | 1E | 43C1E0 | `CutScene::IsInShovelTutorial` |
| 43C1F0 | 1BE | 43C200 | `CutScene::Update` |
| 43C3B0 | 4B | 43C3C0 | `CutScene::StartZombiesWon` |
| 43C400 | 4F9 | 43C410 | `CutScene::UpdateZombiesWon` |
| 43C900 | 38 | 43C910 | `CutScene::ZombieWonClick` |
| 43C940 | 4A2 | 43C950 | `CutScene::AdvanceCrazyDaveDialog` |
| 43CDF0 | 47A | 43CE00 | `CutScene::MouseDown` |
| 43D270 | 5AC | 43D280 | `CutScene::KeyDown` |
| 43D820 | 10D | 43D830 | `CutScene::ParseDelayTimeFromMessage` |
| 43D930 | 10D | 43D940 | `CutScene::ParseTalkTimeFromMessage` |
| 43DA40 | 14E | 43DA50 | `CutScene::ClearUpsellBoard` |
| 43DB90 | CE8 | 43DBA0 | `CutScene::LoadIntroBoard` |
| 43E880 | A75 | 43E890 | `CutScene::LoadUpsellBoardPool` |
| 43F300 | A01 | 43F310 | `CutScene::LoadUpsellBoardFog` |
| 43FD10 | 6E | 43FD20 | `CutScene::LoadUpsellChallengeScreen` |
| 43FD80 | F82 | 43FD90 | `CutScene::LoadUpsellBoardRoof` |
| 440D10 | 5F9 | 440D20 | `CutScene::UpdateUpsell` |
| 441310 | 160 | 441320 | `CutScene::DrawUpsell` |
| 441470 | 110 | 441480 | `CutScene::UpdateIntro` |
| 441580 | 3D4 | 441590 | `CutScene::DrawIntro` |
| 441960 | 25 | 441970 | `std::string::find` |
| 441990 | B9 | 4419A0 | `std::string::find` |
| 441A50 | 8E | 441A60 | `std::char_traits<char>::compare` |
| 441AE0 | 1E | 441AF0 | `` DataReaderException::`scalar deleting destructor' `` |
| 441B00 | 5 | 441B10 | `DataReaderException::~DataReaderException` |
| 441B10 | 53 | 441B20 | `` DataReader::`scalar deleting destructor' `` |
| 441B70 | 3F | 441B80 | `DataReader::~DataReader` |
| 441BB0 | A3 | 441BE0 | `DataReader::ReadBytes` |
| 441C60 | 19 | 441BC0 | `DataReaderException::DataReaderException` |
| 441C80 | 58 | 441C90 | `DataReader::ReadString` |
| 441CE0 | 2E | 441CF0 | `std::string::resize` |
| 441D10 | A6 | 441D20 | `std::string::append` |
| 441DC0 | 58 | 441DD0 | `std::string::_Chassign` |
| 441E20 | 9D | 441E70 | `DataSync::DataSync` |
| 441EC0 | 1E | 441E30 | `` DataSync::`scalar deleting destructor' `` |
| 441EE0 | 8 | 441E50 | `std::map<void*, int, std::less<void*>>::~map<void*, int, std::less<void*>>` |
| 441EF0 | 8 | 441E60 | `std::map<int, void*>::~map<int, void*>` |
| 441F00 | 9D | 441F10 | `DataSync::DataSync` |
| 441FA0 | 6E | 441FB0 | `DataSync::~DataSync` |
| 442010 | E1 | 442020 | `DataSync::ResetPointerTable` |
| 442100 | 77 | 442110 | `std::map<void*, int, std::less<void*>>::operator[]` |
| 442180 | 77 | 442270 | `std::map<int, void*>::operator[]` |
| 442200 | 1C0 | 4422F0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::insert` |
| 4423C0 | 38 | 4426A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Tidy` |
| 442400 | 1C0 | 4426E0 | `std::_Tree<std::_Tmap_traits<int, void*>>::insert` |
| 4425C0 | 38 | 4428E0 | `std::_Tree<std::_Tmap_traits<int, void*>>::_Tidy` |
| 442600 | 5D | 442920 | `std::vector<void**>::erase` |
| 442660 | DC | 442190 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::insert` |
| 442740 | C7 | 4429A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::erase` |
| 442810 | 1E1 | 4424B0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Insert` |
| 442A00 | DC | 442A70 | `std::_Tree<std::_Tmap_traits<int, void*>>::insert` |
| 442AE0 | C7 | 442B50 | `std::_Tree<std::_Tmap_traits<int, void*>>::erase` |
| 442BB0 | 1E1 | 442C20 | `std::_Tree<std::_Tmap_traits<int, void*>>::_Insert` |
| 442DA0 | 19 | 442980 | `std::length_error::length_error` |
| 442DC0 | 2BA | 442E10 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::erase` |
| 443080 | 38 | 443430 | `std::_Tree<std::_Tmap_traits<int, int>>::_Buynode` |
| 4430C0 | 2BA | 4430D0 | `std::_Tree<std::_Tmap_traits<int, void*>>::erase` |
| 443380 | 4C | 443390 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Lrotate` |
| 4433D0 | 50 | 4433E0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Rrotate` |
| 443420 | 1C | 4434F0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Max` |
| 443440 | 77 | 443470 | `std::_Tree<std::_Tmap_traits<int, int>>::const_iterator::_Dec` |
| 4434C0 | E | 4435A0 | `std::logic_error::what` |
| 4434D0 | 19 | 4435B0 | `std::out_of_range::out_of_range` |
| 4434F0 | 5F | 4435D0 | `std::logic_error::logic_error` |
| 443550 | 47 | 443550 | `` std::logic_error::`scalar deleting destructor' `` |
| 4435A0 | 65 | 443630 | `std::logic_error::logic_error` |
| 443610 | 32 | 443510 | `std::out_of_range::~out_of_range` |
| 443650 | 4B | 4436A0 | `` DataWriter::`scalar deleting destructor' `` |
| 4436A0 | 37 | 4436F0 | `DataWriter::~DataWriter` |
| 4436E0 | 37 | 443730 | `DataWriter::EnsureCapacity` |
| 443720 | 45 | 443770 | `DataWriter::WriteLong` |
| 443770 | 47 | 4437C0 | `DataWriter::WriteShort` |
| 4437C0 | A4 | 443810 | `DataWriter::WriteString` |
| 443870 | 42 | 4438C0 | `TodAllocator::Grow` |
| 4438C0 | 8 | 443910 | `std::map<std::string, std::string>::~map<std::string, std::string>` |
| 4438D0 | 70 | 443920 | `GetPakPtr` |
| 443940 | 60 | 443990 | `p_fopen` |
| 4439A0 | E4 | 4439F0 | `Sexy::XMLElement::XMLElement` |
| 443A90 | FB | 443AE0 | `Sexy::XMLElement::~XMLElement` |
| 443B90 | 379 | 443BE0 | `DefinitionLoadImage` |
| 443F10 | B4 | 443F60 | `DefinitionLoadFont` |
| 443FD0 | 8C | 444020 | `DefReadFromCacheArray` |
| 444060 | 59 | 4440B0 | `DefReadFromCacheFloatTrack` |
| 4440C0 | 65 | 444110 | `DefReadFromCacheString` |
| 444130 | 97 | 444180 | `DefReadFromCacheImage` |
| 4441D0 | 96 | 444220 | `DefReadFromCacheFont` |
| 444270 | 93 | 4442C0 | `DefMapReadFromCache` |
| 444330 | 47 | 444380 | `DefinitionCalcHashSymbolMap` |
| 444380 | B8 | 4443D0 | `DefinitionCalcHashDefMap` |
| 444440 | 6D | 444490 | `DefinitionCalcHash` |
| 4444B0 | 5A | 444500 | `DefinitionUncompressCompiledBuffer` |
| 444510 | 207 | 444560 | `DefinitionReadCompiledFile` |
| 444720 | 74 | 444770 | `DefinitionGetCompiledFilePathFromXMLFilePath` |
| 4447A0 | E4 | 4447F0 | `DefinitionCompileAndLoad` |
| 444890 | 101 | 4448E0 | `FloatTrackEvaluate` |
| 4449A0 | 58 | 4449F0 | `FloatTrackSetDefault` |
| 444A00 | 35 | 444A50 | `DefinitionFreeArrayField` |
| 444A40 | 66 | 444A90 | `DefinitionFreeMap` |
| 444AB0 | 1D | 444B00 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::~list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>` |
| 444AD0 | 38 | 444B20 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Tidy` |
| 444B10 | 1A | 444B60 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Buynode` |
| 444B30 | C7 | 444B80 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::erase` |
| 444C00 | 2FE | 444C50 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::erase` |
| 444F00 | 37 | 444F50 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Buynode` |
| 444F40 | 1D | 46BB40 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::const_iterator::operator==` |
| 444F60 | 7D | 444F90 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Erase` |
| 444FE0 | 4C | 445010 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Lrotate` |
| 445030 | 1C | 445060 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Max` |
| 445050 | 13 | 445080 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Min` |
| 445070 | 50 | 4450A0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Rrotate` |
| 4450C0 | 61 | 4450F0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::const_iterator::_Inc` |
| 445130 | 9F | 445160 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |
| 4451D0 | 5 | 445200 | `TodList<DefMap*>::~TodList<DefMap*>` |
| 4451E0 | 4B | 445290 | `std::_Allocate<std::_List_nod<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Node>` |
| 445230 | 152 | 445330 | `EffectSystem::EffectSystemInitialize` |
| 445390 | 10A | 445490 | `EffectSystem::EffectSystemDispose` |
| 4454A0 | 37 | 4455A0 | `` TrailHolder::`scalar deleting destructor' `` |
| 4454E0 | 98 | 4455E0 | `EffectSystem::EffectSystemFreeAll` |
| 445580 | 201 | 445680 | `EffectSystem::ProcessDeleteQueue` |
| 445790 | 11A | 445890 | `EffectSystem::Update` |
| 4458B0 | 19C | 4459B0 | `Tod_Tod_lClip` |
| 445A50 | 1A3 | 445B50 | `Tod_tClip` |
| 445C00 | FE | 445D00 | `Tod_leClip` |
| 445D00 | FE | 445E00 | `Tod_reClip` |
| 445E00 | 100 | 445F00 | `Tod_teClip` |
| 445F00 | 100 | 446000 | `Tod_beClip` |
| 446000 | AA | 446100 | `Tod_clipShape` |
| 4460B0 | 39 | 4461B0 | `TodTriangleGroup::TodTriangleGroup` |
| 4460F0 | 10E | 4461F0 | `TodTriangleGroup::DrawGroup` |
| 446200 | 5CE | 446300 | `TodTriangleGroup::AddTriangle` |
| 4467D0 | 8F | 4468D0 | `DataArray<TodParticleSystem>::DataArrayFreeAll` |
| 446860 | A8 | 446960 | `DataArray<TodParticleEmitter>::DataArrayFreeAll` |
| 446910 | 70 | 446A10 | `DataArray<TodParticle>::DataArrayFreeAll` |
| 446980 | A8 | 446A80 | `DataArray<Reanimation>::DataArrayFreeAll` |
| 446A30 | 4C | 446B30 | `DataArray<Reanimation>::DataArrayFree` |
| 446A80 | 1FF | 446B80 | `RGB_to_HSL` |
| 446C80 | 128 | 446D80 | `HSL_to_RGB` |
| 446DC0 | 38 | 446EC0 | `std::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>::~map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>` |
| 446E00 | C4 | 446F00 | `FilterEffectDisposeForApp` |
| 446ED0 | 1B1 | 446FD0 | `FilterEffectDoLumSat` |
| 447090 | 3F | 447190 | `FilterEffectDoWhite` |
| 4470D0 | 169 | 4471D0 | `FilterEffectCreateImage` |
| 447240 | 93 | 447340 | `FilterEffectGetImage` |
| 4472E0 | 2B | 4473E0 | `std::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>` |
| 447310 | DC | 447410 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::insert` |
| 4473F0 | 6A | 4474F0 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::find` |
| 447460 | 35 | 4428A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Erase` |
| 4474A0 | 1E1 | 447560 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::_Insert` |
| 447690 | C7 | 447750 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::erase` |
| 447760 | 2BA | 447820 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::erase` |
| 447A20 | 5 | 447AE0 | `Sexy::ButtonWidget::MouseUp` |
| 447A30 | 1E | 448770 | `` NewLawnButton::`scalar deleting destructor' `` |
| 447A50 | 8 | 447AF0 | `Sexy::DialogButton::~DialogButton` |
| 447A60 | 151 | 447B00 | `DrawStoneButton` |
| 447BC0 | 173 | 447C60 | `GameButton::GameButton` |
| 447D40 | 79 | 447DE0 | `GameButton::~GameButton` |
| 447DC0 | 54 | 447E60 | `GameButton::DrawButtonImage` |
| 447E20 | 443 | 447EC0 | `GameButton::Draw` |
| 448270 | 1B | 448310 | `GameButton::IsMouseOver` |
| 448290 | 13D | 448330 | `GameButton::Update` |
| 4483D0 | 64 | 448470 | `GameButton::SetLabel` |
| 448440 | 64 | 4484E0 | `NewLawnButton::SetLabel` |
| 4484B0 | 64 | 448550 | `LawnStoneButton::SetLabel` |
| 448520 | 53 | 4485C0 | `LawnStoneButton::Draw` |
| 448580 | 93 | 448620 | `MakeButton` |
| 448620 | AA | 4486C0 | `NewLawnButton::NewLawnButton` |
| 4486D0 | 3D9 | 448790 | `NewLawnButton::Draw` |
| 448AB0 | 50 | 448B70 | `NewLawnButton::IsPointVisible` |
| 448B00 | BC | 448BC0 | `MakeNewButton` |
| 448BC0 | 1047 | 448CB0 | `GameSelector::GameSelector` |
| 449C10 | 1E | 449D00 | `` GameSelector::`scalar deleting destructor' `` |
| 449C30 | 13E | 449D20 | `GameSelector::~GameSelector` |
| 449D70 | 47F | 449E60 | `GameSelector::SyncButtons` |
| 44A1F0 | 3C | 44A2E0 | `GameSelector::AddTrophySparkle` |
| 44A230 | 32A | 44A320 | `GameSelector::SyncProfile` |
| 44A560 | 4F1 | 44A650 | `GameSelector::Draw` |
| 44AA60 | 576 | 44AB50 | `GameSelector::DrawOverlay` |
| 44AFE0 | 1C9 | 44B0D0 | `GameSelector::UpdateTooltip` |
| 44B1B0 | 87C | 44B2A0 | `GameSelector::Update` |
| 44BA30 | 9F | 44BB20 | `GameSelector::TrackButton` |
| 44BAD0 | D3 | 44BBC0 | `GameSelector::AddedToManager` |
| 44BBB0 | D3 | 44BCA0 | `GameSelector::RemovedFromManager` |
| 44BC90 | DD | 44BD80 | `GameSelector::OrderInManagerChanged` |
| 44BD70 | 391 | 44BE60 | `GameSelector::KeyDown` |
| 44C110 | 158 | 44C200 | `GameSelector::KeyChar` |
| 44C270 | 152 | 44C360 | `GameSelector::MouseDown` |
| 44C3D0 | 7F | 44C4C0 | `GameSelector::ButtonMouseEnter` |
| 44C450 | 45 | 44C540 | `GameSelector::ButtonPress` |
| 44C4A0 | 2F8 | 44C590 | `GameSelector::ClickedAdventure` |
| 44C7A0 | 2D | 44C890 | `GameSelector::ShouldDoZenTuturialBeforeAdventure` |
| 44C7D0 | 20A | 44C8C0 | `GameSelector::ButtonDepress` |
| 44CA10 | 49C | 44CB00 | `GameSelector::AddPreviewProfiles` |
| 44CEB0 | 57 | 44CFA0 | `GridItem::GridItem` |
| 44CF10 | 6B | 44D000 | `GridItem::GridItemDie` |
| 44CF80 | C7 | 44D070 | `GridItem::DrawGridItemOverlay` |
| 44D050 | D7 | 44D140 | `GridItem::DrawGridItem` |
| 44D160 | 145 | 44D250 | `GridItem::DrawIZombieBrain` |
| 44D2B0 | 2E5 | 44D3A0 | `GridItem::DrawGraveStone` |
| 44D5A0 | 1D0 | 44D690 | `GridItem::DrawStinky` |
| 44D770 | 298 | 44D860 | `GridItem::DrawCrater` |
| 44DA10 | 4B1 | 44DB00 | `GridItem::DrawScaryPot` |
| 44DEE0 | B5 | 44DFD0 | `GridItem::DrawLadder` |
| 44DFA0 | 11E | 44E090 | `GridItem::AddGraveStoneParticles` |
| 44E0C0 | 1A5 | 44E1B0 | `GridItem::OpenPortal` |
| 44E270 | 9E | 44E360 | `GridItem::ClosePortal` |
| 44E310 | 118 | 44E400 | `GridItem::UpdatePortal` |
| 44E430 | B9 | 44E520 | `GridItem::UpdateScaryPot` |
| 44E4F0 | B5 | 44E5E0 | `GridItem::Update` |
| 44E5B0 | D3 | 44E6A0 | `GridItem::RakeFindZombie` |
| 44E690 | 11B | 44E780 | `GridItem::UpdateRake` |
| 44E7B0 | 13 | 44E8A0 | `LawnGetCloseRequest` |
| 44E7D0 | 24 | 44E8C0 | `LawnHasUsedCheatKeys` |
| 44E800 | 1A1 | 44E8F0 | `_WinMain@16` |
| 44E9B0 | 327 | 44EAA0 | `LawnApp::LawnApp` |
| 44ECE0 | 1E | 44EDD0 | `` LawnApp::`scalar deleting destructor' `` |
| 44ED00 | 3BA | 44EDF0 | `LawnApp::~LawnApp` |
| 44F0C0 | 4E | 44F1B0 | `` TypingCheck::`scalar deleting destructor' `` |
| 44F110 | 173 | 44F200 | `LawnApp::Shutdown` |
| 44F290 | 80 | 44F380 | `LawnApp::KillBoard` |
| 44F310 | 4F | 44F410 | `LawnApp::CanPauseNow` |
| 44F360 | 1F | 44F460 | `LawnApp::LostFocus` |
| 44F380 | AC | 44F480 | `LawnApp::WriteToRegistry` |
| 44F430 | 5 | 44F530 | `LawnApp::ReadFromRegistry` |
| 44F440 | 15 | 44F540 | `LawnApp::WriteCurrentUserConfig` |
| 44F460 | 8F | 44F560 | `LawnApp::PreNewGame` |
| 44F4F0 | BF | 44F5F0 | `LawnApp::MakeNewBoard` |
| 44F5B0 | 4B | 44F6B0 | `LawnApp::StartPlaying` |
| 44F600 | 91 | 44F700 | `LawnApp::SaveFileExists` |
| 44F6A0 | E1 | 44F7A0 | `LawnApp::TryLoadGame` |
| 44F790 | 4A | 44F890 | `LawnApp::NewGame` |
| 44F7E0 | F3 | 44F8E0 | `LawnApp::ShowGameSelector` |
| 44F8E0 | 36 | 44F9E0 | `LawnApp::KillGameSelector` |
| 44F920 | C6 | 44FA20 | `LawnApp::ShowAwardScreen` |
| 44F9F0 | 36 | 44FAF0 | `LawnApp::KillAwardScreen` |
| 44FA30 | BF | 44FB30 | `LawnApp::ShowCreditScreen` |
| 44FAF0 | 36 | 44FBF0 | `LawnApp::KillCreditScreen` |
| 44FB30 | C5 | 44FC30 | `LawnApp::ShowChallengeScreen` |
| 44FC00 | 36 | 44FD00 | `LawnApp::KillChallengeScreen` |
| 44FC40 | 72 | 44FD40 | `LawnApp::ShowStoreScreen` |
| 44FCC0 | A2 | 44FDC0 | `LawnApp::ShowSeedChooserScreen` |
| 44FD70 | 36 | 44FE70 | `LawnApp::KillSeedChooserScreen` |
| 44FDB0 | 42 | 44FEB0 | `LawnApp::DoBackToMain` |
| 44FE00 | 1CE | 44FF00 | `LawnApp::DoConfirmBackToMain` |
| 44FFD0 | AE | 4500D0 | `LawnApp::DoNewOptions` |
| 450080 | 9F | 450180 | `LawnApp::DoAlmanacDialog` |
| 450120 | 94 | 450220 | `LawnApp::DoContinueDialog` |
| 4501C0 | 1E5 | 4502C0 | `LawnApp::DoPauseDialog` |
| 4503B0 | 2B6 | 4504B0 | `LawnApp::LawnMessageBox` |
| 450670 | 10A | 450770 | `LawnApp::DoDialog` |
| 450780 | B0 | 450880 | `LawnApp::DoUserDialog` |
| 450830 | DB | 450930 | `LawnApp::FinishUserDialog` |
| 450910 | A3 | 450A10 | `LawnApp::DoCreateUserDialog` |
| 4509C0 | 352 | 450AC0 | `LawnApp::FinishCreateUserDialog` |
| 450D20 | 120 | 450E20 | `LawnApp::DoConfirmDeleteUserDialog` |
| 450E40 | 231 | 450F40 | `LawnApp::FinishConfirmDeleteUserDialog` |
| 451080 | DB | 451180 | `LawnApp::DoRenameUserDialog` |
| 451160 | 222 | 451260 | `LawnApp::FinishRenameUserDialog` |
| 451390 | 3F | 451490 | `LawnApp::FinishNameError` |
| 4513D0 | A9 | 4514D0 | `LawnApp::FinishRestartConfirmDialog` |
| 451480 | AE | 451580 | `LawnApp::NewDialog` |
| 451530 | 83 | 451630 | `LawnApp::KillNewOptionsDialog` |
| 4515C0 | 30 | 4516C0 | `LawnApp::KillAlmanacDialog` |
| 4515F0 | 81 | 4516F0 | `LawnApp::NeedPauseGame` |
| 451680 | 7D | 451780 | `LawnApp::ModalOpen` |
| 451700 | 1 | 44F400 | `LawnApp::GotFocus` |
| 451710 | 65 | 451800 | `LawnApp::KillDialog` |
| 451780 | 5 | 451870 | `LawnApp::ShowResourceError` |
| 451790 | A18 | 451880 | `LawnApp::Init` |
| 4521B0 | 5 | 4522A0 | `LawnApp::ChangeDirHook` |
| 4521C0 | F | 4522B0 | `LawnApp::Start` |
| 4521D0 | 12 | 4522C0 | `LawnApp::DebugKeyDown` |
| 4521F0 | 2E | 4522E0 | `LawnApp::HandleCmdLineParam` |
| 452220 | 1D7 | 452310 | `LawnApp::UpdatePlayerProfileForFinishingLevel` |
| 452400 | 153 | 4524F0 | `LawnApp::CheckForGameEnd` |
| 452560 | E3 | 452650 | `LawnApp::UpdateFrames` |
| 452650 | 199 | 452740 | `LawnApp::LoadGroup` |
| 4527F0 | 375 | 4528E0 | `LawnApp::LoadingThreadProc` |
| 452B70 | 4D | 452C60 | `LawnApp::FastLoad` |
| 452BC0 | C2 | 452CB0 | `LawnApp::LoadingCompleted` |
| 452C90 | 15E | 452D80 | `LawnApp::URLOpenFailed` |
| 452DF0 | 1F | 452EE0 | `LawnApp::URLOpenSucceeded` |
| 452E10 | 13C | 452F00 | `LawnApp::OpenURL` |
| 452F50 | 185 | 453040 | `LawnApp::ConfirmQuit` |
| 4530E0 | 5 | 4531D0 | `LawnApp::PreDisplayHook` |
| 4530F0 | 3AD | 4531E0 | `LawnApp::ButtonDepress` |
| 453540 | 18 | 453630 | `LawnApp::PlayFoley` |
| 453560 | 1F | 453650 | `LawnApp::PlayFoleyPitch` |
| 453580 | 56 | 453670 | `LawnApp::GetStageString` |
| 4535E0 | 16 | 4536D0 | `LawnApp::IsSurvivalMode` |
| 453600 | 20 | 4536F0 | `LawnApp::IsPuzzleMode` |
| 453620 | 2E | 453710 | `LawnApp::IsChallengeMode` |
| 453650 | 63 | 453740 | `LawnApp::IsContinuousChallenge` |
| 4536C0 | 17 | 4537B0 | `LawnApp::IsSquirrelLevel` |
| 4536E0 | 47 | 4537D0 | `LawnApp::IsIZombieLevel` |
| 453730 | 17 | 453820 | `LawnApp::IsShovelLevel` |
| 453750 | 2F | 453840 | `LawnApp::IsWallnutBowlingLevel` |
| 453780 | 17 | 453870 | `LawnApp::IsSlotMachineLevel` |
| 4537A0 | 2A | 453890 | `LawnApp::IsWhackAZombieLevel` |
| 4537D0 | 2A | 4538C0 | `LawnApp::IsLittleTroubleLevel` |
| 453800 | 26 | 4538F0 | `LawnApp::IsScaryPotterLevel` |
| 453830 | 2A | 453920 | `LawnApp::IsStormyNightLevel` |
| 453860 | 2A | 453950 | `LawnApp::IsBungeeBlitzLevel` |
| 453890 | 41 | 453980 | `LawnApp::IsMiniBossLevel` |
| 4538E0 | 2A | 4539D0 | `LawnApp::IsFinalBossLevel` |
| 453910 | 43 | 453A00 | `LawnApp::IsChallengeWithoutSeedBank` |
| 453960 | 1B | 453A50 | `LawnApp::UpdateApp` |
| 453980 | 20 | 453A70 | `LawnApp::CloseRequestAsync` |
| 4539A0 | 2E | 453A90 | `LawnApp::GetAwardSeedForLevel` |
| 4539D0 | 51 | 453AC0 | `LawnApp::GetSeedsAvailable` |
| 453A30 | 105 | 453B20 | `LawnApp::HasSeedType` |
| 453B40 | 4D | 453C30 | `LawnApp::AddReanimation` |
| 453B90 | 26 | 453C80 | `LawnApp::AddTodParticle` |
| 453BC0 | 31 | 453CB0 | `LawnApp::ReanimationTryToGet` |
| 453C00 | 2E | 453CF0 | `LawnApp::RemoveReanimation` |
| 453C30 | 9E | 453D20 | `LawnApp::AdvanceCrazyDaveText` |
| 453CD0 | 2A1 | 453DC0 | `LawnApp::GetCrazyDaveText` |
| 453F80 | 1E | 454070 | `LawnApp::CanShowAlmanac` |
| 453FA0 | 27 | 454090 | `LawnApp::CanShowStore` |
| 453FD0 | 5A | 4540C0 | `LawnApp::CanShowZenGarden` |
| 454030 | 4A | 454120 | `LawnApp::HasBeatenChallenge` |
| 454080 | 16 | 454170 | `LawnApp::HasFinishedAdventure` |
| 4540A0 | 1F | 454190 | `LawnApp::IsFirstTimeAdventureMode` |
| 4540C0 | 13F | 4541B0 | `LawnApp::CrazyDaveEnter` |
| 454200 | 5D | 4542F0 | `LawnApp::CrazyDaveDie` |
| 454260 | D4 | 454350 | `LawnApp::CrazyDaveLeave` |
| 454340 | 66 | 454430 | `LawnApp::CrazyDaveTalkIndex` |
| 4543B0 | 80 | 4544A0 | `LawnApp::CrazyDaveDoneHanding` |
| 454430 | 43 | 454520 | `LawnApp::CrazyDaveStopSound` |
| 454480 | 957 | 454570 | `LawnApp::CrazyDaveTalkMessage` |
| 454DE0 | 169 | 454ED0 | `LawnApp::CrazyDaveStopTalking` |
| 454F50 | 2A7 | 455040 | `LawnApp::UpdateCrazyDave` |
| 455200 | 377 | 4552F0 | `LawnApp::DrawCrazyDave` |
| 455580 | B0 | 455670 | `LawnApp::GetNumPreloadingTasks` |
| 455630 | 20C | 455720 | `LawnApp::PreloadForUser` |
| 455840 | 168 | 455930 | `LawnApp::EnforceCursor` |
| 4559B0 | F5 | 455AA0 | `LawnApp::Pluralize` |
| 455AB0 | 74 | 455BA0 | `LawnApp::GetNumTrophies` |
| 455B30 | 29 | 455C20 | `LawnApp::TrophiesNeedForGoldSunflower` |
| 455B60 | 40 | 455C50 | `LawnApp::EarnedGoldTrophy` |
| 455BA0 | 30 | 455C90 | `LawnApp::IsTrialStageLocked` |
| 455BD0 | 141 | 455CC0 | `LawnApp::InitHook` |
| 455D20 | C1 | 455E10 | `LawnApp::GetMoneyString` |
| 455DF0 | 171 | 455EE0 | `LawnGetCurrentLevelName` |
| 455F70 | 1B | 456060 | `LawnApp::CanDoPinataMode` |
| 455F90 | 1B | 456080 | `LawnApp::CanDoDanceMode` |
| 455FB0 | 18 | 4560A0 | `LawnApp::CanDoDaisyMode` |
| 455FD0 | 11 | 4560C0 | `LawnApp::PlaySample` |
| 455FF0 | 4C | 4560E0 | `LawnApp::SwitchScreenMode` |
| 456040 | 61 | 456130 | `std::string::clear` |
| 4560B0 | 34 | 4562A0 | `std::list<Sexy::Image*>::clear` |
| 4560F0 | 26 | 4561A0 | `std::list<std::string>::push_back` |
| 456120 | A8 | 4561D0 | `std::string::erase` |
| 4561D0 | 1A | 456280 | `std::list<Sexy::ButtonWidget*>::_Buynode` |
| 4561F0 | 70 | 4562E0 | `std::list<std::string>::_Buynode` |
| 456280 | 8E | 456370 | `std::list<std::string>::_Incsize` |
| 456310 | 27 | 456400 | `std::operator==<char,std::char_traits<char>,std::allocator<char>>` |
| 456340 | 4F | 456430 | `std::_Allocate<std::_List_nod<Sexy::ButtonWidget*>::_Node>` |
| 456390 | 52 | 456480 | `std::_Construct<std::string, std::string>` |
| 4563F0 | 4F | 4564E0 | `std::_Allocate<std::_List_nod<std::string>::_Node>` |
| 456440 | 33 | 456530 | `TodList<ReanimCacheImageVariation>::RemoveAll` |
| 456480 | 2D | 456570 | `std::string::compare` |
| 4564B0 | 6E | 4565A0 | `std::string::compare` |
| 456520 | 52 | 456610 | `std::_String_const_iterator<char>::_String_const_iterator<char>` |
| 456580 | 34 | 456670 | `std::string::begin` |
| 4565C0 | 27 | 4566B0 | `std::string::end` |
| 4565F0 | 5 | 4566E0 | `Sexy::EditWidget::MouseDown` |
| 456600 | 1E | 456700 | `` LawnEditWidget::`scalar deleting destructor' `` |
| 456620 | 31 | 456720 | `LawnEditWidget::KeyDown` |
| 456660 | 44 | 456760 | `LawnEditWidget::KeyChar` |
| 4566B0 | A7 | 4567B0 | `CreateEditWidget` |
| 456760 | 6A | 456860 | `MakeNewCheckbox` |
| 4567D0 | AA | 4568D0 | `GetSavedGameName` |
| 456880 | 75 | 456980 | `GetCurrentDaysSince2000` |
| 456900 | 3F4 | 456A80 | `LawnDialog::LawnDialog` |
| 456D00 | 8A | 456EA0 | `LawnDialog::~LawnDialog` |
| 456D90 | 22E | 456F30 | `LawnDialog::CalcSize` |
| 456FC0 | 49 | 457160 | `LawnDialog::AddedToManager` |
| 457010 | 7B | 4571B0 | `LawnDialog::RemovedFromManager` |
| 457090 | 43 | 457230 | `LawnDialog::SetButtonDelay` |
| 4570E0 | 53 | 457280 | `LawnDialog::Update` |
| 457140 | 1A | 4572E0 | `LawnDialog::ButtonPress` |
| 457160 | 13 | 457300 | `LawnDialog::ButtonDepress` |
| 457180 | 1A | 457320 | `LawnDialog::CheckboxChecked` |
| 4571A0 | 87 | 457340 | `LawnDialog::KeyDown` |
| 457230 | 1CD | 4573D0 | `LawnDialog::Resize` |
| 457400 | 3F8 | 4575A0 | `LawnDialog::Draw` |
| 457800 | 42 | 4579A0 | `ReanimationWidget::ReanimationWidget` |
| 457850 | 1F | 4579F0 | `` ReanimationWidget::`scalar deleting destructor' `` |
| 457870 | 6D | 457A10 | `ReanimationWidget::~ReanimationWidget` |
| 4578E0 | F7 | 457A80 | `ReanimationWidget::AddReanimation` |
| 4579E0 | 19 | 457B80 | `ReanimationWidget::Draw` |
| 457A00 | 1F | 457BA0 | `ReanimationWidget::Update` |
| 457A20 | 286 | 457BC0 | `GameOverDialog::GameOverDialog` |
| 457CB0 | 1E | 456E80 | `` LawnDialog::`scalar deleting destructor' `` |
| 457CD0 | CA | 457E50 | `GameOverDialog::ButtonDepress` |
| 457DA0 | 5D | 457F20 | `GameOverDialog::AddedToManager` |
| 457E00 | 25 | 457F80 | `GameOverDialog::RemovedFromManager` |
| 457E30 | 4A | 457FB0 | `GameOverDialog::MouseDrag` |
| 457E80 | 1D6 | 458000 | `LawnMower::LawnMowerInitialize` |
| 458060 | 355 | 4581E0 | `LawnMower::UpdatePool` |
| 4583C0 | 19F | 458540 | `LawnMower::MowZombie` |
| 458560 | 398 | 4586E0 | `LawnMower::Update` |
| 458900 | 287 | 458A80 | `LawnMower::Draw` |
| 458B90 | 8A | 458D10 | `LawnMower::Die` |
| 458C20 | 103 | 458DA0 | `LawnMower::StartMower` |
| 458D30 | AA | 458EB0 | `LawnMower::SquishMower` |
| 458DE0 | 53 | 458F60 | `LawnMower::EnableSuperMower` |
| 458E40 | 4F | 458FC0 | `MessageWidget::ClearReanim` |
| 458E90 | 1C9 | 459010 | `MessageWidget::SetLabel` |
| 459060 | 2B3 | 4591E0 | `MessageWidget::LayoutReanimText` |
| 459330 | 255 | 4594B0 | `MessageWidget::Update` |
| 459590 | 27C | 459710 | `MessageWidget::DrawReanimatedText` |
| 459810 | 28 | 459990 | `MessageWidget::GetFont` |
| 459860 | 67A | 4599E0 | `MessageWidget::Draw` |
| 459F10 | 29 | 45A090 | `std::string::string` |
| 459F40 | 70 | 45A0C0 | `GetPakPtr` |
| 459FB0 | 60 | 45A130 | `p_fopen` |
| 45A010 | 32 | 45A190 | `p_fclose` |
| 45A050 | 29 | 45A1D0 | `p_fseek` |
| 45A080 | 26 | 45A200 | `p_ftell` |
| 45A0B0 | 2E | 45A230 | `p_fread` |
| 45A0E0 | 51 | 45A260 | `Music::Music` |
| 45A140 | 3F1 | 45A2C0 | `Music::TodLoadMusic` |
| 45A540 | 1DF | 45A6C0 | `Music::SetupMusicFileForTune` |
| 45A720 | D3 | 45A8A0 | `Music::MusicTitleScreenInit` |
| 45A800 | 135 | 45A980 | `Music::MusicInit` |
| 45A940 | E2 | 45AAC0 | `Music::MusicCreditScreenInit` |
| 45AA30 | 65 | 45ABB0 | `Music::StopAllMusic` |
| 45AAA0 | 47 | 45AC20 | `Music::GetBassMusicHandle` |
| 45AAF0 | 131 | 45AC70 | `Music::PlayFromOffset` |
| 45AC30 | 3C8 | 45ADB0 | `Music::PlayMusic` |
| 45B030 | 88 | 45B1B0 | `Music::MusicResyncChannel` |
| 45B0C0 | 15 | 45B240 | `Music::StartBurst` |
| 45B0E0 | 406 | 45B260 | `Music::UpdateMusicBurst` |
| 45B4F0 | D5 | 45B670 | `Music::MusicUpdate` |
| 45B5D0 | 1B | 45B750 | `Music::MakeSureMusicIsPlaying` |
| 45B5F0 | 1B3 | 45B770 | `Music::StartGameMusic` |
| 45B7B0 | 16E | 45B930 | `Music::GameMusicPause` |
| 45B920 | DE | 45BAA0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::insert` |
| 45BA00 | 6A | 45BB80 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::find` |
| 45BA70 | 94 | 45BBF0 | `std::string::rfind` |
| 45BB10 | 1DC | 45BC90 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Insert` |
| 45BCF0 | 4C | 45BE70 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Lrotate` |
| 45BD40 | 50 | 45BEC0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Rrotate` |
| 45BD90 | 3F | 45BF10 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Buynode` |
| 45BDD0 | 77 | 45BF50 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::const_iterator::_Dec` |
| 45BE50 | 1C | 45BFD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Max` |
| 45BE70 | 51 | 45BFF0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Node>` |
| 45BED0 | 70E | 45C050 | `NewOptionsDialog::NewOptionsDialog` |
| 45C5E0 | 1E | 45C760 | `` NewOptionsDialog::`scalar deleting destructor' `` |
| 45C600 | F8 | 45C780 | `NewOptionsDialog::~NewOptionsDialog` |
| 45C700 | B | 45C880 | `NewOptionsDialog::GetPreferredHeight` |
| 45C710 | 91 | 45C890 | `NewOptionsDialog::AddedToManager` |
| 45C7B0 | 91 | 45C930 | `NewOptionsDialog::RemovedFromManager` |
| 45C850 | 17D | 45C9D0 | `NewOptionsDialog::Resize` |
| 45C9D0 | 3F4 | 45CB50 | `NewOptionsDialog::Draw` |
| 45CDD0 | 94 | 45CF50 | `NewOptionsDialog::SliderVal` |
| 45CE70 | 29F | 45CFF0 | `NewOptionsDialog::CheckboxChecked` |
| 45D110 | 58 | 45D290 | `NewOptionsDialog::KeyDown` |
| 45D170 | 1A | 45D2F0 | `NewOptionsDialog::ButtonPress` |
| 45D190 | 2E9 | 45D310 | `NewOptionsDialog::ButtonDepress` |
| 45D490 | 1C2 | 45D610 | `NewUserDialog::NewUserDialog` |
| 45D660 | 1E | 45D7E0 | `` NewUserDialog::`scalar deleting destructor' `` |
| 45D680 | 70 | 45D800 | `NewUserDialog::~NewUserDialog` |
| 45D6F0 | 10 | 433470 | `ContinueDialog::GetPreferredHeight` |
| 45D700 | 6B | 45D870 | `NewUserDialog::AddedToManager` |
| 45D770 | 21 | 45D8E0 | `NewUserDialog::RemovedFromManager` |
| 45D7A0 | 59 | 45D910 | `NewUserDialog::Resize` |
| 45D800 | 5D | 45D970 | `NewUserDialog::Draw` |
| 45D860 | 18 | 45D9D0 | `NewUserDialog::EditWidgetText` |
| 45D880 | 26 | 45D9F0 | `NewUserDialog::AllowChar` |
| 45D8B0 | 104 | 45DA20 | `NewUserDialog::GetName` |
| 45D9C0 | 2C | 45DB30 | `std::string::operator[]` |
| 45D9F0 | C53 | 45DB60 | `Plant::PlantInitialize` |
| 45E650 | 97 | 45E7C0 | `Plant::CalcRenderOrder` |
| 45E6F0 | 2A7 | 45E860 | `Plant::SetSleeping` |
| 45E9A0 | B5 | 45EB10 | `Plant::GetDamageRangeFlags` |
| 45EA60 | 21 | 45EBD0 | `Plant::IsOnHighGround` |
| 45EA90 | F6 | 45EC00 | `Plant::SpikeRockTakeDamage` |
| 45EB90 | 194 | 45ED00 | `Plant::DoRowAreaDamage` |
| 45ED30 | 69 | 45EEA0 | `Plant::AddAttachedParticle` |
| 45EDA0 | 381 | 45EF10 | `Plant::FindTargetAndFire` |
| 45F130 | 1C3 | 45F2A0 | `Plant::LaunchThreepeater` |
| 45F300 | 26C | 45F470 | `Plant::FindStarFruitTarget` |
| 45F570 | 34 | 45F6E0 | `Plant::LaunchStarFruit` |
| 45F5B0 | 16A | 45F720 | `Plant::StarFruitFire` |
| 45F730 | E0 | 45F8A0 | `Plant::UpdateShooter` |
| 45F810 | 18 | 45F980 | `Plant::MakesSun` |
| 45F830 | 1C6 | 45F9A0 | `Plant::UpdateProductionPlant` |
| 45FA00 | FF | 45FB70 | `Plant::UpdateSunShroom` |
| 45FB00 | 11F | 45FC70 | `Plant::UpdateGraveBuster` |
| 45FC20 | 88 | 45FD90 | `Plant::PlayBodyReanim` |
| 45FCB0 | 239 | 45FE20 | `Plant::UpdatePotato` |
| 45FEF0 | 2BF | 460060 | `Plant::UpdateTanglekelp` |
| 4601B0 | 47 | 460320 | `Plant::SpikeweedAttack` |
| 460200 | A8 | 460370 | `Plant::UpdateSpikeweed` |
| 4602B0 | 1E2 | 460420 | `Plant::UpdateScaredyShroom` |
| 4604A0 | E0 | 460610 | `Plant::UpdateTorchwood` |
| 460580 | E9 | 4606F0 | `Plant::DoSquashDamage` |
| 460670 | 1ED | 4607E0 | `Plant::FindSquashTarget` |
| 460860 | 3FB | 4609D0 | `Plant::UpdateSquash` |
| 460C60 | 126 | 460DD0 | `Plant::UpdateDoomShroom` |
| 460D90 | 52 | 460F00 | `Plant::UpdateBlover` |
| 460DF0 | 32 | 460F60 | `Plant::UpdateCoffeeBean` |
| 460E30 | 79 | 460FA0 | `Plant::UpdateUmbrella` |
| 460EB0 | 1C3 | 461020 | `Plant::UpdateCobCannon` |
| 461080 | 12C | 4611F0 | `Plant::UpdateCactus` |
| 4611B0 | 2AD | 461320 | `Plant::UpdateChomper` |
| 461460 | 32 | 4615D0 | `Plant::GetFreeMagnetItem` |
| 4614A0 | 6BF | 461610 | `Plant::MagnetShroomAttactItem` |
| 461B60 | B5 | 461CD0 | `Plant::DrawMagnetItemsOnTop` |
| 461C20 | 5FC | 461D90 | `Plant::UpdateMagnetShroom` |
| 462220 | 118 | 462390 | `Plant::FindGoldMagnetTarget` |
| 462340 | 118 | 4624B0 | `Plant::GoldMagnetFindTargets` |
| 462460 | AF | 4625D0 | `Plant::IsAGoldMagnetAboutToSuck` |
| 462510 | 36B | 462680 | `Plant::UpdateGoldMagnetShroom` |
| 462880 | 18B | 4629F0 | `Plant::RemoveEffects` |
| 462A10 | 153 | 462B80 | `Plant::Squish` |
| 462B70 | 465 | 462CE0 | `Plant::UpdateBowling` |
| 462FE0 | 2C4 | 463150 | `Plant::UpdateAbilities` |
| 4632B0 | 43 | 463420 | `Plant::IsPartOfUpgradableTo` |
| 463300 | 14F | 463470 | `Plant::IsUpgradableTo` |
| 463450 | 329 | 4635C0 | `Plant::UpdateReanimColor` |
| 463780 | 21 | 4638F0 | `Plant::IsInPlay` |
| 4637B0 | 513 | 463920 | `Plant::UpdateReanim` |
| 463CD0 | AA | 463E40 | `Plant::Update` |
| 463D80 | 38 | 463EF0 | `Plant::NotOnGround` |
| 463DC0 | 2FF | 463F30 | `Plant::AttachBlinkAnim` |
| 4640C0 | 157 | 464230 | `Plant::DoBlink` |
| 464220 | 79 | 464390 | `Plant::EndBlink` |
| 4642A0 | 63 | 464410 | `Plant::UpdateBlink` |
| 464310 | 1F5 | 464480 | `Plant::AnimateNuts` |
| 464510 | DC | 464680 | `Plant::AnimateGarlic` |
| 4645F0 | B2 | 464760 | `Plant::AnimatePumpkin` |
| 4646B0 | 586 | 464820 | `Plant::UpdateShooting` |
| 464C40 | 13F | 464DB0 | `Plant::Animate` |
| 464D80 | 14B | 464EF0 | `PlantFlowerPotHeightOffset` |
| 464ED0 | 33E | 465040 | `PlantDrawHeightOffset` |
| 465210 | DB | 465380 | `Plant::GetPeaHeadOffset` |
| 4652F0 | 214 | 465460 | `Plant::DrawMagnetItems` |
| 465510 | 40B | 465680 | `Plant::DrawShadow` |
| 465920 | 618 | 465A90 | `Plant::Draw` |
| 465F40 | 2D9 | 4660B0 | `Plant::DrawSeedType` |
| 466220 | 87 | 466390 | `Plant::MouseDown` |
| 4662B0 | 8A | 466420 | `Plant::IceZombies` |
| 466340 | FC | 4664B0 | `Plant::BurnRow` |
| 466440 | 9F | 4665B0 | `Plant::BlowAwayFliers` |
| 4664E0 | 4F | 466650 | `Plant::KillAllPlantsNearDoom` |
| 466530 | 4D6 | 4666A0 | `Plant::DoSpecial` |
| 466A10 | 118 | 466B80 | `Plant::ImitaterMorph` |
| 466B30 | B0 | 466CA0 | `Plant::UpdateImitater` |
| 466BE0 | AF | 466D50 | `Plant::CobCannonFire` |
| 466C90 | 756 | 466E00 | `Plant::Fire` |
| 467450 | 2F0 | 4675C0 | `Plant::FindTargetZombie` |
| 467740 | F6 | 4678B0 | `Plant::DistanceToClosestZombie` |
| 467840 | 14C | 4679B0 | `Plant::Die` |
| 467990 | A9 | 467B00 | `Plant::GetCost` |
| 467A90 | 1AF | 467C00 | `Plant::GetNameString` |
| 467C40 | 7D | 467DB0 | `Plant::GetToolTip` |
| 467CC0 | 2E | 467E30 | `Plant::GetRefreshTime` |
| 467CF0 | 38 | 467E60 | `Plant::IsNocturnal` |
| 467D30 | 1A | 467EA0 | `Plant::IsAquatic` |
| 467D50 | 2E | 467EC0 | `Plant::IsUpgrade` |
| 467D80 | 96 | 467EF0 | `Plant::GetPlantRect` |
| 467E20 | 24A | 467F90 | `Plant::GetPlantAttackRect` |
| 468070 | 9B | 4681E0 | `Plant::PreloadPlantResources` |
| 468110 | 5F | 468280 | `Plant::PlayIdleAnim` |
| 468170 | 2F | 4682E0 | `Sexy::SexyVector2::Magnitude` |
| 4681A0 | 80 | 468310 | `PlayerInfo::SyncSummary` |
| 468220 | 1064 | 468390 | `PlayerInfo::SyncDetails` |
| 469290 | 1A1 | 469400 | `PlayerInfo::LoadDetails` |
| 469480 | 220 | 4695F0 | `PlayerInfo::SaveDetails` |
| 4696A0 | 123 | 469810 | `PlayerInfo::DeleteUserFiles` |
| 4697D0 | C0 | 469940 | `PlayerInfo::Reset` |
| 469890 | 59 | 469A00 | `PottedPlant::InitializePottedPlant` |
| 4698F0 | 151 | 469A60 | `PoolEffect::PoolEffectInitialize` |
| 469A50 | E0 | 469BC0 | `PoolEffect::BilinearLookupFixedPoint` |
| 469B30 | 13E | 469CA0 | `PoolEffect::UpdateWaterEffect` |
| 469C70 | 8C3 | 469DE0 | `PoolEffect::PoolEffectDraw` |
| 46A540 | 9C | 46A6E0 | `ProfileMgr::ProfileMgr` |
| 46A5E0 | 27 | 46A780 | `` ProfileMgr::`scalar deleting destructor' `` |
| 46A610 | 5 | 46A7B0 | `std::map<std::string, PlayerInfo, Sexy::StringLessNoCase>::~map<std::string, PlayerInfo, Sexy::StringLessNoCase>` |
| 46A620 | 30 | 46A7C0 | `ProfileMgr::GetAnyProfile` |
| 46A650 | 37 | 46A7F0 | `ProfileMgr::Clear` |
| 46A690 | 1FF | 46A830 | `ProfileMgr::SyncState` |
| 46A890 | 18A | 46AA30 | `PlayerInfo::operator=` |
| 46AA20 | 171 | 46ABC0 | `ProfileMgr::Load` |
| 46ABE0 | 1E9 | 46AD80 | `ProfileMgr::Save` |
| 46ADD0 | 71 | 46AF70 | `ProfileMgr::DeleteProfile` |
| 46AE50 | 174 | 46AFF0 | `ProfileMgr::RenameProfile` |
| 46AFD0 | 43 | 46B170 | `std::pair<const std::string, PlayerInfo>::~pair<const std::string, PlayerInfo>` |
| 46B020 | C8 | 46B1C0 | `ProfileMgr::DeleteOldestProfile` |
| 46B0F0 | 72 | 46B290 | `ProfileMgr::GetProfile` |
| 46B170 | 1B4 | 46B310 | `ProfileMgr::AddProfile` |
| 46B330 | 16E | 46B4D0 | `std::map<std::string, PlayerInfo, Sexy::StringLessNoCase>::operator[]` |
| 46B4A0 | F5 | 46B640 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::insert` |
| 46B5A0 | 38F | 46B740 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::erase` |
| 46B930 | 61 | 46BAD0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::find` |
| 46B9A0 | 5F | 46BB60 | `std::pair<const std::string, PlayerInfo>::pair<const std::string, PlayerInfo>` |
| 46BA00 | 17E | 46BBC0 | `PlayerInfo::PlayerInfo` |
| 46BB80 | 218 | 46BD40 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::insert` |
| 46BDA0 | 80 | 46BF60 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Erase` |
| 46BE20 | 1BA | 46BFE0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Insert` |
| 46BFE0 | 4F | 46C1A0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Lrotate` |
| 46C030 | 1F | 46C1F0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Max` |
| 46C050 | 1E | 46C210 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Min` |
| 46C070 | 53 | 46C230 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Rrotate` |
| 46C0D0 | 38 | 46C290 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Tidy` |
| 46C110 | C7 | 46C2D0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::erase` |
| 46C1E0 | 66 | 46C3A0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Lbound` |
| 46C250 | 81 | 46C410 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Buynode` |
| 46C2F0 | 6D | 46C4B0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::const_iterator::_Inc` |
| 46C360 | 3D | 46C520 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Buynode` |
| 46C3A0 | 8D | 46C560 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::const_iterator::_Dec` |
| 46C430 | 5E | 46C5F0 | `std::pair<const std::string, PlayerInfo>::pair<const std::string, PlayerInfo>` |
| 46C490 | 50 | 46C650 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Node>` |
| 46C4E0 | 45 | 46C6A0 | `Sexy::StringLessNoCase::operator()` |
| 46C530 | 3D | 46C6F0 | `FloatApproxEqual` |
| 46C570 | 362 | 46C730 | `Projectile::ProjectileInitialize` |
| 46C8E0 | 18E | 46CAA0 | `Projectile::FindCollisionTargetPlant` |
| 46CA70 | 105 | 46CC30 | `Projectile::PeaAboutToHitTorchwood` |
| 46CB80 | 13A | 46CD40 | `Projectile::FindCollisionTarget` |
| 46CCC0 | 20A | 46CE80 | `Projectile::CheckForCollision` |
| 46CED0 | 33 | 46D090 | `Projectile::CantHitHighGround` |
| 46CF10 | 117 | 46D0D0 | `Projectile::CheckForHighGround` |
| 46D030 | 3E | 46D1F0 | `Projectile::IsSplashDamage` |
| 46D070 | 76 | 46D230 | `Projectile::GetDamageFlags` |
| 46D0F0 | E0 | 46D2B0 | `Projectile::IsZombieHitBySplash` |
| 46D1D0 | F7 | 46D390 | `Projectile::DoSplashDamage` |
| 46D2D0 | 3FB | 46D490 | `Projectile::UpdateLobMotion` |
| 46D6D0 | 3D3 | 46D890 | `Projectile::UpdateNormalMotion` |
| 46DAB0 | B6 | 46DC70 | `Projectile::UpdateMotion` |
| 46DB70 | 2CA | 46DD30 | `Projectile::PlayImpactSound` |
| 46DE40 | 45F | 46E000 | `Projectile::DoImpact` |
| 46E2A0 | D6 | 46E460 | `Projectile::Update` |
| 46E380 | 372 | 46E540 | `Projectile::Draw` |
| 46E700 | 25C | 46E8C0 | `Projectile::DrawShadow` |
| 46E960 | 9A | 46EB20 | `Projectile::Die` |
| 46EA00 | E8 | 46EBC0 | `Projectile::GetProjectileRect` |
| 46EAF0 | 146 | 46ECB0 | `Projectile::ConvertToFireball` |
| 46EC40 | 74 | 46EE00 | `Projectile::ConvertToPea` |
| 46ECC0 | 7A | 46EE80 | `Sexy::SexyVector2::Normalize` |
| 46ED40 | 1F7 | 46EF00 | `ReanimatorCache::UpdateReanimationForVariation` |
| 46EF40 | 177 | 46F100 | `ReanimatorCache::DrawReanimatorFrame` |
| 46F0C0 | A7 | 46F280 | `ReanimatorCache::MakeBlankMemoryImage` |
| 46F170 | 20F | 46F330 | `ReanimatorCache::MakeCachedMowerFrame` |
| 46F390 | 344 | 46F550 | `ReanimatorCache::MakeCachedPlantFrame` |
| 46F6E0 | 51A | 46F8A0 | `ReanimatorCache::MakeCachedZombieFrame` |
| 46FC00 | 103 | 46FDC0 | `ReanimatorCache::ReanimatorCacheInitialize` |
| 46FD10 | D2 | 46FED0 | `ReanimatorCache::ReanimatorCacheDispose` |
| 46FDF0 | 156 | 46FFB0 | `ReanimatorCache::DrawCachedPlant` |
| 46FF50 | 5B | 470110 | `ReanimatorCache::DrawCachedMower` |
| 46FFB0 | 4E | 470170 | `ReanimatorCache::DrawCachedZombie` |
| 470000 | 87 | 4701C0 | `TodList<ReanimCacheImageVariation>::AddHead` |
| 470090 | 34 | 470250 | `ReanimAtlas::ReanimAtlas` |
| 4700D0 | A7 | 470290 | `ReanimAtlasMakeBlankMemoryImage` |
| 470180 | 30 | 470340 | `sSortByNonIncreasingHeight` |
| 4701B0 | AF | 470370 | `ReanimAtlas::PickAtlasWidth` |
| 470260 | 93 | 470420 | `ReanimAtlas::ImageFits` |
| 470300 | BF | 4704C0 | `ReanimAtlas::ImageFindPlaceOnSide` |
| 4703C0 | F5 | 470580 | `ReanimAtlas::ArrangeImages` |
| 4704C0 | 243 | 470680 | `ReanimAtlas::ReanimAtlasCreate` |
| 470710 | 143 | 4708D0 | `std::_Sort<ReanimAtlasImage*, int, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 470860 | 43F | 470A20 | `std::_Unguarded_partition<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 470CA0 | 8E | 470E60 | `std::_Insertion_sort<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 470D30 | 1C5 | 470EF0 | `std::_Median<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 470F00 | 4F | 4710C0 | `std::iter_swap<ReanimAtlasImage*, ReanimAtlasImage*>` |
| 470F50 | 71 | 471110 | `std::_Make_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 470FD0 | 82 | 471190 | `std::_Sort_heap<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 471060 | D0 | 471220 | `std::_Adjust_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 471130 | 9D | 4712F0 | `std::_Push_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 4711D0 | 132 | 471390 | `std::_Rotate<ReanimAtlasImage*, int, ReanimAtlasImage>` |
| 471310 | 6B | 4714D0 | `std::_Pop_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 471380 | 43 | 4452E0 | `AttacherInfo::~AttacherInfo` |
| 4713D0 | 2D | 471540 | `ReanimatorTransform::ReanimatorTransform` |
| 471400 | 38 | 471570 | `ReanimatorTransformConstructor` |
| 471440 | 1A | 4715B0 | `ReanimatorTrackConstructor` |
| 471460 | 1F | 4715D0 | `ReanimatorDefinitionConstructor` |
| 471480 | 1D5 | 4715F0 | `ReanimationLoadDefinition` |
| 471660 | B3 | 4717D0 | `ReanimationFreeDefinition` |
| 471720 | 85 | 471890 | `ReanimatorTrackInstance::ReanimatorTrackInstance` |
| 4717B0 | F8 | 471920 | `Reanimation::Reanimation` |
| 4718B0 | 35 | 471A20 | `Reanimation::~Reanimation` |
| 4718F0 | 2F | 471A60 | `Reanimation::ReanimationInitializeType` |
| 471920 | 70 | 471A90 | `ReanimationCreateAtlas` |
| 471990 | B5 | 471B00 | `Reanimation::ReanimationInitialize` |
| 471A50 | 285 | 471BC0 | `Reanimation::Update` |
| 471CE0 | 13E | 471E50 | `BlendTransform` |
| 471E20 | 8D | 471F90 | `Reanimation::GetCurrentTransform` |
| 471EB0 | D0 | 472020 | `Reanimation::GetTransformAtTime` |
| 471F80 | 9C | 4720F0 | `Reanimation::MatrixFromTransform` |
| 472020 | 21A | 472190 | `Reanimation::ReanimBltMatrix` |
| 472240 | 7B2 | 4723B0 | `Reanimation::DrawTrack` |
| 472A00 | 86 | 472B70 | `Reanimation::GetCurrentTrackImage` |
| 472A90 | 18D | 472C00 | `Reanimation::GetTrackMatrix` |
| 472C20 | A5 | 472D90 | `Reanimation::GetFrameTime` |
| 472CD0 | E1 | 472E40 | `Reanimation::DrawRenderGroup` |
| 472DC0 | 44 | 472F30 | `Reanimation::FindTrackIndex` |
| 472E10 | 50 | 472F80 | `Reanimation::AttachToAnotherReanimation` |
| 472E60 | 91 | 472FD0 | `Reanimation::GetTrackBasePoseMatrix` |
| 472F00 | 93 | 473070 | `Reanimation::AttachParticleToTrack` |
| 472FA0 | C0 | 473110 | `Reanimation::GetAttachmentOverlayMatrix` |
| 473060 | AA | 4731D0 | `Reanimation::GetFramesForLayer` |
| 473110 | 39 | 473280 | `Reanimation::SetFramesForLayer` |
| 473150 | 44 | 4732C0 | `Reanimation::TrackExists` |
| 4731A0 | D5 | 473310 | `Reanimation::StartBlend` |
| 473280 | 7E | 4733F0 | `Reanimation::ReanimationDie` |
| 473300 | 18 | 473470 | `Reanimation::GetImageOverride` |
| 473320 | 1E | 473490 | `Reanimation::SetImageOverride` |
| 473340 | 44 | 4734B0 | `Reanimation::SetTruncateDisappearingFrames` |
| 473390 | 86 | 473500 | `ReanimationHolder::~ReanimationHolder` |
| 473420 | 46 | 473590 | `ReanimationHolder::AllocReanimation` |
| 473470 | 16A | 4735E0 | `ReanimatorEnsureDefinitionLoaded` |
| 4735E0 | 11F | 473750 | `ReanimatorLoadDefinitions` |
| 473700 | 59 | 473870 | `ReanimatorFreeDefinitions` |
| 473760 | 53 | 4738D0 | `Reanimation::GetTrackVelocity` |
| 4737C0 | 4A | 473930 | `Reanimation::IsTrackShowing` |
| 473810 | 57 | 473980 | `Reanimation::ShowOnlyTrack` |
| 473870 | 52 | 4739E0 | `Reanimation::AssignRenderGroupToTrack` |
| 4738D0 | 92 | 473A40 | `Reanimation::AssignRenderGroupToPrefix` |
| 473970 | 86 | 473AE0 | `Reanimation::PropogateColorToAttachments` |
| 473A00 | 79 | 473B70 | `Reanimation::ShouldTriggerTimedEvent` |
| 473A80 | 6A | 473BF0 | `Reanimation::PlayReanim` |
| 473AF0 | 24D | 473C60 | `Reanimation::ParseAttacherTrack` |
| 473D40 | 1F8 | 473EB0 | `Reanimation::AttacherSynchWalkSpeed` |
| 473F40 | 4FA | 4740B0 | `Reanimation::UpdateAttacherTrack` |
| 474440 | 31 | 4745B0 | `Reanimation::IsAnimPlaying` |
| 474480 | 54 | 4745F0 | `Reanimation::FindSubReanim` |
| 4744E0 | 2E | 474650 | `DataArray<Reanimation>::~DataArray<Reanimation>` |
| 474510 | 74 | 474680 | `DataArray<Reanimation>::DataArrayAlloc` |
| 474590 | 26 | 46A6B0 | `_floorf` |
| 4745C0 | 34E | 474700 | `Sexy::ExtractResourcesByName` |
| 474910 | 8 | 474A50 | `std::map<std::string, int>::~map<std::string, int>` |
| 474920 | 693 | 474A60 | `Sexy::ExtractDelayLoad_AlmanacResources` |
| 474FD0 | 99 | 475110 | `Sexy::ExtractDelayLoad_AwardScreenResources` |
| 475090 | 14D | 4751D0 | `Sexy::ExtractDelayLoad_Background1Resources` |
| 475200 | 14D | 475340 | `Sexy::ExtractDelayLoad_Background2Resources` |
| 475370 | 14D | 4754B0 | `Sexy::ExtractDelayLoad_Background3Resources` |
| 4754E0 | 201 | 475620 | `Sexy::ExtractDelayLoad_Background4Resources` |
| 475700 | F3 | 475840 | `Sexy::ExtractDelayLoad_Background5Resources` |
| 475810 | F3 | 475950 | `Sexy::ExtractDelayLoad_Background6Resources` |
| 475920 | 14D | 475A60 | `Sexy::ExtractDelayLoad_BackgroundUnsoddedResources` |
| 475A90 | 30F | 475BD0 | `Sexy::ExtractDelayLoad_ChallengeScreenResources` |
| 475DC0 | 454 | 475F00 | `Sexy::ExtractDelayLoad_CreditsResources` |
| 476230 | 99 | 476370 | `Sexy::ExtractDelayLoad_GreenHouseGardenResources` |
| 4762F0 | 99 | 476430 | `Sexy::ExtractDelayLoad_GreenHouseOverlayResources` |
| 4763B0 | 99 | 4764F0 | `Sexy::ExtractDelayLoad_MushroomGardenResources` |
| 476470 | 8AF | 4765B0 | `Sexy::ExtractDelayLoad_StoreResources` |
| 476D40 | 8 | 476E80 | `Sexy::ExtractDelayLoad_TreeOfWisdomResources` |
| 476D50 | 99 | 476E90 | `Sexy::ExtractDelayLoad_ZombieFinalNoteResources` |
| 476E10 | 99 | 476F50 | `Sexy::ExtractDelayLoad_ZombieNoteResources` |
| 476ED0 | 99 | 477010 | `Sexy::ExtractDelayLoad_ZombieNote1Resources` |
| 476F90 | 99 | 4770D0 | `Sexy::ExtractDelayLoad_ZombieNote2Resources` |
| 477050 | 99 | 477190 | `Sexy::ExtractDelayLoad_ZombieNote3Resources` |
| 477110 | 99 | 477250 | `Sexy::ExtractDelayLoad_ZombieNote4Resources` |
| 4771D0 | 99 | 477310 | `Sexy::ExtractDelayLoad_ZombieNoteHelpResources` |
| 477290 | 14D | 4773D0 | `Sexy::ExtractDelayLoad_ZombiquariumResources` |
| 477400 | 14D | 477540 | `Sexy::ExtractInitResources` |
| 477570 | 313 | 4776B0 | `Sexy::ExtractLoaderBarResources` |
| 4778A0 | 548 | 4779E0 | `Sexy::ExtractLoadingFontsResources` |
| 477E10 | 5A2B | 477F50 | `Sexy::ExtractLoadingImagesResources` |
| 47D860 | 21F9 | 47D9A0 | `Sexy::ExtractLoadingSoundsResources` |
| 47FA80 | 14F | 47FBC0 | `GetIdByVariable` |
| 47FBD0 | 78 | 47FD10 | `std::_Tree<std::_Tmap_traits<std::string, int>>::find` |
| 47FC50 | 7B | 47FD90 | `std::map<int, int>::operator[]` |
| 47FCD0 | 35 | 47FE10 | `std::_Tree<std::_Tmap_traits<int, int>>::clear` |
| 47FD10 | 73 | 47FE50 | `std::_Tree<std::_Tmap_traits<int, int>>::find` |
| 47FD90 | 28 | 47FED0 | `std::less<std::string>::operator()` |
| 47FDC0 | 38 | 47FF00 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Tidy` |
| 47FE00 | 1C6 | 47FF40 | `std::_Tree<std::_Tmap_traits<int, int>>::insert` |
| 47FFD0 | 37 | 480110 | `std::_Tree<std::_Tmap_traits<int, int>>::lower_bound` |
| 480010 | 46 | 480150 | `std::_Tree<std::_Tmap_traits<int, int>>::_Tidy` |
| 480060 | 15F | 4801A0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::insert` |
| 4801C0 | C7 | 480300 | `std::_Tree<std::_Tmap_traits<std::string, int>>::erase` |
| 480290 | 1E5 | 4803D0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Insert` |
| 480480 | 8A | 4805C0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Lbound` |
| 480510 | B2 | 480650 | `std::_Tree<std::_Tmap_traits<int, int>>::insert` |
| 4805D0 | B7 | 480710 | `std::_Tree<std::_Tmap_traits<int, int>>::erase` |
| 480690 | 212 | 4807D0 | `std::_Tree<std::_Tmap_traits<int, int>>::_Insert` |
| 4808B0 | 2E0 | 4809F0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::erase` |
| 480B90 | 4C | 5149F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Lrotate` |
| 480BE0 | 50 | 514A40 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Rrotate` |
| 480C30 | 37 | 480CD0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Buynode` |
| 480C70 | 99 | 480D10 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Buynode` |
| 480D20 | 2C2 | 480DC0 | `std::_Tree<std::_Tmap_traits<int, int>>::erase` |
| 480FF0 | 45 | 481090 | `std::_Tree<std::_Tmap_traits<int, int>>::_Lrotate` |
| 481040 | 49 | 4810E0 | `std::_Tree<std::_Tmap_traits<int, int>>::_Rrotate` |
| 481090 | 37 | 481130 | `std::_Tree<std::_Tmap_traits<int, int>>::_Buynode` |
| 4810D0 | 56 | 481170 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Erase` |
| 481130 | 13 | 4811F0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Min` |
| 481150 | 61 | 481300 | `std::_Tree<std::_Tmap_traits<int, int>>::const_iterator::_Inc` |
| 4811C0 | 4E | 514E50 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Node>` |
| 481210 | 51 | 481370 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::_Node>` |
| 481270 | 9A | 4813D0 | `SaveGameContext::SyncBytes` |
| 481310 | 46 | 481470 | `SaveGameContext::SyncInt` |
| 481360 | 9C | 4814C0 | `SaveGameContext::SyncReanimationDef` |
| 481400 | 89 | 481560 | `SaveGameContext::SyncParticleDef` |
| 481490 | 91 | 4815F0 | `SaveGameContext::SyncTrailDef` |
| 481530 | 76 | 481690 | `SaveGameContext::SyncImage` |
| 4815B0 | AA | 481710 | `SyncDataIDList` |
| 481660 | BB | 4817C0 | `SyncParticleEmitter` |
| 481720 | 6D | 481880 | `SyncParticleSystem` |
| 481790 | DE | 4818F0 | `SyncReanimation` |
| 481870 | 30C | 4819D0 | `SyncBoard` |
| 481B80 | 2FC | 481CE0 | `FixBoardAfterLoad` |
| 481E80 | DC | 481FE0 | `LawnLoadGame` |
| 481F60 | 5 | 4820C0 | `SaveGameContext::~SaveGameContext` |
| 481F70 | B5 | 4820D0 | `LawnSaveGame` |
| 482030 | EE | 482190 | `SyncDataArray<Zombie>` |
| 482120 | EE | 482280 | `SyncDataArray<Plant>` |
| 482210 | EE | 482370 | `SyncDataArray<Projectile>` |
| 482300 | EE | 482460 | `SyncDataArray<Coin>` |
| 4823F0 | F1 | 482550 | `SyncDataArray<LawnMower>` |
| 4824F0 | EE | 482650 | `SyncDataArray<GridItem>` |
| 4825E0 | EB | 482740 | `SyncDataArray<TodParticleSystem>` |
| 4826D0 | EE | 482830 | `SyncDataArray<TodParticleEmitter>` |
| 4827C0 | EE | 482920 | `SyncDataArray<TodParticle>` |
| 4828B0 | EE | 482A10 | `SyncDataArray<Attachment>` |
| 4829A0 | 1D9 | 482B00 | `ImitaterDialog::ImitaterDialog` |
| 482B80 | 4A | 482CE0 | `` ImitaterDialog::`scalar deleting destructor' `` |
| 482BD0 | 9B | 482D30 | `ImitaterDialog::SeedHitTest` |
| 482C70 | 7A | 482DD0 | `ImitaterDialog::UpdateCursor` |
| 482CF0 | 15 | 482E50 | `ImitaterDialog::Update` |
| 482D10 | 43 | 482E70 | `ImitaterDialog::GetSeedPosition` |
| 482D60 | 16A | 482EC0 | `ImitaterDialog::Draw` |
| 482ED0 | 233 | 483030 | `ImitaterDialog::ShowToolTip` |
| 483110 | FF | 483270 | `ImitaterDialog::MouseDown` |
| 483210 | BCF | 483380 | `SeedChooserScreen::SeedChooserScreen` |
| 483DE0 | 1E | 483F50 | `` SeedChooserScreen::`scalar deleting destructor' `` |
| 483E00 | 2AB | 483F70 | `SeedChooserScreen::CrazyDavePickSeeds` |
| 4840B0 | 1D6 | 484220 | `SeedChooserScreen::Has7Rows` |
| 484290 | 71 | 484400 | `SeedChooserScreen::GetSeedPositionInChooser` |
| 484310 | 41 | 484480 | `SeedChooserScreen::GetSeedPositionInBank` |
| 484360 | 10B | 4844D0 | `SeedChooserScreen::~SeedChooserScreen` |
| 484470 | 34 | 4845E0 | `SeedChooserScreen::SeedNotRecommendedToPick` |
| 4844B0 | 1F | 484620 | `SeedChooserScreen::SeedNotAllowedToPick` |
| 4844D0 | 41 | 484640 | `SeedChooserScreen::SeedNotAllowedDuringTrial` |
| 484520 | 59F | 484690 | `SeedChooserScreen::Draw` |
| 484AC0 | 396 | 484C30 | `SeedChooserScreen::UpdateViewLawn` |
| 484E60 | 69 | 484FD0 | `SeedChooserScreen::LandFlyingSeed` |
| 484ED0 | 151 | 485040 | `SeedChooserScreen::UpdateCursor` |
| 485030 | 19D | 4851A0 | `SeedChooserScreen::Update` |
| 4851D0 | 29 | 485340 | `SeedChooserScreen::DisplayRepickWarningDialog` |
| 485200 | 54 | 485370 | `SeedChooserScreen::FlyersAreComing` |
| 485260 | 4E | 4853D0 | `SeedChooserScreen::FlyProtectionCurrentlyPlanted` |
| 4852B0 | 1D9 | 485420 | `SeedChooserScreen::CheckSeedUpgrade` |
| 485490 | 3A4 | 485600 | `SeedChooserScreen::OnStartButton` |
| 485840 | 1F8 | 4859B0 | `SeedChooserScreen::PickRandomSeeds` |
| 485A40 | 1D0 | 485BB0 | `SeedChooserScreen::ButtonDepress` |
| 485C10 | 96 | 485D80 | `SeedChooserScreen::SeedHitTest` |
| 485CB0 | 62 | 485E20 | `SeedChooserScreen::FindSeedInBank` |
| 485D20 | 19B | 485E90 | `SeedChooserScreen::ClickedSeedInBank` |
| 485EC0 | 11C | 486030 | `SeedChooserScreen::ClickedSeedInChooser` |
| 485FE0 | 4A8 | 486150 | `SeedChooserScreen::ShowToolTip` |
| 486490 | 26 | 486600 | `SeedChooserScreen::CancelLawnView` |
| 4864C0 | A7 | 486630 | `SeedChooserScreen::MouseUp` |
| 486570 | 8C | 4866E0 | `SeedChooserScreen::UpdateImitaterButton` |
| 486600 | 56A | 486770 | `SeedChooserScreen::MouseDown` |
| 486B70 | 33 | 486CE0 | `SeedChooserScreen::PickedPlantType` |
| 486BB0 | 15C | 486D20 | `SeedChooserScreen::CloseSeedChooser` |
| 486D10 | 14 | 486E80 | `SeedChooserScreen::KeyDown` |
| 486D30 | 68 | 486EA0 | `SeedChooserScreen::KeyChar` |
| 486DA0 | 154 | 486F10 | `SeedChooserScreen::UpdateAfterPurchase` |
| 486F00 | 113 | 487070 | `SeedPacket::PickNextSlotMachineSeed` |
| 487020 | BF | 487190 | `SeedPacket::FlashIfReady` |
| 4870E0 | 12A | 487250 | `SeedPacket::Update` |
| 487210 | 36E | 487380 | `SeedPacketDrawSeed` |
| 487580 | B2C | 4876F0 | `DrawSeedPacket` |
| 4880B0 | 2DA | 488220 | `SeedPacket::Draw` |
| 488390 | 8F | 488500 | `SeedPacket::CanPickUp` |
| 488420 | 92B | 488590 | `SeedPacket::MouseDown` |
| 488D50 | C4 | 488EC0 | `SeedPacket::WasPlanted` |
| 488E20 | 63 | 488F90 | `SeedPacket::MouseHitTest` |
| 488E90 | 622 | 489000 | `SeedBank::SeedBank` |
| 4894C0 | 33B | 489630 | `SeedBank::Draw` |
| 489800 | A1 | 489970 | `SeedBank::MouseHitTest` |
| 4898B0 | 2B | 489A20 | `SeedBank::ContainsPoint` |
| 4898E0 | 6E | 489A50 | `SeedBank::AddSeed` |
| 489950 | 55 | 489AC0 | `SeedBank::RemoveSeed` |
| 4899B0 | 22 | 489B20 | `SeedBank::GetNumSeedsOnConveyorBelt` |
| 4899E0 | 113 | 489B50 | `SeedPacket::SetPacketType` |
| 489B00 | 53 | 489C70 | `SeedBank::UpdateConveyorBelt` |
| 489B60 | 78 | 489CD0 | `SeedBank::UpdateWidth` |
| 489BE0 | 4F | 489D50 | `SeedBank::RefreshAllPackets` |
| 489C30 | 10 | 448C80 | `GameSelectorOverlay::Draw` |
| 489C40 | 1E | 448C90 | `` GameSelectorOverlay::`scalar deleting destructor' `` |
| 489C60 | 862 | 489DA0 | `StoreScreen::StoreScreen` |
| 48A4D0 | 1E | 48A610 | `` StoreScreen::`scalar deleting destructor' `` |
| 48A4F0 | 125 | 48A630 | `StoreScreen::~StoreScreen` |
| 48A620 | 168 | 48A760 | `StoreScreen::GetStoreItemType` |
| 48A790 | 61 | 48A8D0 | `StoreScreen::IsFullVersionOnly` |
| 48A800 | 86 | 48A940 | `StoreScreen::IsComingSoon` |
| 48A890 | FB | 48A9D0 | `StoreScreen::IsItemSoldOut` |
| 48A990 | 178 | 48AAD0 | `StoreScreen::IsItemUnavailable` |
| 48AB10 | 520 | 48AC50 | `StoreScreen::DrawItemIcon` |
| 48B030 | 34E | 48B170 | `StoreScreen::DrawItem` |
| 48B380 | 56B | 48B4C0 | `StoreScreen::Draw` |
| 48B8F0 | 6E | 48BA30 | `StoreScreen::DrawOverlay` |
| 48B960 | 25 | 48BAA0 | `StoreScreen::SetBubbleText` |
| 48B990 | 2D5 | 48BAD0 | `StoreScreen::UpdateMouse` |
| 48BCF0 | 121 | 48BE30 | `StoreScreen::StorePreLoad` |
| 48BE20 | 3F0 | 48BF60 | `StoreScreen::Update` |
| 48C210 | 51 | 48C350 | `StoreScreen::AddedToManager` |
| 48C270 | 5E | 48C3B0 | `StoreScreen::RemovedFromManager` |
| 48C2D0 | 2B | 48C410 | `StoreScreen::ButtonPress` |
| 48C300 | 88 | 48C440 | `StoreScreen::IsPageShown` |
| 48C390 | 112 | 48C4D0 | `StoreScreen::ButtonDepress` |
| 48C4B0 | 21 | 48C5F0 | `StoreScreen::KeyChar` |
| 48C4E0 | A4 | 48C620 | `StoreScreen::GetItemCost` |
| 48C600 | 804 | 48C740 | `StoreScreen::PurchaseItem` |
| 48CE10 | 1DD | 48CF50 | `StoreScreen::AdvanceCrazyDaveDialog` |
| 48CFF0 | 1AC | 48D130 | `StoreScreen::MouseDown` |
| 48D1A0 | BB | 48D2E0 | `StoreScreen::EnableButtons` |
| 48D260 | 10A | 48D3A0 | `StoreScreen::SetupForIntro` |
| 48D370 | 1F4 | 48D4B0 | `TitleScreen::TitleScreen` |
| 48D570 | 1E | 48D6B0 | `` TitleScreen::`scalar deleting destructor' `` |
| 48D590 | 5E | 48D6D0 | `TitleScreen::~TitleScreen` |
| 48D5F0 | 5 | 4064C0 | `AwardScreen::Resize` |
| 48D600 | 574 | 48D730 | `TitleScreen::Draw` |
| 48DB80 | 8EB | 48DCB0 | `TitleScreen::Update` |
| 48E470 | 23 | 48E5A0 | `TitleScreen::AddedToManager` |
| 48E4A0 | 23 | 48E5D0 | `TitleScreen::RemovedFromManager` |
| 48E4D0 | 17 | 48E600 | `TitleScreen::ButtonPress` |
| 48E4F0 | 25 | 48E620 | `TitleScreen::ButtonDepress` |
| 48E520 | 37 | 48E650 | `TitleScreen::MouseDown` |
| 48E560 | 5D | 48E690 | `TitleScreen::KeyDown` |
| 48E5C0 | 12C5 | 48E6F0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |
| 48F890 | F53 | 48F9C0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |
| 4907F0 | 1872 | 490920 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |
| 492070 | 17C1 | 4921A0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |
| 493840 | 2236 | 493970 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |
| 495A80 | 18CE | 495BB0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |
| 497350 | 2346 | 497480 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |
| 4996A0 | E3B | 4997D0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |
| 49A4E0 | 1674 | 49A610 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |
| 49BB60 | F19 | 49BC90 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |
| 49CA80 | 1841 | 49CBB0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |
| 49E2D0 | 180C | 49E400 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |
| 49FAE0 | 21DF | 49FC10 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |
| 4A1CC0 | 1915 | 4A1DF0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |
| 4A35E0 | 2293 | 4A3710 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |
| 4A5880 | A02 | 4A59B0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |
| 4A6290 | D09 | 4A63C0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |
| 4A6FA0 | C96 | 4A70D0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0_ADDITIVE` |
| 4A7C40 | 16B7 | 4A7D70 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |
| 4A9300 | 166D | 4A9430 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1_ADDITIVE` |
| 4AA970 | 15F1 | 4AAAA0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |
| 4ABF70 | 14E8 | 4AC0A0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0_ADDITIVE` |
| 4AD460 | 2042 | 4AD590 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |
| 4AF4B0 | 1F97 | 4AF5E0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1_ADDITIVE` |
| 4B1450 | 16CE | 4B1580 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |
| 4B2B20 | 1671 | 4B2C50 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0_ADDITIVE` |
| 4B41A0 | 2118 | 4B42D0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |
| 4B62C0 | 2100 | 4B63F0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1_ADDITIVE` |
| 4B83C0 | C6F | 4B84F0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |
| 4B9030 | BCF | 4B9160 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0_ADDITIVE` |
| 4B9C00 | 14C7 | 4B9D30 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |
| 4BB0D0 | 1470 | 4BB200 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1_ADDITIVE` |
| 4BC540 | D05 | 4BC670 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |
| 4BD250 | CBD | 4BD380 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0_ADDITIVE` |
| 4BDF10 | 16C1 | 4BE040 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |
| 4BF5E0 | 164A | 4BF710 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1_ADDITIVE` |
| 4C0C30 | 161C | 4C0D60 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |
| 4C2250 | 153A | 4C2380 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0_ADDITIVE` |
| 4C3790 | 2047 | 4C38C0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |
| 4C57E0 | 1EAE | 4C5910 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1_ADDITIVE` |
| 4C7690 | 1701 | 4C77C0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |
| 4C8DA0 | 16A2 | 4C8ED0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0_ADDITIVE` |
| 4CA450 | 2178 | 4CA580 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |
| 4CC5D0 | 1FF9 | 4CC700 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1_ADDITIVE` |
| 4CE5D0 | A66 | 4CE700 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |
| 4CF040 | 1384 | 4CF170 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |
| 4D03D0 | E48 | 4D0500 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |
| 4D1220 | D5B | 4D1350 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND0_ADDITIVE` |
| 4D1F80 | 17C7 | 4D20B0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |
| 4D3750 | 16B4 | 4D3880 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND1_ADDITIVE` |
| 4D4E10 | 172B | 4D4F40 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |
| 4D6540 | 15A9 | 4D6670 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND0_ADDITIVE` |
| 4D7AF0 | 21A7 | 4D7C20 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |
| 4D9CA0 | 2015 | 4D9DD0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND1_ADDITIVE` |
| 4DBCC0 | 183B | 4DBDF0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |
| 4DD500 | 1704 | 4DD630 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND0_ADDITIVE` |
| 4DEC10 | 228E | 4DED40 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |
| 4E0EA0 | 2175 | 4E0FD0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND1_ADDITIVE` |
| 4E3020 | D7C | 4E3150 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |
| 4E3DA0 | CB5 | 4E3ED0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND0_ADDITIVE` |
| 4E4A60 | 1608 | 4E4B90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |
| 4E6070 | 151B | 4E61A0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND1_ADDITIVE` |
| 4E7590 | E4B | 4E76C0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |
| 4E83E0 | D95 | 4E8510 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND0_ADDITIVE` |
| 4E9180 | 17DC | 4E92B0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |
| 4EA960 | 16E0 | 4EAA90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND1_ADDITIVE` |
| 4EC040 | 176E | 4EC170 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |
| 4ED7B0 | 1584 | 4ED8E0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND0_ADDITIVE` |
| 4EED40 | 21C4 | 4EEE70 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |
| 4F0F10 | 1F69 | 4F1040 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND1_ADDITIVE` |
| 4F2E80 | 1864 | 4F2FB0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |
| 4F46F0 | 1765 | 4F4820 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND0_ADDITIVE` |
| 4F5E60 | 2285 | 4F5F90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |
| 4F80F0 | 205D | 4F8220 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND1_ADDITIVE` |
| 4FA150 | A66 | 4FA280 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |
| 4FABC0 | 1384 | 4FACF0 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |
| 4FBF50 | DC3 | 4FC080 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |
| 4FCD20 | 1702 | 4FCE50 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |
| 4FE430 | 1617 | 4FE560 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |
| 4FFA50 | 20F4 | 4FFB80 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |
| 501B50 | 1706 | 501C80 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |
| 503260 | 213E | 503390 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |
| 5053A0 | D06 | 5054D0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |
| 5060B0 | 1529 | 5061E0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |
| 5075E0 | D9F | 507710 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |
| 508380 | 171C | 5084B0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |
| 509AA0 | 165B | 509BD0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |
| 50B100 | 20B9 | 50B230 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |
| 50D1C0 | 1715 | 50D2F0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |
| 50E8E0 | 21A3 | 50EA10 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |
| 510A90 | 5DB | 510BC0 | `Tod_SWTri_AddAllDrawTriFuncs` |
| 511070 | A6 | 5111A0 | `Sexy::ResourceManager::BaseRes::~BaseRes` |
| 511120 | 94 | 511250 | `Sexy::ResourceManager::ImageRes::ImageRes` |
| 5111C0 | 1E | 5112F0 | `` Sexy::ResourceManager::BaseRes::`scalar deleting destructor' `` |
| 5111E0 | 1F | 511310 | `` Sexy::ResourceManager::ImageRes::`scalar deleting destructor' `` |
| 511200 | 81 | 511330 | `Sexy::ResourceManager::BaseRes::BaseRes` |
| 511290 | 114 | 5113C0 | `Sexy::ResourceManager::ImageRes::~ImageRes` |
| 5113B0 | 2C | 5114E0 | `TodGetCurrentLevelName` |
| 5113E0 | 3 | 511510 | `TodAppHasUsedCheatKeys` |
| 5113F0 | 47 | 511520 | `TodPickArrayItemFromWeightedArray` |
| 511440 | 4A | 511570 | `TodPickFromWeightedGridArray` |
| 511490 | E6 | 5115C0 | `TodCalcSmoothWeight` |
| 511580 | 133 | 5116B0 | `TodPickFromSmoothArray` |
| 5116C0 | CB | 5117F0 | `TodUpdateSmoothArrayPick` |
| 511790 | 21 | 5118C0 | `TodCurveS` |
| 5117C0 | 73 | 5118F0 | `TodCurveInvQuadS` |
| 511840 | 38 | 511970 | `TodCurveBounce` |
| 511880 | 145 | 5119B0 | `TodCurveEvaluate` |
| 511A00 | 64 | 511B30 | `TodCurveEvaluateClamped` |
| 511A70 | 4D | 511BA0 | `TodAnimateCurveFloatTime` |
| 511AC0 | 42 | 511BF0 | `TodAnimateCurveFloat` |
| 511B10 | 69 | 511C40 | `TodAnimateCurve` |
| 511B80 | 29 | 511CB0 | `RandRangeFloat` |
| 511BB0 | A7 | 511CE0 | `TodDrawString` |
| 511C60 | BB | 511D90 | `TodDrawImageCelScaled` |
| 511D20 | 71B | 511E50 | `TodDrawStringMatrix` |
| 512440 | 51 | 512570 | `TodDrawImageCelF` |
| 5124A0 | 7F | 5125D0 | `TodScaleRotateTransformMatrix` |
| 512520 | 16C | 512650 | `TodBltMatrix` |
| 512690 | BC | 5127C0 | `TodDrawImageCelCenterScaledF` |
| 512750 | C9 | 512880 | `TodDrawImageCelScaledF` |
| 512820 | B2 | 512950 | `TodDrawImageScaledF` |
| 5128E0 | A8 | 512A10 | `TodDrawImageCenterScaledF` |
| 512990 | 19B | 512AC0 | `AverageNearByPixels` |
| 512B30 | 9D | 512C60 | `FixPixelsOnAlphaEdgeForBlending` |
| 512BD0 | 118 | 512D00 | `SexyMatrix3Inverse` |
| 512CF0 | FC | 512E20 | `SexyMatrix3Multiply` |
| 512DF0 | 5B | 512F20 | `GetFlashingColor` |
| 512E50 | 94 | 512F80 | `ColorAdd` |
| 512EF0 | 2E | 513020 | `ColorComponentMultiply` |
| 512F20 | CF | 513050 | `ColorsMultiply` |
| 512FF0 | 14 | 513120 | `TodLoadResources` |
| 513010 | EB | 513140 | `TodResourceManager::TodLoadResources` |
| 513100 | C8 | 513230 | `TodResourceManager::AddImageToMap` |
| 5131D0 | 23B | 513330 | `TodResourceManager::TodLoadNextResource` |
| 513410 | 8B | 513570 | `FindGlobalAllocator` |
| 5134A0 | 52 | 513600 | `FreeGlobalAllocators` |
| 513500 | BF | 513660 | `TodReplaceString` |
| 5135C0 | C8 | 513720 | `TodReplaceNumberString` |
| 513690 | B2 | 5137F0 | `TodIsPointInPolygon` |
| 513750 | 68 | 5138B0 | `std::_Tree<std::_Tmap_traits<char, int>>::find` |
| 5137C0 | 91 | 513920 | `std::map<char, Sexy::TRect<int>>::operator[]` |
| 513860 | 26 | 5139C0 | `std::vector<int>::~vector<int>` |
| 513890 | F8 | 5139F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::insert` |
| 513990 | 15F | 513AF0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::insert` |
| 513AF0 | 1D | 513C50 | `std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>::operator!=` |
| 513B10 | 3AB | 513C70 | `std::string::replace` |
| 513EC0 | 1C0 | 514020 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::insert` |
| 514080 | 1DC | 5141E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Insert` |
| 514260 | 1DC | 5143C0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Insert` |
| 514440 | DC | 5145D0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::insert` |
| 514520 | 1E9 | 5146B0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Insert` |
| 514710 | 4C | 5148A0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Lrotate` |
| 514760 | 50 | 5148F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Rrotate` |
| 5147B0 | 8B | 514940 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Buynode` |
| 514860 | 96 | 514A90 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Buynode` |
| 514910 | 24 | 5145A0 | `std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>::operator++` |
| 514940 | 4C | 514B40 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Lrotate` |
| 514990 | 50 | 514B90 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Rrotate` |
| 5149E0 | 4D | 514BE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Buynode` |
| 514A30 | 77 | 514C30 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::const_iterator::_Dec` |
| 514AB0 | 77 | 481210 | `std::_Tree<std::_Tmap_traits<std::string, int>>::const_iterator::_Dec` |
| 514B30 | 61 | 481290 | `std::_Tree<std::_Tmap_traits<std::string, int>>::const_iterator::_Inc` |
| 514BA0 | 1C | 514CB0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Max` |
| 514BC0 | 1C | 4811D0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Max` |
| 514BE0 | 77 | 514CD0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::const_iterator::_Dec` |
| 514C60 | 61 | 514D50 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::const_iterator::_Inc` |
| 514CD0 | 1C | 514DC0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Max` |
| 514CF0 | 13 | 514DE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Min` |
| 514D10 | 4B | 514E00 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Node>` |
| 514D60 | 2D | 514EA0 | `TodErrorMessageBox` |
| 514D90 | 9E | 514ED0 | `FoleyTypeData::FoleyTypeData` |
| 514E30 | 6D | 514F70 | `SoundSystemReleaseFinishedInstances` |
| 514EA0 | 3C | 514FE0 | `SoundSystemHasFoleyPlayedTooRecently` |
| 514EE0 | 216 | 515020 | `TodFoley::PlayFoleyPitch` |
| 515100 | 44 | 515240 | `TodFoley::PlayFoley` |
| 515150 | 40 | 515290 | `TodFoley::StopFoley` |
| 515190 | 11B | 5152D0 | `TodFoley::GamePause` |
| 5152B0 | 67 | 5153F0 | `TodFoley::CancelPausedFoley` |
| 515320 | 40 | 515460 | `TodFoley::ApplyMusicVolume` |
| 515360 | B3 | 5154A0 | `TodFoley::RehookupSoundWithMusicVolume` |
| 515420 | 36 | 515560 | `TodFoley::IsFoleyPlaying` |
| 515460 | 1C | 5155A0 | `ParticleFieldConstructor` |
| 515480 | 52 | 5155C0 | `TodEmitterDefinitionConstructor` |
| 5154E0 | 19 | 515620 | `TodParticleDefinitionConstructor` |
| 515500 | 697 | 515640 | `TodParticleLoadADef` |
| 515BA0 | 144 | 515CE0 | `TodParticleLoadDefinitions` |
| 515CF0 | 5B | 515E30 | `TodParticleFreeDefinitions` |
| 515D50 | DF | 515E90 | `TodParticleSystem::TodParticleInitializeFromDef` |
| 515E30 | 14D | 515F70 | `TodParticleEmitter::TodEmitterInitialize` |
| 515F80 | 93 | 5160C0 | `TodParticleSystem::ParticleSystemDie` |
| 516020 | 686 | 516160 | `TodParticleEmitter::SpawnParticle` |
| 5166B0 | 2F | 5167F0 | `FloatTrackEvaluateFromLastTime` |
| 5166E0 | 524 | 516820 | `TodParticleEmitter::UpdateParticleField` |
| 516C30 | FC | 516D70 | `TodParticleEmitter::UpdateSystemField` |
| 516D30 | 8C | 516E70 | `TodParticleEmitter::CrossFadeParticleToName` |
| 516DC0 | 260 | 516F00 | `TodParticleEmitter::UpdateParticle` |
| 517020 | 155 | 517160 | `TodParticleEmitter::UpdateSpawning` |
| 517180 | 37 | 5172C0 | `TodParticleEmitter::DeleteNonCrossFading` |
| 5171C0 | 6B | 517300 | `TodParticleEmitter::DeleteAll` |
| 517230 | 6D | 517370 | `TodParticleSystem::Update` |
| 5172A0 | A6 | 5173E0 | `TodParticleEmitter::CrossFadeParticle` |
| 517350 | BE | 517490 | `TodParticleEmitter::DeleteParticle` |
| 517410 | 147 | 517550 | `TodParticleEmitter::Update` |
| 517560 | 776 | 5176A0 | `TodParticleEmitter::GetRenderParams` |
| 517CE0 | 3E5 | 517E20 | `RenderParticle` |
| 5180D0 | 15C | 518210 | `TodParticleEmitter::DrawParticle` |
| 518230 | 2D | 518370 | `TodParticleSystem::Draw` |
| 518260 | 99 | 5183A0 | `TodParticleEmitter::Draw` |
| 518300 | 40 | 518440 | `TodParticleSystem::SystemMove` |
| 518340 | DA | 518480 | `TodParticleEmitter::SystemMove` |
| 518420 | 65 | 518560 | `TodParticleSystem::OverrideColor` |
| 518490 | 29 | 5185D0 | `TodParticleSystem::OverrideExtraAdditiveDraw` |
| 5184C0 | 29 | 518600 | `TodParticleSystem::OverrideImage` |
| 5184F0 | 31 | 518630 | `TodParticleSystem::OverrideScale` |
| 518530 | 51 | 518670 | `TodParticleSystem::FindEmitterDefByName` |
| 518590 | BF | 5186D0 | `TodParticleEmitter::CrossFadeEmitter` |
| 518650 | DC | 518790 | `TodParticleSystem::CrossFade` |
| 518730 | 8A | 518870 | `TodParticleHolder::~TodParticleHolder` |
| 5187C0 | 9B | 518900 | `TodParticleHolder::InitializeHolder` |
| 518860 | C4 | 5189A0 | `TodParticleHolder::DisposeHolder` |
| 518930 | 5D | 518A70 | `TodParticleHolder::AllocParticleSystem` |
| 518990 | 71 | 518AD0 | `TodList<ParticleID>::AddHead` |
| 518A10 | 74 | 445210 | `TodList<DefMap*>::AddTail` |
| 518A90 | 33 | 518B50 | `TodList<ParticleEmitterID>::RemoveAll` |
| 518AD0 | 8B | 518B90 | `DataArray<TodParticleSystem>::DataArrayAlloc` |
| 518B60 | 8E | 518C20 | `DataArray<TodParticleEmitter>::DataArrayAlloc` |
| 518BF0 | 7B | 518CB0 | `DataArray<TodParticle>::DataArrayAlloc` |
| 518C70 | 28 | 518D30 | `DataArray<TodParticle>::DataArrayTryToGet` |
| 518CA0 | 70 | 518D60 | `GetPakPtr` |
| 518D10 | 6B | 518DD0 | `p_fopen` |
| 518D80 | 11C | 518E40 | `TodStringListReadName` |
| 518EA0 | 45 | 518F60 | `TodStringRemoveReturnChars` |
| 518EF0 | C6 | 518FB0 | `TodStringListReadValue` |
| 518FC0 | 1B9 | 519080 | `TodStringListReadItems` |
| 519180 | 141 | 519240 | `TodStringListReadFile` |
| 5192D0 | 73 | 519390 | `TodStringListLoad` |
| 519350 | 10B | 519410 | `TodStringListFind` |
| 519460 | AE | 519520 | `TodStringTranslate` |
| 519510 | E8 | 5195D0 | `TodStringTranslate` |
| 519600 | ED | 5196C0 | `TodStringListExists` |
| 5196F0 | BC | 5197B0 | `TodWriteStringSetFormat` |
| 5197B0 | 2C9 | 519870 | `TodWriteString` |
| 519A90 | 4E4 | 519B50 | `TodDrawStringWrappedHelper` |
| 519F80 | 102 | 51A040 | `TodDrawStringWrapped` |
| 51A090 | 27 | 51A150 | `std::wstring::~wstring` |
| 51A0C0 | 78 | 51A180 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::find` |
| 51A140 | 1F4 | 51A200 | `std::string::replace` |
| 51A340 | 4F | 51A400 | `std::wstring::_Tidy` |
| 51A390 | 8A | 51A450 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Lbound` |
| 51A420 | 1B | 51A4E0 | `_wmemcpy_s` |
| 51A440 | 23 | 51A500 | `std::wstring::_Eos` |
| 51A470 | 1D4 | 51A530 | `ToolTipWidget::GetLines` |
| 51A650 | 1BB | 51A710 | `ToolTipWidget::CalculateSize` |
| 51A810 | 7E | 51A8D0 | `ToolTipWidget::SetLabel` |
| 51A890 | 7D | 51A950 | `ToolTipWidget::SetTitle` |
| 51A910 | 7E | 51A9D0 | `ToolTipWidget::SetWarningText` |
| 51A990 | 3E0 | 51AA50 | `ToolTipWidget::Draw` |
| 51AD70 | 39 | 51B050 | `std::vector<std::string>::~vector<std::string>` |
| 51ADB0 | 21 | 51AE30 | `std::vector<std::string>::size` |
| 51ADE0 | 38 | 51AE60 | `std::vector<std::string>::operator[]` |
| 51AE20 | A6 | 51AEA0 | `std::vector<std::string>::push_back` |
| 51AED0 | B1 | 51AF50 | `std::vector<std::string>::insert` |
| 51AF90 | 3C | 51B010 | `std::vector<std::string>::_Buy` |
| 51AFD0 | 26 | 51B090 | `std::vector<std::string>::_Ufill` |
| 51B000 | 202 | 51B0C0 | `std::vector<std::string>::_Insert_n` |
| 51B310 | 70 | 51B3D0 | `std::vector<std::string>::_Xlen` |
| 51B390 | 55 | 51B450 | `std::_Allocate<std::string>` |
| 51B3F0 | 23 | 51B4B0 | `std::vector<std::string>::_Umove<std::string*>` |
| 51B420 | 1C | 51B4E0 | `std::fill<std::string*, std::string>` |
| 51B440 | 4E | 51B500 | `stdext::_Unchecked_move_backward<std::string*, std::string*>` |
| 51B490 | 6B | 51B550 | `std::_Uninit_fill_n<std::string*, unsigned int, std::string, std::allocator<std::string>>` |
| 51B530 | 39 | 51B5F0 | `std::_Destroy_range<std::string, std::allocator<std::string>>` |
| 51B570 | 22 | 513300 | `std::allocator<std::string>::destroy` |
| 51B5A0 | D4 | 51B630 | `std::_Uninit_move<std::string*, std::string*, std::allocator<std::string>>` |
| 51B6C0 | 69 | 51B750 | `std::_Move_backward_opt<std::string*, std::string*, std::forward_iterator_tag>` |
| 51B730 | 2D | 51B7C0 | `TrailDefinition::TrailDefinition` |
| 51B760 | 37 | 51B7F0 | `TrailDefinitionConstructor` |
| 51B7A0 | 124 | 51B830 | `TrailLoadADef` |
| 51B8D0 | 149 | 51B960 | `TrailLoadDefinitions` |
| 51BA20 | 77 | 51BAB0 | `TrailFreeDefinitions` |
| 51BAA0 | CA | 51BB30 | `Trail::AddPoint` |
| 51BB70 | 36 | 51BC00 | `Trail::Update` |
| 51BBB0 | 190 | 51BC40 | `Trail::GetNormalAtPoint` |
| 51BD40 | 6A0 | 51BDD0 | `Trail::Draw` |
| 51C3E0 | 55 | 51C470 | `TypingCheck::TypingCheck` |
| 51C440 | 3C | 51C4D0 | `TypingCheck::SetPhrase` |
| 51C480 | 85 | 51C510 | `TypingCheck::AddChar` |
| 51C510 | F9 | 51C5A0 | `TypingCheck::Check` |
| 51C610 | 29 | 51C6A0 | `std::string::string` |
| 51C640 | 8F | 51C6D0 | `std::string::assign` |
| 51C6D0 | 3 | 483370 | `ImitaterDialog::MouseUp` |
| 51C6E0 | 452 | 51C760 | `UserDialog::UserDialog` |
| 51CB40 | 1E | 51CBC0 | `` UserDialog::`scalar deleting destructor' `` |
| 51CB60 | 9E | 51CBE0 | `UserDialog::~UserDialog` |
| 51CC00 | 9A | 51CC80 | `UserDialog::Resize` |
| 51CCA0 | 12 | 51CD20 | `UserDialog::GetPreferredHeight` |
| 51CCC0 | 79 | 51CD40 | `UserDialog::AddedToManager` |
| 51CD40 | 41 | 51CDC0 | `UserDialog::RemovedFromManager` |
| 51CD90 | 58 | 51CE10 | `UserDialog::GetSelName` |
| 51CDF0 | D5 | 51CE70 | `UserDialog::FinishDeleteUser` |
| 51CED0 | 5 | 51CF50 | `UserDialog::Draw` |
| 51CEE0 | 3E | 51CF60 | `UserDialog::ListClicked` |
| 51CF20 | B3 | 51CFA0 | `UserDialog::ButtonDepress` |
| 51CFE0 | 18 | 51D060 | `UserDialog::EditWidgetText` |
| 51D000 | 16 | 51D080 | `UserDialog::AllowChar` |
| 51D020 | 37 | 51D0A0 | `std::operator!=<char,std::char_traits<char>,std::allocator<char>>` |
| 51D060 | 2B | 51D0E0 | `ZenGarden::DrawPottedPlantIcon` |
| 51D090 | 28A | 51D110 | `ZenGarden::DrawPottedPlant` |
| 51D320 | 218 | 51D3A0 | `ZenGarden::PlacePottedPlant` |
| 51D540 | 6E | 51D5C0 | `ZenGarden::RemovePottedPlant` |
| 51D5B0 | 78 | 51D630 | `ZenGarden::ZenGardenInitLevel` |
| 51D630 | 52 | 51D6B0 | `ZenGarden::PlantCanHaveChocolate` |
| 51D690 | 27 | 51D710 | `ZenGarden::CanDropChocolate` |
| 51D6C0 | 61 | 51D740 | `ZenGarden::IsZenGardenFull` |
| 51D730 | 103 | 51D7B0 | `ZenGarden::FindOpenZenGardenSpot` |
| 51D840 | A8 | 51D8C0 | `ZenGarden::AddPottedPlant` |
| 51D8F0 | 8A | 51D970 | `ZenGarden::GetPlantSellPrice` |
| 51D980 | 539 | 51DA00 | `ZenGarden::MouseDownWithMoneySign` |
| 51DEC0 | 1C1 | 51DF40 | `ZenGarden::PlantFertilized` |
| 51E090 | 17E | 51E110 | `ZenGarden::PlantFulfillNeed` |
| 51E210 | 5C | 51E290 | `ZenGarden::PlantsNeedWater` |
| 51E270 | 2F | 51E2F0 | `ZenGarden::PlantCanBeWatered` |
| 51E2A0 | 64 | 51E320 | `ZenGarden::CountPlantsNeedingFertilizer` |
| 51E310 | 35 | 51E390 | `ZenGarden::AllPlantsHaveBeenFertilized` |
| 51E350 | 18D | 51E3D0 | `ZenGarden::PlantWatered` |
| 51E4E0 | 1C7 | 51E560 | `ZenGarden::UpdatePlantEffectState` |
| 51E6B0 | A8 | 51E730 | `ZenGarden::AddHappyEffect` |
| 51E760 | A9 | 51E7E0 | `ZenGarden::RemoveHappyEffect` |
| 51E810 | 72 | 51E890 | `ZenGarden::WasPlantNeedFulfilledToday` |
| 51E890 | 72 | 51E910 | `ZenGarden::PlantShouldRefreshNeed` |
| 51E910 | 97 | 51E990 | `ZenGarden::UpdatePlantNeeds` |
| 51E9B0 | 13D | 51EA30 | `ZenGarden::GetPlantsNeed` |
| 51EAF0 | 6AA | 51EB70 | `ZenGarden::MouseDownWithFeedingTool` |
| 51F1A0 | 7A | 51F220 | `ZenGarden::FeedChocolateToPlant` |
| 51F220 | 2DD | 51F2A0 | `ZenGarden::DoFeedingTool` |
| 51F500 | 17B | 51F580 | `ZenGarden::MouseDownWithTool` |
| 51F680 | 246 | 51F700 | `ZenGarden::MovePlant` |
| 51F8D0 | 1EF | 51F950 | `ZenGarden::PlantPottedDrawHeightOffset` |
| 51FAC0 | 183 | 51FB40 | `ZenGarden::AddStinky` |
| 51FC50 | 44F | 51FCD0 | `ZenGarden::StinkyPickGoal` |
| 5200A0 | A1 | 520120 | `ZenGarden::StinkyWakeUp` |
| 520150 | 69 | 5201D0 | `ZenGarden::StinkyStartFallingAsleep` |
| 5201C0 | 192 | 520240 | `ZenGarden::StinkyFinishFallingAsleep` |
| 520360 | 8D | 5203E0 | `ZenGarden::UpdateStinkyMotionTrail` |
| 5203F0 | 81 | 520470 | `ZenGarden::StinkyAnimRateUpdate` |
| 520480 | 5BB | 520500 | `ZenGarden::StinkyUpdate` |
| 520A40 | 64 | 520AC0 | `ZenGarden::ZenToolUpdate` |
| 520AB0 | 1B8 | 520B30 | `ZenGarden::ZenGardenUpdate` |
| 520C70 | 3F | 520CF0 | `ZenGarden::GetStinky` |
| 520CB0 | 3B8 | 520D30 | `ZenGarden::GotoNextGarden` |
| 521070 | 18B | 5210F0 | `ZenGarden::MouseDownWithFullWheelBarrow` |
| 521200 | 89 | 521280 | `ZenGarden::MouseDownWithEmptyWheelBarrow` |
| 521290 | 33 | 521310 | `ZenGarden::GetPottedPlantInWheelbarrow` |
| 5212D0 | 76 | 521350 | `ZenGarden::PixelToGridX` |
| 521350 | 76 | 5213D0 | `ZenGarden::PixelToGridY` |
| 5213D0 | 62 | 521450 | `ZenGarden::GridToPixelX` |
| 521440 | 62 | 5214C0 | `ZenGarden::GridToPixelY` |
| 5214B0 | 12D | 521530 | `ZenGarden::DrawBackdrop` |
| 5215E0 | 133 | 521660 | `ZenGarden::ShowTutorialArrowOnWateringCan` |
| 521720 | E0 | 5217A0 | `ZenGarden::AdvanceCrazyDaveDialog` |
| 521800 | 239 | 521880 | `ZenGarden::MouseDownZenGarden` |
| 521A40 | 1FC | 521AC0 | `ZenGarden::SetPlantAnimSpeed` |
| 521C40 | 76 | 521CC0 | `ZenGarden::PlantGetMinutesSinceHappy` |
| 521CC0 | 12E | 521D40 | `ZenGarden::PlantUpdateProduction` |
| 521DF0 | BC | 521E70 | `ZenGarden::PottedPlantUpdate` |
| 521EB0 | 9A | 521F30 | `ZenGarden::DrawPlantOverlay` |
| 521F60 | A9 | 521FE0 | `ZenGarden::WakeStinky` |
| 522010 | 27 | 522090 | `ZenGarden::IsStinkyHighOnChocolate` |
| 522040 | 43 | 5220C0 | `ZenGarden::ShouldStinkyBeAwake` |
| 522090 | 1B9 | 522110 | `ZenGarden::OpenStore` |
| 522250 | DD | 5222D0 | `ZenGarden::SetupForZenTutorial` |
| 522330 | 37 | 5223B0 | `ZenGarden::PickRandomSeedType` |
| 522370 | 11E | 5223F0 | `ZenGarden::LeaveGarden` |
| 522490 | 62 | 522510 | `Zombie::Zombie` |
| 522500 | 1ABE | 522580 | `Zombie::ZombieInitialize` |
| 523FC0 | 69 | 524040 | `Zombie::SetupDoorArms` |
| 524030 | 160 | 5240B0 | `Zombie::SetupReanimLayers` |
| 524190 | 64 | 524210 | `Zombie::ShowDoorArms` |
| 524200 | 88 | 524280 | `Zombie::ReanimIgnoreClipRect` |
| 524290 | 58 | 524310 | `Zombie::ReanimReenableClipping` |
| 5242F0 | FF | 524370 | `Zombie::LoadPlainZombieReanim` |
| 5243F0 | 11A | 524470 | `Zombie::LoadReanim` |
| 524510 | 107 | 524590 | `Zombie::CountBungeesTargetingSunFlowers` |
| 524620 | 2C7 | 5246A0 | `Zombie::PickBungeeZombieTarget` |
| 5248F0 | F2 | 524970 | `Zombie::BungeeDropZombie` |
| 5249F0 | 1F1 | 524A70 | `Zombie::PickRandomSpeed` |
| 524BF0 | F4 | 524C70 | `Zombie::BungeeStealTarget` |
| 524CF0 | 173 | 524D70 | `Zombie::BungeeLiftTarget` |
| 524E70 | 281 | 524EF0 | `Zombie::BungeeLanding` |
| 525100 | 1CD | 525180 | `Zombie::UpdateZombieBungee` |
| 5252D0 | 102 | 525350 | `Zombie::PogoBreak` |
| 5253E0 | 13 | 525460 | `Zombie::IsBouncingPogo` |
| 525400 | 2A8 | 525480 | `Zombie::UpdateZombiePogo` |
| 5256B0 | 152 | 525730 | `Zombie::ZombieCatapultFire` |
| 525810 | 13B | 525890 | `Zombie::FindCatapultTarget` |
| 525950 | 187 | 5259D0 | `Zombie::UpdateZombieCatapult` |
| 525AE0 | 7B | 525B60 | `Zombie::LandFlyer` |
| 525B60 | F6 | 525BE0 | `Zombie::UpdateZombieFlyer` |
| 525C60 | DF | 525CE0 | `Zombie::UpdateZombieNewspaper` |
| 525D40 | 3CA | 525DC0 | `Zombie::UpdateZombiePolevaulter` |
| 526110 | 42 | 526190 | `Zombie::IsTanglekelpTarget` |
| 526160 | 536 | 5261E0 | `Zombie::UpdateZombieDolphinRider` |
| 5266A0 | 3B8 | 526720 | `Zombie::UpdateZombieSnorkel` |
| 526A60 | 22B | 526AE0 | `Zombie::UpdateZombieJackInTheBox` |
| 526C90 | 5CE | 526D10 | `Zombie::UpdateZombieGargantuar` |
| 527260 | F0 | 5272E0 | `Zombie::UpdateZombieImp` |
| 527350 | 1ED | 5273D0 | `Zombie::UpdateZombiePeaHead` |
| 527540 | 18B | 5275C0 | `Zombie::UpdateZombieJalapenoHead` |
| 5276D0 | 350 | 527750 | `Zombie::UpdateZombieGatlingHead` |
| 527A20 | 476 | 527AA0 | `Zombie::UpdateZombieSquashHead` |
| 527EA0 | 124 | 527F20 | `Zombie::BobsledCrash` |
| 527FD0 | 1E4 | 528050 | `Zombie::UpdateZombieBobsled` |
| 5281C0 | C2 | 528240 | `Zombie::DiggerLoseAxe` |
| 528290 | 44E | 528310 | `Zombie::UpdateZombieDigger` |
| 5286E0 | 20C | 528760 | `Zombie::SummonBackupDancer` |
| 5288F0 | CE | 528970 | `Zombie::SummonBackupDancers` |
| 5289D0 | AC | 528A50 | `Zombie::NeedsMoreBackupDancers` |
| 528A80 | 78 | 528B00 | `Zombie::PlayZombieReanim` |
| 528B00 | 119 | 528B80 | `Zombie::UpdateZombieBackupDancer` |
| 528C20 | 21F | 528CA0 | `Zombie::UpdateZombieDancer` |
| 528E40 | AF | 528EC0 | `Zombie::UpdateZombieRiseFromGrave` |
| 528EF0 | 26E | 528F70 | `Zombie::ZombiquariumFindClosestBrain` |
| 529160 | 40A | 5291E0 | `Zombie::UpdateZombiquarium` |
| 529570 | F0 | 5295F0 | `Zombie::UpdateZombiePool` |
| 529660 | 8E | 5296E0 | `Zombie::UpdateZombieHighGround` |
| 5296F0 | 77 | 529770 | `Zombie::UpdateZombieFalling` |
| 529770 | 14 | 5297F0 | `Zombie::OverrideParticleScale` |
| 529790 | 5D | 529810 | `Zombie::OverrideParticleColor` |
| 5297F0 | FC | 529870 | `Zombie::DropFlag` |
| 5298F0 | B9 | 529970 | `Zombie::DropPole` |
| 5299B0 | 4B5 | 529A30 | `Zombie::DropHead` |
| 529E70 | 577 | 529EF0 | `Zombie::DropArm` |
| 52A3F0 | 10A | 52A470 | `Zombie::UpdateDamageStates` |
| 52A500 | 88 | 52A580 | `Zombie::ZombieTargetLeadX` |
| 52A590 | 198 | 52A610 | `Zombie::ZombieNotWalking` |
| 52A730 | 128 | 52A7B0 | `Zombie::UpdateZamboni` |
| 52A860 | 49 | 52A8E0 | `Zombie::UpdateYeti` |
| 52A8B0 | 10B | 52A930 | `Zombie::UpdateLadder` |
| 52A9C0 | 2EA | 52AA40 | `Zombie::UpdateZombieWalking` |
| 52ACB0 | 10C | 52AD30 | `Zombie::UpdateZombiePosition` |
| 52ADC0 | 13 | 52AE40 | `Zombie::IsOnBoard` |
| 52ADE0 | 1A1 | 52AE60 | `Zombie::Update` |
| 52AF90 | F3 | 52B010 | `Zombie::UpdateClimbingLadder` |
| 52B090 | 16C | 52B110 | `Zombie::UpdateActions` |
| 52B200 | BF | 52B280 | `Zombie::CheckForBoardEdge` |
| 52B2C0 | 216 | 52B340 | `Zombie::UpdatePlaying` |
| 52B4E0 | 46 | 52B560 | `Zombie::HasYuckyFaceImage` |
| 52B530 | EC | 52B5B0 | `Zombie::ShowYuckyFace` |
| 52B620 | 293 | 52B6A0 | `Zombie::UpdateYuckyFace` |
| 52B8C0 | 1FB | 52B940 | `Zombie::AnimateChewSound` |
| 52BAC0 | 160 | 52BB40 | `Zombie::AnimateChewEffect` |
| 52BC20 | 1D3 | 52BCA0 | `Zombie::Animate` |
| 52BE00 | 34 | 52BE80 | `Zombie::DrawZombie` |
| 52BE60 | 7D | 52BEE0 | `Zombie::IsWalkingBackwards` |
| 52BEE0 | 3A1 | 52BF60 | `Zombie::DrawZombiePart` |
| 52C290 | 3B6 | 52C310 | `Zombie::UpdateReanim` |
| 52C650 | 3B2 | 52C6D0 | `Zombie::DrawBobsledReanim` |
| 52CA10 | 204 | 52CA90 | `Zombie::DrawBungeeReanim` |
| 52CC20 | 143 | 52CCA0 | `Zombie::DrawBungeeTarget` |
| 52CD70 | 20F | 52CDF0 | `Zombie::DrawDancerReanim` |
| 52CFA0 | 6A6 | 52D020 | `Zombie::DrawReanim` |
| 52D650 | 3F | 52D6D0 | `Zombie::GetHelmDamageIndex` |
| 52D690 | 6F | 52D710 | `Zombie::GetBodyDamageIndex` |
| 52D700 | 3F | 52D780 | `Zombie::GetShieldDamageIndex` |
| 52D740 | 218 | 52D7C0 | `Zombie::DrawBungeeCord` |
| 52D960 | 5B0 | 52D9E0 | `Zombie::GetDrawPos` |
| 52DF10 | 49 | 52DF90 | `Zombie::GetDancerFrame` |
| 52DF60 | 3F | 52DFE0 | `Zombie::GetDancerPhase` |
| 52DFA0 | 12A | 52E020 | `Zombie::DrawIceTrap` |
| 52E0D0 | 18F | 52E150 | `Zombie::DrawButter` |
| 52E260 | 1D9 | 52E2E0 | `Zombie::Draw` |
| 52E440 | 2BC | 52E4C0 | `Zombie::CanTargetPlant` |
| 52E700 | BB | 52E780 | `Zombie::FindPlantTarget` |
| 52E7C0 | D7 | 52E840 | `Zombie::FindZombieTarget` |
| 52E8A0 | 78 | 52E920 | `Zombie::SquishAllInSquare` |
| 52E920 | 255 | 52E9A0 | `Zombie::ZamboniDeath` |
| 52EB80 | 1A1 | 52EC00 | `Zombie::CatapultDeath` |
| 52ED30 | 13F | 52EDB0 | `Zombie::CheckSquish` |
| 52EE70 | 18 | 52EEF0 | `Zombie::IsImmobilizied` |
| 52EE90 | C0 | 52EF10 | `Zombie::IsMovingAtChilledSpeed` |
| 52EF50 | 16 | 52EFD0 | `Zombie::SetAnimRate` |
| 52EF70 | 54 | 52EFF0 | `Zombie::ApplyAnimRate` |
| 52EFD0 | 1F3 | 52F050 | `Zombie::UpdateAnimSpeed` |
| 52F1D0 | 81 | 52F250 | `Zombie::StartEating` |
| 52F260 | 156 | 52F2E0 | `Zombie::StartWalkAnim` |
| 52F3C0 | 7F | 52F440 | `Zombie::StopEating` |
| 52F440 | 201 | 52F4C0 | `Zombie::CheckIfPreyCaught` |
| 52F650 | 19F | 52F6D0 | `Zombie::PoolSplash` |
| 52F7F0 | 141 | 52F870 | `Zombie::CheckForPool` |
| 52F940 | 59 | 52F9C0 | `Zombie::IsOnHighGround` |
| 52F9A0 | 3F | 52FA20 | `Zombie::CheckForHighGround` |
| 52F9E0 | DA | 52FA60 | `Zombie::StartMindControlled` |
| 52FAC0 | 2C3 | 52FB40 | `Zombie::EatPlant` |
| 52FD90 | 34 | 52FE10 | `Zombie::EatZombie` |
| 52FDD0 | 31C | 52FE50 | `Zombie::TrySpawnLevelAward` |
| 5300F0 | 174 | 530170 | `Zombie::DropLoot` |
| 530270 | 1B | 5302F0 | `Zombie::DieWithLoot` |
| 530290 | 90 | 530310 | `Zombie::BobsledDie` |
| 530320 | 6B | 5303A0 | `Zombie::BobsledBurn` |
| 530390 | 67 | 530410 | `Zombie::BungeeDropPlant` |
| 530400 | 81 | 530480 | `Zombie::BungeeDie` |
| 530490 | 128 | 530510 | `Zombie::DieNoLoot` |
| 5305C0 | 129 | 530640 | `Zombie::PlayZombieAppearSound` |
| 5306F0 | D2 | 530770 | `Zombie::StartZombieSound` |
| 5307D0 | FA | 530850 | `Zombie::StopZombieSound` |
| 5308D0 | A1 | 530950 | `Zombie::ApplyChill` |
| 530980 | 1BB | 530A00 | `Zombie::DropShield` |
| 530B40 | 263 | 530BC0 | `Zombie::TakeShieldDamage` |
| 530DB0 | 1A7 | 530E30 | `Zombie::DropHelm` |
| 530F60 | 2E6 | 530FE0 | `Zombie::TakeHelmDamage` |
| 531250 | 4E3 | 5312D0 | `Zombie::TakeBodyDamage` |
| 531740 | BE | 5317C0 | `Zombie::TakeDamage` |
| 531800 | A2 | 531880 | `Zombie::GetPosYBasedOnRow` |
| 5318B0 | 52 | 531930 | `Zombie::~Zombie` |
| 531910 | 73 | 531990 | `Zombie::CanBeChilled` |
| 531990 | 6F | 531A10 | `Zombie::CanBeFrozen` |
| 531A00 | 203 | 531A80 | `Zombie::EffectedByDamage` |
| 531C10 | 3C9 | 531C90 | `Zombie::RiseFromGrave` |
| 531FE0 | 41 | 532060 | `ZombieTypeCanGoInPool` |
| 532030 | 83 | 5320B0 | `Zombie::GetZombieRect` |
| 5320C0 | B0 | 532140 | `Zombie::GetZombieAttackRect` |
| 532170 | CA | 5321F0 | `Zombie::AddAttachedParticle` |
| 532240 | 82 | 5322C0 | `Zombie::AddAttachedReanim` |
| 5322D0 | 6A | 532350 | `Zombie::RemoveIceTrap` |
| 532340 | E7 | 5323C0 | `Zombie::HitIceTrap` |
| 532430 | 56 | 5324B0 | `Zombie::IsTangleKelpTarget` |
| 532490 | 5B | 532510 | `Zombie::BalloonPropellerHatSpin` |
| 5324F0 | 15C | 532570 | `Zombie::RemoveButter` |
| 532650 | 10B | 5326D0 | `Zombie::ApplyButter` |
| 532760 | 35E | 5327E0 | `Zombie::MowDown` |
| 532AC0 | 2B | 532B40 | `Zombie::RemoveColdEffects` |
| 532AF0 | 481 | 532B70 | `Zombie::ApplyBurn` |
| 532F80 | D6 | 533000 | `Zombie::AttachShield` |
| 533060 | DB | 5330E0 | `Zombie::DetachShield` |
| 533140 | 40 | 5331C0 | `Zombie::ReanimShowPrefix` |
| 533180 | 3E | 533200 | `Zombie::ReanimShowTrack` |
| 5331C0 | 354 | 533240 | `Zombie::PlayDeathAnim` |
| 533520 | 10F | 5335A0 | `Zombie::DoDaisies` |
| 533630 | 858 | 5336B0 | `Zombie::UpdateDeath` |
| 533E90 | 5F | 533F10 | `Zombie::UpdateMowered` |
| 533EF0 | C9 | 533F70 | `Zombie::HasShadow` |
| 533FC0 | 77 | 534040 | `Zombie::SetupDrawZombieWon` |
| 534040 | 528 | 5340C0 | `Zombie::DrawShadow` |
| 534570 | 84 | 5345F0 | `Zombie::GetTrackPosition` |
| 534600 | 13 | 534680 | `Zombie::IsFlying` |
| 534620 | 56 | 5346A0 | `Zombie::GetBobsledPosition` |
| 534680 | 21 | 534700 | `Zombie::IsDeadOrDying` |
| 5346B0 | 48 | 534730 | `Zombie::UpdateZombieChimney` |
| 534700 | 194 | 534780 | `Zombie::WalkIntoHouse` |
| 5348A0 | 34 | 534920 | `Zombie::BossPlayIdle` |
| 5348E0 | 75 | 534960 | `Zombie::DrawBossFireBall` |
| 534960 | D5 | 5349E0 | `Zombie::DrawBossBackArm` |
| 534A40 | C4 | 534AC0 | `Zombie::BossRVAttack` |
| 534B10 | D3 | 534B90 | `Zombie::BossRVLanding` |
| 534BF0 | 12E | 534C70 | `Zombie::BossSpawnAttack` |
| 534D40 | 67 | 534DC0 | `Zombie::BossSpawnContact` |
| 534DB0 | 11F | 534E30 | `Zombie::BossStompAttack` |
| 534EE0 | 8D | 534F60 | `Zombie::BossCanStompRow` |
| 534F70 | CD | 534FF0 | `Zombie::BossStompContact` |
| 535040 | 123 | 5350C0 | `Zombie::BossBungeeAttack` |
| 535170 | B5 | 5351F0 | `Zombie::BossBungeeSpawn` |
| 535230 | 8A | 5352B0 | `Zombie::BossBungeeLeave` |
| 5352C0 | 57 | 535340 | `Zombie::BossAreBungeesDone` |
| 535320 | 93 | 5353A0 | `Zombie::BossHeadAttack` |
| 5353C0 | 1D7 | 535440 | `Zombie::BossHeadSpit` |
| 5355B0 | 9B | 535630 | `Zombie::BossDestroyIceballInRow` |
| 535650 | 193 | 5356D0 | `Zombie::BossDestroyFireball` |
| 5357F0 | 1F1 | 535870 | `Zombie::BossHeadSpitEffect` |
| 5359F0 | 1EC | 535A70 | `Zombie::BossHeadSpitContact` |
| 535BE0 | 34C | 535C60 | `Zombie::UpdateBossFireball` |
| 535F30 | C2 | 535FB0 | `Zombie::BossStartDeath` |
| 536000 | 645 | 536080 | `Zombie::UpdateBoss` |
| 536650 | 111 | 5366D0 | `Zombie::BossDie` |
| 536770 | 142 | 5367F0 | `Zombie::BossSetupReanim` |
| 5368C0 | 8B | 536940 | `Zombie::DrawBossPart` |
| 536960 | 11B | 5369E0 | `Zombie::PreloadZombieResources` |
| 536A80 | 188 | 536B00 | `Zombie::ApplyBossSmokeParticles` |
| 536C10 | F6 | 536C90 | `Zombie::EnableMustache` |
| 536D10 | F2 | 536D90 | `Zombie::EnableFuture` |
| 536E20 | 41 | 536EA0 | `Zombie::SetupWaterTrack` |
| 536E70 | 10 | 536EF0 | `Sexy::AutoModalFlags::~AutoModalFlags` |
| 536E80 | 5B | 536F00 | `Sexy::WidgetContainer::WidgetContainer` |
| 536EE0 | 1E | 536F60 | `` Sexy::WidgetContainer::`scalar deleting destructor' `` |
| 536F00 | 24 | 536F80 | `Sexy::WidgetContainer::~WidgetContainer` |
| 536F30 | 5F | 536FB0 | `Sexy::WidgetContainer::RemoveAllWidgets` |
| 536F90 | 1E | 537010 | `Sexy::WidgetContainer::GetRect` |
| 536FB0 | 6F | 537030 | `Sexy::WidgetContainer::Intersects` |
| 537020 | BB | 5370A0 | `Sexy::WidgetContainer::AddWidget` |
| 5370E0 | 5A | 537160 | `Sexy::WidgetContainer::HasWidget` |
| 537140 | CE | 5371C0 | `Sexy::WidgetContainer::RemoveWidget` |
| 537210 | 1D2 | 537290 | `Sexy::WidgetContainer::GetWidgetAtHelper` |
| 5373F0 | 7F | 537470 | `Sexy::WidgetContainer::IsBelowHelper` |
| 537470 | 1E | 5374F0 | `Sexy::WidgetContainer::IsBelow` |
| 537490 | 6A | 537510 | `Sexy::WidgetContainer::MarkAllDirty` |
| 537500 | 12B | 537580 | `Sexy::WidgetContainer::InsertWidgetHelper` |
| 537630 | CB | 5376B0 | `Sexy::WidgetContainer::BringToFront` |
| 537700 | CD | 537780 | `Sexy::WidgetContainer::BringToBack` |
| 5377D0 | 101 | 537850 | `Sexy::WidgetContainer::PutBehind` |
| 5378E0 | 12F | 537960 | `Sexy::WidgetContainer::PutInfront` |
| 537A10 | 51 | 537A90 | `Sexy::WidgetContainer::GetAbsPos` |
| 537A70 | 63 | 537AF0 | `Sexy::WidgetContainer::AddedToManager` |
| 537AE0 | 7C | 537B60 | `Sexy::WidgetContainer::RemovedFromManager` |
| 537B60 | 17 | 537BE0 | `Sexy::WidgetContainer::MarkDirty` |
| 537B80 | 17 | 537C00 | `Sexy::WidgetContainer::MarkDirtyFull` |
| 537BA0 | 26A | 537C20 | `Sexy::WidgetContainer::MarkDirtyFull` |
| 537E10 | B2 | 537E90 | `Sexy::WidgetContainer::MarkDirty` |
| 537ED0 | 5 | 537F50 | `Sexy::WidgetContainer::Update` |
| 537EE0 | 18C | 537F60 | `Sexy::WidgetContainer::UpdateAll` |
| 538070 | 145 | 5380F0 | `Sexy::WidgetContainer::UpdateFAll` |
| 5381C0 | 1EA | 538240 | `Sexy::WidgetContainer::DrawAll` |
| 5383B0 | 61 | 538430 | `Sexy::WidgetContainer::SysColorChangedAll` |
| 538420 | 3 | 539D90 | `Sexy::Widget::KeyUp` |
| 538430 | 14A | 5384A0 | `Sexy::WidgetManager::WidgetManager` |
| 538580 | 1E | 5385F0 | `` Sexy::WidgetManager::`scalar deleting destructor' `` |
| 5385A0 | 4A | 538610 | `Sexy::WidgetManager::~WidgetManager` |
| 5385F0 | 78 | 538660 | `Sexy::WidgetManager::DisableWidget` |
| 538670 | 20 | 5386E0 | `Sexy::WidgetManager::GetWidgetFlags` |
| 538690 | 23 | 538700 | `Sexy::WidgetManager::GetAnyWidgetAt` |
| 5386C0 | 20 | 538730 | `Sexy::WidgetManager::GetWidgetAt` |
| 5386E0 | 33 | 538750 | `Sexy::WidgetManager::DoMouseUps` |
| 538720 | 1FE | 538790 | `Sexy::WidgetManager::FlushDeferredOverlayWidgets` |
| 538920 | 69 | 538990 | `Sexy::WidgetManager::DoMouseUps` |
| 538990 | 57 | 538A00 | `Sexy::WidgetManager::RemapMouse` |
| 5389F0 | 25 | 538A60 | `Sexy::WidgetManager::MouseEnter` |
| 538A20 | 25 | 538A90 | `Sexy::WidgetManager::MouseLeave` |
| 538A50 | DA | 538AC0 | `Sexy::WidgetManager::SetBaseModal` |
| 538B30 | 7B | 538BA0 | `Sexy::WidgetManager::AddBaseModal` |
| 538BB0 | 10 | 538C20 | `Sexy::WidgetManager::AddBaseModal` |
| 538BC0 | E1 | 538C30 | `Sexy::WidgetManager::RemoveBaseModal` |
| 538CB0 | 62 | 538D20 | `Sexy::WidgetManager::Resize` |
| 538D20 | 58 | 538D90 | `Sexy::WidgetManager::SetFocus` |
| 538D80 | 25 | 538DF0 | `Sexy::WidgetManager::GotFocus` |
| 538DB0 | 51 | 538E20 | `Sexy::WidgetManager::LostFocus` |
| 538E10 | 2C | 538E80 | `Sexy::WidgetManager::InitModalFlags` |
| 538E40 | 286 | 538EB0 | `Sexy::WidgetManager::DrawScreen` |
| 5390D0 | 2D | 539140 | `Sexy::WidgetManager::UpdateFrame` |
| 539100 | 2D | 539170 | `Sexy::WidgetManager::UpdateFrameF` |
| 539130 | 17 | 5391A0 | `Sexy::WidgetManager::RemovePopupCommandWidget` |
| 539150 | A6 | 5391C0 | `Sexy::WidgetManager::MousePosition` |
| 539200 | 6F | 539270 | `Sexy::WidgetManager::RehupMouse` |
| 539270 | A9 | 5392E0 | `Sexy::WidgetManager::MouseUp` |
| 539320 | 107 | 539390 | `Sexy::WidgetManager::MouseDown` |
| 539430 | 37 | 5394A0 | `Sexy::WidgetManager::MouseMove` |
| 539470 | DF | 5394E0 | `Sexy::WidgetManager::MouseDrag` |
| 539550 | 2E | 5395C0 | `Sexy::WidgetManager::MouseExit` |
| 539580 | 20 | 5395F0 | `Sexy::WidgetManager::MouseWheel` |
| 5395A0 | 49 | 539610 | `Sexy::WidgetManager::KeyChar` |
| 5395F0 | 33 | 539660 | `Sexy::WidgetManager::KeyDown` |
| 539630 | 41 | 5396A0 | `Sexy::WidgetManager::KeyUp` |
| 539680 | 85 | 5396F0 | `Sexy::Widget::Widget` |
| 539710 | 40 | 5397A0 | `Sexy::Widget::~Widget` |
| 539750 | DF | 5397E0 | `Sexy::Widget::WidgetRemovedHelper` |
| 539830 | 5 | 5398C0 | `Sexy::Widget::IsPointVisible` |
| 539840 | 2F | 5398D0 | `Sexy::Widget::SetVisible` |
| 539870 | 12 | 539900 | `Sexy::Widget::DrawOverlay` |
| 539890 | 95 | 539920 | `Sexy::Widget::SetColors` |
| 539930 | 99 | 5399C0 | `Sexy::Widget::SetColors` |
| 5399D0 | 74 | 539A60 | `Sexy::Widget::SetColor` |
| 539A50 | 68 | 539AE0 | `Sexy::Widget::GetColor` |
| 539AC0 | 7C | 539B50 | `Sexy::Widget::GetColor` |
| 539B40 | 5F | 539BD0 | `Sexy::Widget::Resize` |
| 539BA0 | 22 | 539C30 | `Sexy::Widget::Resize` |
| 539BD0 | 1F | 539C60 | `Sexy::Widget::Move` |
| 539BF0 | 4 | 539C80 | `Sexy::Widget::WantsFocus` |
| 539C00 | 74 | 539C90 | `Sexy::Widget::SetDisabled` |
| 539C80 | 5 | 539D10 | `Sexy::Widget::GotFocus` |
| 539C90 | 5 | 539D20 | `Sexy::Widget::LostFocus` |
| 539CA0 | 5 | 539D30 | `Sexy::Widget::Update` |
| 539CB0 | 46 | 539D40 | `Sexy::Widget::KeyDown` |
| 539D00 | 28 | 539DA0 | `Sexy::Widget::ShowFinger` |
| 539D30 | 1 | 5509A0 | `Sexy::SexyAppBase::Done3dTesting` |
| 539D40 | 56 | 539DD0 | `Sexy::Widget::MouseDown` |
| 539DA0 | 3 | 539E40 | `Sexy::Widget::MouseUp` |
| 539DB0 | 68 | 539E50 | `Sexy::Widget::MouseUp` |
| 539E20 | 3 | 539E30 | `Sexy::Widget::MouseDown` |
| 539E30 | 73 | 539EC0 | `Sexy::Widget::WriteCenteredLine` |
| 539EB0 | 110 | 539F40 | `Sexy::Widget::WriteCenteredLine` |
| 539FC0 | 46 | 53A050 | `Sexy::Widget::WriteString` |
| 53A010 | 37 | 53A0A0 | `Sexy::Widget::WriteWordWrapped` |
| 53A050 | 1D | 53A0E0 | `Sexy::Widget::GetWordWrappedHeight` |
| 53A070 | 1F | 53A100 | `Sexy::Widget::GetNumDigits` |
| 53A090 | 104 | 53A120 | `Sexy::Widget::WriteNumberFromStrip` |
| 53A1A0 | 37 | 53A230 | `Sexy::Widget::Contains` |
| 53A1E0 | 36 | 53A270 | `Sexy::Widget::GetInsetRect` |
| 53A220 | 203 | 53A2B0 | `Sexy::Widget::Layout` |
| 53A480 | 64 | 53A510 | `Sexy::Slider::Slider` |
| 53A4F0 | 46 | 53A580 | `Sexy::Slider::SetValue` |
| 53A540 | 367 | 53A5D0 | `Sexy::Slider::Draw` |
| 53A8B0 | 10E | 53A940 | `Sexy::Slider::MouseDown` |
| 53A9C0 | CB | 53AA50 | `Sexy::Slider::MouseMove` |
| 53AA90 | EC | 53AB20 | `Sexy::Slider::MouseDrag` |
| 53AB80 | 3A | 53AC10 | `Sexy::Slider::MouseUp` |
| 53ABC0 | 17 | 53AC50 | `Sexy::Slider::MouseLeave` |
| 53ABE0 | 11F | 53AC70 | `Sexy::ListWidget::ListWidget` |
| 53AD00 | 1E | 53AD90 | `` Sexy::ListWidget::`scalar deleting destructor' `` |
| 53AD20 | 85 | 53ADB0 | `Sexy::ListWidget::~ListWidget` |
| 53ADB0 | 32 | 53AE40 | `Sexy::ListWidget::RemovedFromManager` |
| 53ADF0 | 239 | 53AE80 | `Sexy::ListWidget::GetSortKey` |
| 53B030 | 4A1 | 53B0C0 | `Sexy::ListWidget::Sort` |
| 53B4E0 | 7B | 53B570 | `Sexy::ListWidget::GetStringAt` |
| 53B560 | 9D | 53B5F0 | `Sexy::ListWidget::Resize` |
| 53B600 | 460 | 53B690 | `Sexy::ListWidget::AddLine` |
| 53BA60 | 64 | 53BAF0 | `Sexy::ListWidget::SetLine` |
| 53BAD0 | 27 | 53BB60 | `Sexy::ListWidget::GetLineCount` |
| 53BB00 | D7 | 53BB90 | `Sexy::ListWidget::GetLineIdx` |
| 53BBE0 | 2A | 53BC70 | `Sexy::ListWidget::SetColor` |
| 53BC10 | 5 | 53BCA0 | `Sexy::ListWidget::SetColor` |
| 53BC20 | B7 | 53BCB0 | `Sexy::ListWidget::SetLineColor` |
| 53BCE0 | 1C4 | 53BD70 | `Sexy::ListWidget::RemoveLine` |
| 53BEB0 | 1BE | 53BF40 | `Sexy::ListWidget::RemoveAll` |
| 53C070 | E2 | 53C100 | `Sexy::ListWidget::GetOptimalWidth` |
| 53C160 | 55 | 53C1F0 | `Sexy::ListWidget::GetOptimalHeight` |
| 53C1C0 | 43 | 53C250 | `Sexy::ListWidget::OrderInManagerChanged` |
| 53C210 | 48F | 53C2A0 | `Sexy::ListWidget::Draw` |
| 53C6A0 | 41 | 53C730 | `Sexy::ListWidget::ScrollPosition` |
| 53C6F0 | 2F | 53C780 | `Sexy::ListWidget::SetHilite` |
| 53C720 | EA | 53C7B0 | `Sexy::ListWidget::MouseMove` |
| 53C810 | 36 | 53C8A0 | `Sexy::ListWidget::MouseDown` |
| 53C850 | 4C | 53C8E0 | `Sexy::ListWidget::MouseLeave` |
| 53C8A0 | 3E | 53C930 | `Sexy::ListWidget::SetSelect` |
| 53C8E0 | 5D | 53C970 | `Sexy::ListWidget::MouseWheel` |
| 53C940 | E | 53C9D0 | `Sexy::Insets::Insets` |
| 53C950 | 51 | 53C9E0 | `Sexy::HyperlinkWidget::HyperlinkWidget` |
| 53C9B0 | 1A0 | 53CA60 | `Sexy::HyperlinkWidget::Draw` |
| 53CB50 | 12 | 53CC00 | `Sexy::HyperlinkWidget::MouseEnter` |
| 53CB70 | 12 | 53CC20 | `Sexy::HyperlinkWidget::MouseLeave` |
| 53CB90 | 12B | 53CC40 | `Sexy::EditWidget::EditWidget` |
| 53CCC0 | 1E | 53CD70 | `` Sexy::EditWidget::`scalar deleting destructor' `` |
| 53CCE0 | 116 | 53CD90 | `Sexy::EditWidget::~EditWidget` |
| 53CE00 | 89 | 53CEB0 | `Sexy::EditWidget::ClearWidthCheckFonts` |
| 53CE90 | 78 | 53CF40 | `Sexy::EditWidget::AddWidthCheckFont` |
| 53CF10 | 66 | 53CFC0 | `Sexy::EditWidget::SetText` |
| 53CF80 | C1 | 53D030 | `Sexy::EditWidget::GetDisplayString` |
| 53D050 | 30 | 53D100 | `Sexy::EditWidget::Resize` |
| 53D080 | 4B | 53D130 | `Sexy::EditWidget::SetFont` |
| 53D0D0 | 526 | 53D180 | `Sexy::EditWidget::Draw` |
| 53D600 | 78 | 53D6B0 | `Sexy::EditWidget::UpdateCaretPos` |
| 53D680 | 5F | 53D730 | `Sexy::EditWidget::GotFocus` |
| 53D6E0 | 3F | 53D790 | `Sexy::EditWidget::LostFocus` |
| 53D720 | 5E | 53D7D0 | `Sexy::EditWidget::Update` |
| 53D780 | 1D4 | 53D830 | `Sexy::EditWidget::EnforceMaxPixels` |
| 53D960 | 35 | 53DA10 | `Sexy::EditWidget::IsPartOfWord` |
| 53D9A0 | EA8 | 53DA50 | `Sexy::EditWidget::ProcessKey` |
| 53E850 | 47 | 53E900 | `Sexy::EditWidget::KeyDown` |
| 53E8A0 | 14 | 53E950 | `Sexy::EditWidget::KeyChar` |
| 53E8C0 | 146 | 53E970 | `Sexy::EditWidget::GetCharAt` |
| 53EA10 | 1F1 | 53EAC0 | `Sexy::EditWidget::FocusCursor` |
| 53EC10 | 61 | 53ECC0 | `Sexy::EditWidget::MouseDown` |
| 53EC80 | 65 | 53ED30 | `Sexy::EditWidget::MouseUp` |
| 53ECF0 | E6 | 53EDA0 | `Sexy::EditWidget::HiliteWord` |
| 53EDE0 | 4F | 53EE90 | `Sexy::EditWidget::MouseDrag` |
| 53EE30 | 10 | 53EEE0 | `Sexy::EditWidget::MouseEnter` |
| 53EE40 | D | 53EEF0 | `Sexy::EditWidget::MouseLeave` |
| 53EE50 | 39 | 53EF00 | `Sexy::EditWidget::MarkDirty` |
| 53EE90 | 5 | 53EF40 | `Sexy::Checkbox::MouseDown` |
| 53EEA0 | D5 | 53EF50 | `Sexy::Checkbox::Checkbox` |
| 53EF80 | 1E | 539780 | `` Sexy::Widget::`scalar deleting destructor' `` |
| 53EFA0 | 39 | 53F030 | `Sexy::Checkbox::SetChecked` |
| 53EFE0 | 7 | 53F070 | `Sexy::Checkbox::IsChecked` |
| 53EFF0 | 13C | 53F080 | `Sexy::Checkbox::Draw` |
| 53F130 | 38 | 53F1C0 | `Sexy::Checkbox::MouseDown` |
| 53F170 | 138 | 53F200 | `Sexy::ButtonWidget::ButtonWidget` |
| 53F2B0 | 1E | 53CA40 | `` Sexy::ButtonWidget::`scalar deleting destructor' `` |
| 53F2D0 | 95 | 53F340 | `Sexy::ButtonWidget::~ButtonWidget` |
| 53F370 | 2A | 53F3E0 | `Sexy::ButtonWidget::SetFont` |
| 53F3A0 | 1B | 53F410 | `Sexy::ButtonWidget::IsButtonDown` |
| 53F3C0 | 1A | 53F430 | `Sexy::ButtonWidget::HaveButtonImage` |
| 53F3E0 | 50 | 53F450 | `Sexy::ButtonWidget::DrawButtonImage` |
| 53F430 | 658 | 53F4A0 | `Sexy::ButtonWidget::Draw` |
| 53FA90 | 30 | 53FB00 | `Sexy::ButtonWidget::SetDisabled` |
| 53FAC0 | AA | 53FB30 | `Sexy::ButtonWidget::MouseEnter` |
| 53FB70 | D2 | 53FBE0 | `Sexy::ButtonWidget::MouseLeave` |
| 53FC50 | 25 | 53FCC0 | `Sexy::ButtonWidget::MouseMove` |
| 53FC80 | 28 | 53FCF0 | `Sexy::ButtonWidget::MouseDown` |
| 53FCB0 | 36 | 53FD20 | `Sexy::ButtonWidget::MouseUp` |
| 53FCF0 | D8 | 53FD60 | `Sexy::ButtonWidget::Update` |
| 53FDD0 | 515 | 53FE40 | `Sexy::Dialog::Dialog` |
| 5402F0 | 1E | 540360 | `` Sexy::Dialog::`scalar deleting destructor' `` |
| 540310 | 12E | 540380 | `Sexy::Dialog::~Dialog` |
| 540440 | 86 | 5404B0 | `Sexy::Dialog::SetColor` |
| 5404D0 | 41 | 540540 | `Sexy::Dialog::SetButtonFont` |
| 540520 | 2A | 540590 | `Sexy::Dialog::SetHeaderFont` |
| 540550 | 2A | 5405C0 | `Sexy::Dialog::SetLinesFont` |
| 540580 | 157 | 5405F0 | `Sexy::Dialog::EnsureFonts` |
| 5406E0 | 191 | 540750 | `Sexy::Dialog::GetPreferredHeight` |
| 540880 | 30C | 5408F0 | `Sexy::Dialog::Draw` |
| 540B90 | 3B | 540C00 | `Sexy::Dialog::AddedToManager` |
| 540BD0 | 3B | 540C40 | `Sexy::Dialog::RemovedFromManager` |
| 540C10 | 31 | 540C80 | `Sexy::Dialog::OrderInManagerChanged` |
| 540C50 | 146 | 540CC0 | `Sexy::Dialog::Resize` |
| 540DA0 | 39 | 540E10 | `Sexy::Dialog::MouseDown` |
| 540DE0 | 10B | 540E50 | `Sexy::Dialog::MouseDrag` |
| 540EF0 | 24 | 540F60 | `Sexy::Dialog::MouseUp` |
| 540F20 | 5 | 540F90 | `Sexy::Dialog::Update` |
| 540F30 | 7 | 540FA0 | `Sexy::Dialog::IsModal` |
| 540F40 | 60 | 540FB0 | `Sexy::Dialog::WaitForResult` |
| 540FA0 | 2C | 541010 | `Sexy::Dialog::ButtonPress` |
| 540FD0 | 33 | 541040 | `Sexy::Dialog::ButtonDepress` |
| 541010 | 86 | 541080 | `Sexy::DialogButton::DialogButton` |
| 5410A0 | 3D6 | 541110 | `Sexy::DialogButton::Draw` |
| 541480 | 4A | 541540 | `std::list<Sexy::Widget*>::insert` |
| 5414D0 | 5A | 5C4B70 | `std::list<Sexy::ResourceManager::BaseRes*>::erase` |
| 541530 | 76 | 456A00 | `Sexy::TRect<int>::Intersection` |
| 5415B0 | 59 | 5415C0 | `std::vector<int>::push_back` |
| 541610 | 26 | 541590 | `std::vector<std::pair<Sexy::Widget*, int>>::~vector<std::pair<Sexy::Widget*, int>>` |
| 541640 | 125 | 541680 | `std::vector<Sexy::Color>::operator=` |
| 541770 | 3D | 5417B0 | `std::vector<Sexy::Color>::resize` |
| 5417B0 | 75 | 5417F0 | `std::vector<Sexy::Color>::push_back` |
| 541830 | 8E | 541870 | `std::vector<Sexy::Color>::insert` |
| 5418C0 | 3B | 541900 | `std::vector<Sexy::Color>::clear` |
| 541900 | E8 | 541980 | `std::vector<std::string>::vector<std::string>` |
| 541A00 | 194 | 541A80 | `std::vector<std::string>::operator=` |
| 541BA0 | 50 | 541C20 | `std::vector<std::string>::erase` |
| 541BF0 | 68 | 541C70 | `std::vector<std::string>::erase` |
| 541C60 | 3D | 541CE0 | `std::vector<std::string>::clear` |
| 541CA0 | 5B | 541DC0 | `std::vector<std::pair<Sexy::Widget*, int>>::resize` |
| 541D00 | 1A | 541E20 | `std::list<Sexy::PreModalInfo>::_Buynode` |
| 541D20 | 8A | 541E40 | `std::vector<int>::insert` |
| 541DB0 | AF | 541ED0 | `std::vector<Sexy::Color>::resize` |
| 541E60 | 44 | 541F80 | `std::vector<Sexy::Color>::erase` |
| 541EB0 | 49 | 541FD0 | `std::vector<Sexy::Color>::_Buy` |
| 541F00 | 1A5 | 542020 | `std::vector<Sexy::Color>::_Insert_n` |
| 542150 | 21 | 542270 | `std::vector<Sexy::Color>::_Ufill` |
| 542180 | 1A | 5422A0 | `std::list<Sexy::EditWidget::WidthCheck>::_Buynode` |
| 5421A0 | 33 | 55AC30 | `std::list<Sexy::Dialog*>::_Buynode` |
| 5421E0 | 9A | 542300 | `std::list<Sexy::Widget*>::_Incsize` |
| 542280 | 6C | 5423A0 | `std::vector<std::pair<Sexy::Widget*, int>>::erase` |
| 5422F0 | 47 | 542410 | `std::list<Sexy::PreModalInfo>::_Buynode` |
| 542340 | 9A | 542460 | `std::list<Sexy::PreModalInfo>::_Incsize` |
| 5423E0 | 228 | 542500 | `std::vector<int>::_Insert_n` |
| 542610 | 75 | 542730 | `std::vector<int>::_Xlen` |
| 542690 | 7B | 5427B0 | `std::vector<Sexy::Color>::_Xlen` |
| 542710 | 35 | 55B040 | `std::list<Sexy::WidgetSafeDeleteInfo>::_Buynode` |
| 542750 | 9A | 542830 | `std::list<Sexy::EditWidget::WidthCheck>::_Incsize` |
| 5427F0 | 36 | 5428D0 | `stdext::unchecked_copy<Sexy::Color*, Sexy::Color*>` |
| 542830 | 2E | 542940 | `std::vector<std::string>::_Ucopy<std::_Vector_const_iterator<std::string>>` |
| 542860 | 24 | 542970 | `stdext::unchecked_copy<std::string*, std::string*>` |
| 542890 | 23 | 5429A0 | `std::vector<std::string>::_Ucopy<std::string*>` |
| 5428C0 | 21 | 542910 | `std::vector<Sexy::Color>::_Ucopy<Sexy::Color*>` |
| 5428F0 | 24 | 5429D0 | `std::fill<Sexy::Color*, Sexy::Color>` |
| 542920 | 3B | 542A00 | `stdext::_Unchecked_move_backward<Sexy::Color*, Sexy::Color*>` |
| 542960 | 4B | 5A0940 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, char>>::_Node>` |
| 5429B0 | 4A | 542B90 | `std::_Copy_opt<std::string*, std::string*>` |
| 542A00 | 2B | 542BE0 | `std::_Uninit_fill_n<Sexy::Color*, unsigned int, Sexy::Color, std::allocator<Sexy::Color>>` |
| 542A30 | 2B | 542C10 | `std::_Uninit_copy<Sexy::Color*, Sexy::Color*, std::allocator<Sexy::Color>>` |
| 542A60 | 71 | 542C40 | `std::_Uninit_copy<const std::string*, std::string*, std::allocator<std::string>>` |
| 542B10 | 71 | 542CF0 | `std::_Uninit_copy<std::string*, std::string*, std::allocator<std::string>>` |
| 542BC0 | 1B | 542DA0 | `_wmemmove_s` |
| 542BE0 | 27 | 542DC0 | `std::char_traits<wchar_t>::_Move_s` |
| 542C10 | 6B | 542DF0 | `std::runtime_error::runtime_error` |
| 542C80 | 32 | 543660 | `std::ios_base::failure::~failure` |
| 542CC0 | E | 542E60 | `std::runtime_error::what` |
| 542CD0 | 47 | 542E70 | `` std::runtime_error::`scalar deleting destructor' `` |
| 542D20 | CA | 542EC0 | `std::_Locinfo::_Locinfo` |
| 542DF0 | D3 | 542F90 | `std::_Locinfo::~_Locinfo` |
| 542ED0 | 2E | 543070 | `std::_Locinfo::_Getctype` |
| 542F00 | 71 | 5430A0 | `std::runtime_error::runtime_error` |
| 542F80 | 36 | 543120 | `std::locale::id::operator unsigned int` |
| 542FC0 | 29 | 543160 | `std::locale::facet::_Incref` |
| 542FF0 | 3C | 543190 | `std::locale::facet::_Decref` |
| 543030 | 4C | 5431D0 | `std::locale::~locale` |
| 543080 | 3A | 543220 | `std::locale::_Getfacet` |
| 5430C0 | 1F | 543260 | `` std::locale::facet::`scalar deleting destructor' `` |
| 5430E0 | 3 | 543290 | `std::codecvt_base::do_always_noconv` |
| 5430F0 | 6 | 5432A0 | `std::codecvt_base::do_encoding` |
| 543100 | 7 | 543280 | `std::codecvt_base::~codecvt_base` |
| 543110 | FB | 5432B0 | `std::ctype<char>::ctype<char>` |
| 543210 | 72 | 5433B0 | `std::ctype<char>::_Getcat` |
| 543290 | 31 | 543430 | `std::ctype<char>::_Init` |
| 5432D0 | 15 | 543470 | `std::ctype<char>::do_tolower` |
| 5432F0 | 30 | 543490 | `std::ctype<char>::do_tolower` |
| 543320 | 15 | 5434C0 | `std::ctype<char>::do_toupper` |
| 543340 | 30 | 5434E0 | `std::ctype<char>::do_toupper` |
| 543370 | 7 | 543510 | `std::ctype<char>::do_widen` |
| 543380 | 22 | 543520 | `std::ctype<char>::do_widen` |
| 5433B0 | 36 | 543550 | `std::ctype<char>::_Do_widen_s` |
| 5433F0 | 7 | 543590 | `std::ctype<char>::do_narrow` |
| 543400 | 27 | 5435A0 | `std::ctype<char>::do_narrow` |
| 543430 | 36 | 5435D0 | `std::ctype<char>::_Do_narrow_s` |
| 543470 | 45 | 543610 | `` std::ctype<char>::`scalar deleting destructor' `` |
| 5434C0 | 12B | 5436A0 | `std::ios_base::clear` |
| 5435F0 | 36 | 5437D0 | `std::ios_base::getloc` |
| 543630 | 81 | 543810 | `std::ios_base::_Init` |
| 5436C0 | 19 | 5438A0 | `std::ios_base::failure::failure` |
| 5436E0 | 9 | 5438C0 | `Sexy::MTAutoDisallowRand::~MTAutoDisallowRand` |
| 5436F0 | 18 | 5438D0 | `std::_Fputc<char>` |
| 543710 | A | 5438F0 | `Sexy::AutoCrit::~AutoCrit` |
| 543720 | 9A | 543900 | `GetPakPtr` |
| 5437C0 | 60 | 5439A0 | `p_fopen` |
| 543820 | 32 | 543A00 | `p_fclose` |
| 543860 | 29 | 543A40 | `p_fseek` |
| 543890 | 26 | 543A70 | `p_ftell` |
| 5438C0 | 2E | 543AA0 | `p_fread` |
| 5438F0 | 3C | 543AD0 | `GetSHGetFolderPath` |
| 543930 | E2C | 543B10 | `Sexy::SexyAppBase::SexyAppBase` |
| 544760 | 1E | 544940 | `` Sexy::SexyAppBase::`scalar deleting destructor' `` |
| 544780 | 8 | 544960 | `std::map<int, Sexy::Dialog*>::~map<int, Sexy::Dialog*>` |
| 544790 | 8 | 544970 | `std::set<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>::~set<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>` |
| 5447A0 | 8 | 544980 | `std::map<std::pair<std::string, std::string>, Sexy::SharedImage>::~map<std::pair<std::string, std::string>, Sexy::SharedImage>` |
| 5447B0 | 8 | 544990 | `std::map<std::string, std::wstring>::~map<std::string, std::wstring>` |
| 5447C0 | 8 | 5449A0 | `std::map<std::string, bool>::~map<std::string, bool>` |
| 5447D0 | 8 | 5449B0 | `std::map<std::string, double>::~map<std::string, double>` |
| 5447E0 | 8 | 5449C0 | `std::map<std::string, std::vector<std::string>>::~map<std::string, std::vector<std::string>>` |
| 5447F0 | B2F | 5449D0 | `Sexy::SexyAppBase::~SexyAppBase` |
| 545320 | 199 | 545500 | `ChangeDisplayWindowEnumProc` |
| 5454C0 | 15 | 5456A0 | `Sexy::SexyAppBase::ClearUpdateBacklog` |
| 5454E0 | 7 | 5456C0 | `Sexy::SexyAppBase::IsScreenSaver` |
| 5454F0 | C | 5456D0 | `Sexy::SexyAppBase::AppCanRestore` |
| 545500 | 517 | 5456E0 | `Sexy::SexyAppBase::ReadDemoBuffer` |
| 545A20 | 3 | 545C00 | `` `public: bool __thiscall Sexy::SexyAppBase::ReadDemoBuffer(std::string &)'::`5'::AutoFile::AutoFile `` |
| 545A30 | A | 545C10 | `` `public: bool __thiscall Sexy::SexyAppBase::ReadDemoBuffer(std::string &)'::`5'::AutoFile::~AutoFile `` |
| 545A40 | 21D | 545C20 | `Sexy::SexyAppBase::WriteDemoBuffer` |
| 545C60 | B0 | 545E40 | `Sexy::SexyAppBase::DemoSyncBuffer` |
| 545D10 | 9E | 545EF0 | `Sexy::SexyAppBase::DemoSyncString` |
| 545DB0 | 74 | 545F90 | `Sexy::SexyAppBase::DemoSyncBool` |
| 545E30 | 88 | 546010 | `Sexy::SexyAppBase::NewDialog` |
| 545EC0 | 4F | 5460A0 | `Sexy::SexyAppBase::DoDialog` |
| 545F10 | 64 | 5460F0 | `Sexy::SexyAppBase::GetDialog` |
| 545F80 | 163 | 546160 | `Sexy::SexyAppBase::KillDialog` |
| 5460F0 | 16 | 5462D0 | `Sexy::SexyAppBase::KillDialog` |
| 546110 | 18 | 5462F0 | `Sexy::SexyAppBase::KillDialog` |
| 546130 | 7 | 546310 | `Sexy::SexyAppBase::GetDialogCount` |
| 546140 | 109 | 546320 | `Sexy::SexyAppBase::AddDialog` |
| 546250 | 19 | 546430 | `Sexy::SexyAppBase::AddDialog` |
| 546270 | 43 | 546450 | `Sexy::SexyAppBase::DialogButtonPress` |
| 5462C0 | 43 | 5464A0 | `Sexy::SexyAppBase::DialogButtonDepress` |
| 546310 | A | 5464F0 | `Sexy::SexyAppBase::URLOpenFailed` |
| 546320 | 1D | 546500 | `Sexy::SexyAppBase::URLOpenSucceeded` |
| 546340 | B0 | 546520 | `Sexy::SexyAppBase::OpenURL` |
| 5463F0 | 175 | 5465D0 | `Sexy::SexyAppBase::GetProductVersion` |
| 546570 | 28 | 546750 | `Sexy::SexyAppBase::WaitForLoadingThread` |
| 5465A0 | 4C0 | 546780 | `Sexy::SexyAppBase::TakeScreenshot` |
| 546A60 | 27DD | 546C40 | `Sexy::SexyAppBase::DumpProgramInfo` |
| 549260 | 1E | 549440 | `` std::basic_fstream<char>::`vbase destructor' `` |
| 549280 | 38 | 549460 | `std::multimap<int, Sexy::MemoryImage*, std::greater<int>>::~multimap<int, Sexy::MemoryImage*, std::greater<int>>` |
| 5492C0 | 4C | 5494A0 | `Sexy::SexyAppBase::GetLoadingThreadProgress` |
| 549310 | 3C2 | 5494F0 | `Sexy::SexyAppBase::RegistryWrite` |
| 5496E0 | 31 | 5498C0 | `Sexy::SexyAppBase::RegistryWriteString` |
| 549720 | 12 | 549900 | `Sexy::SexyAppBase::RegistryWriteInteger` |
| 549740 | 1F | 549920 | `Sexy::SexyAppBase::RegistryWriteBoolean` |
| 549760 | 34E | 549940 | `Sexy::SexyAppBase::WriteToRegistry` |
| 549AB0 | 2BF | 549C90 | `Sexy::SexyAppBase::RegistryEraseValue` |
| 549D70 | 1A | 549F50 | `Sexy::SexyAppBase::RegistryRead` |
| 549D90 | 3E7 | 549F70 | `Sexy::SexyAppBase::RegistryReadKey` |
| 54A180 | 8F | 54A360 | `Sexy::SexyAppBase::RegistryReadString` |
| 54A210 | 47 | 54A3F0 | `Sexy::SexyAppBase::RegistryReadInteger` |
| 54A260 | 2E | 54A440 | `Sexy::SexyAppBase::RegistryReadBoolean` |
| 54A290 | 55D | 54A470 | `Sexy::SexyAppBase::ReadFromRegistry` |
| 54A7F0 | 283 | 54A9D0 | `Sexy::SexyAppBase::WriteBytesToFile` |
| 54AA80 | 1E | 54AC60 | `Sexy::SexyAppBase::WriteBufferToFile` |
| 54AAA0 | 535 | 54AC80 | `Sexy::SexyAppBase::ReadBufferFromFile` |
| 54AFE0 | 9C | 54B1C0 | `Sexy::SexyAppBase::FileExists` |
| 54B080 | 34 | 54B260 | `Sexy::SexyAppBase::EraseFile` |
| 54B0C0 | 35 | 54B2A0 | `Sexy::SexyAppBase::SEHOccured` |
| 54B100 | 526 | 54B2E0 | `Sexy::SexyAppBase::GetGameSEHInfo` |
| 54B630 | 117 | 54B810 | `Sexy::SexyAppBase::Shutdown` |
| 54B750 | 35 | 54B930 | `Sexy::SexyAppBase::RestoreScreenResolution` |
| 54B790 | F | 54B970 | `Sexy::SexyAppBase::DoExit` |
| 54B7A0 | 40 | 54B980 | `Sexy::SexyAppBase::UpdateFrames` |
| 54B7E0 | 2A | 54B9C0 | `Sexy::SexyAppBase::DoUpdateFramesF` |
| 54B810 | E3 | 54B9F0 | `Sexy::SexyAppBase::DoUpdateFrames` |
| 54B900 | 196 | 54BAE0 | `Sexy::SexyAppBase::Redraw` |
| 54BAA0 | 411 | 54BC80 | `CalculateFPS` |
| 54BEC0 | 27D | 54C0A0 | `FPSDrawCoords` |
| 54C140 | 321 | 54C320 | `CalculateDemoTimeLeft` |
| 54C470 | 2FC | 54C650 | `Sexy::SexyAppBase::DrawDirtyStuff` |
| 54C770 | 17A | 54C950 | `Sexy::SexyAppBase::LogScreenSaverError` |
| 54C8F0 | 30 | 54CAD0 | `Sexy::SexyAppBase::BeginPopup` |
| 54C920 | 40 | 54CB00 | `Sexy::SexyAppBase::EndPopup` |
| 54C960 | 7B | 54CB40 | `Sexy::SexyAppBase::MsgBox` |
| 54C9E0 | E7 | 54CBC0 | `Sexy::SexyAppBase::MsgBox` |
| 54CAD0 | 1BD | 54CCB0 | `Sexy::SexyAppBase::Popup` |
| 54CC90 | 20B | 54CE70 | `Sexy::SexyAppBase::Popup` |
| 54CEA0 | 51 | 54D080 | `Sexy::SexyAppBase::SafeDeleteWidget` |
| 54CF00 | 35E | 54D0E0 | `MarkerListDialogProc` |
| 54D260 | 7 | 54D440 | `lpdwAlign` |
| 54D270 | 127 | 54D450 | `ListDemoMarkers` |
| 54D3A0 | 2FB | 54D580 | `JumpToTimeDialogProc` |
| 54D6A0 | 1E0 | 54D880 | `DemoJumpToTime` |
| 54D880 | 97 | 54DA60 | `ToggleDemoSoundVolume` |
| 54D920 | 358 | 54DB00 | `ScreenSaverWindowProc` |
| 54DD80 | 9B8 | 54DF60 | `Sexy::SexyAppBase::WindowProc` |
| 54E900 | 95 | 54EAE0 | `Sexy::SexyAppBase::HandleNotifyGameMessage` |
| 54E9A0 | 9A | 54EB80 | `Sexy::SexyAppBase::RehupFocus` |
| 54EA40 | 35 | 54EC20 | `Sexy::SexyAppBase::ClearKeysDown` |
| 54EA80 | 89 | 54EC60 | `Sexy::SexyAppBase::WriteDemoTimingBlock` |
| 54EB10 | 78 | 54ECF0 | `Sexy::SexyAppBase::PrepareDemoCommand` |
| 54EB90 | 31A | 54ED70 | `Sexy::SexyAppBase::ProcessDemo` |
| 54EF00 | 95B | 54F0E0 | `Sexy::SexyAppBase::ShowMemoryUsage` |
| 54F860 | 38 | 54FA40 | `std::map<Sexy::PixelFormat, std::pair<int, int>>::~map<Sexy::PixelFormat, std::pair<int, int>>` |
| 54F8A0 | 21 | 54FA80 | `Sexy::SexyAppBase::IsAltKeyUsed` |
| 54F8D0 | 2AA | 54FAB0 | `Sexy::SexyAppBase::DebugKeyDown` |
| 54FB80 | 5 | 54FD60 | `Sexy::SexyAppBase::DebugKeyDownAsync` |
| 54FB90 | B2A | 54FD70 | `Sexy::SexyAppBase::ProcessDeferredMessages` |
| 5507C0 | 2D | 5509B0 | `Sexy::SexyAppBase::NotifyCrashHook` |
| 5507F0 | 79E | 5509E0 | `Sexy::SexyAppBase::MakeWindow` |
| 550F90 | 71 | 551180 | `Sexy::SexyAppBase::DeleteNativeImageData` |
| 551010 | C6 | 551200 | `Sexy::SexyAppBase::DeleteExtraImageData` |
| 5510E0 | 71 | 5512D0 | `Sexy::SexyAppBase::ReInitImages` |
| 551160 | 6C | 551350 | `Sexy::SexyAppBase::LoadingThreadProcStub` |
| 5511D0 | 37 | 5513C0 | `Sexy::SexyAppBase::StartLoadingThread` |
| 551210 | 11A | 551400 | `Sexy::SexyAppBase::CursorThreadProc` |
| 551330 | 14 | 551520 | `Sexy::SexyAppBase::CursorThreadProcStub` |
| 551350 | 30 | 551540 | `Sexy::SexyAppBase::StartCursorThread` |
| 551380 | B9 | 551570 | `Sexy::SexyAppBase::SwitchScreenMode` |
| 551440 | 22 | 551630 | `Sexy::SexyAppBase::SwitchScreenMode` |
| 551470 | 23 | 551660 | `Sexy::SexyAppBase::SwitchScreenMode` |
| 5514A0 | 46 | 551690 | `Sexy::SexyAppBase::SetAlphaDisabled` |
| 5514F0 | 20F | 5516E0 | `Sexy::SexyAppBase::EnforceCursor` |
| 551700 | F9 | 5518F0 | `Sexy::SexyAppBase::ProcessSafeDeleteList` |
| 551800 | 6C | 5519F0 | `Sexy::SexyAppBase::UpdateFTimeAcc` |
| 551870 | 57D | 551A60 | `Sexy::SexyAppBase::Process` |
| 551DF0 | 37 | 551FE0 | `Sexy::SexyAppBase::DoMainLoop` |
| 551E30 | 174 | 552020 | `Sexy::SexyAppBase::UpdateAppStep` |
| 551FB0 | 46 | 5521A0 | `Sexy::SexyAppBase::UpdateApp` |
| 552000 | CE | 5521F0 | `Sexy::SexyAppBase::InitDDInterface` |
| 5520D0 | 1EF | 5522C0 | `Sexy::SexyAppBase::Start` |
| 5522C0 | 5 | 5524B0 | `Sexy::SexyAppBase::CheckSignature` |
| 5522D0 | 2ED | 5524C0 | `Sexy::SexyAppBase::LoadProperties` |
| 5525C0 | 81 | 5527B0 | `Sexy::SexyAppBase::ShowResourceError` |
| 552650 | 62 | 552840 | `Sexy::SexyAppBase::GetBoolean` |
| 5526C0 | 62 | 5528B0 | `Sexy::SexyAppBase::GetInteger` |
| 552730 | 9B | 552920 | `Sexy::SexyAppBase::GetString` |
| 5527D0 | E8 | 5529C0 | `Sexy::SexyAppBase::SetString` |
| 5528C0 | 44 | 552AB0 | `std::pair<const std::string, std::wstring>::~pair<const std::string, std::wstring>` |
| 552910 | BF | 552B00 | `Sexy::SexyAppBase::SetBoolean` |
| 5529D0 | BE | 552BC0 | `Sexy::SexyAppBase::SetInteger` |
| 552A90 | C0 | 552C80 | `Sexy::SexyAppBase::SetDouble` |
| 552B50 | 22 | 552D40 | `std::pair<std::string, int>::~pair<std::string, int>` |
| 552B80 | AF | 552D70 | `Sexy::SexyAppBase::DoParseCmdLine` |
| 552C30 | 1A3 | 552E20 | `Sexy::SexyAppBase::ParseCmdLine` |
| 552DE0 | 2D5 | 552FD0 | `GetMaxDemoFileNum` |
| 5530C0 | 38 | 5532B0 | `std::set<int>::~set<int>` |
| 553100 | 677 | 5532F0 | `Sexy::SexyAppBase::HandleCmdLineParam` |
| 553780 | E7 | 553980 | `Sexy::SexyAppBase::CreateMusicInterface` |
| 553870 | C44 | 553A70 | `Sexy::SexyAppBase::Init` |
| 5544C0 | 2F | 5546C0 | `Sexy::SexyAppBase::HandleGameAlreadyRunning` |
| 5544F0 | 104 | 5546F0 | `Sexy::SexyAppBase::CopyToClipboard` |
| 554600 | B3 | 554800 | `Sexy::SexyAppBase::GetClipboard` |
| 5546C0 | D | 5548C0 | `Sexy::SexyAppBase::SetCursor` |
| 5546D0 | D | 5548D0 | `Sexy::SexyAppBase::EnableCustomCursors` |
| 5546E0 | 22A | 5548E0 | `Sexy::SexyAppBase::GetImage` |
| 554910 | CE | 554B10 | `Sexy::SexyAppBase::CopyImage` |
| 5549E0 | 39 | 554BE0 | `Sexy::SexyAppBase::CopyImage` |
| 554A20 | 2F | 554C20 | `Sexy::SexyAppBase::PlaySample` |
| 554A50 | 41 | 554C50 | `Sexy::SexyAppBase::PlaySample` |
| 554AA0 | C | 554CA0 | `Sexy::SexyAppBase::IsMuted` |
| 554AB0 | 4D | 554CB0 | `Sexy::SexyAppBase::Mute` |
| 554B00 | 56 | 554D00 | `Sexy::SexyAppBase::Unmute` |
| 554B60 | 7 | 554D60 | `Sexy::SexyAppBase::GetMusicVolume` |
| 554B70 | 38 | 554D70 | `Sexy::SexyAppBase::SetMusicVolume` |
| 554BB0 | 7 | 554DB0 | `Sexy::SexyAppBase::GetSfxVolume` |
| 554BC0 | 38 | 554DC0 | `Sexy::SexyAppBase::SetSfxVolume` |
| 554C00 | D | 554E00 | `Sexy::SexyAppBase::GetMasterVolume` |
| 554C10 | 20 | 554E10 | `Sexy::SexyAppBase::SetMasterVolume` |
| 554C30 | 75 | 554E30 | `Sexy::SexyAppBase::AddMemoryImage` |
| 554CB0 | B4 | 554EB0 | `Sexy::SexyAppBase::RemoveMemoryImage` |
| 554D70 | 16 | 554F70 | `Sexy::SexyAppBase::Remove3DData` |
| 554D90 | A | 554F90 | `Sexy::SexyAppBase::Is3DAccelerated` |
| 554DA0 | 1E | 554FA0 | `Sexy::SexyAppBase::Is3DAccelerationSupported` |
| 554DC0 | 2B | 554FC0 | `Sexy::SexyAppBase::Is3DAccelerationRecommended` |
| 554DF0 | 5E | 554FF0 | `Sexy::SexyAppBase::DemoSyncRefreshRate` |
| 554E50 | 215 | 555050 | `Sexy::SexyAppBase::Set3DAcclerated` |
| 555070 | 2A6 | 555270 | `Sexy::SexyAppBase::SetSharedImage` |
| 555320 | 43 | 5414F0 | `std::pair<std::string, std::string>::~pair<std::string, std::string>` |
| 555370 | 326 | 555520 | `Sexy::SexyAppBase::GetSharedImage` |
| 5556A0 | 121 | 555850 | `Sexy::SexyAppBase::CleanSharedImages` |
| 5557D0 | 5 | 555980 | `Sexy::SexyAppBase::OverrideWindowProc` |
| 5557E0 | CB | 555990 | `std::basic_ostream<char>::operator<<` |
| 555930 | 9D | 555AE0 | `std::basic_ostream<char>::put` |
| 555A50 | 52 | 555C00 | `std::basic_ostream<char>::flush` |
| 555AB0 | E | 555C60 | `std::basic_ios<char>::~basic_ios<char>` |
| 555AC0 | F | 555C70 | `std::basic_istream<char>::~basic_istream<char>` |
| 555AD0 | 2B | 555C80 | `std::basic_streambuf<char>::~basic_streambuf<char>` |
| 555B00 | 6 | 555CB0 | `std::basic_streambuf<char>::overflow` |
| 555B10 | 3 | 5F7710 | `_jpeg_mem_init` |
| 555B20 | 4 | 555CC0 | `std::basic_streambuf<char>::underflow` |
| 555B30 | 28 | 555CD0 | `std::basic_streambuf<char>::uflow` |
| 555B60 | 16 | 555D00 | `std::basic_streambuf<char>::xsgetn` |
| 555B80 | 94 | 555D20 | `std::basic_streambuf<char>::_Xsgetn_s` |
| 555C20 | 92 | 555DC0 | `std::basic_streambuf<char>::xsputn` |
| 555CC0 | 1A | 555E60 | `std::basic_streambuf<char>::seekoff` |
| 555CE0 | 1A | 555E80 | `std::basic_streambuf<char>::seekpos` |
| 555D00 | 5 | 555EA0 | `std::basic_streambuf<char>::setbuf` |
| 555D10 | 40 | 555EB0 | `std::wstring::wstring` |
| 555D50 | 97 | 555EF0 | `std::wstring::erase` |
| 555DF0 | DC | 555F90 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::insert` |
| 555ED0 | 2BF | 556070 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::erase` |
| 556190 | 6A | 556330 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::find` |
| 556200 | 1D | 5563C0 | `std::list<tagMSG>::~list<tagMSG>` |
| 556220 | E0 | 5563E0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::insert` |
| 556300 | 2BF | 5564C0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |
| 5565C0 | D8 | 5567F0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::insert` |
| 5566A0 | 322 | 5568D0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::erase` |
| 5569D0 | 1A | 5BE6B0 | `std::list<std::string>::_Tidy` |
| 5569F0 | 26 | 556C00 | `std::list<std::pair<std::string, int>>::push_back` |
| 556A20 | 15F | 556C30 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::insert` |
| 556B80 | 15F | 556D90 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::insert` |
| 556CE0 | 15F | 556F70 | `std::_Tree<std::_Tmap_traits<std::string, double>>::insert` |
| 556E40 | 7B | 541D20 | `std::pair<std::string, std::string>::pair<std::string, std::string>` |
| 556EC0 | 85 | 5570D0 | `std::map<HWND__*, tagRECT, std::less<HWND__*>>::operator[]` |
| 556F50 | 73 | 557160 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::find` |
| 556FD0 | DF | 5571E0 | `std::basic_fstream<char>::basic_fstream<char>` |
| 5570B0 | 8F | 5572C0 | `std::basic_fstream<char>::~basic_fstream<char>` |
| 557140 | 37 | 557350 | `std::basic_iostream<char>::~basic_iostream<char>` |
| 557180 | 81 | 557390 | `std::basic_filebuf<char>::~basic_filebuf<char>` |
| 557210 | 32B | 557420 | `std::basic_filebuf<char>::overflow` |
| 557540 | 6E | 557750 | `std::basic_filebuf<char>::pbackfail` |
| 5575B0 | 45 | 5577C0 | `std::basic_filebuf<char>::underflow` |
| 557600 | 355 | 557810 | `std::basic_filebuf<char>::uflow` |
| 557960 | DB | 557B70 | `std::basic_filebuf<char>::seekoff` |
| 557A40 | EB | 557C50 | `std::basic_filebuf<char>::seekpos` |
| 557B30 | 7F | 557D40 | `std::basic_filebuf<char>::setbuf` |
| 557BB0 | 30 | 557DC0 | `std::basic_filebuf<char>::sync` |
| 557BE0 | 3B | 557DF0 | `std::basic_filebuf<char>::imbue` |
| 557C20 | 7F | 557E30 | `std::map<Sexy::PixelFormat, std::pair<int, int>>::operator[]` |
| 557CA0 | 7C | 557EB0 | `std::pair<const std::string, std::wstring>::pair<const std::string, std::wstring>` |
| 557D20 | DE | 557F30 | `std::_Tree<std::_Tset_traits<int>>::insert` |
| 557E00 | 39 | 558010 | `` std::basic_ostream<char>::`vector deleting destructor' `` |
| 557E40 | 28 | 558050 | `` std::basic_ios<char>::`scalar deleting destructor' `` |
| 557E70 | 39 | 558080 | `` std::basic_istream<char>::`scalar deleting destructor' `` |
| 557EB0 | 40 | 5580C0 | `` std::basic_streambuf<char>::`scalar deleting destructor' `` |
| 557EF0 | 76 | 542B10 | `std::pair<std::string, std::string>::pair<std::string, std::string>` |
| 557F70 | 35 | 558100 | `` std::basic_fstream<char>::`vector deleting destructor' `` |
| 557FB0 | 61 | 558140 | `` std::basic_iostream<char>::`scalar deleting destructor' `` |
| 558020 | 1E | 5581B0 | `` std::basic_filebuf<char>::`vector deleting destructor' `` |
| 558040 | 11 | 5581D0 | `std::basic_streambuf<char>::_Gnavail` |
| 558060 | 11 | 5581F0 | `std::basic_streambuf<char>::_Pnavail` |
| 558080 | 26 | 558210 | `std::wstring::wstring` |
| 5580B0 | 1ED | 558240 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Insert` |
| 5582A0 | 38 | 558430 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Tidy` |
| 5582E0 | 1E8 | 558490 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Insert` |
| 5584D0 | 4C | 55C640 | `std::_Tree<std::_Tset_traits<int>>::_Lrotate` |
| 558520 | 38 | 5586F0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Tidy` |
| 558560 | 1E6 | 558730 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Insert` |
| 558750 | 4C | 558920 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Lrotate` |
| 5587A0 | 1C | 558970 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Max` |
| 5587C0 | 50 | 558990 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Rrotate` |
| 558810 | 38 | 5589E0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Tidy` |
| 558850 | 1A | 558A20 | `std::list<std::pair<std::string, int>>::_Buynode` |
| 558870 | 1E8 | 558A40 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Insert` |
| 558A60 | 38 | 558C30 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Tidy` |
| 558AA0 | 1E8 | 558C70 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Insert` |
| 558C90 | 38 | 558E60 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Tidy` |
| 558CD0 | 1E8 | 558EA0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Insert` |
| 558EC0 | 38 | 559090 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Tidy` |
| 558F00 | 38 | 5590D0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Tidy` |
| 558F40 | 1C6 | 559110 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::insert` |
| 559110 | 37 | 5592E0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::lower_bound` |
| 559150 | 46 | 559320 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Tidy` |
| 5591A0 | 6A | 559370 | `std::basic_iostream<char>::basic_iostream<char>` |
| 559210 | 104 | 5593E0 | `std::basic_filebuf<char>::open` |
| 559320 | 4B | 5594F0 | `std::basic_filebuf<char>::close` |
| 559370 | 312 | 559540 | `std::basic_filebuf<char>::_Endwrite` |
| 559690 | 64 | 559860 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::insert` |
| 559700 | 1C0 | 5598D0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::insert` |
| 5598C0 | 1E8 | 559A90 | `std::_Tree<std::_Tset_traits<int>>::_Insert` |
| 559AB0 | 85 | 559C80 | `std::basic_ostream<char>::sentry::sentry` |
| 559B40 | 70 | 559D10 | `std::basic_ostream<char>::sentry::~sentry` |
| 559BB0 | 24D | 559D80 | `std::num_put<char>::do_put` |
| 559E00 | 92 | 559FD0 | `std::num_put<char>::do_put` |
| 559EA0 | 92 | 55A070 | `std::num_put<char>::do_put` |
| 559F40 | 92 | 55A110 | `std::num_put<char>::do_put` |
| 559FE0 | 92 | 55A1B0 | `std::num_put<char>::do_put` |
| 55A080 | 1CE | 55A250 | `std::num_put<char>::do_put` |
| 55A250 | 1D4 | 55A420 | `std::num_put<char>::do_put` |
| 55A430 | 79 | 55A600 | `std::num_put<char>::do_put` |
| 55A4B0 | 1C | 55A680 | `std::codecvt<char, char, int>::do_out` |
| 55A4D0 | 12 | 55A6A0 | `std::codecvt<char, char, int>::do_unshift` |
| 55A4F0 | 15 | 55A6C0 | `std::codecvt<char, char, int>::do_length` |
| 55A510 | 1D | 5BEF00 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::const_iterator::operator==` |
| 55A530 | 53 | 55A6E0 | `std::basic_ostream<char>::_Osfx` |
| 55A590 | 8F | 55A740 | `std::basic_istream<char>::basic_istream<char>` |
| 55A620 | A3 | 55A7D0 | `std::basic_streambuf<char>::basic_streambuf<char>` |
| 55A6D0 | 30 | 55A880 | `std::basic_streambuf<char>::getloc` |
| 55A700 | 58 | 55A8B0 | `std::basic_streambuf<char>::_Init` |
| 55A760 | EF | 55A910 | `std::wstring::assign` |
| 55A850 | DA | 55AA00 | `std::wstring::assign` |
| 55A930 | 37 | 55AAE0 | `std::_String_const_iterator<char>::operator*` |
| 55A970 | C7 | 55AB20 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::erase` |
| 55AA40 | 38 | 55ABF0 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Buynode` |
| 55AA80 | 9A | 55AC70 | `std::list<Sexy::Dialog*>::_Incsize` |
| 55AB20 | 3A | 55AD10 | `std::list<tagMSG>::_Buynode` |
| 55AB60 | 9A | 55AD50 | `std::list<tagMSG>::_Incsize` |
| 55AC00 | C7 | 55ADF0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |
| 55ACD0 | C7 | 55AEC0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::erase` |
| 55ADA0 | 95 | 55AF90 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Buynode` |
| 55AE50 | 9A | 55B080 | `std::list<Sexy::WidgetSafeDeleteInfo>::_Incsize` |
| 55AEF0 | 58 | 5BC690 | `std::list<std::string>::clear` |
| 55AF50 | 77 | 55B120 | `std::list<std::pair<std::string, int>>::_Buynode` |
| 55AFE0 | 9A | 55B1B0 | `std::list<std::pair<std::string, int>>::_Incsize` |
| 55B080 | C7 | 55B250 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::erase` |
| 55B150 | 4C | 55B320 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Lrotate` |
| 55B1A0 | 50 | 55B370 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Rrotate` |
| 55B1F0 | 86 | 55B3C0 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Buynode` |
| 55B290 | C7 | 55B460 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::erase` |
| 55B360 | 50 | 55B610 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Rrotate` |
| 55B3B0 | A1 | 55B660 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Buynode` |
| 55B470 | C7 | 55B720 | `std::_Tree<std::_Tmap_traits<std::string, double>>::erase` |
| 55B540 | 4C | 55B7F0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Lrotate` |
| 55B590 | A1 | 55B890 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Buynode` |
| 55B650 | C7 | 55B950 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::erase` |
| 55B720 | 61 | 55BA90 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::const_iterator::_Inc` |
| 55B790 | B2 | 55BB00 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::insert` |
| 55B850 | B7 | 55BBC0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::erase` |
| 55B910 | 220 | 55BC80 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Insert` |
| 55BB30 | C7 | 55BEA0 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::erase` |
| 55BC00 | 1ED | 55BF70 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::_Insert` |
| 55BDF0 | DC | 55C1D0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::insert` |
| 55BED0 | C7 | 55C2B0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::erase` |
| 55BFA0 | 1ED | 55C380 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Insert` |
| 55C190 | C7 | 55C570 | `std::_Tree<std::_Tset_traits<int>>::erase` |
| 55C260 | 50 | 5586A0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Rrotate` |
| 55C2B0 | 6D4 | 55C6D0 | `std::num_put<char>::_Fput` |
| 55C990 | 91 | 55CDB0 | `std::num_put<char>::_Ifmt` |
| 55CA30 | 31C | 55CE50 | `std::num_put<char>::_Iput` |
| 55CD50 | 7A | 55D170 | `std::num_put<char>::_Put` |
| 55CDD0 | 71 | 55D1F0 | `std::num_put<char>::_Rep` |
| 55CE50 | 1D | 55D270 | `std::numpunct<char>::falsename` |
| 55CE70 | 1D | 55D290 | `std::numpunct<char>::truename` |
| 55CE90 | 4 | 55D2B0 | `std::numpunct<char>::do_decimal_point` |
| 55CEA0 | 4 | 55D2C0 | `std::numpunct<char>::do_thousands_sep` |
| 55CEB0 | 4C | 55D2D0 | `std::numpunct<char>::do_grouping` |
| 55CF00 | 4C | 55D320 | `std::numpunct<char>::do_falsename` |
| 55CF50 | 4C | 55D370 | `std::numpunct<char>::do_truename` |
| 55CFA0 | 43 | 55D3C0 | `` std::numpunct<char>::`scalar deleting destructor' `` |
| 55CFF0 | FD | 55D410 | `std::string::insert` |
| 55D0F0 | C7 | 55D510 | `std::wstring::_Grow` |
| 55D1C0 | 37 | 55D620 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Buynode` |
| 55D200 | 31A | 55D660 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::erase` |
| 55D520 | 37 | 55D980 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Buynode` |
| 55D560 | 30F | 55D9C0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::erase` |
| 55D870 | 30F | 55DCD0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::erase` |
| 55DB80 | 37 | 55DFE0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Buynode` |
| 55DBC0 | 323 | 55E020 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::erase` |
| 55DEF0 | 37 | 55E350 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Buynode` |
| 55DF30 | 77 | 55E390 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::const_iterator::_Dec` |
| 55DFB0 | 2C6 | 55E410 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::erase` |
| 55E280 | 35 | 55E6E0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::clear` |
| 55E2C0 | 45 | 55E720 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Lrotate` |
| 55E310 | 49 | 55E770 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Rrotate` |
| 55E360 | 37 | 55E7C0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Buynode` |
| 55E3A0 | 4A | 55E800 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Buynode` |
| 55E3F0 | 2BF | 55E850 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::erase` |
| 55E6B0 | 50 | 55EB10 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::_Rrotate` |
| 55E700 | 37 | 59F200 | `std::_Tree<std::_Tmap_traits<char, int>>::_Buynode` |
| 55E740 | 77 | 55EB60 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::const_iterator::_Dec` |
| 55E7C0 | 2BF | 55EBE0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::erase` |
| 55EA80 | 4C | 55EEA0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Lrotate` |
| 55EAD0 | 50 | 55EEF0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Rrotate` |
| 55EB20 | 37 | 55EF40 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Buynode` |
| 55EB60 | 3E | 55EF80 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Buynode` |
| 55EBA0 | 2BF | 55F040 | `std::_Tree<std::_Tset_traits<int>>::erase` |
| 55EE60 | 1C | 558680 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Max` |
| 55EE80 | 37 | 55D5E0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Buynode` |
| 55EEC0 | CB | 55F300 | `std::num_put<char>::_Putgrouped` |
| 55EF90 | 50 | 55F3D0 | `std::ostreambuf_iterator<char, std::char_traits<char>>::operator=` |
| 55EFE0 | 1D | 55F420 | `std::numpunct<char>::grouping` |
| 55F000 | 23 | 55F440 | `std::numpunct<char>::_Tidy` |
| 55F030 | 77 | 55F470 | `std::pair<const std::string, std::wstring>::pair<const std::string, std::wstring>` |
| 55F0B0 | 71 | 55F4F0 | `std::basic_ios<char>::widen` |
| 55F130 | 80 | 55F570 | `std::wstring::_Copy` |
| 55F280 | 7D | 55F6C0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Erase` |
| 55F300 | 76 | 55F740 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Erase` |
| 55F380 | 1C | 55F7C0 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Max` |
| 55F3A0 | 1C | 59C820 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Max` |
| 55F3C0 | 56 | 55F7E0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Erase` |
| 55F420 | 1C | 55F8D0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Max` |
| 55F440 | 86 | 55F840 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Erase` |
| 55F4D0 | 50 | 55B840 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Rrotate` |
| 55F520 | 35 | 55F8F0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Erase` |
| 55F560 | 1C | 55F930 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Max` |
| 55F580 | 77 | 55F950 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::const_iterator::_Dec` |
| 55F600 | 61 | 55F9D0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::const_iterator::_Inc` |
| 55F670 | 35 | 55FA40 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Erase` |
| 55F6B0 | 1C | 55FA80 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Max` |
| 55F6D0 | 77 | 55FAA0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::const_iterator::_Dec` |
| 55F750 | 61 | 55FB20 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::const_iterator::_Inc` |
| 55F7C0 | 61 | 55FC00 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::const_iterator::_Inc` |
| 55F830 | 61 | 55FB90 | `std::_Tree<std::_Tmap_traits<std::string, double>>::const_iterator::_Inc` |
| 55F8A0 | 61 | 55C160 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::const_iterator::_Inc` |
| 55F910 | 12B | 55FC70 | `std::use_facet<std::ctype<char>>` |
| 55FA40 | 1D4 | 55FDA0 | `std::operator<<<std::char_traits<char>>` |
| 55FC50 | 20C | 55FFB0 | `std::operator<<<char,std::char_traits<char>,std::allocator<char>>` |
| 55FEA0 | 12B | 560200 | `std::use_facet<std::num_put<char>>` |
| 55FFD0 | 12B | 560330 | `std::use_facet<std::codecvt<char, char, int>>` |
| 560100 | 7B | 560460 | `std::operator<<std::string,std::string>` |
| 560180 | 12B | 5604E0 | `std::use_facet<std::numpunct<char>>` |
| 5602B0 | 51 | 560660 | `std::_Allocate<std::_List_nod<std::pair<std::string, int>>::_Node>` |
| 560310 | 4E | 5606C0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Node>` |
| 560360 | 63 | 560710 | `std::_Construct<std::pair<std::string, int>, std::pair<std::string, int>>` |
| 5603D0 | 51 | 5C4390 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<Sexy::PerfInfo>>::_Node>` |
| 560430 | 53 | 5607D0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Node>` |
| 560490 | 4F | 560610 | `std::_Allocate<std::_List_nod<tagMSG>::_Node>` |
| 5604E0 | 55 | 560830 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Node>` |
| 560540 | 56 | 560890 | `std::_Allocate<wchar_t>` |
| 5605A0 | 51 | 5608F0 | `std::pair<const std::string, std::vector<std::string>>::~pair<const std::string, std::vector<std::string>>` |
| 560600 | 6E | 560950 | `std::num_put<char>::_Getcat` |
| 560670 | 6E | 5609C0 | `std::codecvt<char, char, int>::_Getcat` |
| 5606E0 | 6E | 560A30 | `std::numpunct<char>::_Getcat` |
| 560750 | A4 | 560AA0 | `std::num_put<char>::num_put<char>` |
| 560800 | 99 | 560B50 | `std::codecvt<char, char, int>::codecvt<char, char, int>` |
| 5608A0 | C4 | 560BF0 | `std::numpunct<char>::numpunct<char>` |
| 560970 | BF | 560CC0 | `std::numpunct<char>::_Init` |
| 560A50 | 44 | 560DA0 | `std::_Maklocstr<char>` |
| 560AA0 | 29 | 560DF0 | `Sexy::Ratio::operator!=` |
| 560AD0 | 34 | 560E20 | `Sexy::Ratio::operator>` |
| 560B10 | 6A | 560E60 | `Sexy::D3DTester::TestException::TestException` |
| 560B80 | 41 | 560ED0 | `` Sexy::D3DTester::TestException::`scalar deleting destructor' `` |
| 560BD0 | 1F5 | 560F50 | `Sexy::DDInterface::DDInterface` |
| 560DD0 | 1E | 561150 | `` Sexy::DDInterface::`scalar deleting destructor' `` |
| 560DF0 | 5 | 561170 | `std::set<Sexy::DDImage*, std::less<Sexy::DDImage*>>::~set<Sexy::DDImage*, std::less<Sexy::DDImage*>>` |
| 560E00 | E3 | 561180 | `Sexy::DDInterface::~DDInterface` |
| 560EF0 | A1 | 561270 | `Sexy::DDInterface::ResultToString` |
| 560FB0 | CF | 561330 | `Sexy::DDInterface::GotDXError` |
| 561080 | 7 | 561400 | `Sexy::DDInterface::GetScreenImage` |
| 561090 | 206 | 561410 | `Sexy::DDInterface::CreateSurface` |
| 5612A0 | 8B | 561620 | `Sexy::DDInterface::ClearSurface` |
| 561330 | C3 | 5616B0 | `Sexy::DDInterface::Do3DTest` |
| 561400 | 1224 | 561780 | `Sexy::DDInterface::Init` |
| 562630 | 17D | 5629B0 | `Sexy::DDInterface::WindowResize` |
| 5627B0 | 16D | 562B30 | `Sexy::DDInterface::SetVideoOnlyDraw` |
| 562920 | 6F | 562CA0 | `Sexy::DDInterface::AddDDImage` |
| 562990 | A1 | 562D10 | `Sexy::DDInterface::RemoveDDImage` |
| 562A40 | D | 562DC0 | `Sexy::DDInterface::Remove3DData` |
| 562A50 | 184 | 562DD0 | `Sexy::DDInterface::Cleanup` |
| 562BE0 | 770 | 562F60 | `Sexy::DDInterface::Redraw` |
| 563350 | 11C | 5636D0 | `Sexy::DDInterface::RestoreOldCursorAreaFrom` |
| 563470 | 432 | 5637F0 | `Sexy::DDInterface::DrawCursorTo` |
| 5638B0 | 670 | 563C30 | `Sexy::DDInterface::MoveCursorTo` |
| 563F20 | 2E | 5642A0 | `Sexy::DDInterface::SetCursorImage` |
| 563F50 | 93 | 5642D0 | `Sexy::DDInterface::SetCursorPos` |
| 563FF0 | 14 | 564370 | `Sexy::Color::Color` |
| 564010 | 34 | 564390 | `Sexy::Color::Color` |
| 564050 | 16 | 5643D0 | `Sexy::Color::Color` |
| 564070 | 16 | 5643F0 | `Sexy::Color::Color` |
| 564090 | 18 | 564410 | `Sexy::Color::Color` |
| 5640B0 | 3 | 564430 | `Sexy::Color::GetRed` |
| 5640C0 | 4 | 564440 | `Sexy::Color::GetGreen` |
| 5640D0 | 15 | 564450 | `Sexy::Color::ToInt` |
| 5640F0 | 34 | 564470 | `Sexy::operator==` |
| 564130 | 27 | 5644B0 | `Sexy::operator!=` |
| 564160 | 165 | 5644E0 | `Sexy::D3DInterface::CheckDXError` |
| 5642D0 | BD | 564650 | `Sexy::D3DInterface::D3DInterface` |
| 564390 | 1E | 564710 | `` Sexy::D3DInterface::`scalar deleting destructor' `` |
| 5643B0 | 7A | 564730 | `Sexy::D3DInterface::~D3DInterface` |
| 564430 | BD | 5647B0 | `Sexy::D3DInterface::MakeDDPixelFormat` |
| 564510 | AA | 564890 | `Sexy::D3DInterface::GetDDPixelFormat` |
| 5645C0 | 17 | 564940 | `Sexy::D3DInterface::PixelFormatsCallback` |
| 5645E0 | 8A | 564960 | `Sexy::D3DInterface::UpdateViewport` |
| 564670 | 2A | 5649F0 | `EnumZBufferCallback` |
| 5646A0 | 20A | 564A20 | `Sexy::D3DInterface::InitD3D` |
| 5648B0 | 6E | 564C30 | `Sexy::D3DInterface::InitFromDDInterface` |
| 564920 | 159 | 564CA0 | `Sexy::D3DInterface::PreDraw` |
| 564A80 | 11D | 564E00 | `CreateTextureSurface` |
| 564BA0 | EF | 564F20 | `CopyImageToTexture8888` |
| 564C90 | 68 | 565010 | `CopyTexture8888ToImage` |
| 564D00 | 17B | 565080 | `CopyImageToTexture4444` |
| 564E80 | AB | 565200 | `CopyTexture4444ToImage` |
| 564F30 | 15E | 5652B0 | `CopyImageToTexture565` |
| 565090 | B2 | 565410 | `CopyTexture565ToImage` |
| 565150 | 63 | 5654D0 | `CopyImageToTexturePalette8` |
| 5651C0 | DD | 565540 | `CopyTexturePalette8ToImage` |
| 5652A0 | 193 | 565620 | `CopyImageToTexture` |
| 565460 | 17 | 5657E0 | `GetClosestPowerOf2Above` |
| 565480 | 1C | 565800 | `IsPowerOf2` |
| 5654A0 | 14C | 565820 | `GetBestTextureDimensions` |
| 5655F0 | 32 | 565970 | `Sexy::TextureData::TextureData` |
| 565630 | 60 | 5659B0 | `Sexy::TextureData::~TextureData` |
| 565690 | 82 | 565A10 | `Sexy::TextureData::ReleaseTextures` |
| 565720 | 2B2 | 565AA0 | `Sexy::TextureData::CreateTextureDimensions` |
| 5659E0 | 31A | 565D60 | `Sexy::TextureData::CreateTextures` |
| 565D00 | 3B | 566080 | `Sexy::TextureData::CheckCreateTextures` |
| 565D40 | E5 | 5660C0 | `Sexy::TextureData::GetTexture` |
| 565E30 | 7A | 5661B0 | `SetLinearFilter` |
| 565EB0 | 285 | 566230 | `Sexy::TextureData::Blt` |
| 566140 | 12 | 5664C0 | `VertexList::~VertexList` |
| 566160 | 5C | 5664E0 | `VertexList::reserve` |
| 5661C0 | 3F | 566540 | `VertexList::push_back` |
| 566200 | 36 | 566580 | `VertexList::operator=` |
| 566240 | 22 | 5665C0 | `GetCoord` |
| 566280 | 1CE | 566600 | `Interpolate` |
| 566450 | 2C8 | 5667D0 | `BuildClippedPrimitive` |
| 566720 | C6 | 566AA0 | `DrawPolyClipped` |
| 5667F0 | DA | 566B70 | `DoPolyTextureClip` |
| 5668D0 | 59B | 566C50 | `Sexy::TextureData::BltTransformed` |
| 566E70 | AF1 | 5671F0 | `Sexy::TextureData::BltTriangles` |
| 567970 | EA | 567CF0 | `Sexy::D3DInterface::CreateImageTexture` |
| 567A60 | 1E0 | 567DE0 | `Sexy::D3DInterface::RecoverBits` |
| 567C60 | 96 | 567FE0 | `Sexy::D3DInterface::RemoveMemoryImage` |
| 567D00 | 11C | 568080 | `Sexy::D3DInterface::Cleanup` |
| 567E20 | 46 | 5681A0 | `Sexy::D3DInterface::SetupDrawMode` |
| 567E70 | 92 | 5681F0 | `Sexy::D3DInterface::Blt` |
| 567F10 | 92 | 568290 | `Sexy::D3DInterface::BltMirror` |
| 567FB0 | 62 | 568330 | `Sexy::D3DInterface::BltClipF` |
| 568020 | CB | 5683A0 | `Sexy::D3DInterface::StretchBlt` |
| 5680F0 | AA | 568470 | `Sexy::D3DInterface::BltRotated` |
| 5681A0 | 201 | 568520 | `Sexy::D3DInterface::BltTransformed` |
| 5683B0 | 22D | 568730 | `Sexy::D3DInterface::DrawLine` |
| 5685E0 | 276 | 568960 | `Sexy::D3DInterface::FillRect` |
| 568860 | 248 | 568BE0 | `Sexy::D3DInterface::FillPoly` |
| 568AB0 | 8D | 568E30 | `Sexy::D3DInterface::DrawTrianglesTex` |
| 568B40 | 24 | 568EC0 | `Sexy::D3DInterface::Flush` |
| 568B70 | 12 | 568EF0 | `Sexy::D3DTestImage::D3DTestImage` |
| 568B90 | 1E | 568F10 | `` Sexy::D3DTestImage::`scalar deleting destructor' `` |
| 568BB0 | 22 | 568F30 | `Sexy::D3DTestImage::D3DTestImage` |
| 568BE0 | 10 | 568F60 | `Sexy::D3DTestImage::~D3DTestImage` |
| 568BF0 | 41 | 568F70 | `Sexy::D3DTestImage::Create` |
| 568C40 | 15 | 568FC0 | `Sexy::D3DTestImage::FreeImage` |
| 568C60 | 32 | 568FE0 | `Sexy::D3DTestImage::FillRect` |
| 568CA0 | 3A | 569020 | `Sexy::D3DTestImage::MakeVerticalBands` |
| 568CE0 | 111 | 569060 | `Sexy::D3DTestImage::CopyToTexture8888` |
| 568E00 | 166 | 569180 | `Sexy::D3DTestImage::CopyToTexture4444` |
| 568F70 | 19C | 5692F0 | `Sexy::D3DTestImage::DrawPieceToDevice` |
| 569110 | 9A | 569490 | `Sexy::D3DTestImage::DrawToDevice` |
| 5691B0 | 47 | 569530 | `Sexy::D3DTestImage::ColorDistance` |
| 569200 | 76 | 569580 | `Sexy::D3DTestImage::IsUniformColor` |
| 569280 | 65 | 569600 | `Sexy::D3DTestImage::CheckUniformBands` |
| 5692F0 | 1C | 569670 | `D3DTestHighBit` |
| 569310 | 91 | 569690 | `Sexy::D3DTester::D3DTester` |
| 5693B0 | 1E | 569730 | `` Sexy::D3DTester::`scalar deleting destructor' `` |
| 5693D0 | E6 | 569750 | `Sexy::D3DTester::~D3DTester` |
| 5694C0 | 264 | 569840 | `Sexy::D3DTester::CheckRegistry` |
| 569730 | E6 | 569AB0 | `Sexy::D3DTester::WriteToRegistry` |
| 569820 | 16A | 569BA0 | `Sexy::D3DTester::FileContains` |
| 569990 | B9 | 569D10 | `Sexy::D3DTester::IsSupportedCard` |
| 569A50 | 956 | 569DD0 | `Sexy::D3DTester::Init` |
| 56A3F0 | 17 | 56A770 | `Sexy::D3DTester::PixelFormatsCallback` |
| 56A410 | 82 | 56A790 | `Sexy::D3DTester::Cleanup` |
| 56A4A0 | 10 | 56A820 | `Sexy::D3DTester::Fail` |
| 56A4B0 | 13 | 56A830 | `Sexy::D3DTester::Warn` |
| 56A4D0 | FD | 56A850 | `Sexy::D3DTester::CheckDXError` |
| 56A5D0 | 71 | 56A950 | `Sexy::D3DTester::TestException::TestException` |
| 56A650 | 154 | 56A9D0 | `Sexy::D3DTester::CopyPrimaryToTestImage` |
| 56A7B0 | 249 | 56AB30 | `Sexy::D3DTester::TestAlphaBlend` |
| 56AA40 | 249 | 56ADC0 | `Sexy::D3DTester::TestAdditiveBlend` |
| 56ACD0 | 249 | 56B050 | `Sexy::D3DTester::TestAlphaAddBlend` |
| 56AF60 | 26C | 56B2E0 | `Sexy::D3DTester::TestAlphaModulate` |
| 56B210 | 1A9 | 56B590 | `Sexy::D3DTester::TestClipProblem` |
| 56B400 | 3A | 56B780 | `Sexy::D3DTester::DoTest` |
| 56B440 | D | 56B7C0 | `Sexy::D3DTester::SetVidMemoryConstraints` |
| 56B450 | B1 | 56B7D0 | `Sexy::D3DTester::TestD3D` |
| 56B510 | 5B | 56B890 | `Sexy::DDImage::DDImage` |
| 56B570 | 1E | 56B8F0 | `` Sexy::DDImage::`scalar deleting destructor' `` |
| 56B590 | 68 | 56B910 | `Sexy::DDImage::DDImage` |
| 56B600 | 70 | 56B980 | `Sexy::DDImage::~DDImage` |
| 56B670 | 26 | 56B9F0 | `Sexy::DDImage::Init` |
| 56B6A0 | 25 | 56BA20 | `Sexy::DDImage::Check3D` |
| 56B6D0 | 1A | 56BA50 | `Sexy::DDImage::Check3D` |
| 56B6F0 | 53 | 56BA70 | `Sexy::DDImage::LockSurface` |
| 56B750 | 27 | 56BAD0 | `Sexy::DDImage::UnlockSurface` |
| 56B780 | 63 | 56BB00 | `Sexy::DDImage::SetSurface` |
| 56B7F0 | 901 | 56BB70 | `Sexy::DDImage::GenerateDDSurface` |
| 56C100 | 34 | 56C480 | `Sexy::DDImage::DeleteDDSurface` |
| 56C140 | 15 | 56C4C0 | `Sexy::DDImage::ReInit` |
| 56C160 | 7F | 56C4E0 | `Sexy::DDImage::PurgeBits` |
| 56C1E0 | 50 | 56C560 | `Sexy::DDImage::DeleteAllNonSurfaceData` |
| 56C230 | 15 | 56C5B0 | `Sexy::DDImage::DeleteNativeData` |
| 56C250 | 15 | 56C5D0 | `Sexy::DDImage::DeleteExtraBuffers` |
| 56C270 | 1F | 56C5F0 | `Sexy::DDImage::SetVideoMemory` |
| 56C290 | 10A | 56C610 | `Sexy::DDImage::RehupFirstPixelTrans` |
| 56C3A0 | 13 | 56C720 | `Sexy::DDImage::GetSurface` |
| 56C3C0 | 43 | 56C740 | `Sexy::DDImage::PolyFill3D` |
| 56C410 | B8 | 56C790 | `Sexy::DDImage::FillRect` |
| 56C4D0 | 11E8 | 56C850 | `Sexy::DDImage::NormalDrawLine` |
| 56D6C0 | C5B | 56DA40 | `Sexy::DDImage::AdditiveDrawLine` |
| 56E320 | 21E | 56E6A0 | `Sexy::DDImage::DrawLine` |
| 56E540 | 2745 | 56E8C0 | `Sexy::DDImage::NormalDrawLineAA` |
| 570C90 | 21E | 571010 | `Sexy::DDImage::DrawLineAA` |
| 570EB0 | C | 571230 | `Sexy::DDImage::CommitBits` |
| 570EC0 | 31 | 571240 | `Sexy::DDImage::Create` |
| 570F00 | 20 | 571280 | `Sexy::DDImage::BitsChanged` |
| 570F20 | 248 | 5712A0 | `Sexy::DDImage::GetBits` |
| 571170 | 47C | 5714F0 | `Sexy::DDImage::NormalFillRect` |
| 5715F0 | 413 | 571970 | `Sexy::DDImage::AdditiveFillRect` |
| 571A10 | 3A99 | 571D90 | `Sexy::DDImage::NormalBlt` |
| 5754B0 | 23B3 | 575830 | `Sexy::DDImage::NormalBltMirror` |
| 577870 | 125E | 577BF0 | `Sexy::DDImage::AdditiveBlt` |
| 578AD0 | 130A | 578E50 | `Sexy::DDImage::AdditiveBltMirror` |
| 579DE0 | 267 | 57A160 | `Sexy::DDImage::Blt` |
| 57A050 | B2 | 57A3D0 | `Sexy::DDImage::BltMirror` |
| 57A110 | 171 | 57A490 | `Sexy::DDImage::BltF` |
| 57A290 | 7318 | 57A610 | `Sexy::DDImage::BltRotated` |
| 5815B0 | 21B5 | 581930 | `Sexy::DDImage::StretchBlt` |
| 583770 | 1DC6 | 583AF0 | `Sexy::DDImage::StretchBltMirror` |
| 585540 | 12C | 5858C0 | `Sexy::DDImage::BltMatrix` |
| 585670 | 128 | 5859F0 | `Sexy::DDImage::BltTrianglesTex` |
| 5857A0 | 19 | 585B20 | `Sexy::DDImage::Palletize` |
| 5857C0 | 505 | 585B40 | `Sexy::DDImage::FillScanLinesWithCoverage` |
| 585CD0 | 1D6 | 586050 | `Sexy::DDImage::ReadFromCache` |
| 585EB0 | 541 | 586230 | `Sexy::DDImage::WriteToCache` |
| 586400 | 15 | 586780 | `Sexy::Font::Font` |
| 586420 | 1E | 5867A0 | `` Sexy::Font::`scalar deleting destructor' `` |
| 586440 | 1F | 5867C0 | `Sexy::Font::Font` |
| 586460 | 7 | 5867E0 | `Sexy::Font::~Font` |
| 586470 | 4 | 5867F0 | `Sexy::Font::GetAscent` |
| 586480 | 4 | 586800 | `Sexy::Font::GetAscentPadding` |
| 586490 | 7 | 586810 | `Sexy::Font::GetDescent` |
| 5864A0 | 4 | 586820 | `Sexy::Font::GetHeight` |
| 5864B0 | 4 | 586830 | `Sexy::Font::GetLineSpacingOffset` |
| 5864C0 | 7 | 586840 | `Sexy::Font::GetLineSpacing` |
| 5864D0 | 5 | 586850 | `Sexy::Font::StringWidth` |
| 5864E0 | 93 | 586860 | `Sexy::Font::CharWidth` |
| 586580 | F | 586900 | `Sexy::Font::CharWidthKern` |
| 586590 | 87 | 586920 | `Sexy::GraphicsState::CopyStateFrom` |
| 586620 | 58 | 5869B0 | `Sexy::Graphics::Graphics` |
| 586680 | 1E | 586A10 | `` Sexy::Graphics::`scalar deleting destructor' `` |
| 5866A0 | D2 | 586A30 | `Sexy::Graphics::Graphics` |
| 586780 | 24 | 586B10 | `Sexy::Graphics::~Graphics` |
| 5867B0 | 84 | 586B40 | `Sexy::Graphics::PushState` |
| 586840 | 53 | 586BD0 | `Sexy::Graphics::PopState` |
| 5868A0 | 70 | 586C30 | `Sexy::Graphics::Create` |
| 586910 | 4 | 586CA0 | `Sexy::Graphics::GetFont` |
| 586920 | 4 | 586CB0 | `Sexy::Graphics::SetFont` |
| 586930 | 18 | 586CC0 | `Sexy::Graphics::SetColor` |
| 586950 | 4 | 586CE0 | `Sexy::Graphics::GetColor` |
| 586960 | 4 | 586CF0 | `Sexy::Graphics::SetDrawMode` |
| 586970 | 4 | 586D00 | `Sexy::Graphics::GetDrawMode` |
| 586980 | 4 | 586D10 | `Sexy::Graphics::SetColorizeImages` |
| 586990 | 4 | 586D20 | `Sexy::Graphics::GetColorizeImages` |
| 5869A0 | 4 | 586D30 | `Sexy::Graphics::SetFastStretch` |
| 5869B0 | 4 | 586D40 | `Sexy::Graphics::SetLinearBlend` |
| 5869C0 | 6C | 586D50 | `Sexy::Graphics::FillRect` |
| 586A30 | 1B | 586DC0 | `Sexy::Graphics::FillRect` |
| 586A50 | 105 | 586DE0 | `Sexy::Graphics::DrawRect` |
| 586B60 | 1B | 586EF0 | `Sexy::Graphics::DrawRect` |
| 586B80 | 170 | 586F10 | `Sexy::Graphics::DrawLineClipHelper` |
| 586CF0 | 93 | 587080 | `Sexy::Graphics::DrawLine` |
| 586D90 | 2D | 587120 | `Sexy::Graphics::DrawString` |
| 586DC0 | 119 | 587150 | `Sexy::Graphics::DrawImage` |
| 586EE0 | 217 | 587270 | `Sexy::Graphics::DrawImage` |
| 587100 | 85 | 587490 | `Sexy::Graphics::DrawImageMirror` |
| 587190 | 87 | 587520 | `Sexy::Graphics::DrawImage` |
| 587220 | 73 | 5875B0 | `Sexy::Graphics::DrawImage` |
| 5872A0 | 75 | 587630 | `Sexy::Graphics::DrawImageF` |
| 587320 | 5A | 5876B0 | `Sexy::Graphics::DrawImageF` |
| 587380 | 4E | 587710 | `Sexy::Graphics::DrawTrianglesTex` |
| 5873D0 | 2A | 587760 | `Sexy::Graphics::ClearClipRect` |
| 587400 | 86 | 587790 | `Sexy::Graphics::SetClipRect` |
| 587490 | 17 | 587820 | `Sexy::Graphics::SetClipRect` |
| 5874B0 | 61 | 587840 | `Sexy::Graphics::ClipRect` |
| 587520 | 17 | 5878B0 | `Sexy::Graphics::Translate` |
| 587540 | 25 | 5878D0 | `Sexy::Graphics::SetScale` |
| 587570 | 30 | 587900 | `Sexy::Graphics::DrawImageBox` |
| 5875A0 | 51B | 587930 | `Sexy::Graphics::DrawImageBox` |
| 587AC0 | 24 | 587E50 | `Sexy::Graphics::DrawImageCel` |
| 587AF0 | 69 | 587E80 | `Sexy::Graphics::DrawImageCel` |
| 587B60 | 3C7 | 587EF0 | `Sexy::Graphics::WriteString` |
| 587F30 | 42 | 5882C0 | `WriteWordWrappedHelper` |
| 587F80 | 39A | 588310 | `Sexy::Graphics::WriteWordWrapped` |
| 588320 | 4F | 5886B0 | `Sexy::Graphics::DrawStringWordWrapped` |
| 588370 | 9E | 588700 | `Sexy::Graphics::GetWordWrappedHeight` |
| 588410 | 27 | 5887A0 | `Sexy::NativeDisplay::NativeDisplay` |
| 588440 | 1E | 5887D0 | `` Sexy::NativeDisplay::`scalar deleting destructor' `` |
| 588460 | 7 | 5887F0 | `Sexy::NativeDisplay::~NativeDisplay` |
| 588470 | 2D | 588800 | `Sexy::Image::Image` |
| 5884A0 | 1E | 588830 | `` Sexy::Image::`scalar deleting destructor' `` |
| 5884C0 | A8 | 588850 | `Sexy::Image::Image` |
| 588570 | 79 | 588900 | `Sexy::AnimInfo::AnimInfo` |
| 5885F0 | 3D | 588980 | `Sexy::Image::~Image` |
| 588630 | 42 | 5889C0 | `` Sexy::AnimInfo::`scalar deleting destructor' `` |
| 588680 | 4 | 588A10 | `Sexy::Image::GetWidth` |
| 588690 | 4 | 588A20 | `Sexy::Image::GetHeight` |
| 5886A0 | 8 | 588A30 | `Sexy::Image::GetCelHeight` |
| 5886B0 | 8 | 588A40 | `Sexy::Image::GetCelWidth` |
| 5886C0 | 57 | 588A50 | `Sexy::AnimInfo::AnimInfo` |
| 588720 | 4F | 588AB0 | `Sexy::AnimInfo::SetPerFrameDelay` |
| 588770 | 1B8 | 588B00 | `Sexy::AnimInfo::Compute` |
| 588930 | 97 | 588CC0 | `Sexy::Image::CopyAttributes` |
| 5889D0 | F1 | 588D60 | `Sexy::Image::DrawRect` |
| 588AD0 | 3 | 588E60 | `Sexy::Image::DrawLine` |
| 588AE0 | 63 | 588E70 | `Sexy::Image::FillScanLines` |
| 588B50 | 5 | 588EE0 | `Sexy::Image::PolyFill3D` |
| 588B60 | 3 | 586910 | `Sexy::Font::DrawString` |
| 588B70 | 3 | 588F00 | `Sexy::Image::StretchBlt` |
| 588B80 | 3 | 588EF0 | `Sexy::Image::BltRotated` |
| 588B90 | 3 | 588F10 | `Sexy::Image::BltMatrix` |
| 588BA0 | 3E | 588F20 | `Sexy::CharData::CharData` |
| 588BE0 | 181 | 588F60 | `Sexy::FontLayer::FontLayer` |
| 588D70 | 8 | 5890F0 | `std::map<char, Sexy::CharData>::~map<char, Sexy::CharData>` |
| 588D80 | 19C | 589100 | `Sexy::FontLayer::FontLayer` |
| 588F20 | 157 | 5892A0 | `Sexy::FontLayer::GetCharData` |
| 589080 | B | 589400 | `Sexy::CharData::~CharData` |
| 589090 | B | 589410 | `std::pair<const char, Sexy::CharData>::~pair<const char, Sexy::CharData>` |
| 5890A0 | FC | 589420 | `Sexy::FontData::FontData` |
| 5891A0 | 1E | 589520 | `` Sexy::FontData::`scalar deleting destructor' `` |
| 5891C0 | 8 | 589540 | `std::map<char, char>::~map<char, char>` |
| 5891D0 | 8 | 589550 | `std::map<std::string, Sexy::FontLayer*>::~map<std::string, Sexy::FontLayer*>` |
| 5891E0 | 1D6 | 589560 | `Sexy::FontData::~FontData` |
| 5893C0 | 5 | 589740 | `Sexy::FontData::Ref` |
| 5893D0 | F | 589750 | `Sexy::FontData::DeRef` |
| 5893E0 | 1D0 | 589760 | `Sexy::FontData::Error` |
| 5895B0 | 14E | 589930 | `Sexy::FontData::DataToLayer` |
| 589700 | 1DE | 589A80 | `Sexy::FontData::GetColorFromDataElement` |
| 5898E0 | 2BF9 | 589C60 | `Sexy::FontData::HandleCommand` |
| 58C4E0 | 112 | 58C860 | `Sexy::FontLayer::~FontLayer` |
| 58C600 | 12A | 58C980 | `Sexy::FontData::Load` |
| 58C730 | 3E2 | 58CAB0 | `Sexy::FontData::LoadLegacy` |
| 58CB20 | 31 | 58CEA0 | `Sexy::ActiveFontLayer::ActiveFontLayer` |
| 58CB60 | 1E | 58CEE0 | `` Sexy::ActiveFontLayer::`scalar deleting destructor' `` |
| 58CB80 | 8 | 58CF00 | `std::map<char, Sexy::TRect<int>>::~map<char, Sexy::TRect<int>>` |
| 58CB90 | 85 | 58CF10 | `Sexy::ActiveFontLayer::ActiveFontLayer` |
| 58CC20 | 6E | 58CFA0 | `Sexy::ActiveFontLayer::~ActiveFontLayer` |
| 58CC90 | A5 | 58D010 | `Sexy::ImageFont::ImageFont` |
| 58CD40 | 1E | 58D0C0 | `` Sexy::ImageFont::`scalar deleting destructor' `` |
| 58CD60 | D8 | 58D0E0 | `Sexy::ImageFont::ImageFont` |
| 58CE40 | B9 | 58D1C0 | `Sexy::ImageFont::ImageFont` |
| 58CF00 | D2 | 58D280 | `Sexy::ImageFont::ImageFont` |
| 58CFE0 | A1 | 58D360 | `Sexy::ImageFont::~ImageFont` |
| 58D090 | AEB | 58D410 | `Sexy::ImageFont::GenerateActiveFontLayers` |
| 58DB80 | 6D | 58DF00 | `Sexy::ImageFont::GetMappedChar` |
| 58DBF0 | 7C | 58DF70 | `Sexy::ImageFont::StringWidth` |
| 58DC70 | 277 | 58DFF0 | `Sexy::ImageFont::CharWidthKern` |
| 58DEF0 | 11 | 58E270 | `Sexy::ImageFont::CharWidth` |
| 58DF10 | 81A | 58E290 | `Sexy::ImageFont::DrawStringEx` |
| 58E730 | 2C | 58EAB0 | `Sexy::ImageFont::DrawString` |
| 58E760 | 6A | 58EAE0 | `Sexy::ImageFont::Duplicate` |
| 58E7D0 | E | 58EB50 | `Sexy::ImageFont::SetPointSize` |
| 58E7E0 | E | 58EB60 | `Sexy::ImageFont::SetScale` |
| 58E7F0 | 4 | 58EB70 | `Sexy::ImageFont::GetPointSize` |
| 58E800 | 7 | 58EB80 | `Sexy::ImageFont::GetDefaultPointSize` |
| 58E810 | 9D | 58EB90 | `Sexy::ImageFont::AddTag` |
| 58E8B0 | 104 | 58EC30 | `Sexy::ImageFont::RemoveTag` |
| 58E9C0 | 6D | 58ED40 | `Sexy::ImageFont::HasTag` |
| 58EA30 | 5D | 58EDB0 | `Sexy::ImageFont::GetDefine` |
| 58EA90 | 16 | 58EE10 | `Sexy::ImageFont::Prepare` |
| 58EAB0 | 8F8 | 58EE30 | `Sexy::ImageFont::ReadFromCache` |
| 58F3B0 | 9BC | 58F730 | `Sexy::ImageFont::WriteToCache` |
| 58FD70 | 5F | 5900F0 | `Sexy::MemoryImage::MemoryImage` |
| 58FDD0 | 1E | 590150 | `` Sexy::MemoryImage::`scalar deleting destructor' `` |
| 58FDF0 | 5D | 590170 | `Sexy::MemoryImage::MemoryImage` |
| 58FE50 | 259 | 5901D0 | `Sexy::MemoryImage::MemoryImage` |
| 5900B0 | 91 | 590430 | `Sexy::MemoryImage::~MemoryImage` |
| 590150 | 3E | 5904D0 | `Sexy::MemoryImage::Init` |
| 590190 | 43 | 590510 | `Sexy::MemoryImage::BitsChanged` |
| 5901E0 | 8A3 | 590560 | `Sexy::MemoryImage::NormalDrawLine` |
| 590A90 | 512 | 590E10 | `Sexy::MemoryImage::AdditiveDrawLine` |
| 590FB0 | 19E | 591330 | `Sexy::MemoryImage::DrawLine` |
| 591150 | E8A | 5914D0 | `Sexy::MemoryImage::NormalDrawLineAA` |
| 591FE0 | 16A | 592360 | `Sexy::MemoryImage::DrawLineAA` |
| 592150 | D9 | 5924D0 | `Sexy::MemoryImage::CommitBits` |
| 592230 | 15 | 5925B0 | `Sexy::MemoryImage::SetImageMode` |
| 592250 | A | 5925D0 | `Sexy::MemoryImage::SetVolatile` |
| 592260 | 225 | 5925E0 | `Sexy::MemoryImage::GetNativeAlphaData` |
| 592490 | 254 | 592810 | `Sexy::MemoryImage::GetRLAlphaData` |
| 5926F0 | 230 | 592A70 | `Sexy::MemoryImage::GetRLAdditiveData` |
| 592920 | 7B | 592CA0 | `Sexy::MemoryImage::PurgeBits` |
| 5929A0 | 4B | 592D20 | `Sexy::MemoryImage::DeleteSWBuffers` |
| 5929F0 | A | 592D70 | `Sexy::MemoryImage::Delete3DBuffers` |
| 592A00 | 14 | 592D80 | `Sexy::MemoryImage::DeleteExtraBuffers` |
| 592A20 | 25 | 592DA0 | `Sexy::MemoryImage::ReInit` |
| 592A50 | 3B | 592DD0 | `Sexy::MemoryImage::DeleteNativeData` |
| 592A90 | C7 | 592E10 | `Sexy::MemoryImage::SetBits` |
| 592B60 | 39 | 592EE0 | `Sexy::MemoryImage::Create` |
| 592BA0 | 1DD | 592F20 | `Sexy::MemoryImage::GetBits` |
| 592D80 | 1D5 | 593100 | `Sexy::MemoryImage::FillRect` |
| 592F60 | 63 | 5932E0 | `Sexy::MemoryImage::ClearRect` |
| 592FD0 | 43 | 593350 | `Sexy::MemoryImage::Clear` |
| 593020 | ACB | 5933A0 | `Sexy::MemoryImage::AdditiveBlt` |
| 593AF0 | E71 | 593E70 | `Sexy::MemoryImage::NormalBlt` |
| 594970 | 62 | 594CF0 | `Sexy::MemoryImage::Blt` |
| 5949E0 | 4D | 594D60 | `Sexy::MemoryImage::BltF` |
| 594A30 | 3A4 | 594DB0 | `Sexy::MemoryImage::BltRotatedClipHelper` |
| 594DE0 | F6 | 595160 | `Sexy::MemoryImage::StretchBltClipHelper` |
| 594EE0 | FD | 595260 | `Sexy::MemoryImage::StretchBltMirrorClipHelper` |
| 594FE0 | 2B37 | 595360 | `Sexy::MemoryImage::BltRotated` |
| 597B20 | 1469 | 597EA0 | `Sexy::MemoryImage::SlowStretchBlt` |
| 598F90 | 210 | 599310 | `Sexy::MemoryImage::FastStretchBlt` |
| 5991A0 | 97 | 599520 | `Sexy::MemoryImage::StretchBlt` |
| 599240 | 213 | 5995C0 | `Sexy::MemoryImage::BltMatrixHelper` |
| 599460 | 7A | 5997E0 | `Sexy::MemoryImage::BltMatrix` |
| 5994E0 | 10B | 599860 | `Sexy::MemoryImage::BltTrianglesTexHelper` |
| 5995F0 | 18B | 599970 | `Sexy::MemoryImage::FillScanLinesWithCoverage` |
| 599780 | 7A | 599B00 | `Sexy::MemoryImage::BltTrianglesTex` |
| 599800 | A3 | 599B80 | `Sexy::MemoryImage::Palletize` |
| 5998B0 | 36 | 599C30 | `Sexy::SysFont::SysFont` |
| 5998F0 | 1E | 599C70 | `` Sexy::SysFont::`scalar deleting destructor' `` |
| 599910 | 30 | 599C90 | `Sexy::SysFont::SysFont` |
| 599940 | E0 | 599CC0 | `Sexy::SysFont::Init` |
| 599A20 | 63 | 599DA0 | `Sexy::SysFont::SysFont` |
| 599A90 | 1B | 599E10 | `Sexy::SysFont::~SysFont` |
| 599AB0 | 88 | 599E30 | `Sexy::SysFont::StringWidth` |
| 599B40 | 814 | 599EC0 | `Sexy::SysFont::DrawString` |
| 59A360 | 20 | 59A6E0 | `Sexy::SysFont::Duplicate` |
| 59A380 | 17A | 59A700 | `Sexy::Quantize8Bit` |
| 59A500 | E | 59A880 | `Sexy::SharedImage::SharedImage` |
| 59A510 | 17 | 59A890 | `Sexy::SharedImageRef::SharedImageRef` |
| 59A530 | B | 59A8B0 | `Sexy::SharedImageRef::SharedImageRef` |
| 59A540 | 5 | 59A8C0 | `Sexy::SharedImageRef::~SharedImageRef` |
| 59A550 | 42 | 59A8D0 | `Sexy::SharedImageRef::Release` |
| 59A5A0 | 1E | 59A920 | `Sexy::SharedImageRef::operator=` |
| 59A5C0 | 12 | 59A940 | `Sexy::SharedImageRef::operator=` |
| 59A5E0 | 15 | 59A960 | `Sexy::SharedImageRef::operator=` |
| 59A600 | 5 | 59A980 | `Sexy::SharedImageRef::operator Sexy::Image *` |
| 59A610 | F | 59A990 | `Sexy::SharedImageRef::operator Sexy::MemoryImage *` |
| 59A620 | C | 59A9A0 | `Sexy::SharedImageRef::operator Sexy::DDImage *` |
| 59A630 | F1 | 59A9B0 | `GetD3D8AdapterInfo2` |
| 59A730 | 51 | 59AAB0 | `Sexy::GetD3D8AdapterInfo` |
| 59A790 | 31 | 59AB10 | `std::wstring::operator=` |
| 59A7D0 | E0 | 59AB50 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::insert` |
| 59A8B0 | 2BF | 59AC30 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::erase` |
| 59AB70 | 6A | 556780 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::find` |
| 59ABE0 | A5 | 59AEF0 | `std::vector<int>::vector<int>` |
| 59AC90 | 1E | 59AFA0 | `std::vector<Sexy::TextureDataPiece>::size` |
| 59ACB0 | 3B | 59AFC0 | `std::vector<Sexy::TextureDataPiece>::clear` |
| 59ACF0 | 69 | 59B000 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |
| 59AD60 | B6 | 59B070 | `Sexy::TRect<double>::Intersection` |
| 59AE20 | 13 | 541940 | `std::vector<Sexy::DataElement*>::size` |
| 59AE40 | 1F | 541960 | `std::vector<Sexy::DataElement*>::operator[]` |
| 59AE60 | 5F | 59B130 | `std::vector<Sexy::DataElement*>::push_back` |
| 59AEC0 | 15F | 59B190 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::insert` |
| 59B020 | 30F | 59B2F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::erase` |
| 59B330 | DC | 59B600 | `std::_Tree<std::_Tmap_traits<char, int>>::insert` |
| 59B410 | 77 | 59B6E0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Tree<std::_Tmap_traits<std::string, std::string>>` |
| 59B4A0 | 167 | 59B770 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::insert` |
| 59B610 | 77 | 59B8E0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Tree<std::_Tmap_traits<char, Sexy::CharData>>` |
| 59B6A0 | DE | 59B970 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::insert` |
| 59B780 | 68 | 59BA50 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::find` |
| 59B7F0 | DE | 59BAC0 | `std::_Tree<std::_Tmap_traits<char, char>>::insert` |
| 59B8D0 | 68 | 59BBA0 | `std::_Tree<std::_Tmap_traits<char, char>>::find` |
| 59B940 | 1D | 59BC10 | `std::list<Sexy::FontLayer>::~list<Sexy::FontLayer>` |
| 59B960 | 26 | 59BC50 | `std::list<Sexy::FontLayer>::push_back` |
| 59B990 | 15F | 59BC80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::insert` |
| 59BAF0 | 77 | 59BDE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>` |
| 59BB80 | 1D | 59BE70 | `std::list<Sexy::ActiveFontLayer>::~list<Sexy::ActiveFontLayer>` |
| 59BBA0 | 41 | 59BE90 | `std::list<Sexy::ActiveFontLayer>::operator=` |
| 59BBF0 | 3E | 59BEE0 | `std::list<Sexy::ActiveFontLayer>::clear` |
| 59BC30 | 1D | 59BF20 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::operator!=` |
| 59BC50 | 2C | 59BF60 | `std::pair<const std::string, Sexy::DataElement*>::pair<const std::string, Sexy::DataElement*>` |
| 59BC80 | 7B | 59BF90 | `std::pair<const std::string, std::string>::pair<const std::string, std::string>` |
| 59BD00 | 7E | 59C010 | `std::string::find_first_of` |
| 59BD80 | 1E8 | 59C090 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Insert` |
| 59BF70 | 38 | 59C280 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Tidy` |
| 59BFB0 | D3 | 59C2C0 | `std::vector<int>::resize` |
| 59C090 | D6 | 59C3A0 | `std::vector<Sexy::TextureDataPiece>::resize` |
| 59C170 | 44 | 59C480 | `std::vector<Sexy::TextureDataPiece>::erase` |
| 59C1C0 | 56 | 59C4D0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::equal_range` |
| 59C220 | 1A | 59C530 | `std::list<Sexy::SexyMatrix3>::_Buynode` |
| 59C240 | 1A | 59C550 | `std::list<Sexy::GraphicsState>::_Buynode` |
| 59C260 | 86 | 59C570 | `std::vector<Sexy::DataElement*>::insert` |
| 59C2F0 | 23 | 59C600 | `std::vector<Sexy::DataElement*>::_Ufill` |
| 59C320 | 1E8 | 59C630 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Insert` |
| 59C510 | 4C | 55B5C0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Lrotate` |
| 59C560 | 77 | 59C840 | `std::_Tree<std::_Tmap_traits<char, int>>::_Tree<std::_Tmap_traits<char, int>>` |
| 59C5F0 | 1EF | 59C8D0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Insert` |
| 59C7E0 | 38 | 59CAC0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Tidy` |
| 59C820 | 6C | 59CB00 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Copy` |
| 59C890 | 1EA | 59CB70 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Insert` |
| 59CA80 | 6F | 59CD60 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Copy` |
| 59CAF0 | 1EA | 59CDD0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Insert` |
| 59CCE0 | 38 | 59CFC0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Tidy` |
| 59CD20 | 1E8 | 59D000 | `std::_Tree<std::_Tmap_traits<char, char>>::_Insert` |
| 59CF10 | 38 | 59D1F0 | `std::_Tree<std::_Tmap_traits<char, char>>::_Tidy` |
| 59CF50 | 1A | 59D230 | `std::list<Sexy::FontLayer>::_Buynode` |
| 59CF70 | 1E8 | 59D250 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Insert` |
| 59D160 | 38 | 59D440 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Tidy` |
| 59D1A0 | 6C | 59D480 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Copy` |
| 59D210 | 38 | 59D4F0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Tidy` |
| 59D250 | 1A | 558470 | `std::list<tagMSG>::_Buynode` |
| 59D270 | 22 | 59D530 | `std::list<Sexy::ActiveFontLayer>::_Iterator<1>::operator--` |
| 59D2A0 | C7 | 59D560 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::erase` |
| 59D370 | 36 | 55C690 | `std::_Tree<std::_Tset_traits<int>>::_Buynode` |
| 59D3B0 | 1DA | 59D630 | `std::vector<Sexy::TextureDataPiece>::_Insert_n` |
| 59D670 | 7B | 59D8F0 | `std::vector<Sexy::TextureDataPiece>::_Xlen` |
| 59D6F0 | 34 | 5422C0 | `std::list<Sexy::Widget*>::clear` |
| 59D730 | 3A | 59D970 | `std::list<Sexy::GraphicsState>::_Buynode` |
| 59D770 | 9A | 59D9B0 | `std::list<Sexy::GraphicsState>::_Incsize` |
| 59D810 | 218 | 59DA50 | `std::vector<Sexy::DataElement*>::_Insert_n` |
| 59DA30 | 8A | 55B530 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Lbound` |
| 59DAC0 | A1 | 59DC70 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Buynode` |
| 59DB80 | C7 | 59DD30 | `std::_Tree<std::_Tmap_traits<char, int>>::erase` |
| 59DC50 | 6C | 59DE00 | `std::_Tree<std::_Tmap_traits<char, int>>::_Copy` |
| 59DCC0 | 4C | 59DE70 | `std::_Tree<std::_Tmap_traits<char, int>>::_Lrotate` |
| 59DD10 | 3B | 59DEC0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Buynode` |
| 59DD50 | 9B | 59DF00 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Copy` |
| 59DE10 | 8C | 59DFC0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Buynode` |
| 59DEC0 | C7 | 59E070 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::erase` |
| 59DF90 | 9B | 59E140 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Copy` |
| 59E050 | 4C | 59E200 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Lrotate` |
| 59E0A0 | 1C | 59E250 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Max` |
| 59E0C0 | 13 | 59E270 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Min` |
| 59E0E0 | 50 | 59E290 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Rrotate` |
| 59E130 | 37 | 59E2E0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Buynode` |
| 59E170 | 7B | 59E320 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Buynode` |
| 59E210 | C7 | 59E3C0 | `std::_Tree<std::_Tmap_traits<char, char>>::erase` |
| 59E2E0 | 4C | 59E490 | `std::_Tree<std::_Tmap_traits<char, char>>::_Lrotate` |
| 59E330 | 50 | 59E4E0 | `std::_Tree<std::_Tmap_traits<char, char>>::_Rrotate` |
| 59E380 | 38 | 59E530 | `std::_Tree<std::_Tmap_traits<char, char>>::_Buynode` |
| 59E3C0 | 3F | 59E570 | `std::list<Sexy::FontLayer>::clear` |
| 59E400 | 7B | 59E5B0 | `std::list<Sexy::FontLayer>::_Buynode` |
| 59E4A0 | 9A | 59E650 | `std::list<Sexy::FontLayer>::_Incsize` |
| 59E540 | C7 | 59E6F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::erase` |
| 59E610 | A1 | 59E7C0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Buynode` |
| 59E6D0 | C7 | 59E880 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::erase` |
| 59E7A0 | 9A | 59E950 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Copy` |
| 59E850 | 37 | 59EA00 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Buynode` |
| 59E890 | 7B | 59EA40 | `std::list<Sexy::ActiveFontLayer>::_Buynode` |
| 59E930 | 9A | 59EAE0 | `std::list<Sexy::ActiveFontLayer>::_Incsize` |
| 59E9D0 | 61 | 59EB80 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::_Inc` |
| 59EA40 | 61 | 5A0260 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::const_iterator::_Inc` |
| 59EAB0 | 75 | 59EBF0 | `std::vector<double>::_Xlen` |
| 59EB30 | 61 | 59EC70 | `std::_Tree<std::_Tmap_traits<char, char>>::const_iterator::_Inc` |
| 59EBA0 | 41 | 59ECE0 | `std::list<Sexy::TRect<int>>::_Buynode` |
| 59EBF0 | 9A | 59ED30 | `std::list<Sexy::TRect<int>>::_Incsize` |
| 59EC90 | 20 | 59EDD0 | `std::vector<Sexy::TextureDataPiece>::_Ufill` |
| 59ECB0 | 7B | 59EDF0 | `std::vector<Sexy::DataElement*>::_Xlen` |
| 59ED30 | 2B8 | 59EE70 | `std::_Tree<std::_Tmap_traits<char, int>>::erase` |
| 59EFF0 | 9A | 59F130 | `std::_Tree<std::_Tmap_traits<char, int>>::_Copy` |
| 59F0A0 | 1C | 5BF2A0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Max` |
| 59F0C0 | 13 | 59F1E0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Min` |
| 59F0E0 | 2D0 | 59F240 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::erase` |
| 59F3B0 | 3F | 59F510 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Erase` |
| 59F3F0 | 2BF | 59F550 | `std::_Tree<std::_Tmap_traits<char, char>>::erase` |
| 59F6B0 | 37 | 59F810 | `std::_Tree<std::_Tmap_traits<char, char>>::_Buynode` |
| 59F6F0 | 30F | 59F850 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::erase` |
| 59FA00 | 37 | 5C30E0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Buynode` |
| 59FA40 | 2B8 | 59FB60 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::erase` |
| 59FD00 | 77 | 59FE20 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::_Dec` |
| 59FD80 | 77 | 59FEA0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::const_iterator::_Dec` |
| 59FE00 | 77 | 59FF20 | `std::_Tree<std::_Tmap_traits<char, char>>::const_iterator::_Dec` |
| 59FE80 | 77 | 5A0020 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::const_iterator::_Dec` |
| 59FF00 | 60 | 5A00A0 | `std::_Tree_nod<std::_Tmap_traits<char, Sexy::CharData>>::_Node::_Node` |
| 59FF60 | 76 | 5A0100 | `std::pair<const std::string, std::string>::pair<const std::string, std::string>` |
| 59FFE0 | 35 | 5A0180 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Erase` |
| 5A0020 | 35 | 5A0200 | `std::_Tree<std::_Tmap_traits<char, char>>::_Erase` |
| 5A0060 | 1C | 5A0240 | `std::_Tree<std::_Tmap_traits<char, char>>::_Max` |
| 5A0080 | 8A | 5A02D0 | `PointClipper<std::less<float>>::ClipPoints` |
| 5A0110 | 8A | 5A0360 | `PointClipper<std::greater_equal<float>>::ClipPoints` |
| 5A01A0 | 12F | 5A03F0 | `D3DTestPixelConvert<unsigned long>` |
| 5A02D0 | 133 | 5A0520 | `D3DTestPixelConvert<unsigned short>` |
| 5A0410 | 41 | 5A0660 | `stdext::unchecked_copy<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*>` |
| 5A0460 | 21 | 5A06B0 | `std::vector<Sexy::TextureDataPiece>::_Umove<Sexy::TextureDataPiece*>` |
| 5A0490 | 1E | 5A06E0 | `std::fill<Sexy::TextureDataPiece*, Sexy::TextureDataPiece>` |
| 5A04B0 | 4B | 5A0700 | `std::_Allocate<std::_List_nod<Sexy::SexyMatrix3>::_Node>` |
| 5A0500 | 4B | 5A0750 | `std::_Allocate<std::_List_nod<Sexy::GraphicsState>::_Node>` |
| 5A0550 | 22 | 542A90 | `std::vector<int>::_Umove<int*>` |
| 5A0580 | 50 | 5A07A0 | `std::_Allocate<std::_List_nod<Sexy::FontLayer>::_Node>` |
| 5A05D0 | 4F | 5A07F0 | `std::_Allocate<double>` |
| 5A0620 | 4F | 542AC0 | `std::_Allocate<int>` |
| 5A0670 | 4B | 5A08F0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, Sexy::CharData>>::_Node>` |
| 5A06C0 | 51 | 5A0990 | `std::_Construct<Sexy::FontLayer, Sexy::FontLayer>` |
| 5A0720 | 4E | 5A0840 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Node>` |
| 5A0770 | 52 | 5A09F0 | `std::_Construct<Sexy::ActiveFontLayer, Sexy::ActiveFontLayer>` |
| 5A07D0 | 51 | 5A0890 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, int>>::_Node>` |
| 5A0830 | 87 | 5A0A50 | `Sexy::GraphicsState::GraphicsState` |
| 5A08C0 | 1E0 | 5A0AE0 | `PointClipper<std::less<float>>::ClipPoint` |
| 5A0AE0 | 1E0 | 5A0D00 | `PointClipper<std::greater_equal<float>>::ClipPoint` |
| 5A0D00 | 36 | 5A0F20 | `std::_Find<std::string*, std::string>` |
| 5A0D40 | 39 | 5A0F60 | `std::_Distance2<std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::iterator, unsigned int>` |
| 5A0D80 | 25 | 5A0FA0 | `std::_Uninit_fill_n<Sexy::TextureDataPiece*, unsigned int, Sexy::TextureDataPiece, std::allocator<Sexy::TextureDataPiece>>` |
| 5A0DB0 | 4D | 5A0FD0 | `std::_Copy_backward_opt<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*>` |
| 5A0E00 | A1 | 5A1020 | `std::list<Sexy::ActiveFontLayer>::_Insert<std::list<Sexy::ActiveFontLayer>::_Const_iterator<1>>` |
| 5A0F10 | 62 | 5A1130 | `std::list<Sexy::ActiveFontLayer>::erase` |
| 5A0F80 | 25 | 5A11A0 | `std::_Uninit_copy<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*, std::allocator<Sexy::TextureDataPiece>>` |
| 5A0FB0 | 32 | 5A11D0 | `_wmemset` |
| 5A0FF0 | C8 | 5A1210 | `std::_Locinfo::_Locinfo` |
| 5A10C0 | 2E | 5A12E0 | `std::_Locinfo::_Getname` |
| 5A10F0 | 77 | 5A1310 | `std::locale::_Locimp::~_Locimp` |
| 5A1170 | 7C | 5A1390 | `std::locale::_Locimp::_Locimp` |
| 5A11F0 | 167 | 5A1410 | `std::locale::locale` |
| 5A1380 | 7F | 5A15A0 | `std::locale::operator=` |
| 5A1400 | 1E | 5A1620 | `` std::locale::_Locimp::`vector deleting destructor' `` |
| 5A1420 | 9A | 5A1640 | `GetPakPtr` |
| 5A14C0 | 60 | 5A16E0 | `p_fopen` |
| 5A1520 | 32 | 5A1740 | `p_fclose` |
| 5A1560 | 29 | 5A1780 | `p_fseek` |
| 5A1590 | 26 | 5A17B0 | `p_ftell` |
| 5A15C0 | 2E | 5A17E0 | `p_fread` |
| 5A15F0 | 26 | 5A1810 | `p_fgetc` |
| 5A1620 | 28 | 5A1840 | `p_ungetc` |
| 5A1650 | 26 | 5A1870 | `p_feof` |
| 5A1680 | 39 | 5A18A0 | `Sexy::XMLParser::XMLParser` |
| 5A16C0 | 1E | 5A18E0 | `` Sexy::XMLParser::`scalar deleting destructor' `` |
| 5A16E0 | 72 | 5A1900 | `Sexy::XMLParser::~XMLParser` |
| 5A1760 | 12 | 5A1980 | `Sexy::XMLParser::Fail` |
| 5A1780 | 2A | 5A19A0 | `Sexy::XMLParser::Init` |
| 5A17B0 | 14E | 5A19D0 | `Sexy::XMLParser::AddAttribute` |
| 5A1900 | 151 | 5A1B20 | `Sexy::XMLParser::AddAttributeEncoded` |
| 5A1A60 | D5 | 5A1C80 | `Sexy::XMLParser::OpenFile` |
| 5A1B40 | 17F7 | 5A1D60 | `Sexy::XMLParser::NextElement` |
| 5A3340 | 4 | 5A3560 | `Sexy::XMLParser::HasFailed` |
| 5A3350 | 26 | 5A3570 | `Sexy::XMLParser::GetErrorText` |
| 5A3380 | 4 | 5A35A0 | `Sexy::XMLParser::GetCurrentLineNum` |
| 5A3390 | 26 | 5A35B0 | `Sexy::XMLParser::GetFileName` |
| 5A33C0 | 18 | 5A35E0 | `Sexy::XMLParser::SetStringSource` |
| 5A33E0 | 1F | 5A3600 | `Sexy::SexyMatrix3::LoadIdentity` |
| 5A3400 | 64 | 5A3620 | `Sexy::SexyMatrix3::operator*` |
| 5A3470 | 25 | 5A3690 | `Sexy::SexyMatrix3::operator*` |
| 5A34A0 | 47 | 5A36C0 | `Sexy::SexyMatrix3::operator*` |
| 5A34F0 | 5 | 5A3710 | `Sexy::SexyTransform2D::SexyTransform2D` |
| 5A3500 | 10 | 5A3720 | `Sexy::SexyTransform2D::operator=` |
| 5A3510 | 3E | 5A3730 | `Sexy::SexyTransform2D::Translate` |
| 5A3550 | 71 | 5A3770 | `Sexy::SexyTransform2D::RotateRad` |
| 5A35D0 | 37 | 5A37F0 | `Sexy::SexyTransform2D::Scale` |
| 5A3610 | 16 | 5A3830 | `Sexy::SEHCatcher::SEHCatcher` |
| 5A3630 | D | 5A3850 | `Sexy::SEHCatcher::~SEHCatcher` |
| 5A3640 | 37 | 5A3860 | `Sexy::SEHCatcher::UnhandledExceptionFilter` |
| 5A3680 | 1B1 | 5A38A0 | `Sexy::SEHCatcher::LoadImageHelp` |
| 5A3840 | 11 | 5A3A60 | `Sexy::SEHCatcher::UnloadImageHelp` |
| 5A3860 | 80 | 5A3A80 | `StrToLongHex` |
| 5A38E0 | BDE | 5A3B00 | `Sexy::SEHCatcher::GetSymbolsFromMapFile` |
| 5A44C0 | 38 | 5A46E0 | `std::map<std::pair<unsigned long, unsigned long>, std::string>::~map<std::pair<unsigned long, unsigned long>, std::string>` |
| 5A4500 | 38 | 5A4720 | `std::map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>::~map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>` |
| 5A4540 | 815 | 5A4760 | `Sexy::SEHCatcher::DoHandleDebugEvent` |
| 5A4D60 | 1DC | 5A4F80 | `Sexy::SEHCatcher::IntelWalk` |
| 5A4F40 | 417 | 5A5160 | `Sexy::SEHCatcher::ImageHelpWalk` |
| 5A5360 | A7 | 5A5580 | `Sexy::SEHCatcher::GetLogicalAddress` |
| 5A5410 | 8F | 5A5630 | `Sexy::SEHCatcher::GetFilename` |
| 5A54A0 | 1D9 | 5A56C0 | `SEHProgressWindowProc` |
| 5A5680 | 17E | 5A58A0 | `CreateProgressWindow` |
| 5A5800 | A4 | 5A5A20 | `Sexy::SEHCatcher::SEHWindowProc` |
| 5A58B0 | FD | 5A5AD0 | `Sexy::SEHCatcher::SubmitInfoWindowProc` |
| 5A59B0 | B9 | 5A5BD0 | `Sexy::SEHCatcher::WriteToFile` |
| 5A5A70 | 11F9 | 5A5C90 | `Sexy::SEHCatcher::SubmitReportThread` |
| 5A6C70 | 2D2 | 5A6E90 | `Sexy::SEHCatcher::ShowSubmitInfoDialog` |
| 5A6F50 | 401 | 5A7170 | `Sexy::SEHCatcher::ShowErrorDialog` |
| 5A7360 | 48E | 5A7580 | `Sexy::SEHCatcher::GetSysInfo` |
| 5A77F0 | 1F | 5A7A10 | `Sexy::PropertiesParser::PropertiesParser` |
| 5A7810 | 1E | 5A7A30 | `` Sexy::PropertiesParser::`scalar deleting destructor' `` |
| 5A7830 | 15E | 5A7A50 | `Sexy::PropertiesParser::Fail` |
| 5A7990 | 2C | 5A7BB0 | `Sexy::PropertiesParser::~PropertiesParser` |
| 5A79C0 | 1D4 | 5A7BE0 | `Sexy::PropertiesParser::ParseSingleElement` |
| 5A7BA0 | 371 | 5A7DC0 | `Sexy::PropertiesParser::ParseStringArray` |
| 5A7F20 | C52 | 5A8140 | `Sexy::PropertiesParser::ParseProperties` |
| 5A8B80 | 2B8 | 5A8DA0 | `Sexy::PropertiesParser::DoParseProperties` |
| 5A8E40 | BE | 5A9060 | `Sexy::PropertiesParser::ParsePropertiesBuffer` |
| 5A8F00 | 26 | 5A9120 | `Sexy::PropertiesParser::GetErrorText` |
| 5A8F30 | D1 | 5A9150 | `CalcCPUSpeed` |
| 5A9010 | 10 | 5A9230 | `Sexy::PerfTimer::PerfTimer` |
| 5A9020 | 49 | 5A9240 | `Sexy::PerfTimer::CalcDuration` |
| 5A9070 | C | 5A9290 | `Sexy::PerfTimer::Start` |
| 5A9080 | 1D | 5A92A0 | `Sexy::PerfTimer::Stop` |
| 5A90A0 | 13 | 5A92C0 | `Sexy::PerfTimer::GetDuration` |
| 5A90C0 | 4B | 5A92E0 | `Sexy::PerfTimer::GetCPUSpeed` |
| 5A9110 | 147 | 5A9330 | `InsertPerfRecord` |
| 5A9260 | B1 | 5A9480 | `CollatePerfRecords` |
| 5A9320 | 6 | 5A9540 | `Sexy::SexyPerf::IsPerfOn` |
| 5A9330 | 5D | 5A9550 | `Sexy::SexyPerf::BeginPerf` |
| 5A9390 | F6 | 5A95B0 | `Sexy::SexyPerf::EndPerf` |
| 5A9490 | 1DE | 5A96B0 | `Sexy::SexyPerf::GetResults` |
| 5A9670 | 5 | 5A9890 | `Sexy::MTRand::MTRand` |
| 5A9680 | 10 | 5A98A0 | `Sexy::MTRand::MTRand` |
| 5A9690 | 20 | 5A98B0 | `Sexy::MTRand::SetRandAllowed` |
| 5A96B0 | 51 | 5A98D0 | `Sexy::MTRand::SRand` |
| 5A9710 | A | 5A9930 | `Sexy::MTRand::Next` |
| 5A9720 | FD | 5A9940 | `Sexy::MTRand::NextNoAssert` |
| 5A9820 | 10 | 5A9A40 | `Sexy::MTRand::NextNoAssert` |
| 5A9830 | 7 | 5A9A50 | `Sexy::MTRand::Next` |
| 5A9840 | 31 | 5A9A60 | `Sexy::MTRand::NextNoAssert` |
| 5A9880 | 10 | 5A9AA0 | `Sexy::MTRand::Next` |
| 5A9890 | 111 | 5A9AB0 | `Sexy::GetKeyCodeFromName` |
| 5A99B0 | DF | 5A9BD0 | `Sexy::InternetManager::InternetManager` |
| 5A9A90 | 1E | 5A9CB0 | `` Sexy::InternetManager::`scalar deleting destructor' `` |
| 5A9AB0 | F5 | 5A9CD0 | `Sexy::InternetManager::~InternetManager` |
| 5A9BB0 | 8 | 5A9DD0 | `Sexy::InternetManager::Init` |
| 5A9BC0 | 91 | 5A9DE0 | `Sexy::InternetManager::FindAdInstanceInList` |
| 5A9C60 | 27B | 5A9E80 | `Sexy::InternetManager::ConfirmParsed` |
| 5A9EE0 | 665 | 5AA100 | `Sexy::InternetManager::ParseAdLine` |
| 5AA550 | 5F | 5AA770 | `Sexy::AdInstance::~AdInstance` |
| 5AA5B0 | 589 | 5AA7D0 | `Sexy::InternetManager::EnsureSufficientMoreGamesAds` |
| 5AAB40 | 8 | 5AAD60 | `std::set<std::string, Sexy::StringLessNoCase>::~set<std::string, Sexy::StringLessNoCase>` |
| 5AAB50 | 131 | 5AAD70 | `Sexy::InternetManager::LoadAdList` |
| 5AAC90 | 1C9 | 5AAEB0 | `Sexy::InternetManager::GenAdLine` |
| 5AAE60 | 172 | 5AB080 | `Sexy::InternetManager::SaveAdList` |
| 5AAFE0 | 399 | 5AB200 | `Sexy::InternetManager::Update` |
| 5AB380 | 54 | 5AB5A0 | `Sexy::InternetManager::GetUpdateURL` |
| 5AB3E0 | 5B | 5AB600 | `Sexy::InternetManager::CheckAdResources` |
| 5AB440 | 47 | 5AB660 | `Sexy::InternetManager::CheckAdResources` |
| 5AB490 | 5E | 5AB6B0 | `Sexy::InternetManager::HasNewAds` |
| 5AB4F0 | 328 | 5AB710 | `Sexy::InternetManager::TryShowAd` |
| 5AB820 | AE | 5ABA40 | `Sexy::HTTPTransfer::HTTPTransfer` |
| 5AB8D0 | 1E | 5ABAF0 | `` Sexy::HTTPTransfer::`scalar deleting destructor' `` |
| 5AB8F0 | 14A | 5ABB10 | `Sexy::HTTPTransfer::~HTTPTransfer` |
| 5ABA40 | 299 | 5ABC60 | `Sexy::HTTPTransfer::GetAbsURL` |
| 5ABCE0 | E | 5ABF00 | `Sexy::HTTPTransfer::Fail` |
| 5ABCF0 | 109 | 5ABF10 | `Sexy::HTTPTransfer::SocketWait` |
| 5ABE00 | 861 | 5AC020 | `Sexy::HTTPTransfer::GetThreadProc` |
| 5AC670 | 9 | 5AC890 | `Sexy::HTTPTransfer::GetThreadProcStub` |
| 5AC680 | 280 | 5AC8A0 | `Sexy::HTTPTransfer::PrepareTransfer` |
| 5AC900 | 32 | 5ACB20 | `Sexy::HTTPTransfer::StartTransfer` |
| 5AC940 | 1A2 | 5ACB60 | `Sexy::HTTPTransfer::GetHelper` |
| 5ACAF0 | 83 | 5ACD10 | `Sexy::HTTPTransfer::Get` |
| 5ACB80 | 4C | 5ACDA0 | `Sexy::HTTPTransfer::SendRequestString` |
| 5ACBD0 | F | 5ACDF0 | `Sexy::HTTPTransfer::Abort` |
| 5ACBE0 | 7C | 5ACE00 | `Sexy::HTTPTransfer::Reset` |
| 5ACC60 | 1EF | 5ACE80 | `Sexy::HTTPTransfer::UpdateStatus` |
| 5ACE50 | 25 | 5AD070 | `Sexy::HTTPTransfer::WaitFor` |
| 5ACE80 | F | 5AD0A0 | `Sexy::HTTPTransfer::GetResultCode` |
| 5ACE90 | 5F | 5AD0B0 | `Sexy::HTTPTransfer::GetContent` |
| 5ACEF0 | FC | 5AD110 | `Sexy::WinInetHTTPTransfer::WinInetHTTPTransfer` |
| 5ACFF0 | 1E | 5AD210 | `` Sexy::WinInetHTTPTransfer::`scalar deleting destructor' `` |
| 5AD010 | 21E | 5AD230 | `Sexy::WinInetHTTPTransfer::~WinInetHTTPTransfer` |
| 5AD230 | 28 | 5AD450 | `Sexy::WinInetHTTPTransfer::Get` |
| 5AD260 | B1 | 5AD480 | `Sexy::WinInetHTTPTransfer::Reset` |
| 5AD320 | F | 5AD540 | `Sexy::WinInetHTTPTransfer::Abort` |
| 5AD330 | 1F | 5AD550 | `Sexy::WinInetHTTPTransfer::WaitFor` |
| 5AD350 | 195 | 5AD570 | `Sexy::WinInetHTTPTransfer::GetContent` |
| 5AD4F0 | 1A | 5AD710 | `Sexy::WinInetHTTPTransfer::TransferThreadProcStub` |
| 5AD510 | 58 | 5AD730 | `Sexy::WinInetHTTPTransfer::GetHelper` |
| 5AD570 | 4D4 | 5AD790 | `Sexy::WinInetHTTPTransfer::PrepareTransfer` |
| 5ADA50 | 53 | 5ADC70 | `Sexy::WinInetHTTPTransfer::StartTransfer` |
| 5ADAB0 | 497 | 5ADCD0 | `Sexy::WinInetHTTPTransfer::TransferThreadProc` |
| 5ADF50 | E | 5AE170 | `Sexy::WinInetHTTPTransfer::Fail` |
| 5ADF60 | 8DB | 5AE180 | `Sexy::GetDirectXErrorString` |
| 5AEED0 | 4B | 5AF0F0 | `SexyAllocMap::SexyAllocMap` |
| 5AEF20 | 225 | 5AF140 | `SexyDumpUnfreed` |
| 5AF150 | 5D | 5AF370 | `OutputDebug` |
| 5AF1B0 | A | 5AF3D0 | `Sexy::CritSect::CritSect` |
| 5AF1C0 | 8 | 5AF3E0 | `Sexy::CritSect::~CritSect` |
| 5AF1D0 | 5 | 5AF3F0 | `Sexy::Rand` |
| 5AF1E0 | A | 5AF400 | `Sexy::Rand` |
| 5AF1F0 | E | 5AF410 | `Sexy::Rand` |
| 5AF200 | A | 5AF420 | `Sexy::SRand` |
| 5AF210 | A4 | 5AF430 | `Sexy::CheckFor98Mill` |
| 5AF2C0 | A4 | 5AF4E0 | `Sexy::CheckForVista` |
| 5AF370 | 27 | 5AF590 | `Sexy::GetAppDataFolder` |
| 5AF3A0 | F8 | 5AF5C0 | `Sexy::SetAppDataFolder` |
| 5AF4A0 | 274 | 5AF6C0 | `Sexy::URLEncode` |
| 5AF760 | A7 | 5AF980 | `Sexy::StringToUpper` |
| 5AF810 | A7 | 5AFA30 | `Sexy::StringToLower` |
| 5AF8C0 | CE | 5AFAE0 | `Sexy::StringToWString` |
| 5AF990 | 94 | 5AFBB0 | `Sexy::WStringToString` |
| 5AFA30 | 1A | 5AFC80 | `Sexy::WStringToSexyString` |
| 5AFA50 | 27 | 5AFC50 | `Sexy::SexyStringToString` |
| 5AFA80 | 16 | 5AFCA0 | `Sexy::SexyStringToWString` |
| 5AFAA0 | 1A | 5AFCC0 | `Sexy::ToSexyString` |
| 5AFAC0 | 94 | 5AFCE0 | `Sexy::Trim` |
| 5AFB60 | 152 | 5AFD80 | `Sexy::StringToInt` |
| 5AFCC0 | 162 | 5AFEE0 | `Sexy::StringToInt` |
| 5AFE30 | 160 | 5B0050 | `Sexy::StringToDouble` |
| 5AFF90 | 9A | 5B01B0 | `Sexy::SetNumberLocale` |
| 5B0060 | 1A5 | 5B0280 | `Sexy::CommaSeperate` |
| 5B0210 | 72 | 5B0430 | `Sexy::GetCurDir` |
| 5B0290 | 6F | 5B04B0 | `Sexy::GetFullPath` |
| 5B0300 | 17 | 5B0520 | `Sexy::GetPathFrom` |
| 5B0320 | 2DA | 5B0540 | `Sexy::Deltree` |
| 5B0600 | 6E | 5B0820 | `Sexy::FileExists` |
| 5B0670 | 112 | 5B0890 | `Sexy::MkDir` |
| 5B0790 | 13 | 5B09B0 | `Sexy::GetFileName` |
| 5B07B0 | 13 | 5B09D0 | `Sexy::GetFileDir` |
| 5B07D0 | 86 | 5B09F0 | `Sexy::RemoveTrailingSlash` |
| 5B0860 | 89 | 5B0A80 | `Sexy::AddTrailingSlash` |
| 5B08F0 | 183 | 5B0B10 | `Sexy::vformat` |
| 5B0A80 | 1E | 5B0CA0 | `Sexy::StrFormat` |
| 5B0AA0 | 4DF | 5B0CC0 | `Sexy::Evaluate` |
| 5B0F80 | 2BE | 5B11A0 | `Sexy::XMLDecodeString` |
| 5B1240 | 2AF | 5B1460 | `Sexy::XMLDecodeString` |
| 5B14F0 | E4 | 5B1710 | `Sexy::Upper` |
| 5B15E0 | A9 | 5B1800 | `Sexy::StrFindNoCase` |
| 5B1690 | 198 | 5B18B0 | `Sexy::BetaSupport::BetaSupport` |
| 5B1830 | 1E | 5B1A50 | `` Sexy::BetaSupport::`scalar deleting destructor' `` |
| 5B1850 | 144 | 5B1A70 | `Sexy::BetaSupport::~BetaSupport` |
| 5B19A0 | 79 | 5B1BC0 | `Sexy::BetaSupport::PositionDialog` |
| 5B1A20 | 63 | 5B1C40 | `Sexy::BetaSupport::WaitForDialogClose` |
| 5B1A90 | 16E | 5B1CB0 | `Sexy::BetaSupport::ValidateWindowProc` |
| 5B1C00 | 21F | 5B1E20 | `Sexy::BetaSupport::LoginWindowProc` |
| 5B1E20 | 130 | 5B2040 | `Sexy::BetaSupport::ReadFromRegistry` |
| 5B1F50 | BA | 5B2170 | `Sexy::BetaSupport::WriteToRegistry` |
| 5B2010 | 44 | 5B2230 | `Sexy::BetaSupport::GetBetaSiteDomainName` |
| 5B2060 | 359 | 5B2280 | `Sexy::BetaSupport::GetLoginInfo` |
| 5B23C0 | 121C | 5B25E0 | `Sexy::BetaSupport::ValidateWithServer` |
| 5B35E0 | 6B | 5B3800 | `Sexy::BetaSupport::Validate` |
| 5B3650 | 1E | 5B3870 | `` Sexy::ResourceManager::SoundRes::`scalar deleting destructor' `` |
| 5B3670 | 1E | 5B3890 | `` Sexy::ResourceManager::FontRes::`scalar deleting destructor' `` |
| 5B3690 | 61 | 5B38B0 | `Sexy::ResourceManager::FontRes::~FontRes` |
| 5B3700 | 6A | 5B3920 | `Sexy::ResourceManagerException::ResourceManagerException` |
| 5B3770 | 2C | 560F20 | `Sexy::D3DTester::TestException::~TestException` |
| 5B37A0 | B | 5B3990 | `Sexy::ResourceManager::ImageRes::DeleteResource` |
| 5B37B0 | 27 | 5B39A0 | `Sexy::ResourceManager::SoundRes::DeleteResource` |
| 5B37E0 | 31 | 5B39D0 | `Sexy::ResourceManager::FontRes::DeleteResource` |
| 5B3820 | 169 | 5B3A10 | `Sexy::ResourceManager::ResourceManager` |
| 5B3990 | 1E | 5B3B80 | `` Sexy::ResourceManager::`scalar deleting destructor' `` |
| 5B39B0 | 5 | 5B3BA0 | `std::map<std::string, Sexy::ResourceManager::BaseRes*>::~map<std::string, Sexy::ResourceManager::BaseRes*>` |
| 5B39C0 | 5 | 5B3BB0 | `std::map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>::~map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>` |
| 5B39D0 | 143 | 5B3BC0 | `Sexy::ResourceManager::~ResourceManager` |
| 5B3B20 | 38 | 5B3D10 | `Sexy::ResourceManager::IsGroupLoaded` |
| 5B3B60 | B0 | 5B3D50 | `Sexy::ResourceManager::DeleteMap` |
| 5B3C10 | C7 | 5B3E00 | `Sexy::ResourceManager::DeleteResources` |
| 5B3CE0 | 41 | 5B3ED0 | `Sexy::ResourceManager::DeleteResources` |
| 5B3D30 | 26 | 5B3F20 | `Sexy::ResourceManager::GetErrorText` |
| 5B3D60 | 4 | 5B3F50 | `Sexy::ResourceManager::HadError` |
| 5B3D70 | 251 | 5B3F60 | `Sexy::ResourceManager::Fail` |
| 5B3FD0 | 517 | 5B41C0 | `Sexy::ResourceManager::ParseCommonResource` |
| 5B44F0 | 2F | 5B46E0 | `std::map<std::string, std::string>::operator=` |
| 5B4520 | 2AC | 5B4710 | `Sexy::ResourceManager::ParseSoundResource` |
| 5B47D0 | C8 | 5B49C0 | `ReadIntVector` |
| 5B48A0 | F61 | 5B4A90 | `Sexy::ResourceManager::ParseImageResource` |
| 5B5810 | 5FF | 5B5A00 | `Sexy::ResourceManager::ParseFontResource` |
| 5B5E10 | 275 | 5B6000 | `Sexy::ResourceManager::ParseSetDefaults` |
| 5B6090 | 47C | 5B6280 | `Sexy::ResourceManager::ParseResources` |
| 5B6510 | 320 | 5B6700 | `Sexy::ResourceManager::DoParseResources` |
| 5B6830 | 231 | 5B6A20 | `Sexy::ResourceManager::ParseResourcesFile` |
| 5B6A70 | 239 | 5B6C60 | `Sexy::ResourceManager::LoadAlphaGridImage` |
| 5B6CB0 | 18E | 5B6EA0 | `Sexy::ResourceManager::LoadAlphaImage` |
| 5B6E40 | 45C | 5B7030 | `Sexy::ResourceManager::DoLoadImage` |
| 5B72A0 | 5 | 5B7490 | `Sexy::ResourceManager::DeleteImage` |
| 5B72B0 | A1 | 5B74A0 | `Sexy::ResourceManager::LoadImageA` |
| 5B7360 | 15A | 5B7550 | `Sexy::ResourceManager::DoLoadSound` |
| 5B74C0 | 546 | 5B76B0 | `Sexy::ResourceManager::DoLoadFont` |
| 5B7A10 | 80 | 5B7C00 | `Sexy::ResourceManager::LoadFont` |
| 5B7A90 | 11A | 5B7C80 | `Sexy::ResourceManager::LoadNextResource` |
| 5B7BB0 | 58 | 5B7DA0 | `Sexy::ResourceManager::StartLoadResources` |
| 5B7C10 | 64 | 5B7E00 | `Sexy::ResourceManager::LoadResources` |
| 5B7C80 | BE | 5B7E70 | `Sexy::ResourceManager::GetNumResources` |
| 5B7D40 | D | 5B7F30 | `Sexy::ResourceManager::GetNumImages` |
| 5B7D50 | D | 5B7F40 | `Sexy::ResourceManager::GetNumSounds` |
| 5B7D60 | D | 5B7F50 | `Sexy::ResourceManager::GetNumFonts` |
| 5B7D70 | 24 | 5B7F60 | `Sexy::ResourceManager::GetNumResources` |
| 5B7DA0 | 62 | 5B7F90 | `Sexy::ResourceManager::GetFont` |
| 5B7E10 | 16E | 5B8000 | `Sexy::ResourceManager::GetImageThrow` |
| 5B7F80 | 71 | 5B8170 | `Sexy::ResourceManagerException::ResourceManagerException` |
| 5B8000 | 136 | 5B81F0 | `Sexy::ResourceManager::GetSoundThrow` |
| 5B8140 | 135 | 5B8330 | `Sexy::ResourceManager::GetFontThrow` |
| 5B8280 | 95 | 5B8470 | `Sexy::ResourceManager::ReplaceImage` |
| 5B8320 | B | 5B8510 | `Sexy::DataElement::DataElement` |
| 5B8330 | 1E | 5B8520 | `` Sexy::DataElement::`scalar deleting destructor' `` |
| 5B8350 | 7 | 5B8540 | `Sexy::DataElement::~DataElement` |
| 5B8360 | 21 | 5B8550 | `Sexy::SingleDataElement::SingleDataElement` |
| 5B8390 | 1E | 5B8580 | `` Sexy::SingleDataElement::`scalar deleting destructor' `` |
| 5B83B0 | 72 | 5B85A0 | `Sexy::SingleDataElement::SingleDataElement` |
| 5B8430 | 81 | 5B8620 | `Sexy::SingleDataElement::~SingleDataElement` |
| 5B84C0 | 7A | 5B86B0 | `Sexy::SingleDataElement::Duplicate` |
| 5B8540 | 74 | 5B8730 | `Sexy::SingleDataElement::SingleDataElement` |
| 5B85C0 | 50 | 5B87B0 | `Sexy::ListDataElement::ListDataElement` |
| 5B8610 | 1E | 5B8800 | `` Sexy::ListDataElement::`scalar deleting destructor' `` |
| 5B8630 | BC | 5B8820 | `Sexy::ListDataElement::~ListDataElement` |
| 5B86F0 | B6 | 5B88E0 | `Sexy::ListDataElement::ListDataElement` |
| 5B87B0 | 14A | 5B89A0 | `Sexy::ListDataElement::operator=` |
| 5B8900 | 68 | 5B8AF0 | `Sexy::ListDataElement::Duplicate` |
| 5B8970 | 96 | 5B8B60 | `Sexy::DescParser::DescParser` |
| 5B8A10 | 1E | 5B8C00 | `` Sexy::DescParser::`scalar deleting destructor' `` |
| 5B8A30 | A1 | 5B8C20 | `Sexy::DescParser::~DescParser` |
| 5B8AE0 | 1C | 5B8CD0 | `Sexy::DescParser::Error` |
| 5B8B00 | DE | 5B8CF0 | `Sexy::DescParser::Dereference` |
| 5B8BE0 | 6B | 5B8DD0 | `Sexy::DescParser::IsImmediate` |
| 5B8C50 | 1EA | 5B8E40 | `Sexy::DescParser::Unquote` |
| 5B8E40 | 423 | 5B9030 | `Sexy::DescParser::GetValues` |
| 5B9270 | 25E | 5B9460 | `Sexy::DescParser::DataElementToString` |
| 5B94D0 | 139 | 5B96C0 | `Sexy::DescParser::DataToString` |
| 5B9610 | EE | 5B9800 | `Sexy::DescParser::DataToInt` |
| 5B9700 | 30D | 5B98F0 | `Sexy::DescParser::DataToStringVector` |
| 5B9A10 | 34 | 5B9C00 | `Sexy::DescParser::DataToList` |
| 5B9A50 | 166 | 5B9C40 | `Sexy::DescParser::DataToIntVector` |
| 5B9BC0 | 164 | 5B9DB0 | `Sexy::DescParser::DataToDoubleVector` |
| 5B9D30 | 377 | 5B9F20 | `Sexy::DescParser::ParseToList` |
| 5BA0B0 | 11C | 5BA2A0 | `Sexy::DescParser::ParseDescriptorLine` |
| 5BA1D0 | 3DD | 5BA3C0 | `Sexy::DescParser::LoadDescriptor` |
| 5BA5B0 | E | 5BA7A0 | `Sexy::Ratio::Ratio` |
| 5BA5C0 | 38 | 5BA7B0 | `Sexy::Ratio::Set` |
| 5BA600 | 55 | 5BA7F0 | `Sexy::SexyCache::~SexyCache` |
| 5BA660 | CC | 5BA850 | `Sexy::SexyCache::SexyCache` |
| 5BA730 | C | 5BA920 | `Sexy::SexyCache::Connected` |
| 5BA740 | B | 5BA930 | `Sexy::SexyCache::Disconnect` |
| 5BA750 | 208 | 5BA940 | `Sexy::SexyCache::GetData` |
| 5BA960 | DD | 5BAB50 | `Sexy::SexyCache::FreeGetData` |
| 5BAA40 | 6C | 5BAC30 | `Sexy::SexyCache::SetFileDeps` |
| 5BAAB0 | 15E | 5BACA0 | `Sexy::SexyCache::AllocSetData` |
| 5BAC10 | E2 | 5BAE00 | `Sexy::SexyCache::FreeSetData` |
| 5BAD00 | 91 | 5BAEF0 | `Sexy::SexyCache::SetData` |
| 5BADA0 | 10 | 5BAF90 | `Sexy::SMemW` |
| 5BADB0 | 40 | 5BAFA0 | `Sexy::SMemWStr` |
| 5BADF0 | 10 | 5BAFE0 | `Sexy::SMemR` |
| 5BAE00 | 56 | 5BAFF0 | `Sexy::SMemRStr` |
| 5BAE60 | 25 | 5BB050 | `Sexy::EncodingParser::EncodingParser` |
| 5BAE90 | 1E | 5BB080 | `` Sexy::EncodingParser::`scalar deleting destructor' `` |
| 5BAEB0 | 6E | 5BB0A0 | `Sexy::EncodingParser::~EncodingParser` |
| 5BAF20 | 56 | 5BB110 | `Sexy::EncodingParser::SetEncodingType` |
| 5BAF90 | 42 | 5BB180 | `Sexy::EncodingParser::GetAsciiChar` |
| 5BAFE0 | 1DF | 5BB1D0 | `Sexy::EncodingParser::GetUTF8Char` |
| 5BB1E0 | 11F | 5BB3D0 | `Sexy::EncodingParser::GetUTF16Char` |
| 5BB300 | 9E | 5BB4F0 | `Sexy::EncodingParser::GetUTF16LEChar` |
| 5BB3A0 | B1 | 5BB590 | `Sexy::EncodingParser::GetUTF16BEChar` |
| 5BB460 | 12D | 5BB650 | `Sexy::EncodingParser::OpenFile` |
| 5BB590 | 21 | 5BB780 | `Sexy::EncodingParser::CloseFile` |
| 5BB5C0 | 31 | 5BB7B0 | `Sexy::EncodingParser::EndOfFile` |
| 5BB600 | 87 | 5BB7F0 | `Sexy::EncodingParser::SetStringSource` |
| 5BB690 | 96 | 5BB880 | `Sexy::EncodingParser::GetChar` |
| 5BB730 | 15 | 5BB920 | `Sexy::EncodingParser::PutChar` |
| 5BB750 | D5 | 5BB940 | `Sexy::EncodingParser::PutString` |
| 5BB830 | A1 | 5BBA20 | `std::string::insert` |
| 5BB8E0 | 49 | 5BBAD0 | `std::string::push_back` |
| 5BB930 | 6A | 5BBB20 | `std::basic_istream<char>::sentry::sentry` |
| 5BB9A0 | 18 | 5BBB90 | `std::basic_istream<char>::_Sentry_base::~_Sentry_base` |
| 5BB9C0 | 1D | 5BBBB0 | `std::basic_streambuf<char>::sgetc` |
| 5BB9E0 | 78 | 5BBBD0 | `std::basic_streambuf<char>::snextc` |
| 5BBA60 | 13 | 5BBC50 | `std::wstring::wstring` |
| 5BBA80 | 34 | 5BBC70 | `std::wstring::begin` |
| 5BBAC0 | 28 | 5BBCB0 | `std::wstring::end` |
| 5BBAF0 | 2C | 5BBCE0 | `std::wstring::operator[]` |
| 5BBB20 | 28 | 5BBD10 | `std::wstring::substr` |
| 5BBB50 | 34 | 5BBD40 | `std::_String_iterator<char>::operator+` |
| 5BBB90 | 43 | 5BBD80 | `std::vector<wchar_t>::back` |
| 5BBBE0 | 5F | 5BBDD0 | `std::vector<wchar_t>::push_back` |
| 5BBC40 | 13E | 5BBE30 | `std::map<std::string, std::string>::operator[]` |
| 5BBD80 | 78 | 5BBF70 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::find` |
| 5BBE00 | 20 | 59BF40 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator::operator->` |
| 5BBE20 | 15F | 5BBFF0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::insert` |
| 5BBF80 | 134 | 5BC150 | `std::map<std::pair<unsigned long, unsigned long>, std::string>::operator[]` |
| 5BC0C0 | 143 | 5BC290 | `std::map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>::operator[]` |
| 5BC210 | 72 | 5BC3E0 | `std::pair<const std::string, std::vector<std::string>>::pair<const std::string, std::vector<std::string>>` |
| 5BC290 | CE | 5BC460 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::insert` |
| 5BC360 | 35 | 5BC530 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::clear` |
| 5BC3A0 | 6E | 5BC570 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::find` |
| 5BC410 | 20 | 5BC5E0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::iterator::operator->` |
| 5BC430 | 84 | 5BC600 | `std::list<std::string>::erase` |
| 5BC4C0 | 1A | 5BC6F0 | `std::list<Sexy::AdInstance>::~list<Sexy::AdInstance>` |
| 5BC4E0 | 3E | 5BC710 | `std::list<Sexy::AdInstance>::operator=` |
| 5BC520 | 62 | 5BC750 | `std::list<Sexy::AdInstance>::erase` |
| 5BC590 | 8D | 5BC7C0 | `std::list<Sexy::AdInstance>::clear` |
| 5BC620 | 72 | 5BC850 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |
| 5BC6A0 | 61 | 5BC8D0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::find` |
| 5BC710 | 34D | 5BC940 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::erase` |
| 5BCA60 | FA | 5BCC90 | `std::map<std::string, Sexy::ResourceManager::BaseRes*>::operator[]` |
| 5BCB60 | 78 | 556EF0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::find` |
| 5BCBE0 | 142 | 5BCD90 | `std::map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>::operator[]` |
| 5BCD30 | F | 5BCEE0 | `std::auto_ptr<ImageLib::Image>::~auto_ptr<ImageLib::Image>` |
| 5BCD40 | 59 | 5BCEF0 | `std::vector<double>::push_back` |
| 5BCDA0 | DC | 5BCF50 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::insert` |
| 5BCE80 | 2BF | 5BD030 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::erase` |
| 5BD140 | 6A | 5BD2F0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::find` |
| 5BD1B0 | 22 | 5BD360 | `std::pair<const std::pair<unsigned long, unsigned long>, std::string>::~pair<const std::pair<unsigned long, unsigned long>, std::string>` |
| 5BD1E0 | 42 | 5BD390 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::~pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |
| 5BD230 | 1E | 5BD3E0 | `` Sexy::Buffer::`scalar deleting destructor' `` |
| 5BD250 | 148 | 5BD400 | `std::string::insert` |
| 5BD3A0 | 6D | 5BD550 | `std::string::find_first_not_of` |
| 5BD410 | 8A | 5BD5C0 | `std::basic_istream<char>::_Ipfx` |
| 5BD4A0 | 119 | 5BD650 | `std::basic_istream<char>::getline` |
| 5BD650 | 2A | 5BD800 | `std::basic_streambuf<char>::sbumpc` |
| 5BD680 | AF | 5BD830 | `std::wstring::append` |
| 5BD730 | CE | 5BD8E0 | `std::wstring::find` |
| 5BD800 | C0 | 5BD9B0 | `std::vector<wchar_t>::resize` |
| 5BD8C0 | 89 | 5BDA70 | `std::vector<wchar_t>::insert` |
| 5BD950 | 25 | 5BDB00 | `std::vector<wchar_t>::_Ufill` |
| 5BD980 | 208 | 5BDB30 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::insert` |
| 5BDB90 | 1E8 | 5BDD40 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Insert` |
| 5BDD80 | 21F | 5BDF30 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::insert` |
| 5BDFA0 | 32 | 5BE150 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Lbound` |
| 5BDFE0 | 1B | 5BE190 | `std::less<std::pair<unsigned long, unsigned long>>::operator()` |
| 5BE000 | 21F | 5BE1B0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::insert` |
| 5BE220 | 32 | 5BE3D0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Lbound` |
| 5BE260 | 225 | 5BE410 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Insert` |
| 5BE490 | 46 | 5BE640 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Tidy` |
| 5BE4E0 | 1A | 5BE690 | `std::list<std::string>::_Buynode` |
| 5BE500 | 1A | 5BE6D0 | `std::list<Sexy::AdInstance>::_Buynode` |
| 5BE520 | 24 | 5BE6F0 | `std::list<Sexy::AdInstance>::_Const_iterator<1>::operator++` |
| 5BE550 | C7 | 5BE720 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |
| 5BE620 | 38 | 5BE7F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Tidy` |
| 5BE660 | 48 | 5BE830 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Lrotate` |
| 5BE6B0 | 1F | 5BE880 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Max` |
| 5BE6D0 | 1E | 5BE8A0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Min` |
| 5BE6F0 | 4C | 5BE8C0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Rrotate` |
| 5BE740 | 46 | 5BE910 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Tidy` |
| 5BE790 | 38 | 5BE960 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Tidy` |
| 5BE7D0 | 212 | 5BE9A0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::insert` |
| 5BE9F0 | 56 | 5BEBC0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Erase` |
| 5BEA50 | 38 | 5BEC20 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Tidy` |
| 5BEA90 | 212 | 5BEC60 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::insert` |
| 5BECB0 | 38 | 5BEE80 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Tidy` |
| 5BECF0 | 5D | 541620 | `std::vector<int>::erase` |
| 5BED50 | 38 | 5BEEC0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Tidy` |
| 5BED90 | 72 | 5BEF20 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |
| 5BEE10 | 85 | 5BEFA0 | `std::vector<double>::insert` |
| 5BEEA0 | 5D | 5BF030 | `std::vector<double>::erase` |
| 5BEF00 | 1A | 5BF090 | `std::vector<double>::_Ufill` |
| 5BEF20 | 1ED | 5BF0B0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Insert` |
| 5BF110 | 38 | 5BF2C0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Tidy` |
| 5BF150 | 166 | 5BF300 | `std::string::insert` |
| 5BF2C0 | 6D | 5BF470 | `std::wstring::_Chassign` |
| 5BF330 | 59 | 5BF4E0 | `std::_String_const_iterator<char>::operator+=` |
| 5BF390 | 53 | 5BF540 | `std::_String_const_iterator<wchar_t>::_String_const_iterator<wchar_t>` |
| 5BF3F0 | 58 | 5BF5A0 | `std::vector<wchar_t>::erase` |
| 5BF450 | 1FA | 5BF600 | `std::vector<wchar_t>::_Insert_n` |
| 5BF650 | 7B | 5BF800 | `std::vector<wchar_t>::_Xlen` |
| 5BF6D0 | 8A | 5BF880 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Lbound` |
| 5BF760 | 35 | 5BF910 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Buynode` |
| 5BF7A0 | 9A | 5BF950 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Incsize` |
| 5BF840 | 53 | 5BF9F0 | `std::vector<unsigned char>::erase` |
| 5BF8A0 | 7B | 5BFA50 | `std::vector<unsigned char>::_Xlen` |
| 5BF920 | 86 | 5BFAD0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Buynode` |
| 5BF9C0 | D5 | 5BFB70 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::insert` |
| 5BFAA0 | C7 | 5BFC50 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::erase` |
| 5BFB70 | 1E6 | 5BFD20 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Insert` |
| 5BFD60 | D5 | 5BFF10 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::insert` |
| 5BFE40 | C7 | 5BFFF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::erase` |
| 5BFF10 | 1E8 | 5C00C0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Insert` |
| 5C0100 | 77 | 5C02B0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::const_iterator::_Dec` |
| 5C0180 | B7 | 5C03B0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::erase` |
| 5C0240 | 39 | 5C0470 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Lbound` |
| 5C0280 | 45 | 5C04B0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Lrotate` |
| 5C02D0 | 49 | 5C0500 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Rrotate` |
| 5C0320 | 7B | 5C0590 | `std::list<Sexy::AdInstance>::_Buynode` |
| 5C03C0 | 9A | 5C0630 | `std::list<Sexy::AdInstance>::_Incsize` |
| 5C0460 | 30F | 5C06D0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |
| 5C0770 | 62 | 5C09E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Lbound` |
| 5C07E0 | B7 | 5C0A50 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::erase` |
| 5C08A0 | C7 | 5C0B10 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::erase` |
| 5C0970 | 4C | 5C0BE0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Lrotate` |
| 5C09C0 | 50 | 5C0C30 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Rrotate` |
| 5C0A10 | 61 | 5C0C80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::const_iterator::_Inc` |
| 5C0A80 | C7 | 5C0CF0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::erase` |
| 5C0B50 | F1 | 5C0DC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::insert` |
| 5C0C50 | C7 | 5C0EC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::erase` |
| 5C0D20 | 1E8 | 5C0F90 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Insert` |
| 5C0F10 | 62 | 5C1180 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Lbound` |
| 5C0F80 | 73 | 5C11F0 | `std::list<Sexy::ResourceManager::BaseRes*>::list<Sexy::ResourceManager::BaseRes*>` |
| 5C1010 | 1A | 541DA0 | `std::list<Sexy::Widget*>::_Buynode` |
| 5C1030 | 9A | 5C1280 | `std::list<Sexy::ResourceManager::BaseRes*>::_Incsize` |
| 5C10D0 | C7 | 5C1320 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::erase` |
| 5C11A0 | 207 | 5C13F0 | `std::vector<double>::_Insert_n` |
| 5C13B0 | C7 | 5C1600 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::erase` |
| 5C1480 | 10B | 5C16D0 | `std::wstring::append` |
| 5C1590 | 30F | 5C17E0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::erase` |
| 5C18A0 | 4C | 5C1AF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Lrotate` |
| 5C18F0 | 1C | 5C1B40 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Max` |
| 5C1910 | 50 | 5C1B60 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Rrotate` |
| 5C1960 | 37 | 5C1BB0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Buynode` |
| 5C19A0 | A3 | 5C1BF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Buynode` |
| 5C1A60 | 30F | 5C1CB0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::erase` |
| 5C1D70 | 4C | 5C2FF0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Lrotate` |
| 5C1DC0 | 37 | 5C2030 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Buynode` |
| 5C1E00 | 77 | 5C2070 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Buynode` |
| 5C1E90 | 77 | 55EFC0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::const_iterator::_Dec` |
| 5C1F10 | 2C6 | 5C2100 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::erase` |
| 5C21E0 | 56 | 5C2410 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Erase` |
| 5C2240 | 62 | 5C2470 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Ubound` |
| 5C22B0 | 37 | 5C24E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Buynode` |
| 5C22F0 | 35 | 5C2520 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::clear` |
| 5C2330 | 3D | 5C2560 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Buynode` |
| 5C2370 | 6D | 5C25A0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::const_iterator::_Inc` |
| 5C23E0 | 317 | 5C2610 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::erase` |
| 5C2700 | 37 | 5C2930 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Buynode` |
| 5C2740 | 30F | 5C2970 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::erase` |
| 5C2A50 | 37 | 5C2C80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Buynode` |
| 5C2A90 | 327 | 5C2CC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::erase` |
| 5C2DC0 | 50 | 5C1FE0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Rrotate` |
| 5C2E10 | 86 | 5C3040 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Buynode` |
| 5C2EB0 | 77 | 59FFA0 | `std::_Tree<std::_Tmap_traits<char, int>>::const_iterator::_Dec` |
| 5C2F30 | 61 | 55BA20 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::const_iterator::_Inc` |
| 5C2FA0 | 6D | 5C3120 | `std::pair<const std::string, std::vector<std::string>>::pair<const std::string, std::vector<std::string>>` |
| 5C3010 | 56 | 5C3190 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Erase` |
| 5C3070 | 56 | 5C31F0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Erase` |
| 5C30D0 | 61 | 5C3250 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::const_iterator::_Inc` |
| 5C3140 | 3B | 5C3330 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Erase` |
| 5C3180 | 5E | 5C3370 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Erase` |
| 5C31E0 | 1C | 5C33D0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Max` |
| 5C3200 | 98 | 5C33F0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Erase` |
| 5C32A0 | 1C | 5C1FC0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Max` |
| 5C32C0 | 77 | 5C0330 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::const_iterator::_Dec` |
| 5C3340 | 61 | 5C32C0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::const_iterator::_Inc` |
| 5C33B0 | 35 | 5A01C0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Erase` |
| 5C33F0 | 4E | 5C3490 | `std::_Tree_nod<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Node::_Node` |
| 5C3440 | 6D | 5C34E0 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |
| 5C34B0 | 61 | 5C3550 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::const_iterator::_Inc` |
| 5C3520 | 29 | 5C35C0 | `std::operator==<wchar_t,std::char_traits<wchar_t>,std::allocator<wchar_t>>` |
| 5C3550 | 3F | 5C35F0 | `std::find<std::list<std::string>::_Iterator<1>, std::string>` |
| 5C3590 | A06 | 5C3630 | `GetPathFrom_<std::string, CharToCharFunc>` |
| 5C3FA0 | AB | 5C4040 | `GetFileName_<std::string, CharToCharFunc>` |
| 5C4050 | 92 | 5C40F0 | `GetFileDir_<std::string, CharToCharFunc>` |
| 5C40F0 | 9E | 5C4190 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |
| 5C4190 | B6 | 5C4230 | `std::operator+<wchar_t,std::char_traits<wchar_t>,std::allocator<wchar_t>>` |
| 5C4250 | 1D | 5C42F0 | `std::vector<wchar_t>::_Umove<wchar_t*>` |
| 5C4270 | 48 | 5C4310 | `std::_Allocate<unsigned char>` |
| 5C42C0 | 22 | 5C4360 | `std::vector<double>::_Umove<double*>` |
| 5C42F0 | 51 | 5C43F0 | `std::_Construct<Sexy::AdInstance, Sexy::AdInstance>` |
| 5C4350 | 4B | 5C4450 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Node>` |
| 5C43A0 | 4F | 542A40 | `std::_Allocate<std::_List_nod<Sexy::Widget*>::_Node>` |
| 5C43F0 | 4B | 5C44A0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Node>` |
| 5C4440 | 57 | 5C44F0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Node>` |
| 5C44A0 | 50 | 5C4550 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Node>` |
| 5C44F0 | B5 | 5C45A0 | `Sexy::AdInstance::AdInstance` |
| 5C45B0 | 40 | 5C4660 | `std::string::operator=` |
| 5C45F0 | 34 | 5C46A0 | `std::_String_iterator<wchar_t>::operator+` |
| 5C4630 | 73 | 5C46E0 | `std::list<std::string>::list<std::string>` |
| 5C46C0 | 98 | 5C4770 | `std::wstring::assign` |
| 5C4760 | 6D | 5C4810 | `std::wstring::compare` |
| 5C47D0 | 5E | 5C4880 | `std::_String_const_iterator<wchar_t>::operator+=` |
| 5C4830 | 5F | 5C48E0 | `std::_Transform<char*, std::_String_iterator<char>, int (__cdecl*)(int)>` |
| 5C4890 | 4D | 5C4940 | `std::_Find<std::list<std::string>::_Iterator<0>, std::string>` |
| 5C48E0 | 7A | 5C4990 | `std::_Copy_opt<std::reverse_iterator<const wchar_t*>, std::_Vector_iterator<wchar_t>>` |
| 5C4960 | 39 | 5C4A10 | `std::_Distance2<std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::iterator, unsigned int>` |
| 5C49A0 | A1 | 5C4A50 | `std::list<Sexy::ResourceManager::BaseRes*>::_Insert<std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>>` |
| 5C4AC0 | A1 | 5C4BD0 | `std::list<std::string>::_Insert<std::list<std::string>::_Const_iterator<1>>` |
| 5C4BE0 | B2 | 5C4CF0 | `std::string::_Replace<char*>` |
| 5C4CA0 | C3 | 5C4DB0 | `std::string::_Replace<std::_String_iterator<char>>` |
| 5C4D70 | A1 | 5C4E80 | `std::list<Sexy::AdInstance>::_Insert<std::list<Sexy::AdInstance>::_Const_iterator<1>>` |
| 5C4E90 | 89 | 5C4FA0 | `std::string::replace` |
| 5C4F20 | 87 | 5C5030 | `std::string::_Construct<char*>` |
| 5C4FF0 | 109 | 5C5100 | `std::string::_Construct<std::_String_iterator<char>>` |
| 5C5140 | 41 | 5C5250 | `std::string::reserve` |
| 5C5190 | 3A | 5C52A0 | `std::_String_const_iterator<char>::operator++` |
| 5C51D0 | 2E | 5C52E0 | `std::_String_const_iterator<char>::operator==` |
| 5C5200 | 7 | 5C5310 | `Sexy::SoundManager::~SoundManager` |
| 5C5210 | 1F | 5C5320 | `` Sexy::SoundManager::`scalar deleting destructor' `` |
| 5C5230 | 7 | 5C5340 | `Sexy::SoundInstance::~SoundInstance` |
| 5C5240 | 1F | 5C5350 | `` Sexy::SoundInstance::`scalar deleting destructor' `` |
| 5C5260 | 9A | 5C5370 | `GetPakPtr` |
| 5C5300 | 60 | 5C5410 | `p_fopen` |
| 5C5360 | 3C | 5C5470 | `p_fclose` |
| 5C53A0 | 28 | 5C54B0 | `p_fseek` |
| 5C53D0 | 2D | 5C54E0 | `p_ftell` |
| 5C5400 | 3C | 5C5510 | `p_fread` |
| 5C5440 | 26 | 5C5550 | `p_feof` |
| 5C5470 | 2BE | 5C5580 | `Sexy::DSoundManager::DSoundManager` |
| 5C5730 | 1E | 5C5840 | `` Sexy::DSoundManager::`scalar deleting destructor' `` |
| 5C5750 | C0 | 5C5860 | `Sexy::DSoundManager::~DSoundManager` |
| 5C5810 | 75 | 5C5920 | `Sexy::DSoundManager::FindFreeChannel` |
| 5C5890 | C | 5C59A0 | `Sexy::DSoundManager::Initialized` |
| 5C58A0 | 35 | 5C59B0 | `Sexy::DSoundManager::VolumeToDB` |
| 5C58E0 | 3B | 5C59F0 | `Sexy::DSoundManager::SetVolume` |
| 5C5920 | 44C | 5C5A30 | `Sexy::DSoundManager::LoadWAVSound` |
| 5C5D70 | 21D | 5C5E80 | `Sexy::DSoundManager::LoadFModSound` |
| 5C5F90 | 21 | 5C60A0 | `p_fseek64_wrap` |
| 5C5FC0 | 3C | 5C60D0 | `ov_pak_open` |
| 5C6000 | 1BA | 5C6110 | `Sexy::DSoundManager::LoadOGGSound` |
| 5C61C0 | 440 | 5C62D0 | `Sexy::DSoundManager::LoadAUSound` |
| 5C6600 | 475 | 5C6710 | `Sexy::DSoundManager::LoadSound` |
| 5C6A80 | 8B | 5C6B90 | `Sexy::DSoundManager::LoadSound` |
| 5C6B10 | 41 | 5C6C20 | `Sexy::DSoundManager::ReleaseSound` |
| 5C6B60 | 1B | 5C6C70 | `Sexy::DSoundManager::GetFreeSoundId` |
| 5C6B80 | 34 | 5C6C90 | `Sexy::DSoundManager::GetNumSounds` |
| 5C6BC0 | 20 | 5C6CD0 | `Sexy::DSoundManager::SetBaseVolume` |
| 5C6BE0 | 20 | 5C6CF0 | `Sexy::DSoundManager::SetBasePan` |
| 5C6C00 | 4E | 5C6D10 | `Sexy::DSoundManager::GetTheFileTime` |
| 5C6C50 | 360 | 5C6D60 | `Sexy::DSoundManager::WriteWAV` |
| 5C6FB0 | 2E8 | 5C70C0 | `Sexy::DSoundManager::WriteToSexyCache` |
| 5C72A0 | 29F | 5C73B0 | `Sexy::DSoundManager::ReadFromSexyCache` |
| 5C7540 | 15D | 5C7650 | `Sexy::DSoundManager::GetSoundInstance` |
| 5C76A0 | 2F | 5C77B0 | `Sexy::DSoundManager::ReleaseSounds` |
| 5C76D0 | 2F | 5C77E0 | `Sexy::DSoundManager::ReleaseChannels` |
| 5C7700 | 40 | 5C7810 | `Sexy::DSoundManager::ReleaseFreeChannels` |
| 5C7740 | 32 | 5C7850 | `Sexy::DSoundManager::StopAllSounds` |
| 5C7780 | 115 | 5C7890 | `Sexy::DSoundManager::GetMasterVolume` |
| 5C78A0 | 131 | 5C79B0 | `Sexy::DSoundManager::SetMasterVolume` |
| 5C79E0 | 21 | 5C7AF0 | `Sexy::DSoundManager::SetCooperativeWindow` |
| 5C7A10 | 140 | 5C7B20 | `Sexy::DSoundInstance::DSoundInstance` |
| 5C7B50 | 1E | 5C7C60 | `` Sexy::DSoundInstance::`scalar deleting destructor' `` |
| 5C7B70 | 5C | 5C7C80 | `Sexy::DSoundInstance::~DSoundInstance` |
| 5C7BD0 | 83 | 5C7CE0 | `Sexy::DSoundInstance::RehupVolume` |
| 5C7C60 | 1B | 5C7D70 | `Sexy::DSoundInstance::RehupPan` |
| 5C7C80 | 10 | 5C7D90 | `Sexy::DSoundInstance::Release` |
| 5C7C90 | 11 | 5C7DA0 | `Sexy::DSoundInstance::SetVolume` |
| 5C7CB0 | 11 | 5C7DC0 | `Sexy::DSoundInstance::SetPan` |
| 5C7CD0 | 11 | 5C7DE0 | `Sexy::DSoundInstance::SetBaseVolume` |
| 5C7CF0 | 11 | 5C7E00 | `Sexy::DSoundInstance::SetBasePan` |
| 5C7D10 | 59 | 5C7E20 | `Sexy::DSoundInstance::Play` |
| 5C7D70 | 25 | 5C7E80 | `Sexy::DSoundInstance::Stop` |
| 5C7DA0 | 8D | 5C7EB0 | `Sexy::DSoundInstance::AdjustPitch` |
| 5C7E30 | 2C | 5C7F40 | `Sexy::DSoundInstance::IsPlaying` |
| 5C7E60 | 2E | 5C7F70 | `Sexy::DSoundInstance::IsReleased` |
| 5C7E90 | 4 | 5C7FA0 | `Sexy::DSoundInstance::GetVolume` |
| 5C7EA0 | 68 | 5C7FB0 | `CheckBassFunction` |
| 5C7F10 | 59A | 5C8020 | `Sexy::BASS_INSTANCE::BASS_INSTANCE` |
| 5C84B0 | 1E | 5C85C0 | `` Sexy::BASS_INSTANCE::`scalar deleting destructor' `` |
| 5C84D0 | 15 | 5C85E0 | `Sexy::BASS_INSTANCE::~BASS_INSTANCE` |
| 5C84F0 | 18 | 5C8600 | `Sexy::BASS_INSTANCE::BASS_MusicSetAmplify` |
| 5C8510 | E | 5C8620 | `Sexy::BASS_INSTANCE::BASS_MusicPlay` |
| 5C8520 | 37 | 5C8630 | `Sexy::BASS_INSTANCE::BASS_MusicPlayEx` |
| 5C8560 | E | 5C8670 | `Sexy::BASS_INSTANCE::BASS_ChannelResume` |
| 5C8570 | 1D | 5C8680 | `Sexy::BASS_INSTANCE::BASS_StreamPlay` |
| 5C8590 | 59 | 5C86A0 | `Sexy::LoadBassDLL` |
| 5C85F0 | 35 | 5C8700 | `Sexy::FreeBassDLL` |
| 5C8630 | 1C | 5C8740 | `Sexy::BassMusicInfo::BassMusicInfo` |
| 5C8650 | 1F8 | 5C8760 | `Sexy::BassMusicInterface::BassMusicInterface` |
| 5C8850 | 1E | 5C8960 | `` Sexy::BassMusicInterface::`scalar deleting destructor' `` |
| 5C8870 | 5 | 5C8980 | `std::map<int, Sexy::BassMusicInfo>::~map<int, Sexy::BassMusicInfo>` |
| 5C8880 | 75 | 5C8990 | `Sexy::BassMusicInterface::~BassMusicInterface` |
| 5C8900 | 30E | 5C8A10 | `Sexy::BassMusicInterface::LoadMusic` |
| 5C8C10 | 12E | 5C8D20 | `Sexy::BassMusicInterface::PlayMusic` |
| 5C8D40 | 6D | 5C8E50 | `Sexy::BassMusicInterface::StopMusic` |
| 5C8DB0 | 7D | 5C8EC0 | `Sexy::BassMusicInterface::StopAllMusic` |
| 5C8E30 | A2 | 5C8F40 | `Sexy::BassMusicInterface::UnloadMusic` |
| 5C8EE0 | EE | 5C8FF0 | `Sexy::BassMusicInterface::UnloadAllMusic` |
| 5C8FD0 | 68 | 5C90E0 | `Sexy::BassMusicInterface::PauseMusic` |
| 5C9040 | 92 | 5C9150 | `Sexy::BassMusicInterface::PauseAllMusic` |
| 5C90E0 | 8E | 5C91F0 | `Sexy::BassMusicInterface::ResumeAllMusic` |
| 5C9170 | 64 | 5C9280 | `Sexy::BassMusicInterface::ResumeMusic` |
| 5C91E0 | 13F | 5C92F0 | `Sexy::BassMusicInterface::FadeIn` |
| 5C9320 | 6D | 5C9430 | `Sexy::BassMusicInterface::FadeOut` |
| 5C9390 | 77 | 5C94A0 | `Sexy::BassMusicInterface::FadeOutAll` |
| 5C9410 | 75 | 5C9520 | `Sexy::BassMusicInterface::SetVolume` |
| 5C9490 | 82 | 5C95A0 | `Sexy::BassMusicInterface::SetSongVolume` |
| 5C9520 | 94 | 5C9630 | `Sexy::BassMusicInterface::SetSongMaxVolume` |
| 5C95C0 | 7D | 5C96D0 | `Sexy::BassMusicInterface::IsPlaying` |
| 5C9640 | 8F | 5C9750 | `Sexy::BassMusicInterface::SetMusicAmplify` |
| 5C96D0 | 115 | 5C97E0 | `Sexy::BassMusicInterface::Update` |
| 5C97F0 | 74 | 5C9900 | `Sexy::BassMusicInterface::GetMusicOrder` |
| 5C9870 | 68 | 5C9980 | `CheckFModFunction` |
| 5C98E0 | 36C | 5C99F0 | `Sexy::FMOD_INSTANCE::FMOD_INSTANCE` |
| 5C9C50 | 1E | 5C9D60 | `` Sexy::FMOD_INSTANCE::`scalar deleting destructor' `` |
| 5C9C70 | 15 | 5C9D80 | `Sexy::FMOD_INSTANCE::~FMOD_INSTANCE` |
| 5C9C90 | 59 | 5C9DA0 | `Sexy::LoadFModDLL` |
| 5C9CF0 | 35 | 5C9E00 | `Sexy::FreeFModDLL` |
| 5C9D30 | 1F | 5C9E40 | `Sexy::FModMusicInfo::FModMusicInfo` |
| 5C9D50 | 91 | 5C9E60 | `Sexy::FModMusicInterface::FModMusicInterface` |
| 5C9DF0 | 1E | 5C9F00 | `` Sexy::FModMusicInterface::`scalar deleting destructor' `` |
| 5C9E10 | 5 | 5C9F20 | `std::map<int, Sexy::FModMusicInfo>::~map<int, Sexy::FModMusicInfo>` |
| 5C9E20 | 60 | 5C9F30 | `Sexy::FModMusicInterface::~FModMusicInterface` |
| 5C9E80 | 512 | 5C9F90 | `Sexy::FModMusicInterface::LoadFMODSample` |
| 5CA3A0 | 11F | 5CA4B0 | `Sexy::FModMusicInterface::LoadSample` |
| 5CA4C0 | 3F9 | 5CA5D0 | `Sexy::FModMusicInterface::LoadSample` |
| 5CA8C0 | 79 | 5CA9D0 | `Sexy::FModMusicInterface::LoadMusic` |
| 5CA940 | 13A | 5CAA50 | `Sexy::FModMusicInterface::PlayMusic` |
| 5CAA80 | 7E | 5CAB90 | `Sexy::FModMusicInterface::PauseMusic` |
| 5CAB00 | 7E | 5CAC10 | `Sexy::FModMusicInterface::ResumeMusic` |
| 5CAB80 | 7C | 5CAC90 | `Sexy::FModMusicInterface::StopMusic` |
| 5CAC00 | 92 | 5CAD10 | `Sexy::FModMusicInterface::StopAllMusic` |
| 5CACA0 | 15B | 5CADB0 | `Sexy::FModMusicInterface::FadeIn` |
| 5CAE00 | 61 | 5CAF10 | `Sexy::FModMusicInterface::FadeOut` |
| 5CAE70 | C5 | 5CAF80 | `Sexy::FModMusicInterface::SetVolume` |
| 5CAF40 | BB | 5CB050 | `Sexy::FModMusicInterface::SetSongVolume` |
| 5CB000 | 73 | 5CB110 | `Sexy::FModMusicInterface::IsPlaying` |
| 5CB080 | 166 | 5CB190 | `Sexy::FModMusicInterface::Update` |
| 5CB1F0 | 7 | 5CB300 | `Sexy::MusicInterface::MusicInterface` |
| 5CB200 | 1E | 5CB310 | `` Sexy::MusicInterface::`scalar deleting destructor' `` |
| 5CB220 | 7 | 5CB330 | `Sexy::MusicInterface::~MusicInterface` |
| 5CB230 | 3 | 5CB350 | `Sexy::MusicInterface::PlayMusic` |
| 5CB240 | 3 | 5CB340 | `Sexy::MusicInterface::FadeIn` |
| 5CB250 | 5 | 553970 | `Sexy::SexyAppBase::ChangeDirHook` |
| 5CB260 | 2BF | 5CB360 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::erase` |
| 5CB520 | DE | 5CB620 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::insert` |
| 5CB600 | 6A | 5CB700 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::find` |
| 5CB670 | 38 | 5CB7B0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Tidy` |
| 5CB6B0 | 1E8 | 5CB7F0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Insert` |
| 5CB8A0 | 38 | 5CB9E0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Tidy` |
| 5CB8E0 | C7 | 5CBA20 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::erase` |
| 5CB9B0 | C7 | 5CBAF0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::erase` |
| 5CBA80 | 4C | 5CBBC0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Lrotate` |
| 5CBAD0 | 50 | 5CBC10 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Rrotate` |
| 5CBB20 | 3F | 5C0550 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Buynode` |
| 5CBB60 | 61 | 5CBC60 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::const_iterator::_Inc` |
| 5CBBD0 | 37 | 5CBCD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Buynode` |
| 5CBC10 | 2BF | 5CBD10 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::erase` |
| 5CBED0 | 37 | 5C23D0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Buynode` |
| 5CBF10 | 77 | 5CBFD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::const_iterator::_Dec` |
| 5CBF90 | 35 | 5CB770 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Erase` |
| 5CBFD0 | 1C | 5CC050 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Max` |
| 5CBFF0 | 123 | 5D0D40 | `_crc32` |
| 5CC120 | 7C | 5D0E70 | `_uncompress` |
| 5CC1A0 | 271 | 5D0EF0 | `Sexy::SexyApp::SexyApp` |
| 5CC420 | 1E | 5D1170 | `` Sexy::SexyApp::`scalar deleting destructor' `` |
| 5CC440 | 205 | 5D1190 | `Sexy::SexyApp::~SexyApp` |
| 5CC650 | 3EC | 5D13A0 | `Sexy::SexyApp::Validate` |
| 5CCA40 | 3B | 5D1790 | `Sexy::SexyApp::WriteRegistrationInfo` |
| 5CCA80 | 5B4 | 5D17D0 | `Sexy::SexyApp::ReadRegistrationInfo` |
| 5CD040 | BA9 | 5D1D90 | `Sexy::SexyApp::ReadFromRegistry` |
| 5CDBF0 | 127 | 5D2940 | `Sexy::SexyApp::WriteToRegistry` |
| 5CDD20 | 548 | 5D2A70 | `Sexy::SexyApp::OpenHTMLTemplate` |
| 5CE270 | D96 | 5D2FC0 | `Sexy::SexyApp::OpenRegisterPage` |
| 5CF010 | 63 | 5D3D60 | `Sexy::SexyApp::ShouldCheckForUpdate` |
| 5CF080 | 22 | 5D3DD0 | `Sexy::SexyApp::UpdateCheckQueried` |
| 5CF0B0 | 21 | 5D3E00 | `Sexy::SexyApp::URLOpenSucceeded` |
| 5CF0E0 | 99 | 5D3E30 | `Sexy::SexyApp::OpenRegisterPage` |
| 5CF180 | 3AD | 5D3ED0 | `Sexy::SexyApp::CheckSignature` |
| 5CF530 | 4E | 5D4280 | `Sexy::SexyApp::PreTerminate` |
| 5CF580 | 9C | 5D42D0 | `Sexy::SexyApp::OpenUpdateURL` |
| 5CF620 | 401 | 5D4370 | `Sexy::SexyApp::HandleCmdLineParam` |
| 5CFA30 | 489 | 5D4780 | `Sexy::SexyApp::GetGameSEHInfo` |
| 5CFEC0 | 3BB | 5D4C10 | `Sexy::SexyApp::GetSEHWebParams` |
| 5D0280 | 32 | 5D4FD0 | `Sexy::SexyApp::PreDisplayHook` |
| 5D02C0 | 4CF | 5D5010 | `Sexy::SexyApp::InitPropertiesHook` |
| 5D0790 | 4BD | 5D54E0 | `Sexy::SexyApp::Init` |
| 5D0C50 | 14 | 5D59A0 | `Sexy::SexyApp::UpdateFrames` |
| 5D0C70 | CD | 5D59C0 | `Sexy::SexyApp::OverrideWindowProc` |
| 5D0D40 | 2A | 5D5A90 | `std::wstring::wstring` |
| 5D0D70 | 9C | 5D5AC0 | `PopDRMComm::PopDRMComm` |
| 5D0E10 | 57 | 5D5B60 | `PopDRMComm::~PopDRMComm` |
| 5D0E70 | 48 | 5D5BC0 | `PopDRMComm::Start` |
| 5D0EC0 | 6C | 5D5C10 | `PopDRMComm::CreateSharedMemory` |
| 5D0F30 | 26 | 5D5C80 | `PopDRMComm::EnableLocking` |
| 5D0F60 | 2E | 5D5CB0 | `PopDRMComm::QueryData` |
| 5D0F90 | 77 | 5D5CE0 | `PopDRMComm::BuyGame` |
| 5D1010 | 51 | 5D5D60 | `PopDRMComm::DoIPC` |
| 5D1070 | FC | 5D5DC0 | `PopDRMComm::EventThreadProc` |
| 5D1170 | 5A | 5D5EC0 | `PopDRMComm::EventWndProc` |
| 5D11D0 | 15F | 5D5F20 | `GetUTF8Char` |
| 5D1350 | 1B | 5D60A0 | `Sexy::Buffer::Buffer` |
| 5D1370 | 30 | 5D60C0 | `Sexy::Buffer::~Buffer` |
| 5D13A0 | E9 | 5D60F0 | `Sexy::Buffer::UTF8ToWideString` |
| 5D1490 | 8 | 5D61E0 | `Sexy::Buffer::SeekFront` |
| 5D14A0 | 43 | 5D61F0 | `Sexy::Buffer::Clear` |
| 5D14F0 | 9A | 5D6240 | `Sexy::Buffer::WriteByte` |
| 5D1590 | F7 | 5D62E0 | `Sexy::Buffer::WriteNumBits` |
| 5D1690 | 12 | 5D63E0 | `Sexy::Buffer::WriteBoolean` |
| 5D16B0 | 16 | 5D6400 | `Sexy::Buffer::WriteShort` |
| 5D16D0 | 2E | 5D6420 | `Sexy::Buffer::WriteLong` |
| 5D1700 | 49 | 5D6450 | `Sexy::Buffer::WriteString` |
| 5D1750 | 8E | 5D64A0 | `Sexy::Buffer::WriteLine` |
| 5D17E0 | 27 | 5D6530 | `Sexy::Buffer::WriteBytes` |
| 5D1810 | 9A | 5D6560 | `Sexy::Buffer::SetData` |
| 5D18B0 | D9 | 5D6600 | `Sexy::Buffer::ReadByte` |
| 5D1990 | D1 | 5D66E0 | `Sexy::Buffer::ReadNumBits` |
| 5D1A70 | C | 5D67C0 | `Sexy::Buffer::ReadBoolean` |
| 5D1A80 | 21 | 5D67D0 | `Sexy::Buffer::ReadShort` |
| 5D1AB0 | 34 | 5D6800 | `Sexy::Buffer::ReadLong` |
| 5D1AF0 | 90 | 5D6840 | `Sexy::Buffer::ReadString` |
| 5D1B80 | 8E | 5D68D0 | `Sexy::Buffer::ReadLine` |
| 5D1C10 | 25 | 5D6960 | `Sexy::Buffer::ReadBytes` |
| 5D1C40 | 28 | 5D6990 | `Sexy::Buffer::GetDataPtr` |
| 5D1C70 | 10 | 5D69C0 | `Sexy::Buffer::GetDataLen` |
| 5D1C80 | E | 5D69D0 | `Sexy::Buffer::AtEnd` |
| 5D1C90 | 53 | 5D69E0 | `std::vector<unsigned char>::push_back` |
| 5D1CF0 | 7F | 5D6A40 | `std::vector<unsigned char>::insert` |
| 5D1D70 | 25 | 5D6AC0 | `std::vector<unsigned char>::_Ufill` |
| 5D1DA0 | 1E4 | 5D6AF0 | `std::vector<unsigned char>::_Insert_n` |
| 5D1F90 | 241 | 5D6CE0 | `std::vector<unsigned char>::_Insert<unsigned char*>` |
| 5D21E0 | 128 | 5D6F30 | `lClip` |
| 5D2310 | 12F | 5D7060 | `bClip` |
| 5D2440 | FE | 5D7190 | `leClip` |
| 5D2540 | FE | 5D7290 | `reClip` |
| 5D2640 | 100 | 5D7390 | `teClip` |
| 5D2740 | 100 | 5D7490 | `beClip` |
| 5D2840 | AC | 5D7590 | `clipShape` |
| 5D28F0 | 3A5 | 5D7640 | `Sexy::SWHelper::SWDrawShape` |
| 5D2CA0 | 67 | 5D79F0 | `Sexy::SWTri_AddDrawTriFunc` |
| 5D2D10 | 87 | 5D7A60 | `Sexy::SWHelper::SWDrawTriangle` |
| 5D2DA0 | 9A | 5CC070 | `GetPakPtr` |
| 5D2E40 | 60 | 5CC110 | `p_fopen` |
| 5D2EA0 | 32 | 5CC170 | `p_fclose` |
| 5D2EE0 | 29 | 5CC1B0 | `p_fseek` |
| 5D2F10 | 26 | 5CC1E0 | `p_ftell` |
| 5D2F40 | 33 | 5CC210 | `p_fread` |
| 5D2F80 | 12 | 5CC250 | `ImageLib::Image::Image` |
| 5D2FA0 | 1E | 5CC270 | `` ImageLib::Image::`scalar deleting destructor' `` |
| 5D2FC0 | 11 | 5CC290 | `ImageLib::Image::~Image` |
| 5D2FE0 | 4 | 5CC2B0 | `ImageLib::Image::GetHeight` |
| 5D2FF0 | 4 | 5CC2C0 | `ImageLib::Image::GetBits` |
| 5D3000 | 36 | 5CC2D0 | `png_pak_read_data` |
| 5D3040 | 199 | 5CC310 | `GetPNGImage` |
| 5D31E0 | 159 | 5CC4B0 | `GetTGAImage` |
| 5D3340 | 38 | 5CC610 | `ReadBlobBlock` |
| 5D3380 | 864 | 5CC650 | `GetGIFImage` |
| 5D3BF0 | 1F | 5CCEC0 | `my_error_exit` |
| 5D3C10 | 209 | 5CCEE0 | `SetJpegTable` |
| 5D3E20 | 2933 | 5CD0F0 | `ImageLib::WriteJPEGImage` |
| 5D6760 | 1B1 | 5CFA30 | `ImageLib::WritePNGImage` |
| 5D6920 | C | 5CFBF0 | `init_source` |
| 5D6930 | 81 | 5CFC00 | `fill_input_buffer` |
| 5D69C0 | 31 | 5CFC90 | `skip_input_data` |
| 5D6A00 | 69 | 5CFCD0 | `jpeg_pak_src` |
| 5D6A70 | 26A | 5CFD40 | `GetJPEGImage` |
| 5D6CE0 | C3 | 5CFFB0 | `ImageLib::InitJPEG2000` |
| 5D6DB0 | 22 | 5D0080 | `ImageLib::CloseJPEG2000` |
| 5D6DE0 | 10 | 5D00B0 | `ImageLib::SetJ2KCodecKey` |
| 5D6DF0 | 14 | 5D00C0 | `Pak_seek` |
| 5D6E10 | 23 | 5D00E0 | `Pak_read` |
| 5D6E40 | 3B6 | 5D0110 | `GetJPEG2000Image` |
| 5D7200 | 862 | 5D04D0 | `ImageLib::GetImage` |
| 5D7A70 | 5 | 5D7AF0 | `PakInterfaceBase::FOpen` |
| 5D7A80 | 7 | 5D7B00 | `PakInterfaceBase::FGetS` |
| 5D7A90 | 9A | 5D7B10 | `GetPakPtr` |
| 5D7B30 | A7 | 5D7BB0 | `StringToUpper` |
| 5D7BE0 | A7 | 5D7C60 | `PakInterface::PakInterface` |
| 5D7C90 | 79 | 5D7D10 | `PakInterface::~PakInterface` |
| 5D7D10 | 6B2 | 5D7D90 | `PakInterface::AddPakFile` |
| 5D83D0 | 22 | 5D8450 | `PakRecord::~PakRecord` |
| 5D8400 | 43 | 5D8480 | `std::pair<const std::string, PakRecord>::~pair<const std::string, PakRecord>` |
| 5D8450 | EE | 5D84D0 | `FixFileName` |
| 5D8540 | 1B9 | 5D85C0 | `PakInterface::FOpen` |
| 5D8700 | 25 | 5D8780 | `PakInterface::FClose` |
| 5D8730 | 7F | 5D87B0 | `PakInterface::FSeek` |
| 5D87B0 | 1E | 5D8830 | `PakInterface::FTell` |
| 5D87D0 | 7F | 5D8850 | `PakInterface::FRead` |
| 5D8850 | 55 | 5D88D0 | `PakInterface::FGetC` |
| 5D88B0 | 39 | 5D8930 | `PakInterface::UnGetC` |
| 5D88F0 | 85 | 5D8970 | `PakInterface::FGetS` |
| 5D8980 | 29 | 5D8A00 | `PakInterface::FEof` |
| 5D89B0 | 2DF | 5D8A30 | `PakInterface::PFindNext` |
| 5D8C90 | E2 | 5D8D10 | `PakInterface::FindFirstFileA` |
| 5D8D80 | 4E | 5D8E00 | `` PFindData::`scalar deleting destructor' `` |
| 5D8DD0 | 5A | 5D8E50 | `PakInterface::FindNextFileA` |
| 5D8E30 | 21 | 5D8EB0 | `PakInterface::FindClose` |
| 5D8E60 | 1D | 5563A0 | `std::list<Sexy::ResourceManager::BaseRes*>::_Tidy` |
| 5D8E80 | 1F | 59BC30 | `std::list<Sexy::FontLayer>::back` |
| 5D8EA0 | 27 | 5D8EE0 | `std::list<PakCollection>::push_back` |
| 5D8ED0 | 15F | 5D8F10 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::insert` |
| 5D9030 | 78 | 5D9070 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::find` |
| 5D90B0 | 97 | 5D90F0 | `std::pair<const std::string, PakRecord>::pair<const std::string, PakRecord>` |
| 5D9150 | 1A | 5D9190 | `std::list<PakCollection>::_Buynode` |
| 5D9170 | 1E8 | 5D91B0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Insert` |
| 5D9360 | 38 | 5D93A0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Tidy` |
| 5D93A0 | 3B | 5D93E0 | `std::list<PakCollection>::_Buynode` |
| 5D93E0 | 9A | 5D9420 | `std::list<PakCollection>::_Incsize` |
| 5D9480 | C7 | 5D94C0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::erase` |
| 5D9550 | 8A | 5D9590 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Lbound` |
| 5D95E0 | 4C | 5D9620 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Lrotate` |
| 5D9630 | 50 | 5D9670 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Rrotate` |
| 5D9680 | 86 | 5D96C0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Buynode` |
| 5D9720 | 61 | 5D9760 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::const_iterator::_Inc` |
| 5D9790 | 31A | 5D97D0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::erase` |
| 5D9AB0 | 37 | 5D9AF0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Buynode` |
| 5D9AF0 | 77 | 5D9B30 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::const_iterator::_Dec` |
| 5D9B70 | 94 | 5D9BB0 | `std::pair<const std::string, PakRecord>::pair<const std::string, PakRecord>` |
| 5D9C10 | 7D | 5D9C50 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Erase` |
| 5D9C90 | 1C | 5D9CD0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Max` |
| 5D9CB0 | 4F | 560780 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<int>>::_Node>` |
| 5D9D00 | 4B | 5D9CF0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, PakRecord>>::_Node>` |
| 5D9D50 | 15 | 5D9D40 | `BigInt::BigInt` |
| 5D9D70 | 1E | 5D9D60 | `` BigInt::`scalar deleting destructor' `` |
| 5D9D90 | 4A | 5D9D80 | `BigInt::BigInt` |
| 5D9DE0 | 1D | 5D9DD0 | `BigInt::BigInt` |
| 5D9E00 | EC | 5D9DF0 | `BigInt::BigInt` |
| 5D9EF0 | 11 | 5D9EE0 | `BigInt::~BigInt` |
| 5D9F10 | 47 | 5D9F00 | `BigInt::Resize` |
| 5D9F60 | 1F | 5D9F50 | `BigInt::DoubleSize` |
| 5D9F80 | 27 | 5D9F70 | `BigInt::Trim` |
| 5D9FB0 | 9 | 5D9FA0 | `BigInt::SetZero` |
| 5D9FC0 | 13 | 5D9FB0 | `BigInt::IsOdd` |
| 5D9FE0 | 4 | 5D9FD0 | `BigInt::IsNegative` |
| 5D9FF0 | 33 | 5D9FE0 | `BigInt::NumBits` |
| 5DA030 | 14 | 5DA020 | `BigInt::HighWord` |
| 5DA050 | 11 | 5DA040 | `BigInt::GetWord` |
| 5DA070 | 69 | 5DA060 | `BigInt::SetWord` |
| 5DA0E0 | 23A | 5DA0D0 | `BigInt::Divide` |
| 5DA320 | E8 | 5DA310 | `BigInt::ShiftLeft` |
| 5DA410 | AB | 5DA400 | `BigInt::ShiftRight` |
| 5DA4C0 | 3D | 5DA4B0 | `BigInt::operator==` |
| 5DA500 | A1 | 5DA4F0 | `BigInt::operator<` |
| 5DA5B0 | 23 | 5DA5A0 | `BigInt::operator>` |
| 5DA5E0 | D | 5DA5D0 | `BigInt::operator>=` |
| 5DA5F0 | 1D | 5DA5E0 | `BigInt::operator-` |
| 5DA610 | 54 | 5DA600 | `BigInt::operator=` |
| 5DA670 | 65 | 5DA660 | `BigInt::operator*=` |
| 5DA6E0 | 66 | 5DA6D0 | `BigInt::operator+=` |
| 5DA750 | 66 | 5DA740 | `BigInt::operator<<=` |
| 5DA7C0 | 5F | 5DA7B0 | `BigInt::operator>>=` |
| 5DA820 | 65 | 5DA810 | `BigInt::operator\|=` |
| 5DA890 | 147 | 5DA880 | `BigInt::operator+` |
| 5DA9E0 | 19B | 5DA9D0 | `BigInt::operator-` |
| 5DAB80 | 14E | 5DAB70 | `BigInt::operator*` |
| 5DACD0 | 7F | 5DACC0 | `BigInt::operator%` |
| 5DAD50 | 6D | 5DAD40 | `BigInt::operator<<` |
| 5DADC0 | 6B | 5DADB0 | `BigInt::operator>>` |
| 5DAE30 | B8 | 5DAE20 | `BigInt::operator\|` |
| 5DAEF0 | 1A9 | 5DAEE0 | `BigInt::ModPow` |
| 5DB0A0 | 10C | 5DB090 | `HashData` |
| 5DB1B0 | 41 | 5DB1A0 | `HashString` |
| 5DB200 | 2D5 | 5DB1F0 | `KeyToInt` |
| 5DB4E0 | 24 | 5DB4D0 | `MD5Init` |
| 5DB510 | BF | 5DB500 | `MD5Update` |
| 5DB5D0 | 88 | 5DB5C0 | `MD5Final` |
| 5DB660 | 676 | 5DB650 | `MD5Transform` |
| 5DBCE0 | 5E | 5DBCD0 | `__get_data` |
| 5DBD40 | 35 | 5DBD30 | `__seek_helper` |
| 5DBD80 | AA | 5DBD70 | `__get_next_page` |
| 5DBE30 | 118 | 5DBE20 | `__get_prev_page` |
| 5DBF50 | 250 | 5DBF40 | `__bisect_forward_serialno` |
| 5DC1A0 | 1BB | 5DC190 | `__fetch_headers` |
| 5DC360 | 368 | 5DC350 | `__prefetch_all_headers` |
| 5DC6D0 | 4E | 5DC6C0 | `__make_decode_ready` |
| 5DC720 | 10C | 5DC710 | `__open_seekable2` |
| 5DC830 | 1F | 5DC820 | `__decode_clear` |
| 5DC850 | 28C | 5DC840 | `__fetch_and_process_packet` |
| 5DCAE0 | D7 | 5DCAD0 | `__ov_open1` |
| 5DCBC0 | 3A | 5DCBB0 | `__ov_open2` |
| 5DCC00 | F5 | 5DCBF0 | `_ov_clear` |
| 5DCD00 | 3A | 5DCCF0 | `_ov_open_callbacks` |
| 5DCD40 | 74 | 5DCD30 | `_ov_pcm_total` |
| 5DCDC0 | 308 | 5DCDB0 | `_ov_raw_seek` |
| 5DD0D0 | 1A | 5DD0C0 | `_ov_info` |
| 5DD0F0 | 161 | 5DD0E0 | `_ov_read` |
| 5DD260 | 1A5 | 5E7D90 | `_deflateInit2_` |
| 5DD410 | 69 | 5E7F40 | `_deflateReset` |
| 5DD480 | 27 | 5E7FB0 | `_putShortMSB` |
| 5DD4B0 | 4F | 5E7FE0 | `_flush_pending` |
| 5DD500 | 219 | 5E8030 | `_deflate` |
| 5DD720 | B6 | 5E8250 | `_deflateEnd` |
| 5DD7E0 | 4F | 5E8310 | `_read_buf` |
| 5DD830 | 80 | 5E8360 | `_lm_init` |
| 5DD8B0 | 17C | 5E83E0 | `_longest_match` |
| 5DDA30 | FB | 5E8560 | `_fill_window` |
| 5DDB30 | 134 | 5E8660 | `_deflate_stored` |
| 5DDC70 | 2E2 | 5E87A0 | `_deflate_fast` |
| 5DDF60 | 3B7 | 5E8A90 | `_deflate_slow` |
| 5DE320 | 3F | 5E8E50 | `_inflateReset` |
| 5DE360 | 3F | 5E8E90 | `_inflateEnd` |
| 5DE3A0 | A3 | 5E8ED0 | `_inflateInit2_` |
| 5DE450 | 5 | 5E8F80 | `_inflateInit_` |
| 5DE460 | 3A9 | 5E8F90 | `_inflate` |
| 5DE850 | 6A | 5DEA10 | `_jpeg_start_compress` |
| 5DE8C0 | C1 | 5DEA80 | `_jpeg_write_scanlines` |
| 5DE990 | 99 | 5DEB50 | `_jpeg_CreateDecompress` |
| 5DEA30 | 5 | 5DEBF0 | `_jpeg_destroy_decompress` |
| 5DEA40 | 1C5 | 5DEC00 | `_default_decompress_parms` |
| 5DEC10 | 68 | 5DEDD0 | `_jpeg_read_header` |
| 5DEC80 | 9F | 5DEE40 | `_jpeg_consume_input` |
| 5DED40 | C7 | 5DEF00 | `_jpeg_finish_decompress` |
| 5DEE10 | 16E | 5DD960 | `_jpeg_add_quant_table` |
| 5DEF80 | 22 | 5DDAD0 | `_jpeg_set_linear_quality` |
| 5DEFB0 | 6 | 5DDB00 | `_jpeg_quality_scaling` |
| 5DEFC0 | 13 | 5DDB10 | `_jpeg_set_quality` |
| 5DEFE0 | A3 | 5DDB30 | `_add_huff_table` |
| 5DF090 | 52 | 5DDBE0 | `_std_huff_tables` |
| 5DF0F0 | E5 | 5DDC40 | `_jpeg_set_defaults` |
| 5DF1E0 | 50 | 5DDD30 | `_jpeg_default_colorspace` |
| 5DF250 | 2CB | 5DDDA0 | `_jpeg_set_colorspace` |
| 5DF540 | 5 | 5E5E90 | `_png_set_bgr` |
| 5DF550 | 3E | 5E5EA0 | `_png_set_filler` |
| 5DF590 | 22 | 5E5EE0 | `_png_do_invert` |
| 5DF5C0 | 28 | 5E5F10 | `_png_do_swap` |
| 5DF5F0 | 45 | 5E5F40 | `_png_do_packswap` |
| 5DF640 | 27B | 5E5F90 | `_png_do_strip_filler` |
| 5DF8C0 | D4 | 5E6210 | `_png_do_bgr` |
| 5DF9A0 | 74 | 5DD760 | `_jpeg_CreateCompress` |
| 5DFA20 | 63 | 5DD7E0 | `_jpeg_suppress_tables` |
| 5DFA90 | 110 | 5DD850 | `_jpeg_finish_compress` |
| 5DFBA0 | 12E | 5E3450 | `_png_create_read_struct` |
| 5DFCF0 | B9D | 5E35A0 | `_png_read_info` |
| 5E0890 | 47E | 5E4140 | `_png_read_row` |
| 5E0D30 | 16 | 5E45E0 | `_png_read_rows` |
| 5E0D50 | B1D | 5E4600 | `_png_read_end` |
| 5E1870 | 54 | 5E5120 | `_png_destroy_read_struct` |
| 5E18D0 | 21B | 5E5180 | `_png_read_destroy` |
| 5E1AF0 | 8 | 5DEFD0 | `_png_set_expand` |
| 5E1B00 | 8 | 5DEFE0 | `_png_set_gray_to_rgb` |
| 5E1B10 | B70 | 5DEFF0 | `_png_init_read_transformations` |
| 5E26B0 | 43C | 5DFB90 | `_png_do_read_transformations` |
| 5E2AF0 | 12D | 5DFFD0 | `_png_do_unpack` |
| 5E2C20 | 1AB | 5E0100 | `_png_do_unshift` |
| 5E2DF0 | 42 | 5E02D0 | `_png_do_chop` |
| 5E2E40 | 180 | 5E0320 | `_png_do_read_swap_alpha` |
| 5E2FC0 | 15B | 5E04A0 | `_png_do_read_invert_alpha` |
| 5E3120 | 31A | 5E0600 | `_png_do_read_filler` |
| 5E3440 | 19F | 5E0920 | `_png_do_gray_to_rgb` |
| 5E35E0 | 6C3 | 5E0AC0 | `_png_do_rgb_to_gray` |
| 5E3CB0 | FB3 | 5E1190 | `_png_do_background` |
| 5E4CB0 | 397 | 5E2190 | `_png_do_gamma` |
| 5E5070 | 247 | 5E2550 | `_png_do_expand_palette` |
| 5E52C0 | 3C8 | 5E27A0 | `_png_do_expand` |
| 5E5690 | 13D | 5E2B70 | `_png_do_dither` |
| 5E57D0 | 6F7 | 5E2CB0 | `_png_build_gamma_table` |
| 5E5ED0 | AA | 5E62F0 | `_get_soi` |
| 5E5F80 | 328 | 5E63A0 | `_get_sof` |
| 5E62B0 | 315 | 5E66D0 | `_get_sos` |
| 5E65D0 | 328 | 5E69F0 | `_get_dht` |
| 5E6900 | 266 | 5E6D20 | `_get_dqt` |
| 5E6B70 | FF | 5E6F90 | `_get_dri` |
| 5E6C70 | 252 | 5E7090 | `_examine_app0` |
| 5E6ED0 | AD | 5E72F0 | `_examine_app14` |
| 5E6F80 | 194 | 5E73A0 | `_get_interesting_appn` |
| 5E7120 | AD | 5E7540 | `_skip_variable` |
| 5E71D0 | 12D | 5E75F0 | `_next_marker` |
| 5E7300 | A7 | 5E7720 | `_first_marker` |
| 5E73B0 | 23F | 5E77D0 | `_read_markers` |
| 5E7730 | 8D | 5E7B50 | `_read_restart_marker` |
| 5E77C0 | 100 | 5E7BE0 | `_jpeg_resync_to_restart` |
| 5E78C0 | 2B | 5E7CE0 | `_reset_marker_reader` |
| 5E78F0 | 78 | 5E7D10 | `_jinit_marker_reader` |
| 5E7970 | 2BE | 5DE090 | `_png_write_info` |
| 5E7C30 | C0 | 5DE350 | `_png_write_end` |
| 5E7CF0 | BC | 5DE410 | `_png_create_write_struct` |
| 5E7DB0 | E | 5DE4D0 | `_png_write_rows` |
| 5E7DC0 | 1BD | 5DE4E0 | `_png_write_row` |
| 5E7FA0 | CC | 5DE6C0 | `_png_write_flush` |
| 5E8070 | BC | 5DE790 | `_png_destroy_write_struct` |
| 5E8130 | ED | 5DE850 | `_png_write_destroy` |
| 5E8220 | CE | 5DE940 | `_png_set_filter_heuristics` |
| 5E82F0 | CE | 5E56F0 | `_jpeg_start_decompress` |
| 5E83C0 | C8 | 5E57C0 | `_output_pass_setup` |
| 5E8490 | 91 | 5E5890 | `_jpeg_read_scanlines` |
| 5E8530 | C7 | 5E53A0 | `_png_sig_cmp` |
| 5E8600 | 5B | 5E5470 | `_png_zalloc` |
| 5E8660 | 10 | 5E54D0 | `_png_zfree` |
| 5E8670 | 16 | 5E54E0 | `_png_reset_crc` |
| 5E8690 | 38 | 5E5500 | `_png_calculate_crc` |
| 5E86D0 | 24 | 5E5540 | `_png_create_info_struct` |
| 5E8700 | 11 | 5E5570 | `_png_info_init` |
| 5E8720 | A8 | 5E5590 | `_png_info_destroy` |
| 5E87D0 | 4 | 5E5640 | `_png_init_io` |
| 5E87E0 | 28 | 5E5930 | `_init_destination` |
| 5E8810 | 4B | 5E5960 | `_empty_output_buffer` |
| 5E8860 | 6E | 5E59B0 | `_term_destination` |
| 5E88D0 | 38 | 5E5A20 | `_jpeg_stdio_dest` |
| 5E8910 | 23 | 5DD250 | `_png_set_bKGD` |
| 5E8940 | 60 | 5DD280 | `_png_set_cHRM` |
| 5E89A0 | 17 | 5DD2E0 | `_png_set_gAMA` |
| 5E89C0 | 13 | 5DD300 | `_png_set_hIST` |
| 5E89E0 | 92 | 5DD320 | `_png_set_IHDR` |
| 5E8A80 | 20 | 5DD3C0 | `_png_set_oFFs` |
| 5E8AA0 | 11E | 5DD3E0 | `_png_set_pCAL` |
| 5E8BC0 | 20 | 5DD500 | `_png_set_pHYs` |
| 5E8BE0 | 1C | 5DD520 | `_png_set_PLTE` |
| 5E8C00 | 1B | 5DD540 | `_png_set_sBIT` |
| 5E8C20 | 1A | 5DD560 | `_png_set_sRGB` |
| 5E8C40 | 7A | 5DD580 | `_png_set_sRGB_gAMA_and_cHRM` |
| 5E8CC0 | D8 | 5DD600 | `_png_set_text` |
| 5E8DA0 | 24 | 5DD6E0 | `_png_set_tIME` |
| 5E8DD0 | 41 | 5DD710 | `_png_set_tRNS` |
| 5E8E20 | 93 | 5E5650 | `_png_get_IHDR` |
| 5E8EC0 | 1F | 5E33B0 | `_png_read_data` |
| 5E8EE0 | 2F | 5E33D0 | `_png_default_read_data` |
| 5E8F10 | 43 | 5E3400 | `_png_set_read_fn` |
| 5E8F60 | 16 | 5E5A60 | `_png_error` |
| 5E8F80 | 14 | 5E5A80 | `_png_warning` |
| 5E8FA0 | 99 | 5E5AA0 | `_png_format_buffer` |
| 5E9040 | 24 | 5E5B40 | `_png_chunk_error` |
| 5E9070 | 31 | 5E5B70 | `_png_chunk_warning` |
| 5E90B0 | 23 | 5E5BB0 | `_png_default_error` |
| 5E90E0 | 18 | 5E5BE0 | `_png_default_warning` |
| 5E9100 | E | 5E5C00 | `_png_set_error_fn` |
| 5E9110 | 1D | 5E5CB0 | `_error_exit` |
| 5E9130 | 59 | 5E5CD0 | `_output_message` |
| 5E9190 | 3A | 5E5D30 | `_emit_message` |
| 5E91D0 | A7 | 5E5D70 | `_format_message` |
| 5E9280 | 11 | 5E5E20 | `_reset_error_mgr` |
| 5E92A0 | 48 | 5E5E40 | `_jpeg_std_error` |
| 5E92F0 | 32 | 5E5C10 | `_jpeg_abort` |
| 5E9330 | 1B | 5E5C50 | `_jpeg_destroy` |
| 5E9350 | 1A | 5E5C70 | `_jpeg_alloc_quant_table` |
| 5E9370 | 1A | 5E5C90 | `_jpeg_alloc_huff_table` |
| 5E9390 | 144 | 5EB4A0 | `_vorbis_synthesis` |
| 5E94E0 | 72 | 5EB5F0 | `_vorbis_packet_blocksize` |
| 5E9560 | D | 5EA4C0 | `_ogg_buffer_create` |
| 5E9570 | 7D | 5EA4D0 | `__ogg_buffer_destroy` |
| 5E95F0 | F | 5EA550 | `_ogg_buffer_destroy` |
| 5E9600 | 68 | 5EA560 | `__fetch_buffer` |
| 5E9670 | 33 | 5EA5D0 | `__fetch_ref` |
| 5E96B0 | 17 | 5EA610 | `_ogg_buffer_alloc` |
| 5E96D0 | 1B | 5EA630 | `_ogg_buffer_realloc` |
| 5E96F0 | 7 | 5EA650 | `__ogg_buffer_mark_one` |
| 5E9700 | 13 | 5EA660 | `_ogg_buffer_mark` |
| 5E9720 | 4B | 5EA680 | `_ogg_buffer_dup` |
| 5E9770 | BD | 5EA6D0 | `_ogg_buffer_split` |
| 5E9830 | 2D | 5EA790 | `_ogg_buffer_release_one` |
| 5E9860 | 15 | 5EA7C0 | `_ogg_buffer_release` |
| 5E9880 | 2D | 5EA7E0 | `_ogg_buffer_pretruncate` |
| 5E98B0 | 1A | 5EA810 | `_ogg_buffer_walk` |
| 5E98D0 | 22 | 5EA830 | `_ogg_buffer_cat` |
| 5E9900 | 22 | 5EA860 | `__positionB` |
| 5E9930 | 3C | 5EA890 | `__positionF` |
| 5E9970 | 33 | 5EA8D0 | `_oggbyte_init` |
| 5E99B0 | 32 | 5EA910 | `_oggbyte_set4` |
| 5E99F0 | 18 | 5EA950 | `_oggbyte_read1` |
| 5E9A10 | 60 | 5EA970 | `_oggbyte_read4` |
| 5E9A70 | DB | 5EA9D0 | `_oggbyte_read8` |
| 5E9B50 | 21 | 5EAAB0 | `_ogg_page_version` |
| 5E9B80 | 21 | 5EAAE0 | `_ogg_page_continued` |
| 5E9BB0 | 21 | 5EAB10 | `_ogg_page_bos` |
| 5E9BE0 | 21 | 5EAB40 | `_ogg_page_eos` |
| 5E9C10 | 1A | 5EAB70 | `_ogg_page_granulepos` |
| 5E9C30 | 1E | 5EAB90 | `_ogg_page_serialno` |
| 5E9C50 | 1E | 5EABB0 | `_ogg_page_pageno` |
| 5E9C70 | 2E | 5EABD0 | `_ogg_sync_create` |
| 5E9CA0 | 36 | 5EAC00 | `_ogg_sync_destroy` |
| 5E9CE0 | 72 | 5EAC40 | `_ogg_sync_bufferin` |
| 5E9D60 | 27 | 5EACC0 | `_ogg_sync_wrote` |
| 5E9D90 | 58 | 5EACF0 | `__checksum` |
| 5E9DF0 | 216 | 5EAD50 | `_ogg_sync_pageseek` |
| 5EA010 | 1D | 5EAF70 | `_ogg_sync_reset` |
| 5EA030 | 1B | 5EAF90 | `_ogg_stream_create` |
| 5EA050 | 24 | 5EAFB0 | `_ogg_stream_destroy` |
| 5EA080 | 4D | 5EAFE0 | `__next_lace` |
| 5EA0D0 | 179 | 5EB030 | `__span_queued_page` |
| 5EA250 | 9C | 5EB1B0 | `_ogg_stream_pagein` |
| 5EA2F0 | 4C | 5EB250 | `_ogg_stream_reset` |
| 5EA340 | 13 | 5EB2A0 | `_ogg_stream_reset_serialno` |
| 5EA360 | 13D | 5EB2C0 | `__packetout` |
| 5EA4A0 | 8 | 5EB400 | `_ogg_stream_packetout` |
| 5EA4B0 | 27 | 5EB410 | `_ogg_packet_release` |
| 5EA4E0 | 23 | 5EB440 | `_ogg_page_release` |
| 5EA510 | 21 | 5EB470 | `_ogg_page_dup` |
| 5EA540 | 2A | 5E9380 | `__v_readstring` |
| 5EA570 | E | 5E93B0 | `_vorbis_comment_init` |
| 5EA580 | 6C | 5E93C0 | `_vorbis_comment_clear` |
| 5EA5F0 | 2C | 5E9430 | `_vorbis_info_init` |
| 5EA620 | 156 | 5E9460 | `_vorbis_info_clear` |
| 5EA780 | DB | 5E95C0 | `__vorbis_unpack_info` |
| 5EA860 | D4 | 5E96A0 | `__vorbis_unpack_comment` |
| 5EA940 | 2AF | 5E9780 | `__vorbis_unpack_books` |
| 5EABF0 | 1AB | 5E9A30 | `_vorbis_synthesis_headerin` |
| 5EADA0 | 25 | 5E9C00 | `_vorbis_block_init` |
| 5EADD0 | 5C | 5E9C30 | `__vorbis_block_alloc` |
| 5EAE30 | 60 | 5E9C90 | `__vorbis_block_ripcord` |
| 5EAE90 | 29 | 5E9CF0 | `_vorbis_block_clear` |
| 5EAEC0 | 197 | 5E9D20 | `__vds_init` |
| 5EB060 | 45 | 5E9EC0 | `_vorbis_synthesis_restart` |
| 5EB0B0 | 17 | 5E9F10 | `_vorbis_synthesis_init` |
| 5EB0D0 | EC | 5E9F30 | `_vorbis_dsp_clear` |
| 5EB1C0 | 42E | 5EA020 | `_vorbis_synthesis_blockin` |
| 5EB5F0 | 4B | 5EA450 | `_vorbis_synthesis_pcmout` |
| 5EB640 | 1A | 5EA4A0 | `_vorbis_synthesis_read` |
| 5EB660 | 60 | 5F3620 | `__tr_init` |
| 5EB6C0 | 6E | 5F3680 | `_init_block` |
| 5EB730 | C6 | 5F36F0 | `_pqdownheap` |
| 5EB800 | 217 | 5F37C0 | `_gen_bitlen` |
| 5EBA20 | 7D | 5F39E0 | `_gen_codes` |
| 5EBAA0 | 1F7 | 5F3A60 | `_build_tree` |
| 5EBCA0 | E2 | 5F3C60 | `_scan_tree` |
| 5EBD90 | 50B | 5F3D50 | `_send_tree` |
| 5EC2A0 | C9 | 5F4260 | `_build_bl_tree` |
| 5EC370 | 25E | 5F4330 | `_send_all_trees` |
| 5EC5D0 | 8E | 5F4590 | `__tr_stored_block` |
| 5EC660 | 1E7 | 5F4620 | `__tr_flush_block` |
| 5EC850 | 40B | 5F4810 | `_compress_block` |
| 5ECC60 | 84 | 5F4C20 | `_set_data_type` |
| 5ECCF0 | 19 | 5F4CB0 | `_bi_reverse` |
| 5ECD10 | 73 | 5F4CD0 | `_bi_windup` |
| 5ECD90 | 7B | 5F4D50 | `_copy_block` |
| 5ECE10 | 137 | 5F4DD0 | `_adler32` |
| 5ECF50 | 13 | 5F4F10 | `_zcalloc` |
| 5ECF70 | C | 5F4F30 | `_zcfree` |
| 5ECF80 | 6A | 5F4F40 | `_inflate_blocks_reset` |
| 5ECFF0 | 99 | 5F4FB0 | `_inflate_blocks_new` |
| 5ED090 | A58 | 5F5050 | `_inflate_blocks` |
| 5EDB20 | 39 | 5F5AE0 | `_inflate_blocks_free` |
| 5EDB60 | A4 | 5EFBF0 | `_jinit_compress_master` |
| 5EDC10 | 1F5 | 5EFCA0 | `_initial_setup` |
| 5EDE10 | 1A2 | 5EFEA0 | `_per_scan_setup` |
| 5EDFC0 | A1 | 5F0050 | `_latch_quant_tables` |
| 5EE070 | 3F | 5F0100 | `_start_input_pass` |
| 5EE0B0 | 11 | 5F0140 | `_finish_input_pass` |
| 5EE0D0 | B7 | 5F0160 | `_consume_markers` |
| 5EE190 | 3F | 5F0220 | `_reset_input_controller` |
| 5EE1D0 | 3D | 5F0260 | `_jinit_input_controller` |
| 5EE210 | 1C | 5EBFF0 | `_out_of_memory` |
| 5EE230 | 115 | 5EC010 | `_alloc_small` |
| 5EE350 | 96 | 5EC130 | `_alloc_large` |
| 5EE3F0 | AB | 5EC1D0 | `_alloc_sarray` |
| 5EE4A0 | AB | 5EC280 | `_alloc_barray` |
| 5EE550 | 6A | 5EC330 | `_request_virt_sarray` |
| 5EE5C0 | 6A | 5EC3A0 | `_request_virt_barray` |
| 5EE630 | 175 | 5EC410 | `_realize_virt_arrays` |
| 5EE7B0 | 99 | 5EC590 | `_do_sarray_io` |
| 5EE850 | 99 | 5EC630 | `_do_barray_io` |
| 5EE8F0 | 139 | 5EC6D0 | `_access_virt_sarray` |
| 5EEA30 | 149 | 5EC810 | `_access_virt_barray` |
| 5EEB80 | DF | 5EC960 | `_free_pool` |
| 5EEC60 | 31 | 5ECA40 | `_self_destruct` |
| 5EECA0 | 119 | 5ECA80 | `_jinit_memory_mgr` |
| 5EEDC0 | 35 | 5EB720 | `_emit_byte` |
| 5EEE00 | 1C | 5EB760 | `_emit_marker` |
| 5EEE20 | 21 | 5EB780 | `_emit_2bytes` |
| 5EEE50 | F9 | 5EB7B0 | `_emit_dqt` |
| 5EEF50 | E1 | 5EB8B0 | `_emit_dht` |
| 5EF040 | 28 | 5EB9A0 | `_emit_dri` |
| 5EF070 | AA | 5EB9D0 | `_emit_sof` |
| 5EF120 | CB | 5EBA80 | `_emit_sos` |
| 5EF1F0 | 92 | 5EBB50 | `_emit_jfif_app0` |
| 5EF290 | 8E | 5EBBF0 | `_emit_adobe_app14` |
| 5EF320 | 40 | 5EBC80 | `_write_marker_header` |
| 5EF360 | 14 | 5EBCC0 | `_write_marker_byte` |
| 5EF380 | 46 | 5EBCE0 | `_write_file_header` |
| 5EF3D0 | F1 | 5EBD30 | `_write_frame_header` |
| 5EF4D0 | C4 | 5EBE30 | `_write_scan_header` |
| 5EF5A0 | 10 | 5EBF00 | `_write_file_trailer` |
| 5EF5B0 | 8A | 5EBF10 | `_write_tables_only` |
| 5EF640 | 4D | 5EBFA0 | `_jinit_marker_writer` |
| 5EF690 | 1F | 5F02A0 | `_png_get_int_32` |
| 5EF6B0 | 11 | 5F02C0 | `_png_get_uint_16` |
| 5EF6D0 | 19 | 5F02E0 | `_png_crc_read` |
| 5EF6F0 | A2 | 5F0300 | `_png_crc_finish` |
| 5EF7A0 | 5C | 5F03B0 | `_png_crc_error` |
| 5EF800 | 1F9 | 5F0410 | `_png_handle_IHDR` |
| 5EFA20 | 159 | 5F0630 | `_png_handle_PLTE` |
| 5EFB80 | 3F | 5F0790 | `_png_handle_IEND` |
| 5EFBC0 | 147 | 5F07D0 | `_png_handle_gAMA` |
| 5EFD10 | 155 | 5F0920 | `_png_handle_sBIT` |
| 5EFE70 | 648 | 5F0A80 | `_png_handle_cHRM` |
| 5F04C0 | 200 | 5F10D0 | `_png_handle_sRGB` |
| 5F06C0 | 1BA | 5F12D0 | `_png_handle_tRNS` |
| 5F0880 | 20C | 5F1490 | `_png_handle_bKGD` |
| 5F0A90 | 127 | 5F16A0 | `_png_handle_hIST` |
| 5F0BC0 | CF | 5F17D0 | `_png_handle_pHYs` |
| 5F0C90 | D2 | 5F18A0 | `_png_handle_oFFs` |
| 5F0D70 | 1FA | 5F1980 | `_png_handle_pCAL` |
| 5F0F70 | EE | 5F1B80 | `_png_handle_tIME` |
| 5F1060 | AC | 5F1C70 | `_png_handle_tEXt` |
| 5F1110 | 338 | 5F1D20 | `_png_handle_zTXt` |
| 5F1450 | 38 | 5F2060 | `_png_handle_unknown` |
| 5F1490 | 5A | 5F20A0 | `_png_check_chunk_name` |
| 5F14F0 | 2D9 | 5F2100 | `_png_combine_row` |
| 5F17D0 | 419 | 5F23E0 | `_png_do_read_interlace` |
| 5F1BF0 | 1A8 | 5F2800 | `_png_read_filter_row` |
| 5F1DB0 | 2C2 | 5F29C0 | `_png_read_finish_row` |
| 5F2080 | 23D | 5F2C90 | `_png_read_start_row` |
| 5F22C0 | 3C | 5EB670 | `_png_create_struct` |
| 5F2300 | C | 5EB6B0 | `_png_destroy_struct` |
| 5F2310 | 27 | 5EB6C0 | `_png_malloc` |
| 5F2340 | 15 | 5EB6F0 | `_png_free` |
| 5F2360 | C | 5EB710 | `_png_memcpy_check` |
| 5F2370 | D | 5F3610 | `_jzero_far` |
| 5F2380 | 8 | 5F3590 | `_jdiv_round_up` |
| 5F2390 | E | 5F35A0 | `_jround_up` |
| 5F23A0 | 41 | 5F35B0 | `_jcopy_sample_rows` |
| 5F23F0 | 10 | 5F3600 | `_jcopy_block_row` |
| 5F2400 | 1B | 5ECBA0 | `_png_save_uint_32` |
| 5F2420 | 1B | 5ECBC0 | `_png_save_int_32` |
| 5F2440 | B | 5ECBE0 | `_png_save_uint_16` |
| 5F2450 | 22 | 5ECBF0 | `_png_write_chunk` |
| 5F2480 | 40 | 5ECC20 | `_png_write_chunk_start` |
| 5F24C0 | 24 | 5ECC60 | `_png_write_chunk_data` |
| 5F24F0 | 20 | 5ECC90 | `_png_write_chunk_end` |
| 5F2510 | 19 | 5ECCB0 | `_png_write_sig` |
| 5F2530 | 2C3 | 5ECCD0 | `_png_write_IHDR` |
| 5F2840 | B0 | 5ECFE0 | `_png_write_PLTE` |
| 5F28F0 | 19 | 5ED090 | `_png_write_IDAT` |
| 5F2910 | 18 | 5ED0B0 | `_png_write_IEND` |
| 5F2930 | 54 | 5ED0D0 | `_png_write_gAMA` |
| 5F2990 | 30 | 5ED130 | `_png_write_sRGB` |
| 5F29C0 | A8 | 5ED160 | `_png_write_sBIT` |
| 5F2A70 | 3B2 | 5ED210 | `_png_write_cHRM` |
| 5F2E30 | F2 | 5ED5D0 | `_png_write_tRNS` |
| 5F2F30 | C7 | 5ED6D0 | `_png_write_bKGD` |
| 5F3000 | 79 | 5ED7A0 | `_png_write_hIST` |
| 5F3080 | 1B6 | 5ED820 | `_png_check_keyword` |
| 5F3240 | 8C | 5ED9E0 | `_png_write_tEXt` |
| 5F32D0 | 3D0 | 5EDA70 | `_png_write_zTXt` |
| 5F36A0 | 63 | 5EDE40 | `_png_write_oFFs` |
| 5F3710 | 1B0 | 5EDEB0 | `_png_write_pCAL` |
| 5F38C0 | 63 | 5EE060 | `_png_write_pHYs` |
| 5F3930 | A6 | 5EE0D0 | `_png_write_tIME` |
| 5F39E0 | 181 | 5EE180 | `_png_write_start_row` |
| 5F3B70 | 198 | 5EE310 | `_png_write_finish_row` |
| 5F3D10 | 246 | 5EE4B0 | `_png_do_write_interlace` |
| 5F3F60 | BCE | 5EE700 | `_png_write_find_filter` |
| 5F4B30 | C5 | 5EF2D0 | `_png_write_filtered_row` |
| 5F4C00 | 1F | 5EFB30 | `_png_write_data` |
| 5F4C20 | 2F | 5EFB50 | `_png_default_write_data` |
| 5F4C50 | F | 5EFB80 | `_png_flush` |
| 5F4C60 | 15 | 5EFB90 | `_png_default_flush` |
| 5F4C80 | 37 | 5EFBB0 | `_png_set_write_fn` |
| 5F4CC0 | 13B | 5EF3A0 | `_png_do_write_transformations` |
| 5F4E00 | 10B | 5EF4E0 | `_png_do_pack` |
| 5F4F10 | 28F | 5EF5F0 | `_png_do_shift` |
| 5F51A0 | 155 | 5EF880 | `_png_do_write_swap_alpha` |
| 5F5300 | 149 | 5EF9E0 | `_png_do_write_invert_alpha` |
| 5F5450 | 75 | 5F2ED0 | `_use_merged_upsample` |
| 5F54D0 | 202 | 5F2F50 | `_jpeg_calc_output_dimensions` |
| 5F56F0 | 95 | 5F3170 | `_prepare_range_limit_table` |
| 5F5790 | 1BE | 5F3210 | `_master_selection` |
| 5F5950 | 158 | 5F33D0 | `_prepare_for_output_pass` |
| 5F5AB0 | 26 | 5F3530 | `_finish_output_pass` |
| 5F5AE0 | 2D | 5F3560 | `_jinit_master_decompress` |
| 5F5B10 | 1E | 5F5B20 | `__adv_halt` |
| 5F5B30 | 51 | 5F5B40 | `__span` |
| 5F5B90 | 2A | 5F5BA0 | `_oggpack_readinit` |
| 5F5BC0 | 1E9 | 5F5BD0 | `_oggpack_look` |
| 5F5DB0 | 26 | 5F5DC0 | `_oggpack_adv` |
| 5F5DE0 | 41 | 5F5DF0 | `__span_one` |
| 5F5E30 | 12 | 5F5E40 | `__halt_one` |
| 5F5E50 | 214 | 5F5E60 | `_oggpack_read` |
| 5F6070 | 94 | 5F6080 | `_VFLOAT_ADD` |
| 5F6110 | E | 605170 | `_ilog` |
| 5F6120 | 4D | 5F6120 | `__float32_unpack` |
| 5F6170 | 172 | 5F6170 | `__make_words` |
| 5F62F0 | 62 | 5F62F0 | `__book_maptype1_quantvals` |
| 5F6360 | 39E | 5F6360 | `__book_unquantize` |
| 5F6700 | 3D | 5F6700 | `_vorbis_staticbook_clear` |
| 5F6740 | 13 | 5F6740 | `_vorbis_staticbook_destroy` |
| 5F6760 | 5E | 5F6760 | `_vorbis_book_clear` |
| 5F67C0 | 5D | 5F6DE0 | `_bitreverse` |
| 5F6820 | 1F | 5F67C0 | `_sort32a` |
| 5F6840 | 3A7 | 5F67E0 | `_vorbis_book_init_decode` |
| 5F6BF0 | 24D | 5F6B90 | `_vorbis_staticbook_unpack` |
| 5F6E40 | FE | 5F6E40 | `_decode_packed_entry_number` |
| 5F6F40 | 15 | 5F6F40 | `_vorbis_book_decode` |
| 5F6F60 | 1BB | 5F6F60 | `_vorbis_book_decodevs_add` |
| 5F7120 | E8 | 5F7120 | `_vorbis_book_decodev_add` |
| 5F7210 | DA | 5F7210 | `_vorbis_book_decodev_set` |
| 5F72F0 | 133 | 5F72F0 | `_vorbis_book_decodevv_add` |
| 5F7430 | 69 | 5F7430 | `__vorbis_window` |
| 5F75A0 | 127 | 5F75A0 | `__vorbis_apply_window` |
| 5F76D0 | 4A3 | 6032E0 | `_huft_build` |
| 5F7B80 | 95 | 603790 | `_inflate_trees_bits` |
| 5F7C20 | 17F | 603830 | `_inflate_trees_dynamic` |
| 5F7DA0 | 1F | 6039B0 | `_inflate_trees_fixed` |
| 5F7DC0 | E4 | 6039D0 | `_inflate_flush` |
| 5F7EB0 | 37 | 603AC0 | `_inflate_codes_new` |
| 5F7EF0 | 668 | 603B00 | `_inflate_codes` |
| 5F8580 | E | 604190 | `_inflate_codes_free` |
| 5F8590 | D1 | 5F7720 | `_rgb_ycc_start` |
| 5F8670 | 112 | 5F7800 | `_rgb_ycc_convert` |
| 5F8790 | A7 | 5F7920 | `_rgb_gray_convert` |
| 5F8840 | 148 | 5F79D0 | `_cmyk_ycck_convert` |
| 5F8990 | 5C | 5F7B20 | `_grayscale_convert` |
| 5F89F0 | 80 | 5F7B80 | `_null_convert` |
| 5F8A70 | 1F3 | 5F7C00 | `_jinit_color_converter` |
| 5F8C90 | 4C | 5F7E20 | `_start_pass_main` |
| 5F8CE0 | A2 | 5F7E70 | `_process_data_simple_main` |
| 5F8D90 | 6C | 5F7F20 | `_jinit_c_main_controller` |
| 5F8E00 | 1C9 | 5F7F90 | `_initial_setup` |
| 5F8FD0 | 3FB | 5F8160 | `_validate_script` |
| 5F93D0 | E7 | 5F8560 | `_select_scan_parameters` |
| 5F94C0 | 1C7 | 5F8650 | `_per_scan_setup` |
| 5F9690 | 1A5 | 5F8820 | `_prepare_for_pass` |
| 5F9840 | 2C | 5F89D0 | `_pass_startup` |
| 5F9870 | 6A | 5F8A00 | `_finish_pass_master` |
| 5F98E0 | 95 | 5F8A70 | `_jinit_c_master_control` |
| 5F9980 | 46 | 5F8B10 | `_start_iMCU_row` |
| 5F99D0 | AC | 5F8B60 | `_start_pass_coef` |
| 5F9A80 | 234 | 5F8C10 | `_compress_data` |
| 5F9CC0 | 212 | 5F8E50 | `_compress_first_pass` |
| 5F9EE0 | 1B5 | 5F9070 | `_compress_output` |
| 5FA0A0 | F6 | 5F9230 | `_jinit_c_coef_controller` |
| 5FA1A0 | 48 | 5F9330 | `_start_pass_prep` |
| 5FA1F0 | 30 | 5F9380 | `_expand_bottom_edge` |
| 5FA220 | 18E | 5F93B0 | `_pre_process_data` |
| 5FA3B0 | 1C6 | 5F9540 | `_pre_process_context` |
| 5FA580 | 11D | 5F9710 | `_create_context_buffer` |
| 5FA6A0 | 9E | 5F9830 | `_jinit_c_prep_controller` |
| 5FA740 | 30E | 5F98D0 | `_start_pass_fdctmgr` |
| 5FAA50 | 403 | 5F9BE0 | `_forward_DCT` |
| 5FAE60 | 775 | 5F9FF0 | `_forward_DCT_float` |
| 5FB5E0 | 8C | 5FA770 | `_jinit_forward_dct` |
| 5FB670 | 4C | 5FA800 | `_expand_right_edge` |
| 5FB6C0 | 89 | 5FA850 | `_sep_downsample` |
| 5FB750 | 129 | 5FA8E0 | `_int_downsample` |
| 5FB880 | 48 | 5FAA10 | `_fullsize_downsample` |
| 5FB8D0 | A4 | 5FAA60 | `_h2v1_downsample` |
| 5FB980 | CD | 5FAB10 | `_h2v2_downsample` |
| 5FBA50 | 27E | 5FABE0 | `_h2v2_smooth_downsample` |
| 5FBCD0 | 18D | 5FAE60 | `_fullsize_smooth_downsample` |
| 5FBE60 | 177 | 5FAFF0 | `_jinit_downsampler` |
| 5FBFE0 | 188 | 5FB170 | `_start_pass_phuff` |
| 5FC170 | 3A | 5FB300 | `_dump_buffer` |
| 5FC1B0 | BD | 5FB340 | `_emit_bits` |
| 5FC270 | 1A | 5FB400 | `_flush_bits` |
| 5FC290 | 29 | 5FB420 | `_emit_symbol` |
| 5FC2C0 | 2E | 5FB450 | `_emit_buffered_bits` |
| 5FC2F0 | 77 | 5FB480 | `_emit_eobrun` |
| 5FC370 | 81 | 5FB500 | `_emit_restart` |
| 5FC400 | 146 | 5FB590 | `_encode_mcu_DC_first` |
| 5FC550 | 1BF | 5FB6E0 | `_encode_mcu_AC_first` |
| 5FC710 | BC | 5FB8A0 | `_encode_mcu_DC_refine` |
| 5FC7D0 | 221 | 5FB960 | `_encode_mcu_AC_refine` |
| 5FCA00 | 3D | 5FBB90 | `_finish_pass_phuff` |
| 5FCA40 | C1 | 5FBBD0 | `_finish_pass_gather_phuff` |
| 5FCB10 | 39 | 5FBCA0 | `_jinit_phuff_encoder` |
| 5FCB50 | 183 | 5FBCE0 | `_start_pass_huff` |
| 5FCCE0 | 204 | 5FBE70 | `_jpeg_make_c_derived_tbl` |
| 5FCEF0 | 24 | 5FC080 | `_dump_buffer` |
| 5FCF20 | AB | 5FC0B0 | `_emit_bits` |
| 5FCFD0 | 21 | 5FC160 | `_flush_bits` |
| 5FD000 | 19F | 5FC190 | `_encode_one_block` |
| 5FD1A0 | 7D | 5FC330 | `_emit_restart` |
| 5FD220 | 163 | 5FC3B0 | `_encode_mcu_huff` |
| 5FD390 | B2 | 5FC520 | `_finish_pass_huff` |
| 5FD450 | E3 | 5FC5E0 | `_htest_one_block` |
| 5FD540 | CF | 5FC6D0 | `_encode_mcu_gather` |
| 5FD610 | 2C2 | 5FC7A0 | `_jpeg_gen_optimal_table` |
| 5FD8E0 | DA | 5FCA70 | `_finish_pass_gather` |
| 5FD9C0 | 4E | 5FCB50 | `_jinit_huff_encoder` |
| 5FDA10 | A | 5F76D0 | `_jpeg_get_small` |
| 5FDA20 | 8 | 5F76E0 | `_jpeg_free_large` |
| 5FDA30 | 12 | 5F76F0 | `_jpeg_open_backing_store` |
| 5FDA50 | 14A | 601190 | `_start_pass_huff_decoder` |
| 5FDBA0 | 2D4 | 6012E0 | `_jpeg_make_d_derived_tbl` |
| 5FDE80 | 12B | 6015C0 | `_jpeg_fill_bit_buffer` |
| 5FDFB0 | D2 | 6016F0 | `_jpeg_huff_decode` |
| 5FE090 | 7E | 6017D0 | `_process_restart` |
| 5FE110 | 40F | 601850 | `_decode_mcu` |
| 5FE520 | 40 | 601C60 | `_jinit_huff_decoder` |
| 5FE560 | E7 | 601CA0 | `_select_ncolors` |
| 5FE650 | 15 | 601D90 | `_output_value` |
| 5FE670 | 13 | 601DB0 | `_largest_input_value` |
| 5FE690 | 16D | 601DD0 | `_create_colormap` |
| 5FE800 | 145 | 601F40 | `_create_colorindex` |
| 5FE950 | 74 | 602090 | `_make_odither_array` |
| 5FE9D0 | 50 | 602110 | `_create_odither_tables` |
| 5FEA20 | AC | 602160 | `_color_quantize` |
| 5FEAD0 | B8 | 602210 | `_color_quantize3` |
| 5FEB90 | 118 | 6022D0 | `_quantize_ord_dither` |
| 5FECB0 | 12D | 6023F0 | `_quantize3_ord_dither` |
| 5FEDE0 | 192 | 602520 | `_quantize_fs_dither` |
| 5FEF80 | 40 | 6026C0 | `_alloc_fs_workspace` |
| 5FEFC0 | E0 | 602700 | `_start_pass_1_quant` |
| 5FF0A0 | 17 | 6027E0 | `_new_color_map_1_quant` |
| 5FF0C0 | 94 | 602800 | `_jinit_1pass_quantizer` |
| 5FF160 | 2FA | 6028A0 | `_start_pass` |
| 5FF480 | 6B | 602BC0 | `_jinit_inverse_dct` |
| 5FF4F0 | 1A | 602C30 | `_start_pass_upsample` |
| 5FF510 | CE | 602C50 | `_sep_upsample` |
| 5FF5E0 | B | 602D20 | `_fullsize_upsample` |
| 5FF5F0 | B | 602D30 | `_noop_upsample` |
| 5FF600 | DD | 602D40 | `_int_upsample` |
| 5FF6E0 | 5A | 602E20 | `_h2v1_upsample` |
| 5FF740 | 70 | 602E80 | `_h2v2_upsample` |
| 5FF7B0 | C2 | 602EF0 | `_h2v1_fancy_upsample` |
| 5FF880 | 13F | 602FC0 | `_h2v2_fancy_upsample` |
| 5FF9C0 | 1DD | 603100 | `_jinit_upsampler` |
| 5FFBA0 | 264 | 5FCBA0 | `_start_pass_phuff_decoder` |
| 5FFE10 | 85 | 5FCE10 | `_process_restart` |
| 5FFEA0 | 242 | 5FCEA0 | `_decode_mcu_DC_first` |
| 6000F0 | 23D | 5FD0F0 | `_decode_mcu_AC_first` |
| 600330 | E5 | 5FD330 | `_decode_mcu_DC_refine` |
| 600420 | 3F2 | 5FD420 | `_decode_mcu_AC_refine` |
| 600820 | 6D | 5FD820 | `_jinit_phuff_decoder` |
| 600890 | C4 | 5FD890 | `_build_ycc_rgb_table` |
| 600960 | 11F | 5FD960 | `_ycc_rgb_convert` |
| 600A80 | 8E | 5FDA80 | `_null_convert` |
| 600B10 | 27 | 5FDB10 | `_grayscale_convert` |
| 600B40 | 58 | 5FDB40 | `_gray_rgb_convert` |
| 600BA0 | 152 | 5FDBA0 | `_ycck_cmyk_convert` |
| 600D00 | 16B | 5FDD00 | `_jinit_color_deconverter` |
| 600E80 | 49 | 5FDE80 | `_start_iMCU_row` |
| 600ED0 | 13 | 5FDED0 | `_start_input_pass` |
| 600EF0 | 49 | 5FDEF0 | `_start_output_pass` |
| 600F40 | 23F | 5FDF40 | `_decompress_onepass` |
| 601180 | 1E5 | 5FE180 | `_consume_data` |
| 601370 | 18F | 5FE370 | `_decompress_data` |
| 601500 | 15E | 5FE500 | `_smoothing_ok` |
| 601660 | 63C | 5FE660 | `_decompress_smooth_data` |
| 601CA0 | 142 | 5FECA0 | `_jinit_d_coef_controller` |
| 601DF0 | 78 | 5FEDF0 | `_prescan_quantize` |
| 601E70 | 2C | 5FEE70 | `_find_biggest_color_pop` |
| 601EA0 | 26 | 5FEEA0 | `_find_biggest_volume` |
| 601ED0 | 3F7 | 5FEED0 | `_update_box` |
| 6022D0 | 14E | 5FF2D0 | `_median_cut` |
| 602420 | 173 | 5FF420 | `_compute_color` |
| 6025A0 | 88 | 5FF5A0 | `_select_colors` |
| 602630 | 1C7 | 5FF630 | `_find_nearby_colors` |
| 602800 | 173 | 5FF800 | `_find_best_colors` |
| 602980 | 13E | 5FF980 | `_fill_inverse_cmap` |
| 602AC0 | C8 | 5FFAC0 | `_pass2_no_dither` |
| 602B90 | 2BE | 5FFB90 | `_pass2_fs_dither` |
| 602E50 | A6 | 5FFE50 | `_init_error_limit` |
| 602F00 | 25 | 5FFF00 | `_finish_pass1` |
| 602F30 | 111 | 5FFF30 | `_start_pass_2_quant` |
| 603050 | F | 600050 | `_new_color_map_2_quant` |
| 603060 | 134 | 600060 | `_jinit_2pass_quantizer` |
| 6031A0 | C4 | 6001A0 | `_build_ycc_rgb_table` |
| 603270 | 15 | 600270 | `_start_pass_merged_upsample` |
| 603290 | C0 | 600290 | `_merged_2v_upsample` |
| 603350 | 38 | 600350 | `_merged_1v_upsample` |
| 603390 | 150 | 600390 | `_h2v1_merged_upsample` |
| 6034E0 | 21A | 6004E0 | `_h2v2_merged_upsample` |
| 603700 | 79 | 600700 | `_jinit_merged_upsampler` |
| 603780 | AA | 600780 | `_alloc_funny_pointers` |
| 603830 | 142 | 600830 | `_make_funny_pointers` |
| 603980 | D7 | 600980 | `_set_wraparound_pointers` |
| 603A60 | A2 | 600A60 | `_set_bottom_pointers` |
| 603B10 | 78 | 600B10 | `_start_pass_main` |
| 603B90 | 6F | 600B90 | `_process_data_simple_main` |
| 603C00 | 13F | 600C00 | `_process_data_context_main` |
| 603D40 | 29 | 600D40 | `_process_data_crank_post` |
| 603D70 | C0 | 600D70 | `_jinit_d_main_controller` |
| 603E30 | FF | 600E30 | `_start_pass_dpost` |
| 603F30 | 79 | 600F30 | `_post_process_1pass` |
| 603FB0 | A1 | 600FB0 | `_post_process_prepass` |
| 604060 | 97 | 601060 | `_post_process_2pass` |
| 604100 | 8B | 601100 | `_jinit_d_post_controller` |
| 604190 | 21 | 6041A0 | `_res0_free_info` |
| 6041C0 | 8F | 6041D0 | `_res0_free_look` |
| 604250 | 12 | 604260 | `_icount` |
| 604270 | 13B | 604280 | `_res0_unpack` |
| 6043B0 | 1E0 | 6043C0 | `_res0_look` |
| 604590 | 1E0 | 6045A0 | `__01inverse` |
| 604770 | 56 | 604780 | `_res0_inverse` |
| 6047D0 | 56 | 6047E0 | `_res1_inverse` |
| 604830 | 188 | 604840 | `_res2_inverse` |
| 6049C0 | 21 | 6049D0 | `_mapping0_free_info` |
| 6049F0 | 91 | 604A00 | `_mapping0_free_look` |
| 604A90 | 149 | 604AA0 | `_mapping0_look` |
| 604BE0 | 18 | 5E9BE0 | `_ilog` |
| 604C00 | 1C8 | 604BF0 | `_mapping0_unpack` |
| 604DD0 | 34B | 604DC0 | `_mapping0_inverse` |
| 605120 | 21 | 605110 | `_floor1_free_info` |
| 605150 | 21 | 605140 | `_floor1_free_look` |
| 605180 | 22B | 605180 | `_floor1_unpack` |
| 6053B0 | 13 | 6053B0 | `_icomp` |
| 6053D0 | 1CA | 6053D0 | `_floor1_look` |
| 6055B0 | 43 | 6055B0 | `_render_point` |
| 605600 | D1 | 605600 | `_render_line` |
| 6056E0 | 2B0 | 6056E0 | `_floor1_inverse1` |
| 605990 | 106 | 605990 | `_floor1_inverse2` |
| 605AA0 | 75 | 605AA0 | `_toBARK` |
| 605B20 | 3E9 | 605B20 | `_vorbis_lsp_to_curve` |
| 605F10 | 1E | 605F10 | `_floor0_free_info` |
| 605F30 | 47 | 605F30 | `_floor0_free_look` |
| 605F80 | CB | 605F80 | `_floor0_unpack` |
| 606050 | 13B | 606050 | `_floor0_look` |
| 606190 | 11E | 606190 | `_floor0_inverse1` |
| 6062B0 | 59 | 6062B0 | `_floor0_inverse2` |
| 606310 | 354 | 608650 | `_inflate_fast` |
| 606670 | 32F | 606310 | `_jpeg_fdct_float` |
| 6069A0 | 312 | 606640 | `_jpeg_fdct_islow` |
| 606CC0 | 6CC | 606960 | `_jpeg_fdct_ifast` |
| 607390 | 319 | 607030 | `_jpeg_idct_4x4` |
| 6076B0 | 470 | 607350 | `_jpeg_idct_2x2` |
| 607B20 | 3B | 6077C0 | `_jpeg_idct_1x1` |
| 607B60 | 3D9 | 607D50 | `_jpeg_idct_ifast` |
| 607F40 | 51C | 608130 | `_jpeg_idct_islow` |
| 608460 | 542 | 607800 | `_jpeg_idct_float` |
| 6089B0 | 81 | 6089B0 | `_mdct_butterfly_8` |
| 608A40 | 110 | 608A40 | `_mdct_butterfly_16` |
| 608B50 | 367 | 608B50 | `_mdct_butterfly_32` |
| 608EC0 | C01 | 608EC0 | `_mdct_butterfly_generic` |
| 609AD0 | AE | 609AD0 | `_mdct_butterflies` |
| 609B80 | 66F | 609B80 | `_mdct_bitreverse` |
| 60A1F0 | C2D | 60A1F0 | `_mdct_backward` |
| 60AE1D | 3E | 60AE1D | `std::_String_base::_Xlen` |
| 60AE5C | 3E | 60AE5C | `std::_String_base::_Xran` |
| 60AE9B | 5 | 60AE9B | `operator new[]` |
| 60AEA0 | 15 | 60AEE4 | `std::_Fac_node::~_Fac_node` |
| 60AEB5 | 1C | 60AEF9 | `__Deletegloballocale` |
| 60AED1 | 2A | 60AF15 | `_tidy_global` |
| 60AEFB | 6 | 60AF3F | `std::locale::_Getgloballocale` |
| 60AF01 | 25 | 60AF45 | `std::locale::_Setgloballocale` |
| 60AF26 | 60 | 60AF6A | `std::locale::_Locimp::_Locimp_dtor` |
| 60AF86 | 43 | 60AFCA | `__Fac_tidy` |
| 60AFC9 | 39 | 60B00D | `std::locale::facet::facet_Register` |
| 60B002 | 23 | 60B046 | `std::_Locinfo::_Locinfo_dtor` |
| 60B025 | 9A | 60B069 | `std::locale::_Init` |
| 60B0BF | 4A | 60B103 | `std::_Locinfo::_Locinfo_ctor` |
| 60B109 | 2F | 60B522 | `std::_Init_locks::_Init_locks` |
| 60B138 | 29 | 60B551 | `std::_Init_locks::~_Init_locks` |
| 60B161 | 21 | 60B57A | `std::_Lockit::_Lockit` |
| 60B182 | 12 | 60B59B | `std::_Lockit::~_Lockit` |
| 60B194 | 81 | 60B6C1 | `__Wcrtomb` |
| 60B215 | 14 | 60B742 | `__Getcvt` |
| 60B229 | 18 | 60AEA0 | `std::_Mutex::_Mutex` |
| 60B241 | 15 | 60AEB8 | `std::_Mutex::~_Mutex` |
| 60B256 | 9 | 60AECD | `std::_Mutex::_Lock` |
| 60B25F | 9 | 60AED6 | `std::_Mutex::_Unlock` |
| 60B268 | 114 | 60B5AD | `__Toupper` |
| 60B37C | 5 | 60AEDF | `std::uncaught_exception` |
| 60B381 | B5 | 60B14D | `std::_Xfsopen` |
| 60B436 | B5 | 60B202 | `std::_Fiopen` |
| 60B4EB | 5B | 60B2B7 | `std::_Fiopen` |
| 60B546 | 22 | 60B47C | `std::ios_base::_Callfns` |
| 60B568 | 46 | 60B49E | `std::ios_base::_Tidy` |
| 60B5AE | 3E | 60B4E4 | `std::ios_base::_Ios_base_dtor` |
| 60B5EC | 10F | 60B312 | `__Tolower` |
| 60B6FB | 5B | 60B421 | `__Getctype` |
| 60B756 | 19 | 60B756 | `std::bad_alloc::bad_alloc` |
| 60B76F | 1F | 60B76F | `std::ctype<char>::ctype<char>` |
| 60B78E | E5 | 60B78E | `std::locale::_Locimp::_Locimp_Addfac` |
| 60B873 | 21 | 60B873 | `std::num_get<char>::num_get<char>` |
| 60B894 | 21 | 60B894 | `std::num_put<char>::num_put<char>` |
| 60B8B5 | 24 | 60B8B5 | `std::istreambuf_iterator<char, std::char_traits<char>>::_Inc` |
| 60B8D9 | 26 | 60B8D9 | `std::istreambuf_iterator<char, std::char_traits<char>>::_Peek` |
| 60B8FF | 42 | 60B8FF | `std::istreambuf_iterator<char, std::char_traits<char>>::equal` |
| 60B941 | 33 | 60B941 | `std::numpunct<char>::numpunct<char>` |
| 60B974 | 13 | 60B974 | `std::istreambuf_iterator<char, std::char_traits<char>>::operator*` |
| 60B987 | 150 | 60B987 | `std::_Getloctxt<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
| 60BAD7 | 85 | 60BAD7 | `std::_Locinfo::_Locinfo_Addcats` |
| 60BB5C | 54 | 60BB5C | `std::num_get<char>::num_get<char>` |
| 60BBB0 | 35 | 60BBB0 | `std::_Locinfo::_Locinfo_ctor` |
| 60BBE5 | 43 | 60BBE5 | `std::num_get<char>::_Getcat` |
| 60BC28 | 99 | 60BC28 | `std::use_facet<std::num_get<char>>` |
| 60BCC1 | 263 | 60BCC1 | `std::locale::_Locimp::_Makeloc` |
| 60BF24 | 2C3 | 60BF24 | `std::num_get<char>::_Getifld` |
| 60C1E7 | 44F | 60C1E7 | `std::num_get<char>::_Getffld` |
| 60C636 | 19A | 60C636 | `std::num_get<char>::do_get` |
| 60C7D0 | CC | 60C7D0 | `std::num_get<char>::do_get` |
| 60C89C | C8 | 60C89C | `std::num_get<char>::do_get` |
| 60C964 | AB | 60C964 | `std::num_get<char>::do_get` |
| 60CA0F | AB | 60CA0F | `std::num_get<char>::do_get` |
| 60CABA | A3 | 60CABA | `std::num_get<char>::do_get` |
| 60CB5D | A3 | 60CB5D | `std::num_get<char>::do_get` |
| 60CC00 | A5 | 60CC00 | `std::num_get<char>::do_get` |
| 60CCA5 | A5 | 60CCA5 | `std::num_get<char>::do_get` |
| 60CD4A | A5 | 60CD4A | `std::num_get<char>::do_get` |
| 60CDEF | B7 | 60CDEF | `std::num_get<char>::do_get` |
| 60CEA6 | 20 | 60CED2 | `_Atexit` |
| 60CEC6 | 25 | 60CEF2 | `_Init_atexit::~_Init_atexit` |
| 60CEEB | B | 60CEA6 | `__Mtxinit` |
| 60CEF6 | B | 60CEB1 | `__Mtxdst` |
| 60CF01 | B | 60CEBC | `__Mtxlock` |
| 60CF0C | B | 60CEC7 | `__Mtxunlock` |
| 60CF17 | 40 | 60CF17 | `__CreateLocForCP` |
| 60CF57 | 92 | 60CF57 | `__GetLocaleForCP` |
| 60CFE9 | 3E | 60CFE9 | `__ReleaseCPLocHash` |
| 60D027 | 13 | 60D027 | `__InitCPLocHash` |
| 60D03A | 171 | 60D03A | `__Mbrtowc` |
| 60D1AB | 9 | 60D1AB | `std::_Timevec::~_Timevec` |
| 60D1B4 | 18 | 60D1B4 | `std::_Locinfo::_Gettnames` |
| 60D1CC | 2C | 60D1CC | `std::_Maklocchr<wchar_t>` |
| 60D1F8 | 9A | 60D1F8 | `std::_Maklocstr<wchar_t>` |
| 60D292 | 32 | 60D292 | `std::ctype<unsigned short>::_Init` |
| 60D2C4 | 7 | 60D2C4 | `std::time_base::~time_base` |
| 60D2CB | 20 | 60D2CB | `std::numpunct<unsigned short>::_Tidy` |
| 60D2EB | 17 | 60D313 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Tidy` |
| 60D302 | 33 | 60D32A | `std::time_put<unsigned short>::_Init` |
| 60D335 | 21 | 60D3A7 | `std::codecvt<wchar_t, char, int>::codecvt<wchar_t, char, int>` |
| 60D356 | F2 | 60D3C8 | `std::codecvt<wchar_t, char, int>::do_out` |
| 60D448 | 94 | 60D4BA | `std::codecvt<wchar_t, char, int>::do_unshift` |
| 60D4DC | 3 | 60D679 | `std::codecvt<unsigned short, char, int>::do_always_noconv` |
| 60D4DF | 4 | 60D5BD | `std::codecvt<wchar_t, char, int>::do_max_length` |
| 60D4E3 | 21 | 60D5C4 | `std::codecvt<unsigned short, char, int>::codecvt<unsigned short, char, int>` |
| 60D504 | 94 | 60D5E5 | `std::codecvt<unsigned short, char, int>::do_in` |
| 60D598 | 6F | 60D54E | `std::codecvt<wchar_t, char, int>::do_length` |
| 60D607 | 1F | 60D67C | `std::ctype<wchar_t>::ctype<wchar_t>` |
| 60D626 | 20 | 60D69B | `std::ctype<wchar_t>::~ctype<wchar_t>` |
| 60D646 | 1E | 60D835 | `std::ctype<unsigned short>::do_is` |
| 60D664 | 1B | 60D853 | `std::ctype<unsigned short>::do_is` |
| 60D67F | 2C | 60D6E7 | `std::ctype<wchar_t>::do_scan_not` |
| 60D6AB | 12 | 60D86E | `std::ctype<unsigned short>::do_tolower` |
| 60D6BD | 12 | 60D8AD | `std::ctype<unsigned short>::do_toupper` |
| 60D6CF | 34 | 60D740 | `std::ctype<wchar_t>::_Dowiden` |
| 60D703 | 5 | 60D774 | `std::ctype<wchar_t>::do_widen` |
| 60D708 | 1C | 60D779 | `std::ctype<wchar_t>::do_widen` |
| 60D724 | 41 | 60D8BF | `std::ctype<unsigned short>::_Do_widen_s` |
| 60D765 | 46 | 60D900 | `std::ctype<unsigned short>::_Donarrow` |
| 60D7AB | 5 | 60D946 | `std::ctype<unsigned short>::do_narrow` |
| 60D7B0 | 21 | 60D94B | `std::ctype<unsigned short>::do_narrow` |
| 60D7D1 | 1C | 60D7DA | `` std::ctype<wchar_t>::`scalar deleting destructor' `` |
| 60D7ED | 1F | 60D7F6 | `std::ctype<unsigned short>::ctype<unsigned short>` |
| 60D80C | 20 | 60D815 | `std::ctype<unsigned short>::~ctype<unsigned short>` |
| 60D82C | 2C | 60D6BB | `std::ctype<wchar_t>::do_scan_is` |
| 60D858 | 2D | 60D880 | `std::ctype<unsigned short>::do_tolower` |
| 60D885 | 2D | 60D713 | `std::ctype<wchar_t>::do_toupper` |
| 60D8B2 | 45 | 60D795 | `std::ctype<wchar_t>::_Do_narrow_s` |
| 60D8F7 | 1C | 60D96C | `` std::ctype<unsigned short>::`scalar deleting destructor' `` |
| 60D913 | 23 | 60D988 | `std::time_put<wchar_t>::time_put<wchar_t>` |
| 60D936 | 1A | 60D9AB | `std::time_put<wchar_t>::~time_put<wchar_t>` |
| 60D950 | 1C | 60D9C5 | `` std::time_put<wchar_t>::`scalar deleting destructor' `` |
| 60D96C | 21 | 60D9E1 | `std::num_get<wchar_t>::num_get<wchar_t>` |
| 60D98D | 28 | 60DA02 | `std::_Maklocbyte<wchar_t>` |
| 60D9B5 | 24 | 60DC71 | `std::basic_streambuf<unsigned short>::sgetc` |
| 60D9D9 | 21 | 60DA2A | `std::num_put<wchar_t>::num_put<wchar_t>` |
| 60D9FA | 5B | 60DA4B | `std::num_put<wchar_t>::_Ffmt` |
| 60DA55 | 21 | 60DB1A | `std::collate<wchar_t>::collate<wchar_t>` |
| 60DA76 | 1F | 60DB3B | `std::collate<wchar_t>::do_compare` |
| 60DA95 | 1D | 60DD0E | `` std::collate<unsigned short>::`scalar deleting destructor' `` |
| 60DAB2 | 21 | 60DB5A | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 60DAD3 | 3B | 60DE69 | `std::_String_const_iterator<unsigned short>::operator++` |
| 60DB0E | 2C | 60DB7B | `std::_String_const_iterator<wchar_t>::operator==` |
| 60DB3A | 21 | 60DBA7 | `std::money_put<wchar_t>::money_put<wchar_t>` |
| 60DB5B | 16 | 60DBC8 | `std::_Mpunct<wchar_t>::~_Mpunct<wchar_t>` |
| 60DB71 | 5 | 60E71E | `std::numpunct<unsigned short>::do_thousands_sep` |
| 60DB76 | 21 | 60DBE7 | `std::num_get<unsigned short>::num_get<unsigned short>` |
| 60DB97 | 1C | 60DC08 | `std::char_traits<unsigned short>::_Copy_s` |
| 60DBB3 | 4C | 60DC24 | `std::_Allocate<unsigned short>` |
| 60DC00 | 21 | 60DC95 | `std::num_put<unsigned short>::num_put<unsigned short>` |
| 60DC21 | 1C | 60DCB6 | `std::char_traits<unsigned short>::_Move_s` |
| 60DC3D | 74 | 60DAA6 | `std::num_put<wchar_t>::_Ifmt` |
| 60DCB1 | 21 | 60DCD2 | `std::collate<unsigned short>::collate<unsigned short>` |
| 60DCD2 | 1B | 60DCF3 | `std::collate<unsigned short>::do_hash` |
| 60DCED | 38 | 60DD2B | `std::_String_const_iterator<unsigned short>::operator*` |
| 60DD25 | 50 | 60DD63 | `std::_String_const_iterator<unsigned short>::_String_const_iterator<unsigned short>` |
| 60DD75 | 41 | 60DDB3 | `std::_LStrcoll<unsigned short>` |
| 60DDB6 | 32 | 60DDF4 | `std::_LStrxfrm<unsigned short>` |
| 60DDE8 | 1F | 60DE26 | `std::collate<unsigned short>::do_compare` |
| 60DE07 | 6 | 618C9C | `std::messages<char>::do_open` |
| 60DE0D | 3 | 60DE45 | `std::messages<unsigned short>::do_close` |
| 60DE10 | 21 | 60DE48 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 60DE31 | 21 | 60DEA4 | `std::money_put<unsigned short>::money_put<unsigned short>` |
| 60DE52 | 35 | 60DEC5 | `std::wstring::_Inside` |
| 60DE87 | 5E | 60DEFA | `std::_String_const_iterator<unsigned short>::operator+=` |
| 60DEE5 | 16 | 60DF58 | `std::_Mpunct<unsigned short>::~_Mpunct<unsigned short>` |
| 60DEFB | C | 60DF6E | `std::_Mpunct<unsigned short>::do_pos_format` |
| 60DF07 | 23 | 60DF7A | `std::time_put<unsigned short>::time_put<unsigned short>` |
| 60DF2A | 1A | 60DF9D | `std::time_put<unsigned short>::~time_put<unsigned short>` |
| 60DF44 | 1C | 60DFB7 | `` std::time_put<unsigned short>::`scalar deleting destructor' `` |
| 60DF60 | 1C | 60DFD3 | `` std::_Mpunct<wchar_t>::`vector deleting destructor' `` |
| 60DF7C | 1C | 60DFEF | `` std::_Mpunct<unsigned short>::`scalar deleting destructor' `` |
| 60DF98 | 31 | 60E00B | `std::basic_streambuf<wchar_t>::sbumpc` |
| 60DFC9 | 3C | 60E03C | `std::basic_streambuf<wchar_t>::sputc` |
| 60E005 | C8 | 60E09B | `std::numpunct<wchar_t>::_Init` |
| 60E0DF | C8 | 60E175 | `std::numpunct<unsigned short>::_Init` |
| 60E1B9 | 28 | 60E24F | `std::wstring::operator[]` |
| 60E1E1 | 23 | 60E078 | `std::ostreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::operator=` |
| 60E204 | 3B | 60E277 | `std::money_put<wchar_t>::_Put` |
| 60E23F | 123 | 60E2B2 | `std::_Mpunct<wchar_t>::_Init` |
| 60E374 | 45 | 60E3E7 | `std::num_put<unsigned short>::_Putc` |
| 60E3B9 | 2A | 60E42C | `std::money_put<unsigned short>::_Rep` |
| 60E3E3 | 4B | 60E456 | `std::wstring::_Chassign` |
| 60E42E | 1D | 60E4A1 | `std::wstring::_Eos` |
| 60E44B | 123 | 60E4BE | `std::_Mpunct<unsigned short>::_Init` |
| 60E580 | 2C | 60E618 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::_Peek` |
| 60E5AC | 25 | 60E5F3 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::_Inc` |
| 60E5D1 | 42 | 60E644 | `std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>::equal` |
| 60E613 | 33 | 60E686 | `std::numpunct<wchar_t>::numpunct<wchar_t>` |
| 60E646 | 16 | 60E6B9 | `std::numpunct<wchar_t>::~numpunct<wchar_t>` |
| 60E65C | 1C | 60E6CF | `` std::numpunct<wchar_t>::`scalar deleting destructor' `` |
| 60E678 | 33 | 60E6EB | `std::numpunct<unsigned short>::numpunct<unsigned short>` |
| 60E6AB | 5 | 60DBDE | `std::_Mpunct<wchar_t>::do_decimal_point` |
| 60E6B0 | 16 | 60E723 | `std::numpunct<unsigned short>::~numpunct<unsigned short>` |
| 60E6C6 | 1C | 60E739 | `` std::numpunct<unsigned short>::`scalar deleting destructor' `` |
| 60E6E2 | 34 | 60E755 | `std::num_put<wchar_t>::_Put` |
| 60E716 | 2A | 60E789 | `std::num_put<wchar_t>::_Rep` |
| 60E740 | 39 | 60E7B3 | `std::_Mpunct<wchar_t>::_Mpunct<wchar_t>` |
| 60E779 | 20 | 60E7EC | `std::wstring::begin` |
| 60E799 | 39 | 60E80C | `std::_Mpunct<unsigned short>::_Mpunct<unsigned short>` |
| 60E7D2 | 14 | 60E845 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::operator*` |
| 60E7E6 | 95 | 60E859 | `std::num_put<wchar_t>::_Putgrouped` |
| 60E87B | 80 | 60E8EE | `std::wstring::erase` |
| 60E8FB | 26 | 60E96E | `std::wstring::end` |
| 60E921 | 4B | 60E994 | `std::wstring::_Tidy` |
| 60E96C | 30 | 60E9DF | `std::_String_iterator<wchar_t>::operator-` |
| 60E99C | 2D | 60EA0F | `std::_String_iterator<unsigned short>::operator+` |
| 60E9C9 | 30 | 60EA3C | `std::_String_iterator<unsigned short>::operator-` |
| 60E9F9 | 60 | 60EA6C | `std::wstring::_Copy` |
| 60EAE0 | 1E | 60EB53 | `std::moneypunct<wchar_t, 0>::moneypunct<wchar_t, 0>` |
| 60EAFE | 22 | 60EB71 | `` std::moneypunct<wchar_t, 0>::`vector deleting destructor' `` |
| 60EB20 | 1E | 60EB93 | `std::moneypunct<wchar_t, 1>::moneypunct<wchar_t, 1>` |
| 60EB3E | 22 | 60EBB1 | `` std::moneypunct<wchar_t, 1>::`vector deleting destructor' `` |
| 60EB60 | 1E | 60EBD3 | `std::moneypunct<unsigned short, 0>::moneypunct<unsigned short, 0>` |
| 60EB7E | 22 | 60EBF1 | `` std::moneypunct<unsigned short, 0>::`vector deleting destructor' `` |
| 60EBA0 | 1E | 60EC13 | `std::moneypunct<unsigned short, 1>::moneypunct<unsigned short, 1>` |
| 60EBBE | 22 | 60EC31 | `` std::moneypunct<unsigned short, 1>::`scalar deleting destructor' `` |
| 60EBE0 | 15 | 60EC53 | `std::wstring::wstring` |
| 60EBF5 | A | 60EC68 | `std::wstring::~wstring` |
| 60EBFF | 17 | 60EDAA | `std::numpunct<unsigned short>::truename` |
| 60EC16 | 61 | 60EC89 | `std::wstring::_Grow` |
| 60EC77 | 17 | 618FED | `std::_Mpunct<char>::negative_sign` |
| 60EC8E | A9 | 60ED01 | `std::wstring::append` |
| 60ED37 | 17 | 60ECEA | `std::_Mpunct<unsigned short>::curr_symbol` |
| 60ED4E | 4E | 60EDC1 | `std::wstring::append` |
| 60ED9C | 9E | 60EE0F | `std::wstring::insert` |
| 60EE3A | 24 | 60EEAD | `std::wstring::resize` |
| 60EE5E | 93 | 60EED1 | `std::wstring::assign` |
| 60EEF1 | 74 | 60EF64 | `std::wstring::assign` |
| 60EF65 | 1D | 60EFD8 | `std::wstring::assign` |
| 60EF82 | 3D | 60EFF5 | `std::wstring::assign` |
| 60EFBF | 9E | 60F032 | `std::wstring::insert` |
| 60F05D | 24 | 60F0D0 | `std::wstring::resize` |
| 60F081 | 161 | 60F0F4 | `std::_Getloctxt<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 60F1E2 | 161 | 60F255 | `std::_Getloctxt<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 60F343 | 147 | 60F3B6 | `std::time_put<wchar_t>::do_put` |
| 60F48A | 147 | 60F4FD | `std::time_put<unsigned short>::do_put` |
| 60F5D1 | 26 | 60F644 | `std::wstring::wstring` |
| 60F5F7 | 26 | 60F66A | `std::wstring::wstring` |
| 60F61D | 22 | 60F690 | `std::wstring::wstring` |
| 60F63F | 26 | 60F6B2 | `std::wstring::wstring` |
| 60F665 | 26 | 60F6D8 | `std::wstring::wstring` |
| 60F68B | 1A | 60F7E0 | `std::_Mpunct<wchar_t>::do_positive_sign` |
| 60F6A5 | AE | 60F718 | `std::collate<wchar_t>::do_transform` |
| 60F753 | 1A | 60F7C6 | `std::messages<wchar_t>::do_get` |
| 60F76D | 1A | 60F6FE | `std::numpunct<wchar_t>::do_falsename` |
| 60F787 | 1A | 60F7FA | `std::_Mpunct<wchar_t>::do_negative_sign` |
| 60F7A1 | 1A | 60F8F6 | `std::_Mpunct<unsigned short>::do_curr_symbol` |
| 60F7BB | 1A | 60F814 | `std::numpunct<unsigned short>::do_truename` |
| 60F7D5 | AE | 60F82E | `std::collate<unsigned short>::do_transform` |
| 60F883 | 1A | 60F8DC | `std::messages<unsigned short>::do_get` |
| 60F89D | 1A | 6191BE | `std::_Mpunct<char>::do_grouping` |
| 60F8B7 | 1A | 60F910 | `std::_Mpunct<unsigned short>::do_negative_sign` |
| 60F8D1 | 3D | 60F92A | `std::_Locinfo::_Getdays` |
| 60F90E | 3D | 60F967 | `std::_Locinfo::_Getmonths` |
| 60F94B | 54 | 60F9A4 | `std::codecvt<wchar_t, char, int>::codecvt<wchar_t, char, int>` |
| 60F99F | 43 | 60F9F8 | `std::codecvt<wchar_t, char, int>::_Getcat` |
| 60F9E2 | 54 | 60FA3B | `std::codecvt<unsigned short, char, int>::codecvt<unsigned short, char, int>` |
| 60FA36 | 43 | 60FA8F | `std::codecvt<unsigned short, char, int>::_Getcat` |
| 60FA79 | 57 | 60FAD2 | `std::ctype<wchar_t>::ctype<wchar_t>` |
| 60FAD0 | 43 | 60FB29 | `std::ctype<wchar_t>::_Getcat` |
| 60FB13 | 57 | 60FB6C | `std::ctype<unsigned short>::ctype<unsigned short>` |
| 60FB6A | 43 | 60FBC3 | `std::ctype<unsigned short>::_Getcat` |
| 60FBAD | 5F | 60FC06 | `std::time_put<wchar_t>::time_put<wchar_t>` |
| 60FC0C | 54 | 60FC65 | `std::num_get<wchar_t>::num_get<wchar_t>` |
| 60FC60 | 54 | 60FCB9 | `std::num_put<wchar_t>::num_put<wchar_t>` |
| 60FCB4 | 91 | 60FD0D | `std::numpunct<wchar_t>::numpunct<wchar_t>` |
| 60FD45 | 54 | 60FD9E | `std::collate<wchar_t>::collate<wchar_t>` |
| 60FD99 | 49 | 60FDF2 | `std::messages<wchar_t>::messages<wchar_t>` |
| 60FDE2 | 54 | 60FE3B | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 60FE36 | 54 | 60FE8F | `std::money_put<wchar_t>::money_put<wchar_t>` |
| 60FE8A | 65 | 60FEE3 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Init` |
| 60FF01 | 54 | 60FF5A | `std::num_get<unsigned short>::num_get<unsigned short>` |
| 60FF55 | 54 | 60FFAE | `std::num_put<unsigned short>::num_put<unsigned short>` |
| 60FFA9 | 91 | 610002 | `std::numpunct<unsigned short>::numpunct<unsigned short>` |
| 61003A | 54 | 610093 | `std::collate<unsigned short>::collate<unsigned short>` |
| 61008E | 49 | 6100E7 | `std::messages<unsigned short>::messages<unsigned short>` |
| 6100D7 | 54 | 610130 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 61012B | 54 | 610184 | `std::money_put<unsigned short>::money_put<unsigned short>` |
| 61017F | 65 | 6101D8 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Init` |
| 6101F6 | 5F | 61024F | `std::time_put<unsigned short>::time_put<unsigned short>` |
| 610255 | 65 | 6102AE | `std::_Mpunct<wchar_t>::_Mpunct<wchar_t>` |
| 6102BA | 65 | 610313 | `std::_Mpunct<unsigned short>::_Mpunct<unsigned short>` |
| 61031F | 99 | 610378 | `std::use_facet<std::ctype<wchar_t>>` |
| 6103B8 | 99 | 610411 | `std::use_facet<std::ctype<unsigned short>>` |
| 610451 | 99 | 6104AA | `std::use_facet<std::codecvt<wchar_t, char, int>>` |
| 6104EA | 99 | 610543 | `std::use_facet<std::codecvt<unsigned short, char, int>>` |
| 610583 | 43 | 6105DC | `std::time_put<wchar_t>::_Getcat` |
| 6105C6 | 43 | 61061F | `std::num_get<wchar_t>::_Getcat` |
| 610609 | 43 | 610662 | `std::num_put<wchar_t>::_Getcat` |
| 61064C | 43 | 6106A5 | `std::numpunct<wchar_t>::_Getcat` |
| 61068F | 43 | 6106E8 | `std::collate<wchar_t>::_Getcat` |
| 6106D2 | 43 | 61072B | `std::messages<wchar_t>::_Getcat` |
| 610715 | 43 | 61076E | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getcat` |
| 610758 | 43 | 6107B1 | `std::money_put<wchar_t>::_Getcat` |
| 61079B | 33 | 6107F4 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 6107CE | 16 | 610895 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::~time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 6107E4 | 1C | 6108AB | `` std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::`scalar deleting destructor' `` |
| 610800 | 195 | 6108C7 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getint` |
| 610995 | D3 | 610D81 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_time` |
| 610A68 | 489 | 610E54 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_date` |
| 610EF1 | 6D | 610A5C | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_year` |
| 610F5E | 3F | 610AC9 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_weekday` |
| 610F9D | 3F | 610B08 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_monthname` |
| 610FDC | 43 | 610B47 | `std::num_get<unsigned short>::_Getcat` |
| 61101F | 43 | 610B8A | `std::num_put<unsigned short>::_Getcat` |
| 611062 | 43 | 610BCD | `std::numpunct<unsigned short>::_Getcat` |
| 6110A5 | 43 | 610C10 | `std::collate<unsigned short>::_Getcat` |
| 6110E8 | 43 | 610C53 | `std::messages<unsigned short>::_Getcat` |
| 61112B | 43 | 610C96 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getcat` |
| 61116E | 43 | 610CD9 | `std::money_put<unsigned short>::_Getcat` |
| 6111B1 | 33 | 610D1C | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 6111E4 | 35 | 610860 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::get_year` |
| 611219 | 16 | 610D4F | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::~time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 61122F | 1C | 610D65 | `` std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::`scalar deleting destructor' `` |
| 61124B | 3F | 6112DD | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_weekday` |
| 61128A | 3F | 61131C | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_monthname` |
| 6112C9 | 43 | 61135B | `std::time_put<unsigned short>::_Getcat` |
| 61130C | 1A | 61139E | `std::moneypunct<wchar_t, 0>::moneypunct<wchar_t, 0>` |
| 611326 | 1A | 6113B8 | `std::moneypunct<wchar_t, 1>::moneypunct<wchar_t, 1>` |
| 611340 | 5F | 6113D2 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 61139F | 1A | 611431 | `std::moneypunct<unsigned short, 0>::moneypunct<unsigned short, 0>` |
| 6113B9 | 1A | 61144B | `std::moneypunct<unsigned short, 1>::moneypunct<unsigned short, 1>` |
| 6113D3 | 5F | 611465 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 611432 | 99 | 6114C4 | `std::use_facet<std::num_get<wchar_t>>` |
| 6114CB | 99 | 61155D | `std::use_facet<std::num_put<wchar_t>>` |
| 611564 | 99 | 6115F6 | `std::use_facet<std::numpunct<wchar_t>>` |
| 6115FD | 99 | 61168F | `std::use_facet<std::collate<wchar_t>>` |
| 611696 | 99 | 611728 | `std::use_facet<std::messages<wchar_t>>` |
| 61172F | 99 | 6117C1 | `std::use_facet<std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>>` |
| 6117C8 | 99 | 61185A | `std::use_facet<std::money_put<wchar_t>>` |
| 611861 | 99 | 6118F3 | `std::use_facet<std::time_put<wchar_t>>` |
| 6118FA | 99 | 61198C | `std::use_facet<std::num_get<unsigned short>>` |
| 611993 | 99 | 611A25 | `std::use_facet<std::num_put<unsigned short>>` |
| 611A2C | 99 | 611ABE | `std::use_facet<std::numpunct<unsigned short>>` |
| 611AC5 | 99 | 611B57 | `std::use_facet<std::collate<unsigned short>>` |
| 611B5E | 99 | 611BF0 | `std::use_facet<std::messages<unsigned short>>` |
| 611BF7 | 99 | 611C89 | `std::use_facet<std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>>` |
| 611C90 | 99 | 611D22 | `std::use_facet<std::money_put<unsigned short>>` |
| 611D29 | 99 | 611DBB | `std::use_facet<std::time_put<unsigned short>>` |
| 611DC2 | 16E | 611E54 | `std::num_put<wchar_t>::do_put` |
| 611F30 | 43 | 611FC2 | `std::moneypunct<wchar_t, 0>::_Getcat` |
| 611F73 | 43 | 612005 | `std::moneypunct<wchar_t, 1>::_Getcat` |
| 611FB6 | 43 | 612048 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getcat` |
| 611FF9 | 16E | 61208B | `std::num_put<unsigned short>::do_put` |
| 612167 | 43 | 6121F9 | `std::moneypunct<unsigned short, 0>::_Getcat` |
| 6121AA | 43 | 61223C | `std::moneypunct<unsigned short, 1>::_Getcat` |
| 6121ED | 43 | 61227F | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getcat` |
| 612230 | 349 | 6122C2 | `std::num_get<wchar_t>::_Getifld` |
| 612579 | 545 | 61260B | `std::num_get<wchar_t>::_Getffld` |
| 612ABE | 472 | 612B50 | `std::num_put<wchar_t>::_Fput` |
| 612F30 | 1EF | 612FC2 | `std::num_put<wchar_t>::_Iput` |
| 61311F | 349 | 6131B1 | `std::num_get<unsigned short>::_Getifld` |
| 613468 | 545 | 6134FA | `std::num_get<unsigned short>::_Getffld` |
| 6139AD | 472 | 613A3F | `std::num_put<unsigned short>::_Fput` |
| 613E1F | 1EF | 613EB1 | `std::num_put<unsigned short>::_Iput` |
| 61400E | 99 | 6140A0 | `std::use_facet<std::moneypunct<wchar_t, 0>>` |
| 6140A7 | 99 | 614139 | `std::use_facet<std::moneypunct<wchar_t, 1>>` |
| 614140 | 99 | 6141D2 | `std::use_facet<std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>>` |
| 6141D9 | 99 | 61426B | `std::use_facet<std::moneypunct<unsigned short, 0>>` |
| 614272 | 99 | 614304 | `std::use_facet<std::moneypunct<unsigned short, 1>>` |
| 61430B | 99 | 61439D | `std::use_facet<std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>>` |
| 6143A4 | 518 | 614436 | `std::locale::_Locimp::_Makewloc` |
| 6148BC | 518 | 61494E | `std::locale::_Locimp::_Makeushloc` |
| 614DD4 | 19A | 614E66 | `std::num_get<wchar_t>::do_get` |
| 614F6E | CC | 615000 | `std::num_get<wchar_t>::do_get` |
| 61503A | C8 | 6150CC | `std::num_get<wchar_t>::do_get` |
| 615102 | AB | 615194 | `std::num_get<wchar_t>::do_get` |
| 6151AD | AB | 61523F | `std::num_get<wchar_t>::do_get` |
| 615258 | A3 | 6152EA | `std::num_get<wchar_t>::do_get` |
| 6152FB | A3 | 61538D | `std::num_get<wchar_t>::do_get` |
| 61539E | A5 | 615430 | `std::num_get<wchar_t>::do_get` |
| 615443 | A5 | 6154D5 | `std::num_get<wchar_t>::do_get` |
| 6154E8 | A5 | 61557A | `std::num_get<wchar_t>::do_get` |
| 61558D | B7 | 61561F | `std::num_get<wchar_t>::do_get` |
| 615644 | 77 | 6156D6 | `std::num_put<wchar_t>::do_put` |
| 6156BB | 77 | 61574D | `std::num_put<wchar_t>::do_put` |
| 615732 | 7A | 6157C4 | `std::num_put<wchar_t>::do_put` |
| 6157AC | 7A | 61583E | `std::num_put<wchar_t>::do_put` |
| 615826 | 165 | 6158B8 | `std::num_put<wchar_t>::do_put` |
| 61598B | 15D | 615A1D | `std::num_put<wchar_t>::do_put` |
| 615AE8 | 66 | 615B7A | `std::num_put<wchar_t>::do_put` |
| 615B4E | 19A | 615BE0 | `std::num_get<unsigned short>::do_get` |
| 615CE8 | CC | 615D7A | `std::num_get<unsigned short>::do_get` |
| 615DB4 | C8 | 615E46 | `std::num_get<unsigned short>::do_get` |
| 615E7C | AB | 615F0E | `std::num_get<unsigned short>::do_get` |
| 615F27 | AB | 615FB9 | `std::num_get<unsigned short>::do_get` |
| 615FD2 | A3 | 616064 | `std::num_get<unsigned short>::do_get` |
| 616075 | A3 | 616107 | `std::num_get<unsigned short>::do_get` |
| 616118 | A5 | 6161AA | `std::num_get<unsigned short>::do_get` |
| 6161BD | A5 | 61624F | `std::num_get<unsigned short>::do_get` |
| 616262 | A5 | 6162F4 | `std::num_get<unsigned short>::do_get` |
| 616307 | B7 | 616399 | `std::num_get<unsigned short>::do_get` |
| 6163BE | 77 | 616450 | `std::num_put<unsigned short>::do_put` |
| 616435 | 77 | 6164C7 | `std::num_put<unsigned short>::do_put` |
| 6164AC | 7A | 61653E | `std::num_put<unsigned short>::do_put` |
| 616526 | 7A | 6165B8 | `std::num_put<unsigned short>::do_put` |
| 6165A0 | 165 | 616632 | `std::num_put<unsigned short>::do_put` |
| 616705 | 15D | 616797 | `std::num_put<unsigned short>::do_put` |
| 616862 | 66 | 6168F4 | `std::num_put<unsigned short>::do_put` |
| 6168C8 | 800 | 61695A | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getmfld` |
| 6170C8 | 59A | 61715A | `std::money_put<wchar_t>::_Putmfld` |
| 617662 | 800 | 6176F4 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getmfld` |
| 617E62 | 59A | 617EF4 | `std::money_put<unsigned short>::_Putmfld` |
| 6183FC | 155 | 61848E | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get` |
| 618551 | 7C | 6185E3 | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get` |
| 6185CD | 12E | 61865F | `std::money_put<wchar_t>::do_put` |
| 6186FB | DB | 61878D | `std::money_put<wchar_t>::do_put` |
| 6187D6 | 155 | 618868 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get` |
| 61892B | 7C | 6189BD | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get` |
| 6189A7 | 12E | 618A39 | `std::money_put<unsigned short>::do_put` |
| 618AD5 | DB | 618B67 | `std::money_put<unsigned short>::do_put` |
| 618BB0 | 28 | 60D2EB | `std::_Mpunct<unsigned short>::_Tidy` |
| 618BD8 | 4A | 60D35D | `std::_Mpunct<unsigned short>::_Makpat` |
| 618C22 | 21 | 618C42 | `std::collate<char>::collate<char>` |
| 618C43 | 1F | 618C63 | `std::collate<char>::do_compare` |
| 618C62 | 1A | 618C82 | `std::collate<char>::do_hash` |
| 618C7C | 21 | 618CA2 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
| 618C9D | 21 | 618CC3 | `std::money_put<char>::money_put<char>` |
| 618CBE | 16 | 618CE4 | `std::_Mpunct<char>::~_Mpunct<char>` |
| 618CD4 | 4 | 618CFA | `std::_Mpunct<char>::do_decimal_point` |
| 618CD8 | 4 | 618CFE | `std::_Mpunct<char>::do_thousands_sep` |
| 618CDC | 4 | 60DBE3 | `std::_Mpunct<wchar_t>::do_frac_digits` |
| 618CE0 | C | 618D02 | `std::_Mpunct<char>::do_neg_format` |
| 618CEC | 23 | 618D0E | `std::time_put<char>::time_put<char>` |
| 618D0F | 1A | 618D31 | `std::time_put<char>::~time_put<char>` |
| 618D29 | 1C | 618D4B | `` std::time_put<char>::`scalar deleting destructor' `` |
| 618D45 | 1C | 618D67 | `` std::_Mpunct<char>::`scalar deleting destructor' `` |
| 618D61 | 3B | 618D83 | `std::money_put<char>::_Put` |
| 618D9C | 2A | 618DBE | `std::money_put<char>::_Rep` |
| 618DC6 | 10A | 618DE8 | `std::_Mpunct<char>::_Init` |
| 618EE2 | 39 | 618F04 | `std::_Mpunct<char>::_Mpunct<char>` |
| 618F1B | 30 | 618F3D | `std::_String_iterator<char>::operator-` |
| 618F4B | 1E | 618F6D | `std::moneypunct<char, 0>::moneypunct<char, 0>` |
| 618F69 | 22 | 618F8B | `` std::moneypunct<char, 0>::`vector deleting destructor' `` |
| 618F8B | 1E | 618FAD | `std::moneypunct<char, 1>::moneypunct<char, 1>` |
| 618FA9 | 22 | 618FCB | `` std::moneypunct<char, 1>::`vector deleting destructor' `` |
| 618FCB | 17 | 60EC72 | `std::_Mpunct<wchar_t>::grouping` |
| 618FE2 | 1A | 619004 | `std::messages<char>::do_get` |
| 618FFC | F5 | 61901E | `std::time_put<char>::do_put` |
| 6190F1 | AB | 619113 | `std::collate<char>::do_transform` |
| 61919C | 1A | 6191D8 | `std::_Mpunct<char>::do_curr_symbol` |
| 6191B6 | 1A | 6191F2 | `std::_Mpunct<char>::do_positive_sign` |
| 6191D0 | 1A | 61920C | `std::_Mpunct<char>::do_negative_sign` |
| 6191EA | 54 | 619226 | `std::collate<char>::collate<char>` |
| 61923E | 49 | 61927A | `std::messages<char>::messages<char>` |
| 619287 | 54 | 6192C3 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
| 6192DB | 54 | 619317 | `std::money_put<char>::money_put<char>` |
| 61932F | 65 | 61936B | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Init` |
| 6193A6 | 5F | 6193E2 | `std::time_put<char>::time_put<char>` |
| 619405 | 65 | 619441 | `std::_Mpunct<char>::_Mpunct<char>` |
| 61946A | 43 | 6194A6 | `std::collate<char>::_Getcat` |
| 6194AD | 43 | 6194E9 | `std::messages<char>::_Getcat` |
| 6194F0 | 43 | 61952C | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getcat` |
| 619533 | 43 | 61956F | `std::money_put<char>::_Getcat` |
| 619576 | 33 | 6195B2 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
| 6195A9 | 4 | 610827 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_date_order` |
| 6195AD | 35 | 61082B | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::get_monthname` |
| 6195E2 | 16 | 6195E5 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::~time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
| 6195F8 | 1C | 6195FB | `` std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::`scalar deleting destructor' `` |
| 619614 | 146 | 619617 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getint` |
| 61975A | B9 | 61975D | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_time` |
| 619813 | 3F5 | 619816 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_date` |
| 619C08 | 6D | 619C0B | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_year` |
| 619C75 | 3F | 619C78 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_weekday` |
| 619CB4 | 3F | 619CB7 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_monthname` |
| 619CF3 | 43 | 619CF6 | `std::time_put<char>::_Getcat` |
| 619D36 | 1A | 619D39 | `std::moneypunct<char, 0>::moneypunct<char, 0>` |
| 619D50 | 1A | 619D53 | `std::moneypunct<char, 1>::moneypunct<char, 1>` |
| 619D6A | 5F | 619D6D | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
| 619DC9 | 99 | 619DCC | `std::use_facet<std::collate<char>>` |
| 619E62 | 99 | 619E65 | `std::use_facet<std::messages<char>>` |
| 619EFB | 99 | 619EFE | `std::use_facet<std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>>` |
| 619F94 | 99 | 619F97 | `std::use_facet<std::money_put<char>>` |
| 61A02D | 99 | 61A030 | `std::use_facet<std::time_put<char>>` |
| 61A0C6 | 43 | 61A0C9 | `std::moneypunct<char, 0>::_Getcat` |
| 61A109 | 43 | 61A10C | `std::moneypunct<char, 1>::_Getcat` |
| 61A14C | 43 | 61A14F | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getcat` |
| 61A18F | 99 | 61A192 | `std::use_facet<std::moneypunct<char, 0>>` |
| 61A228 | 99 | 61A22B | `std::use_facet<std::moneypunct<char, 1>>` |
| 61A2C1 | 99 | 61A2C4 | `std::use_facet<std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>>` |
| 61A35A | 346 | 61A35D | `std::locale::_Locimp::_Makexloc` |
| 61A6A0 | 792 | 61A6A3 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getmfld` |
| 61AE32 | 58F | 61AE35 | `std::money_put<char>::_Putmfld` |
| 61B3C1 | 127 | 61B3C4 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get` |
| 61B4E8 | 7C | 61B4EB | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get` |
| 61B564 | 10B | 61B567 | `std::money_put<char>::do_put` |
| 61B66F | AA | 61B672 | `std::money_put<char>::do_put` |
| 61B719 | 196 | 61B71C | `__Stoulx` |
| 61B8AF | A3 | 61B8B2 | `__Stolx` |
| 61B952 | 20 | 61B955 | `__Stofx` |
| 61B972 | 67 | 61B975 | `__Stodx` |
| 61B9D9 | 5 | 61B9DC | `__Stoldx` |
| 61B9DE | 91 | 61B9E1 | `__Strcoll` |
| 61BA6F | 14 | 61BA72 | `__Getcoll` |
| 61BA83 | 49 | 61BA86 | `__Getdateorder` |
| 61BACC | 2D | 61BACF | `__Getwctype` |
| 61BAF9 | 2B | 61BAFC | `__Getwctypes` |
| 61BB24 | 64 | 61BB27 | `__Towlower` |
| 61BB88 | 63 | 61BB8B | `__Towupper` |
| 61BBEB | AC | 61BBEE | `__Wcscoll` |
| 61BC97 | D7 | 61BC9A | `__Wcsxfrm` |
| 61BD6E | AA | 61BD71 | `__Strxfrm` |
| 61BE18 | 7B | 61BE1B | `_memcpy_s` |
| 61BE93 | 5B | 61BE96 | `_memmove_s` |
| 61BEEE | 11 | 61BEF1 | `std::exception::exception` |
| 61BEFF | 4E | 61BF02 | `std::exception::exception` |
| 61BF4D | 18 | 61BF50 | `std::exception::exception` |
| 61BF65 | 58 | 61BF68 | `std::exception::exception` |
| 61BFBD | 16 | 61BFC0 | `std::exception::~exception` |
| 61BFD3 | D | 61BFD6 | `std::exception::what` |
| 61BFE0 | 19 | 61BFE3 | `std::bad_cast::bad_cast` |
| 61BFF9 | 18 | 61BFFC | `std::bad_cast::bad_cast` |
| 61C011 | B | 61C014 | `std::bad_cast::~bad_cast` |
| 61C01C | 19 | 61C01F | `std::bad_typeid::bad_typeid` |
| 61C035 | 18 | 61C038 | `std::bad_typeid::bad_typeid` |
| 61C04D | 18 | 61C050 | `std::__non_rtti_object::__non_rtti_object` |
| 61C065 | 18 | 61C068 | `std::__non_rtti_object::__non_rtti_object` |
| 61C07D | B | 61C080 | `std::__non_rtti_object::~__non_rtti_object` |
| 61C088 | 1C | 61C08B | `` std::exception::`scalar deleting destructor' `` |
| 61C0A4 | 22 | 61C0A7 | `` std::bad_cast::`scalar deleting destructor' `` |
| 61C0C6 | 22 | 61C0C9 | `` std::__non_rtti_object::`scalar deleting destructor' `` |
| 61C0E8 | E | 61C0EB | `type_info::~type_info` |
| 61C0F6 | 1C | 61C0F9 | `` type_info::`scalar deleting destructor' `` |
| 61C112 | 1B | 61C115 | `type_info::operator==` |
| 61C12D | 69 | 61C130 | `operator new` |
| 61C197 | 5 | 61C19A | `operator delete` |
| 61C19C | 5 | 61C19F | `operator delete[]` |
| 61C1B0 | 365 | 61C1B0 | `_memmove` |
| 61C515 | A | 61C515 | `__initp_misc_invarg` |
| 61C51F | FC | 61C51F | `__invoke_watson` |
| 61C61B | 24 | 61C61B | `__invalid_parameter` |
| 61C63F | 10 | 61C63F | `__invalid_parameter_noinfo` |
| 61C64F | 39 | 61C64F | `__time32` |
| 61C690 | 5 | 61C690 | （strchr.obj 的返回片段，没有自己的名称） |
| 61C6A0 | BE | 61C6A0 | `_strchr` |
| 61C75E | 82 | 61C75E | `_LocaleUpdate::_LocaleUpdate` |
| 61C7E0 | 54 | 61C7E0 | `__isalpha_l` |
| 61C834 | 2B | 61C834 | `_isalpha` |
| 61C85F | 4F | 61C85F | `__isupper_l` |
| 61C8AE | 29 | 61C8AE | `_isupper` |
| 61C8D7 | 4F | 61C8D7 | `__islower_l` |
| 61C926 | 29 | 61C926 | `_islower` |
| 61C94F | 4F | 61C94F | `__isdigit_l` |
| 61C99E | 29 | 61C99E | `_isdigit` |
| 61C9C7 | 54 | 61C9C7 | `__isxdigit_l` |
| 61CA1B | 2B | 61CA1B | `_isxdigit` |
| 61CA46 | 4F | 61CA46 | `__isspace_l` |
| 61CA95 | 29 | 61CA95 | `_isspace` |
| 61CABE | 54 | 61CABE | `__isalnum_l` |
| 61CB12 | 2B | 61CB12 | `_isalnum` |
| 61CB3D | 68 | 61CB3D | `_vscan_fn` |
| 61CBA5 | 1F | 61CBA5 | `_sscanf` |
| 61CBC4 | 35 | 61CBC4 | `___ascii_stricmp` |
| 61CBF9 | D3 | 61CBF9 | `__stricmp_l` |
| 61CCCC | 50 | 61CCCC | `_stricmp` |
| 61CD1C | 11 | 61CD1C | `_atol` |
| 61CD2D | 5 | 61CD2D | `_atoi` |
| 61CD40 | AD | 61CD40 | `_memchr` |
| 61CDED | C4 | 61CDED | `__fsopen` |
| 61CEB1 | 13 | 61CEB1 | `_fopen` |
| 61CEC4 | 72 | 61CEC4 | `__fclose_nolock` |
| 61CF36 | 7C | 61CF36 | `_fclose` |
| 61CFB2 | 206 | 61CFB2 | `__fread_nolock_s` |
| 61D1B8 | 96 | 61D1B8 | `_fread_s` |
| 61D24E | 1B | 61D24E | `_fread` |
| 61D269 | 15F | 61D269 | `__fwrite_nolock` |
| 61D3C8 | 82 | 61D3C8 | `_fwrite` |
| 61D450 | 46 | 61D450 | `_strspn` |
| 61D4A0 | 46 | 61D4A0 | `_strcspn` |
| 61D4F0 | 124 | 61D580 | `_strncpy` |
| 61D614 | 7B | 61D4E6 | `_sprintf` |
| 61D68F | 1C | 61D561 | `_sprintf_s` |
| 61D6AB | 87 | 61D6A4 | `__fseek_nolock` |
| 61D732 | 85 | 61D72B | `_fseek` |
| 61D7B7 | 198 | 61D7B0 | `__ftell_nolock` |
| 61D94F | 6E | 61D948 | `_ftell` |
| 61D9BD | F0 | 61D9B6 | `__strnicmp_l` |
| 61DAAD | 5C | 61DAA6 | `_strnicmp` |
| 61DB09 | 24 | 61DB02 | `__amsg_exit` |
| 61DB2D | 26 | 61DB26 | `___crtCorExitProcess` |
| 61DB53 | 14 | 61DB4C | `___crtExitProcess` |
| 61DB68 | 9 | 61DB61 | `__lockexit` |
| 61DB71 | 9 | 61DB6A | `__unlockexit` |
| 61DB7A | 18 | 61DB73 | `__initterm` |
| 61DB92 | 20 | 61DB8B | `__initterm_e` |
| 61DBB2 | 37 | 61DBAB | `__get_osplatform` |
| 61DBE9 | 3C | 61DBE2 | `__get_winmajor` |
| 61DC25 | 92 | 61DC1E | `__cinit` |
| 61DCB7 | E2 | 61DCB0 | `_doexit` |
| 61DD99 | 11 | 61DD92 | `_exit` |
| 61DDAA | 11 | 61DDA3 | `__exit` |
| 61DDBB | F | 61DDB4 | `__cexit` |
| 61DDCA | F | 61DDC3 | `__c_exit` |
| 61DDD9 | 4C | 61DDD2 | `__init_pointers` |
| 61DE25 | 65 | 61DE1E | `` `eh vector constructor iterator' `` |
| 61DE8A | B9 | 61DE83 | `__onexit_nolock` |
| 61DF43 | 2F | 61DF3C | `___onexitinit` |
| 61DF72 | 3C | 61DF6B | `__onexit` |
| 61DFAE | 12 | 61DFA7 | `_atexit` |
| 61DFC0 | 5E | 61DFB9 | `__ArrayUnwind` |
| 61E01E | 63 | 61E017 | `` `eh vector destructor iterator' `` |
| 61E081 | D | 61E07A | `_srand` |
| 61E08E | 22 | 61E087 | `_rand` |
| 61E0B0 | 3C | 61E0A9 | `__time64` |
| 61E0EC | 2C5 | 61E0E5 | `__localtime64_s` |
| 61E3B1 | 24 | 61E3AA | `__localtime64` |
| 61E3D5 | 118 | 61E3CE | `__toupper_l` |
| 61E4ED | 27 | 61E4E6 | `_toupper` |
| 61E520 | 86 | 61E510 | `_strstr` |
| 61E5A6 | B1 | 61E596 | `__vsnprintf_l` |
| 61E657 | 1B | 61E647 | `__vsnprintf` |
| 61E672 | BE | 61E7B1 | `_strncmp` |
| 61E730 | 117 | 61E86F | `__tolower_l` |
| 61E847 | 27 | 61E986 | `_tolower` |
| 61E86E | 24 | 61E9AD | `_fast_error_exit` |
| 61E892 | 41 | 61E9D1 | `_check_managed_app` |
| 61E8D3 | 1E0 | 61EA12 | `___tmainCRTStartup` |
| 61EAB3 | A | 61EBF2 | `_WinMainCRTStartup` |
| 61EABD | 2A | 61EFE0 | `__purecall` |
| 61EAE7 | 16 | 61EBFC | `FindCompleteObject` |
| 61EAFD | 75 | 61EC12 | `FindSITargetTypeInstance` |
| 61EB72 | 1F | 61EC87 | `PMDtoOffset` |
| 61EB91 | 102 | 61ECA6 | `FindMITargetTypeInstance` |
| 61EC93 | 154 | 61EDA8 | `FindVITargetTypeInstance` |
| 61EDE7 | D5 | 61EEFC | `___RTDynamicCast` |
| 61EEBC | F | 61EFD1 | `@__security_check_cookie@4` |
| 61EECB | FE | 61F55D | `_setvbuf` |
| 61EFC9 | 11E | 61F65B | `__ungetc_nolock` |
| 61F0E7 | 72 | 61F779 | `_ungetc` |
| 61F159 | 26 | 61F7EB | `_localeconv` |
| 61F17F | 49 | 61F811 | `__endthread` |
| 61F1C8 | 40 | 61F85A | `__callthreadstart` |
| 61F209 | 73 | 61F89B | `__threadstart@4` |
| 61F27D | B7 | 61F90F | `__beginthread` |
| 61F334 | 1EE | 61F9C6 | `_asctime_s` |
| 61F522 | 47 | 61FBB4 | `_asctime` |
| 61F569 | 8E | 61FC66 | `_free` |
| 61F5F7 | 6B | 61FBFB | `_fgetpos` |
| 61F662 | 13F | 61F00A | `_fputc` |
| 61F7A1 | 62 | 61FCF4 | `__flush` |
| 61F803 | 42 | 61FD56 | `__fflush_nolock` |
| 61F845 | DA | 61FD98 | `_flsall` |
| 61F91F | 53 | 61FE72 | `_fflush` |
| 61F972 | 9 | 61FEC5 | `__flushall` |
| 61F97B | 42 | 61F149 | `_fsetpos` |
| 61F9BD | 14F | 61E662 | `_fprintf` |
| 61FB0C | BF | 61F18B | `_strtok` |
| 61FBCB | A1 | 61F24A | `__strtime_s` |
| 61FC6C | 18 | 61F2EB | `__strtime` |
| 61FC90 | 11D | 61F440 | `_ceil` |
| 61FCD0 | DD | 61F480 | `__ceil_pentium4` |
| 61FDAD | 137 | 61F303 | `_fgetc` |
| 61FEF0 | 28 | 620060 | `_swap` |
| 61FF20 | 87 | 620090 | `_shortsort` |
| 61FFB0 | 2A7 | 620120 | `_qsort` |
| 620257 | 187 | 61FECE | `_fgets` |
| 6203DE | 2F | 620521 | `_feof` |
| 62040D | 2F | 620550 | `_ferror` |
| 62043C | 13D | 6203C7 | `_vfscanf` |
| 620579 | 1D | 620504 | `_fscanf` |
| 620596 | AD | 620B3C | `__towlower_l` |
| 620643 | 36 | 620843 | `__isleadbyte_l` |
| 620679 | E | 620879 | `_isleadbyte` |
| 620687 | E | 620887 | `_iswspace` |
| 620695 | 188 | 62057F | `__mbstowcs_l_helper` |
| 62081D | 28 | 620707 | `_mbstowcs` |
| 620845 | F6 | 62072F | `__mbstowcs_s_l` |
| 62093B | 1E | 620825 | `_mbstowcs_s` |
| 620959 | 37 | 62095B | `__validdrive` |
| 620990 | 135 | 620992 | `__getdcwd_nolock` |
| 620AC5 | 49 | 620AC7 | `__getcwd` |
| 620B10 | 2D | 620BF0 | `_strrchr` |
| 620B3D | 21B | 620C1D | `_realloc` |
| 620D58 | 79 | 620E38 | `__recalloc` |
| 620DD1 | 2C | 620B10 | `__mkdir` |
| 620E00 | B1 | 620EB4 | `_longjmp` |
| 620EB1 | 11E | 620F65 | `__calloc_impl` |
| 620FCF | 3F | 621083 | `_calloc` |
| 62100E | 4F | 6210C2 | `_V6_HeapAlloc` |
| 62105D | C3 | 621111 | `_malloc` |
| 621120 | 3B | 6211D4 | `__get_errno_from_oserr` |
| 62115B | 13 | 62120F | `__errno` |
| 62116E | 13 | 621222 | `___doserrno` |
| 621181 | 1E | 621235 | `__dosmaperr` |
| 62119F | 23C | 621253 | `__gmtime64_s` |
| 6213DB | 6 | 62148F | `___iob_func` |
| 6213E1 | B1 | 621495 | `___initstdio` |
| 621492 | 20 | 621546 | `___endstdio` |
| 6214B2 | 3C | 621566 | `__lock_file` |
| 6214EE | 2E | 6215A2 | `__lock_file2` |
| 62151C | 36 | 6215D0 | `__unlock_file` |
| 621552 | 2A | 621606 | `__unlock_file2` |
| 62157C | 81 | 621630 | `__getenv_helper_nolock` |
| 6215FD | 83 | 6216B1 | `_getenv` |
| 621680 | 8B | 621740 | `_strlen` |
| 62170B | 4A | 6217CB | `__CxxThrowException@8` |
| 621755 | 30 | 621815 | `_JumpToContinuation` |
| 621785 | 7 | 621845 | `_CallMemberFunction1` |
| 62178C | 52 | 62184C | `_UnwindNestedFrames` |
| 6217DE | 36 | 62189E | `___CxxFrameHandler3` |
| 621814 | 30 | 6218D4 | `CatchGuardHandler` |
| 621844 | D5 | 621904 | `_CallSETranslator` |
| 621919 | 9D | 6219D9 | `TranslatorGuardHandler` |
| 6219B6 | 73 | 621A76 | `_GetRangeOfTrysToCheck` |
| 621A29 | 28 | 621AE9 | `__CreateFrameInfo` |
| 621A51 | 21 | 621B11 | `__IsExceptionObjectToBeDestroyed` |
| 621A72 | 4C | 621B32 | `__FindAndUnlinkFrame` |
| 621ABE | 5E | 621B7E | `_CallCatchBlock2` |
| 621B1C | 33 | 621BDC | `__EH_prolog3` |
| 621B4F | 36 | 621C0F | `__EH_prolog3_catch` |
| 621B85 | 36 | 621C45 | `__EH_prolog3_GS` |
| 621BBB | 14 | 621C7B | `__EH_epilog3` |
| 621BCF | F | 621C8F | `__EH_epilog3_GS` |
| 621BDE | 140 | 62293B | `___freetlocinfo` |
| 621D1E | 86 | 622A7B | `___addlocaleref` |
| 621DA4 | 8C | 622B01 | `___removelocaleref` |
| 621E30 | 24 | 622B8D | `__copytlocinfo_nolock` |
| 621E54 | 3E | 622BB1 | `__updatetlocinfoEx_nolock` |
| 621E92 | 76 | 622BEF | `___updatetlocinfo` |
| 621F08 | 53 | 622C65 | `_sync_legacy_variables_lk` |
| 621F5B | 96 | 622CB8 | `__free_locale` |
| 621FF1 | 3E | 622D4E | `__strcats` |
| 62202F | 129 | 622D8C | `___lc_strtolc` |
| 622158 | 6B | 622EB5 | `___lc_lctostr` |
| 6221C3 | 171 | 622F20 | `__setlocale_get_all` |
| 622334 | 1D4 | 623091 | `__expandlocale` |
| 622508 | 2F6 | 623265 | `__setlocale_set_cat` |
| 6227FE | 1CE | 62355B | `__setlocale_nolock` |
| 6229CC | F3 | 623729 | `__create_locale` |
| 622ABF | 170 | 62381C | `_setlocale` |
| 622C2F | 395 | 6240CA | `___init_ctype` |
| 622FC4 | 29 | 62445F | `____mb_cur_max_func` |
| 622FED | 16 | 624488 | `____mb_cur_max_l_func` |
| 623003 | 26 | 62449E | `____lc_codepage_func` |
| 623029 | 26 | 6244C4 | `____lc_collate_cp_func` |
| 62304F | 26 | 6244EA | `____lc_handle_func` |
| 623075 | 1B | 623CA1 | `__freea` |
| 623090 | 3A2 | 623CBC | `__crtLCMapStringA_stat` |
| 623432 | 43 | 62405E | `___crtLCMapStringA` |
| 623475 | 29 | 6240A1 | `___pctype_func` |
| 62349E | B | 621C9E | `std::bad_exception::~bad_exception` |
| 6234A9 | 22 | 621CA9 | `` std::bad_exception::`scalar deleting destructor' `` |
| 6234CB | 5C | 621CCB | `___TypeMatch` |
| 623527 | 44 | 621D27 | `___FrameUnwindFilter` |
| 62356B | E1 | 621D6B | `___FrameUnwindToState` |
| 62364C | 45 | 621E4C | `ExFilterRethrow` |
| 623691 | 54 | 621E91 | `___DestructExceptionObject` |
| 6236E5 | 25 | 621EE5 | `___AdjustPointer` |
| 62370A | 13 | 621F0A | `__uncaught_exception` |
| 62371D | 79 | 621F1D | `IsInExceptionSpec` |
| 623796 | 31 | 621F96 | `CallUnexpected` |
| 6237DF | 19C | 621FDF | `CallCatchBlock` |
| 62397B | 17F | 62217B | `___BuildCatchObjectHelper` |
| 623AFA | 91 | 6222FA | `___BuildCatchObject` |
| 623B8B | 6C | 62238B | `CatchIt` |
| 623BF7 | F2 | 6223F7 | `FindHandlerForForeignException` |
| 623CE9 | 356 | 6224E9 | `FindHandler` |
| 62403F | 18 | 62283F | `std::bad_exception::bad_exception` |
| 624057 | E4 | 622857 | `___InternalCxxFrameHandler` |
| 62413B | 246 | 62398C | `__wcstombs_l_helper` |
| 624381 | B1 | 623BD2 | `__wcstombs_s_l` |
| 624432 | 1E | 623C83 | `_wcstombs_s` |
| 624450 | C6 | 620895 | `__wfsopen` |
| 624520 | 365 | 624510 | `_memcpy` |
| 624885 | 40 | 624875 | `__malloc_crt` |
| 6248C5 | 48 | 6248B5 | `__calloc_crt` |
| 62490D | 4B | 6248FD | `__realloc_crt` |
| 624958 | 50 | 624948 | `__recalloc_crt` |
| 6249A8 | 15FE | 624998 | `_memcmp` |
| 626030 | 7A | 626020 | `_memset` |
| 6260AA | 294 | 62609A | `strtoxq` |
| 62633E | 29 | 62632E | `__strtoi64` |
| 626367 | 2A | 626357 | `__strtoui64` |
| 626391 | 1 | 626381 | `__fpclear` |
| 626392 | 60 | 626382 | `__cfltcvt_init` |
| 6263F2 | 1E | 6263E2 | `__fpmath` |
| 626410 | F2 | 626400 | `_abort` |
| 626503 | 1E | 6264F3 | `__set_abort_behavior` |
| 626521 | DB | 626511 | `_xtoa_s@20` |
| 6265FC | 28 | 6265EC | `__itoa_s` |
| 626624 | F6 | 626614 | `@x64toa_s@24` |
| 62671A | 1D | 62670A | `__ui64toa_s` |
| 626737 | FE | 626727 | `__Getdays_l` |
| 626835 | 9 | 626825 | `__Getdays` |
| 62683E | FE | 62682E | `__Getmonths_l` |
| 62693C | 9 | 62692C | `__Getmonths` |
| 626945 | 355 | 626935 | `__Gettnames_l` |
| 626C9A | 9 | 626C8A | `__Gettnames` |
| 626CA3 | 20 | 626C93 | `_store_str` |
| 626CC3 | 79 | 626CB3 | `_store_num` |
| 626D3C | 3E6 | 626D2C | `_expandtime` |
| 627122 | 45D | 627112 | `_store_winword` |
| 62757F | 1AF | 62756F | `__Strftime_l` |
| 62772E | 1E | 62771E | `__Strftime` |
| 62774C | 16 | 62773C | `_wcslen` |
| 627762 | 11B | 627752 | `__strtod_l` |
| 62787D | 13 | 62786D | `_strtod` |
| 627890 | 389 | 627880 | `__crtCompareStringA_stat` |
| 627C19 | 40 | 627C09 | `___crtCompareStringA` |
| 627C59 | 224 | 627C49 | `__crtGetStringTypeW_stat` |
| 627E7D | 3E | 627E6D | `___crtGetStringTypeW` |
| 627EBB | 261 | 627EAB | `__crtLCMapStringW_stat` |
| 62811C | 40 | 62810C | `___crtLCMapStringW` |
| 62815C | 1C | 62814C | `wcsncnt` |
| 628178 | 250 | 628168 | `__crtCompareStringW_stat` |
| 6283C8 | 40 | 6283B8 | `___crtCompareStringW` |
| 628408 | 65 | 6283F8 | `_strcpy_s` |
| 62846D | 70 | 62845D | `type_info::_Type_info_dtor` |
| 6284E0 | 88 | 6284D0 | `_strcmp` |
| 628568 | A | 628558 | `__initp_heap_handler` |
| 628572 | 22 | 628562 | `__callnewh` |
| 628594 | 87 | 628584 | `_fastcopy_I` |
| 62861B | E3 | 62860B | `__VEC_memcpy` |
| 6286FE | 14 | 6286EE | `__sse2_mathfcns_init` |
| 628712 | 8 | 628702 | `__crt_debugger_hook` |
| 62871A | 6C | 62870A | `__use_encode_pointer` |
| 628786 | 6E | 628776 | `__encode_pointer` |
| 6287F4 | 9 | 6287E4 | `__encoded_null` |
| 6287FD | 6E | 6287ED | `__decode_pointer` |
| 62886B | 9 | 62885B | `___crtTlsAlloc@4` |
| 628874 | 15 | 628864 | `___fls_getvalue@4` |
| 628889 | 6 | 628879 | `___get_flsindex` |
| 62888F | 32 | 62887F | `___set_flsgetvalue` |
| 6288C1 | 19 | 6288B1 | `___fls_setvalue@8` |
| 6288DA | 3D | 6288CA | `__mtterm` |
| 628917 | BF | 628907 | `__initptd` |
| 6289D6 | 77 | 6289C6 | `__getptd_noexit` |
| 628A4D | 18 | 628A3D | `__getptd` |
| 628A65 | 121 | 628A55 | `__freefls@4` |
| 628B86 | 69 | 628B76 | `__freeptd` |
| 628BEF | 184 | 628BDF | `__mtinit` |
| 628D80 | 68 | 628D70 | `__aulldiv` |
| 628DE8 | 2F | 628DD8 | `CPtoLCID` |
| 628E17 | 55 | 628E07 | `setSBCS` |
| 628E6C | 18A | 628E5C | `setSBUpLow` |
| 628FF6 | A4 | 628FE6 | `___updatetmbcinfo` |
| 62909A | 7A | 62908A | `getSystemCP` |
| 629114 | 1D9 | 629104 | `__setmbcp_nolock` |
| 6292ED | 19A | 6292DD | `__setmbcp` |
| 629487 | 1E | 629477 | `___initmbctable` |
| 6294A5 | B6 | 629495 | `__isctype_l` |
| 62955B | 54 | 62954B | `___check_float_string` |
| 6295AF | 16 | 62959F | `__inc` |
| 6295C5 | 25 | 6295B5 | `__whiteout` |
| 6295EA | C4D | 6295DA | `__input_l` |
| 62A237 | 22B | 62A227 | `strtoxl` |
| 62A462 | 29 | 62A452 | `_strtol` |
| 62A48B | 2A0 | 62A47B | `__openfile` |
| 62A72B | 130 | 62A71B | `__getstream` |
| 62A85C | 45 | 62A84C | `__SEH_prolog4` |
| 62A8A1 | 14 | 62A891 | `__SEH_epilog4` |
| 62A8C0 | 196 | 62A8B0 | `__except_handler4` |
| 62AA58 | 90 | 62AA48 | `__local_unwind4` |
| 62AAE8 | 46 | 62AAD8 | `__unwind_handler4` |
| 62AB2E | 1C | 62AB1E | `__seh_longjmp_unwind4@4` |
| 62AB4A | 17 | 62AB3A | `@_EH4_CallFilterFunc@8` |
| 62AB61 | 19 | 62AB51 | `@_EH4_TransferToHandler@8` |
| 62AB7A | 1A | 62AB6A | `@_EH4_GlobalUnwind@4` |
| 62AB94 | 17 | 62AB84 | `@_EH4_LocalUnwind@16` |
| 62ABAB | 94 | 62AB9B | `__close_nolock` |
| 62AC3F | CD | 62AC2F | `__close` |
| 62AD0C | 2D | 62ACFC | `__fileno` |
| 62AD39 | 2C | 62AD29 | `__freebuf` |
| 62AD65 | 120 | 62AD55 | `__filbuf` |
| 62AE85 | 5C1 | 62AE75 | `__read_nolock` |
| 62B446 | FD | 62B436 | `__read` |
| 62B543 | 160 | 62B533 | `__flsbuf` |
| 62B6A3 | 5C6 | 62B693 | `__write_nolock` |
| 62BC69 | DC | 62BC59 | `__write` |
| 62BD45 | 4A | 63431F | `_write_string` |
| 62BD8F | 974 | 62BD35 | `__output_l` |
| 62C723 | CA | 62C6C9 | `__vsnprintf_helper` |
| 62C7ED | 86 | 62C793 | `__vsprintf_s_l` |
| 62C873 | 72 | 62C819 | `__lseek_nolock` |
| 62C8E5 | DC | 62C88B | `__lseek` |
| 62C9C1 | 240 | 62C967 | `__ioinit` |
| 62CC10 | 61 | 62CBB0 | `___ascii_strnicmp` |
| 62CC71 | 1A0 | 62CC11 | `__NMSG_WRITE` |
| 62CE11 | 39 | 62CDB1 | `__FF_MSGBANNER` |
| 62CE4A | 49 | 62CDEA | `__mtinitlocks` |
| 62CE93 | 55 | 62CE33 | `__mtdeletelocks` |
| 62CEE8 | 15 | 62CE88 | `__unlock` |
| 62CEFD | C3 | 62CE9D | `__mtinitlocknum` |
| 62CFC0 | 31 | 62CF60 | `__lock` |
| 62CFF1 | 24 | 62CF91 | `__RTC_Initialize` |
| 62D015 | 24 | 62CFB5 | `__RTC_Terminate` |
| 62D039 | 1F | 62CFD9 | `__initp_misc_cfltcvt_tab` |
| 62D060 | 29 | 62D000 | `__ValidateImageBase` |
| 62D090 | 42 | 62D030 | `__FindPESection` |
| 62D0E0 | BB | 62D080 | `__IsNonwritableInCurrentImage` |
| 62D19B | 39 | 62D13B | `terminate` |
| 62D1D4 | 13 | 62D174 | `unexpected` |
| 62D1E7 | 37 | 62D187 | `_inconsistency` |
| 62D21E | 11 | 62D1BE | `__initp_eh_hooks` |
| 62D22F | 15E | 62D1CF | `__XcptFilter` |
| 62D38D | 19 | 62D32D | `__initp_misc_winsig` |
| 62D3A6 | 34 | 62D346 | `_siglookup` |
| 62D3DA | D | 62D37A | `___get_sigabrt` |
| 62D3E7 | 1B0 | 62D387 | `_raise` |
| 62D597 | A | 62D537 | `__initp_misc_rand_s` |
| 62D5A1 | 15A | 62D541 | `___getlocaleinfo` |
| 62D6FB | A | 62D69B | `__initp_misc_purevirt` |
| 62D705 | A | 62D6A5 | `__initp_misc_initcrit` |
| 62D70F | 10 | 62D6AF | `___crtInitCritSecNoSpinCount@8` |
| 62D71F | C5 | 62D6BF | `___crtInitCritSecAndSpinCount` |
| 62D7E4 | A3 | 62D784 | `__msize` |
| 62D887 | 349 | 62D827 | `__tzset_nolock` |
| 62DBD0 | 1F5 | 62DB70 | `_cvtdate` |
| 62DDC5 | 1AE | 62DD65 | `__isindst_nolock` |
| 62DF73 | 4F | 62DF13 | `___tzset` |
| 62DFC2 | 41 | 62DF62 | `__isindst` |
| 62E003 | 34 | 62DFA3 | `__get_daylight` |
| 62E037 | 34 | 62DFD7 | `__get_dstbias` |
| 62E06B | 34 | 62E00B | `__get_timezone` |
| 62E09F | 6 | 62E03F | `___daylight` |
| 62E0A5 | 6 | 62E045 | `___dstbias` |
| 62E0AB | 6 | 62E04B | `___timezone` |
| 62E0B1 | 6 | 62E051 | `___tzname` |
| 62E0C0 | AA | 62E060 | `__alldiv` |
| 62E170 | B2 | 62E110 | `__allrem` |
| 62E222 | 48 | 62E1C2 | `___getgmtimebuf` |
| 62E26A | 51 | 62E20A | `x_ismbbtype_l` |
| 62E2BB | 13 | 62E25B | `__ismbblead` |
| 62E2CE | 3D | 62E333 | `__CxxUnhandledExceptionFilter` |
| 62E30B | E | 62E370 | `___CxxSetUnhandledExceptionFilter` |
| 62E319 | 5D | 62E37E | `__wincmdln` |
| 62E376 | DB | 62E3DB | `__setenvp` |
| 62E451 | 198 | 62E4B6 | `_parse_cmdline` |
| 62E5E9 | B9 | 62E64E | `__setargv` |
| 62E6A2 | 135 | 62E707 | `___crtGetEnvironmentStringsA` |
| 62E7D7 | 5B | 62E83C | `___heap_select` |
| 62E832 | 5A | 62E897 | `__heap_init` |
| 62E88C | 94 | 62E8F1 | `___security_init_cookie` |
| 62E920 | 104 | 62E985 | `___report_gsfailure` |
| 62EA24 | 44 | 62EEF2 | `__getbuf` |
| 62EA68 | 48 | 62F25C | `___sbh_heap_init` |
| 62EAB0 | 2B | 62F2A4 | `___sbh_find_block` |
| 62EADB | 314 | 62F2CF | `___sbh_free_block` |
| 62EDEF | B0 | 62F5E3 | `___sbh_alloc_new_region` |
| 62EE9F | 106 | 62F693 | `___sbh_alloc_new_group` |
| 62EFA5 | 2DF | 62F799 | `___sbh_resize_block` |
| 62F284 | 2E3 | 62FA78 | `___sbh_alloc_block` |
| 62F567 | 2DC | 62EF36 | `__ftelli64_nolock` |
| 62F843 | 4A | 62F212 | `__ftelli64` |
| 62F88D | E1 | 62FD5B | `__commit` |
| 62F96E | 99 | 62EA89 | `__fseeki64_nolock` |
| 62FA07 | 4F | 62EB22 | `__fseeki64` |
| 62FA56 | 96 | 62E26E | `__stbuf` |
| 62FAEC | 2F | 62E304 | `__ftbuf` |
| 62FB1B | 27A | 62EB71 | `___libm_error_support` |
| 62FDCB | D1 | 62EE21 | `__ceil_default` |
| 62FE9C | 82 | 62FE3C | `__iswctype_l` |
| 62FF1E | 6E | 62FEBE | `_iswctype` |
| 62FF8C | C6 | 6301B8 | `__getdrive` |
| 630054 | 20 | 630280 | `__global_unwind2` |
| 630074 | 45 | 6302A0 | `__unwind_handler` |
| 6300B9 | 84 | 6302E5 | `__local_unwind2` |
| 63013D | 23 | 630369 | `__abnormal_termination` |
| 630160 | 9 | 63038C | `__NLG_Notify1` |
| 630169 | 1F | 630395 | `__NLG_Notify` |
| 630188 | 3 | 6303B4 | `__NLG_Call` |
| 63018B | 4B | 6303B7 | `__rt_probe_read4@4` |
| 6301E0 | 34 | 630410 | `__allmul` |
| 630214 | 9F | 630444 | `__fcloseall` |
| 6302B3 | EC | 6304E3 | `__mbsnbicoll_l` |
| 63039F | 17 | 6305CF | `__mbsnbicoll` |
| 6303B6 | 95 | 6305E6 | `___wtomb_environ` |
| 63044B | 1A | 63067B | `_strnlen` |
| 630470 | 4C | 6306A0 | `__CallSettingFrame@12` |
| 6304BC | 419 | 6306F9 | `__get_lc_time` |
| 6308D5 | 190 | 630B12 | `___free_lc_time` |
| 630A65 | 73 | 630CA2 | `___init_time` |
| 630AD8 | 40 | 630D15 | `___free_lconv_num` |
| 630B18 | 1C8 | 630D55 | `___init_numeric` |
| 630CE0 | 89 | 630F1D | `___free_lconv_mon` |
| 630D69 | 2C4 | 630FA6 | `___init_monetary` |
| 63102D | 3 | 60D5C1 | `std::codecvt<wchar_t, char, int>::do_encoding` |
| 631030 | 71 | 63126A | `_strcat_s` |
| 6310A1 | B3 | 6312DB | `_strncpy_s` |
| 631154 | 60 | 63138E | `_TranslateName` |
| 6311B4 | 77 | 6313EE | `_ProcessCodePage` |
| 63122B | 1E | 631465 | `_TestDefaultCountry` |
| 631249 | 32 | 631483 | `_LcidFromHexString` |
| 63127B | 1B | 6314B5 | `_GetPrimaryLen` |
| 631296 | 96 | 6314D0 | `_CountryEnumProc@4` |
| 63132C | 72 | 631566 | `_TestDefaultLanguage` |
| 63139E | 1D0 | 6315D8 | `_LangCountryEnumProc@4` |
| 63156E | BF | 6317A8 | `_LanguageEnumProc@4` |
| 63162D | 65 | 631867 | `_GetLcidFromLangCountry` |
| 631692 | 3C | 6318CC | `_GetLcidFromLanguage` |
| 6316CE | 1E3 | 631908 | `___get_qualified_locale` |
| 6318B1 | 1B8 | 631AEB | `__crtGetStringTypeA_stat` |
| 631A69 | 40 | 631CA3 | `___crtGetStringTypeA` |
| 631AB0 | 40 | 631CF0 | `_strpbrk` |
| 631AF0 | 47 | 631D30 | `___ansicp` |
| 631B37 | 1B2 | 631D77 | `___convertcp` |
| 631CF0 | 16 | 631F30 | `__alloca_probe_16` |
| 631D1C | D | 6306EC | `_ValidateExecute` |
| 631D29 | 28C | 62FF2C | `__wopenfile` |
| 631FB5 | 57 | 631F5C | `_fastzero_I` |
| 63200C | 8F | 631FB3 | `__VEC_memzero` |
| 6320A0 | 95 | 632050 | `__aulldvrm` |
| 632135 | 71 | 6320E5 | `__forcdecpt_l` |
| 6321A6 | 80 | 632156 | `__cropzeros_l` |
| 632226 | 16 | 6321D6 | `__positive` |
| 63223C | 40 | 6321EC | `__fassign_l` |
| 63227C | 17 | 63222C | `__fassign` |
| 632293 | 1D | 632243 | `__shift` |
| 6322B0 | E | 632260 | `__forcdecpt` |
| 6322BE | E | 63226E | `__cropzeros` |
| 6322CC | 16D | 63227C | `__cftoe2_l` |
| 632439 | CE | 6323E9 | `__cftoe_l` |
| 632507 | 1E | 6324B7 | `__cftoe` |
| 632525 | 371 | 6324D5 | `__cftoa_l` |
| 632896 | F5 | 632846 | `__cftof2_l` |
| 63298B | B9 | 63293B | `__cftof_l` |
| 632A44 | F8 | 6329F4 | `__cftog_l` |
| 632B3C | 86 | 632AEC | `__cfltcvt_l` |
| 632BC2 | 21 | 632B72 | `__cfltcvt` |
| 632BE3 | 29 | 632B93 | `__setdefaultprecision` |
| 632C0C | 3C | 632BBC | `__ms_p5_test_fdiv` |
| 632C48 | 29 | 632BF8 | `__ms_p5_mp_test_fdiv` |
| 632C80 | A5 | 632C30 | `__fltin2` |
| 632D25 | 50 | 632CD5 | `_has_osfxsr_set` |
| 632D75 | 60 | 632D25 | `__get_sse2_info` |
| 632DD5 | D | 632D85 | `___sse2_available_init` |
| 632DE2 | 113 | 632D92 | `__mbtowc_l` |
| 632EF5 | 17 | 632EA5 | `_mbtowc` |
| 632F0C | 759 | 632EBC | `__tsopen_nolock` |
| 633665 | CC | 633615 | `__sopen_helper` |
| 633731 | 1E | 6336E1 | `__sopen_s` |
| 63374F | 21A | 6336FF | `__mbsicmp_l` |
| 633969 | 13 | 633919 | `__mbsicmp` |
| 63397C | 169 | 63392C | `__mbsnbcmp_l` |
| 633AE5 | 17 | 633A95 | `__mbsnbcmp` |
| 633AFC | 7D | 633AAC | `__set_osfhnd` |
| 633B79 | 81 | 633B29 | `__free_osfhnd` |
| 633BFA | 71 | 633BAA | `__get_osfhandle` |
| 633C6B | A0 | 633C1B | `___lock_fhandle` |
| 633D0B | 22 | 633CBB | `__unlock_fhandle` |
| 633D2D | 19F | 633CDD | `__alloc_osfhnd` |
| 633ECC | 83 | 633E7C | `__lseeki64_nolock` |
| 633F4F | 119 | 633EFF | `__lseeki64` |
| 634068 | 5E | 634018 | `__isatty` |
| 6340C6 | C2 | 634076 | `__putwch_nolock` |
| 634188 | 16 | 634138 | `__get_printf_count_output` |
| 63419E | 15F | 63414E | `__wctomb_s_l` |
| 6342FD | 1B | 6342AD | `_wctomb_s` |
| 634318 | 33 | 6342C8 | `_write_char` |
| 63434B | 24 | 6342FB | `_write_multi_char` |
| 63436F | 98F | 634369 | `__output_s_l` |
| 634D1F | 1BD | 634D19 | `___crtMessageBoxA` |
| 634EDC | 46 | 634ED6 | `__set_error_mode` |
| 634F22 | 9 | 634F1C | `__fptrap` |
| 634F2B | 13B | 634F25 | `__crtGetLocaleInfoW_stat` |
| 635066 | 3B | 635060 | `___crtGetLocaleInfoW` |
| 6350A1 | 13D | 63509B | `__crtGetLocaleInfoA_stat` |
| 6351DE | 3B | 6351D8 | `___crtGetLocaleInfoA` |
| 635220 | 2B | 635B40 | `__alloca_probe` |
| 63524B | 2DA | 635213 | `__raise_exc_ex` |
| 635525 | 21 | 6354ED | `__raise_exc` |
| 635546 | 1E1 | 63550E | `__handle_exc` |
| 635727 | 28 | 6356EF | `__set_errno_from_matherr` |
| 63574F | 2D | 635717 | `__errcode` |
| 63577C | 9E | 635744 | `__umatherr` |
| 63581A | 53 | 6357E2 | `__handle_qnan1` |
| 63586D | BA | 635835 | `__except1` |
| 635927 | 11 | 6358EF | `__frnd` |
| 635938 | 2A | 635900 | `__set_exp` |
| 635962 | 5B | 63592A | `__sptype` |
| 6359BD | AF | 635985 | `__decomp` |
| 635A6C | B | 635A34 | `__statfp` |
| 635A77 | C | 635A3F | `__clrfp` |
| 635A83 | 27 | 635A4B | `__ctrlfp` |
| 635AAA | 56 | 635A72 | `__set_statfp` |
| 635B00 | 72 | 635AC8 | `___set_fpsr_sse2` |
| 635B72 | F8 | 636584 | `__strnicoll_l` |
| 635C6A | 4D | 63667C | `_findenv` |
| 635CB7 | 5D | 6366C9 | `_copy_environ` |
| 635D14 | 24C | 636726 | `___crtsetenv` |
| 635F60 | 75A | 635B6B | `__tsopen_nolock` |
| 6366BA | CC | 6362C5 | `__wsopen_helper` |
| 636786 | 1E | 636391 | `__wsopen_s` |
| 6367A4 | 10F | 6363AF | `__wcsicmp_l` |
| 6368B3 | 91 | 6364BE | `__wcsicmp` |
| 636944 | 35 | 63654F | `_wcsncmp` |
| 636979 | A6 | 636972 | `__atodbl_l` |
| 636A1F | A6 | 636A18 | `__atoflt_l` |
| 636AC5 | BD | 636ABE | `__fptostr` |
| 636B82 | BB | 636B7B | `___dtold` |
| 636C3D | 8E | 636C36 | `__fltout2` |
| 636CD0 | DF | 636CD0 | `__alldvrm` |
| 636DB0 | 1F | 636DB0 | `__aullshr` |
| 636DCF | 6A | 636DCF | `__controlfp_s` |
| 636E39 | 542 | 636E39 | `__ld12tod` |
| 63737B | 542 | 63737B | `__ld12tof` |
| 6378BD | 690 | 6378BD | `___strgtold12_l` |
| 637F7D | 1B4 | 637F7D | `__chsize_nolock` |
| 638131 | BC | 638131 | `__setmode_nolock` |
| 6381ED | 34 | 6381ED | `__get_fmode` |
| 638221 | 1F | 638221 | `___initconout` |
| 638240 | 2D | 638240 | `___termcon` |
| 63826D | 50 | 63826D | `__strdup` |
| 6382BD | BA | 6382BD | `__mbschr_l` |
| 638377 | 13 | 638377 | `__mbschr` |
| 63838A | 8C6 | 63838A | `_$I10_OUTPUT` |
| 638C50 | 8E | 638C50 | `__hw_cw` |
| 638CDE | A0 | 638CDE | `___hw_cw_sse2` |
| 638D7E | 303 | 638D7E | `__control87` |
| 639081 | 1CC | 639081 | `___mtold12` |
| 639250 | 37 | 639250 | `_com_error::~_com_error` |
| 639290 | 32 | 639290 | `_com_raise_error` |
| 6392D0 | 34 | 6392D0 | `_com_error::_com_error` |
| 639310 | 4B | 639310 | `` _com_error::`vector deleting destructor' `` |
| 63935C | 6 | 639362 | `_recv@16` |
| 639362 | 6 | 639368 | `_WSACleanup@0` |
| 639368 | 6 | 63936E | `_select@20` |
| 63936E | 6 | 639374 | `_htons@4` |
| 639374 | 6 | 63937A | `_inet_addr@4` |
| 63937A | 6 | 63938C | `_WSAStartup@8` |
| 639380 | 6 | 639398 | `_connect@12` |
| 639386 | 6 | 639380 | `_closesocket@4` |
| 63938C | 6 | 639386 | `_send@16` |
| 639392 | 6 | 639392 | `___WSAFDIsSet@8` |
| 639398 | 6 | 63939E | `_gethostbyname@4` |
| 63939E | 6 | 6393AA | `_WSAGetLastError@0` |
| 6393A4 | 6 | 63935C | `_ioctlsocket@12` |
| 6393AA | 6 | 6393A4 | `_socket@12` |
| 6393B0 | 6 | 6393B0 | `_RtlUnwind@16` |
| 6393B6 | 123 | 6393B6 | `__chdir` |
| 6394D9 | 2A | 6396EA | `_rmdir` |
| 639503 | 17C | 6394D9 | `_strupr_s_l_stat` |
| 63967F | 33 | 639655 | `__strupr_s_l` |
| 6396B2 | 62 | 639688 | `_strupr` |
| 639714 | A4 | 639714 | `__mbctoupper_l` |
| 6397B8 | E | 6397B8 | `__mbctoupper` |
| 6397D0 | AB | 6397D0 | `__ftol2_sse` |
| 6397D9 | 13 | 6397D9 | `__ftol2_pentium4` |
| 6397EC | 1A | 6397EC | `__ftol2_sse_excpt` |
| 639806 | 75 | 639806 | `__ftol2` |
| 639880 | 21 | 639880 | `__allshr` |
| 6398B0 | 3F | 6398B0 | `_pow` |
| 6398F0 | 54 | 6398F0 | `__CIpow` |
| 63992B | 19 | 63992B | `__CIpow_default` |
| 639B40 | 3F | 639B40 | `_log10` |
| 639B80 | 4F | 639B80 | `__CIlog10` |
| 639BBB | 14 | 639BBB | `__CIlog10_default` |
| 639C98 | FE | 639C98 | `__except_handler3` |
| 639D96 | 1B | 639D96 | `__seh_longjmp_unwind@4` |
| 639DC0 | 121 | 639DC0 | `_floor` |
| 639E00 | E1 | 639E00 | `__floor_pentium4` |
| 639EF0 | A | 639EF0 | `_atan2` |
| 639EFA | A | 639EFA | `__CIatan2` |
| 639F10 | A | 639F10 | `_fmod` |
| 639F1A | 28 | 639F1A | `__CIfmod` |
| 639F50 | 3F | 639F50 | `_cos` |
| 639F90 | 4F | 639F90 | `__CIcos` |
| 639FCB | 14 | 639FCB | `__CIcos_default` |
| 63A080 | 14 | 63A080 | `__CIsqrt` |
| 63A140 | 3F | 63A140 | `_sin` |
| 63A180 | 4F | 63A180 | `__CIsin` |
| 63A1BB | 14 | 63A1BB | `__CIsin_default` |
| 63A26C | 7B | 63A26C | `__setjmp3` |
| 63A2F0 | 19 | 63A2F0 | `__CIpow_pentium4` |
| 63B060 | 67 | 63B060 | `__trandisp1` |
| 63B0C7 | 8C | 63B0C7 | `__trandisp2` |
| 63B230 | 17 | 63B230 | `__startTwoArgErrorHandling` |
| 63B247 | 3C | 63B247 | `__startOneArgErrorHandling` |
| 63B290 | 15 | 63B290 | `__twoToTOS` |
| 63B2A5 | 17 | 63B2A5 | `__load_CW` |
| 63B2BC | 19 | 63B2BC | `__convertTOStoQNaN` |
| 63B2D5 | 43 | 63B2D5 | `__fload_withFB` |
| 63B318 | 16 | 63B318 | `__checkTOS_withFB` |
| 63B32E | D | 63B32E | `__fast_exit` |
| 63B33B | 2A | 63B33B | `__math_exit` |
| 63B365 | B7 | 63B365 | `__check_overflow_exit` |
| 63B379 | A3 | 63B379 | `__check_range_exit` |
| 63B41C | 64 | 63B41C | `__d_inttype` |
| 63B480 | 13E | 63B480 | `__powhlp` |
| 63B5C0 | 18 | 63B5C0 | `__CIlog10_pentium4` |
| 63B850 | 34 | 63B850 | `_CallDestructExceptionObject` |
| 63B890 | B1 | 63B890 | `_ValidateScopeTableHandlers` |
| 63B950 | 3A2 | 63B950 | `__ValidateEH3RN` |
| 63BCF2 | D1 | 63BCF2 | `__floor_default` |
| 63BDD0 | 1C | 63BDD0 | （87triga.obj 的内部片段，没有自己的名称） |
| 63BE80 | 3E | 63BE80 | `__cintrindisp2` |
| 63BEBE | 3D | 63BEBE | `__cintrindisp1` |
| 63BEFB | 196 | 63BEFB | `__ctrandisp2` |
| 63C091 | 33 | 63C091 | `__ctrandisp1` |
| 63C0C4 | 3C | 63C0C4 | `__fload` |
| 63C100 | 117 | 63C100 | `_fdiv_main_routine` |
| 63C217 | 49F | 63C217 | `__adj_fdiv_r` |
| 63C6B6 | 13 | 63C6B6 | `__fdivp_sti_st` |
| 63C6C9 | 13 | 63C6C9 | `__fdivrp_sti_st` |
| 63C6DC | 4C | 63C6DC | `__adj_fdiv_m32` |
| 63C728 | 4C | 63C728 | `__adj_fdiv_m64` |
| 63C774 | 34 | 63C774 | `__adj_fdiv_m16i` |
| 63C7A8 | 34 | 63C7A8 | `__adj_fdiv_m32i` |
| 63C7DC | 4C | 63C7DC | `__adj_fdivr_m32` |
| 63C828 | 4C | 63C828 | `__adj_fdivr_m64` |
| 63C874 | 34 | 63C874 | `__adj_fdivr_m16i` |
| 63C8A8 | 34 | 63C8A8 | `__adj_fdivr_m32i` |
| 63C8DC | 15 | 63C8DC | `__safe_fdiv` |
| 63C8F1 | 15 | 63C8F1 | `__safe_fdivr` |
| 63C906 | 206 | 63C906 | `__fprem_common` |
| 63CB0C | B2 | 63CB0C | `__adj_fprem` |
| 63CBBE | 206 | 63CBBE | `__fprem1_common` |
| 63CDC4 | B5 | 63CDC4 | `__adj_fprem1` |
| 63CE79 | 6 | 63CE79 | `__safe_fprem` |
| 63CE7F | 6 | 63CE7F | `__safe_fprem1` |
| 63CE85 | 3 | 63CE85 | `__adj_fpatan` |
| 63CE88 | 3 | 63CE88 | `__adj_fptan` |
| 63CE90 | 18 | 63CE90 | `__CIcos_pentium4` |
| 63D040 | 18 | 63D040 | `__CIsin_pentium4` |
| 63D208 | FC | 63D208 | `__87except` |
| 63D304 | 94 | 63D304 | `__fpclass` |
| 64FC70 | 10 | 64FC70 | `` `dynamic initializer for 'TimeEarlyDaveEnterEnd'' `` |
| 64FC80 | 10 | 64FC80 | `` `dynamic initializer for 'TimeEarlyDaveLeaveStart'' `` |
| 64FC90 | 10 | 64FC90 | `` `dynamic initializer for 'TimeEarlyDaveLeaveEnd'' `` |
| 64FCA0 | 10 | 64FCA0 | `` `dynamic initializer for 'TimeSeedChoserSlideOnStart'' `` |
| 64FCB0 | 10 | 64FCB0 | `` `dynamic initializer for 'TimeSeedChoserSlideOnEnd'' `` |
| 64FCC0 | 10 | 64FCC0 | `` `dynamic initializer for 'TimeSeedChoserSlideOffStart'' `` |
| 64FCD0 | 10 | 64FCD0 | `` `dynamic initializer for 'TimeSeedChoserSlideOffEnd'' `` |
| 64FCE0 | B | 64FCE0 | `` `dynamic initializer for 'TimeSeedBankOnStart'' `` |
| 64FCF0 | B | 64FCF0 | `` `dynamic initializer for 'TimeSeedBankOnEnd'' `` |
| 64FD00 | B | 64FD00 | `` `dynamic initializer for 'TimePanLeftStart'' `` |
| 64FD10 | 10 | 64FD10 | `` `dynamic initializer for 'TimePanLeftEnd'' `` |
| 64FD20 | B | 64FD20 | `` `dynamic initializer for 'TimeSeedBankRightStart'' `` |
| 64FD30 | B | 64FD30 | `` `dynamic initializer for 'TimeSeedBankRightEnd'' `` |
| 64FD40 | B | 64FD40 | `` `dynamic initializer for 'TimeRollSodStart'' `` |
| 64FD50 | 10 | 64FD50 | `` `dynamic initializer for 'TimeRollSodEnd'' `` |
| 64FD60 | B | 64FD60 | `` `dynamic initializer for 'TimeGraveStoneStart'' `` |
| 64FD70 | 10 | 64FD70 | `` `dynamic initializer for 'TimeGraveStoneEnd'' `` |
| 64FD80 | 47 | 64FD80 | `` `dynamic initializer for 'TimeLawnMowerStart'' `` |
| 64FDD0 | B | 64FDD0 | `` `dynamic initializer for 'TimeReadySetPlantStart'' `` |
| 64FDE0 | 10 | 64FDE0 | `` `dynamic initializer for 'TimeReadySetPlantEnd'' `` |
| 64FDF0 | E | 64FDF0 | `` `dynamic initializer for 'TimeFogRollIn'' `` |
| 64FE00 | 10 | 64FE00 | `` `dynamic initializer for 'TimeCrazyDaveEnterStart'' `` |
| 64FE10 | 10 | 64FE10 | `` `dynamic initializer for 'TimeCrazyDaveEnterEnd'' `` |
| 64FE20 | 10 | 64FE20 | `` `dynamic initializer for 'TimeCrazyDaveLeaveStart'' `` |
| 64FE30 | 10 | 64FE30 | `` `dynamic initializer for 'TimeCrazyDaveLeaveEnd'' `` |
| 64FE40 | B | 64FE40 | `` `dynamic initializer for 'TimeIntroEnd'' `` |
| 64FE50 | 10 | 64FE50 | `` `dynamic initializer for 'LostTimeBrainGraphicStart'' `` |
| 64FE60 | 10 | 64FE60 | `` `dynamic initializer for 'LostTimeBrainGraphicShake'' `` |
| 64FE70 | 10 | 64FE70 | `` `dynamic initializer for 'LostTimeBrainGraphicCancelShake'' `` |
| 64FE80 | 10 | 64FE80 | `` `dynamic initializer for 'LostTimeBrainGraphicEnd'' `` |
| 64FE90 | B | 64FE90 | `` `dynamic initializer for 'LostTimeEnd'' `` |
| 64FEA0 | 10 | 64FEA0 | `` `dynamic initializer for 'TimeIntro_LogoEnd'' `` |
| 64FEB0 | 10 | 64FEB0 | `` `dynamic initializer for 'TimeIntro_PanRightEnd'' `` |
| 64FEC0 | 10 | 64FEC0 | `` `dynamic initializer for 'TimeIntro_FadeOut'' `` |
| 64FED0 | 10 | 64FED0 | `` `dynamic initializer for 'TimeIntro_FadeOutEnd'' `` |
| 64FEE0 | 10 | 64FEE0 | `` `dynamic initializer for 'TimeIntro_End'' `` |
| 64FEF0 | 1F | 64FEF0 | `` `dynamic initializer for 'gTodVertexReservoir'' `` |
| 64FF10 | 24 | 64FF10 | `` `dynamic initializer for 'gFilterMap'' `` |
| 64FF40 | 239 | 64FF40 | `` `dynamic initializer for 'gLawnStringFormats'' `` |
| 650180 | 17 | 650180 | `` `dynamic initializer for 'SAVE_FILE_DATE'' `` |
| 6501A0 | 21 | 6501A0 | `` `dynamic initializer for 'gRenderCommandPool'' `` |
| 6501D0 | 28 | 6501D0 | `` `dynamic initializer for 'gHesitation'' `` |
| 650200 | 53 | 650200 | `` `dynamic initializer for 'gTodDefaultStringFormats'' `` |
| 650260 | 18 | 650260 | `` `dynamic initializer for 'ZOMBIE_MINDCONTROLLED_COLOR'' `` |
| 650280 | 1D | 650280 | `` Sexy::`dynamic initializer for 'DIALOG_YES_STRING'' `` |
| 6502A0 | 1D | 6502A0 | `` Sexy::`dynamic initializer for 'DIALOG_NO_STRING'' `` |
| 6502C0 | 1D | 6502C0 | `` Sexy::`dynamic initializer for 'DIALOG_OK_STRING'' `` |
| 6502E0 | 1D | 6502E0 | `` Sexy::`dynamic initializer for 'DIALOG_CANCEL_STRING'' `` |
| 650300 | 11 | 650300 | `` Sexy::`dynamic initializer for 'gSEHCatcher'' `` |
| 650320 | A | 650320 | `` `dynamic initializer for 'gFPSTimer'' `` |
| 650330 | 11 | 650330 | `` `dynamic initializer for 'public: static Sexy::Color Sexy::Color::Black'' `` |
| 650350 | 17 | 650350 | `` `dynamic initializer for 'public: static Sexy::Color Sexy::Color::White'' `` |
| 650370 | C | 650370 | `` `dynamic initializer for 'public: static std::string Sexy::D3DInterface::mErrorString'' `` |
| 650380 | 16 | 650380 | `` `dynamic initializer for 'public: static Sexy::Image Sexy::GraphicsState::mStaticImage'' `` |
| 6503A0 | 1A | 6503A0 | `` `dynamic initializer for 'gRenderCritSec'' `` |
| 6503C0 | 21 | 6503C0 | `` `dynamic initializer for 'gRenderCommandPool'' `` |
| 6503F0 | C | 6503F0 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mErrorTitle'' `` |
| 650400 | C | 650400 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mErrorText'' `` |
| 650410 | C | 650410 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mUserText'' `` |
| 650420 | C | 650420 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mUploadFileName'' `` |
| 650430 | 16 | 650430 | `` `dynamic initializer for 'public: static Sexy::HTTPTransfer Sexy::SEHCatcher::mSubmitReportTransfer'' `` |
| 650450 | 1D | 650450 | `` `dynamic initializer for 'public: static std::wstring Sexy::SEHCatcher::mCrashMessage'' `` |
| 650470 | C | 650470 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mSubmitHost'' `` |
| 650480 | 1D | 650480 | `` `dynamic initializer for 'public: static std::wstring Sexy::SEHCatcher::mSubmitMessage'' `` |
| 6504A0 | 1D | 6504A0 | `` `dynamic initializer for 'public: static std::wstring Sexy::SEHCatcher::mSubmitErrorMessage'' `` |
| 6504C0 | 3B | 6504C0 | `` `dynamic initializer for 'gPerfInfoSet'' `` |
| 650500 | C | 650500 | `` `dynamic initializer for 'gPerfRecordVector'' `` |
| 650510 | 11 | 650510 | `` `dynamic initializer for 'gSexyAllocMap'' `` |
| 650530 | 1D | 650530 | `` Sexy::`dynamic initializer for 'gAppDataFolder'' `` |
| 650550 | 5 | 650550 | `` Sexy::`dynamic initializer for 'gCommonMTRand'' `` |
| 650560 | 1D | 650560 | `` Sexy::NumberLocale::`dynamic initializer for 'gLocaleString'' `` |
| 650580 | 1B | 650580 | `` Sexy::NumberLocale::`dynamic initializer for 'gLocaleObject'' `` |
| 6505A0 | 13 | 6505A0 | `` Sexy::NumberLocale::`dynamic initializer for 'gLocaleNumPunct'' `` |
| 6505C0 | 3B | 6505C0 | `` `dynamic initializer for 'gStringToIntMap'' `` |
| 650600 | 16 | 650600 | `` Sexy::`dynamic initializer for 'gSexyCache'' `` |
| 650620 | 1D | 650620 | `` `dynamic initializer for 'gJ2KCodecKey'' `` |
| 650640 | C | 650640 | `` ImageLib::`dynamic initializer for 'gColorFileName'' `` |
| 650650 | C | 650650 | `` ImageLib::`dynamic initializer for 'gAlphaFileName'' `` |
| 650660 | 11 | 650660 | `` `dynamic initializer for 'gPakInterfaceStat'' `` |
| 650680 | 461 | 650680 | `` `dynamic initializer for 'gSmallPrimes'' `` |
| 650AE1 | C | 650AE1 | `` std::`dynamic initializer for 'classic_locale'' `` |
| 650AED | 16 | 650AED | `` std::`dynamic initializer for 'initlocks'' `` |
| 650B03 | 16 | 650B03 | `` std::`dynamic initializer for 'initlocks'' `` |
| 650B19 | C | 650B19 | `` `dynamic initializer for 'init_atexit'' `` |
| 650B30 | C | 650B30 | `` `dynamic initializer for 'vtMissing'' `` |
| 650B40 | 14 | 650B40 | `` `dynamic atexit destructor for 'gFilterMap'' `` |
| 650B60 | 8 | 650B60 | `` `Sexy::ResourceId __cdecl GetIdByVariable(void const *)'::`2'::`dynamic atexit destructor for 'aMap'' `` |
| 650B70 | 2E | 650B70 | `` Sexy::`dynamic atexit destructor for 'DIALOG_YES_STRING'' `` |
| 650BA0 | 2E | 650BA0 | `` Sexy::`dynamic atexit destructor for 'DIALOG_NO_STRING'' `` |
| 650BD0 | 2E | 650BD0 | `` Sexy::`dynamic atexit destructor for 'DIALOG_OK_STRING'' `` |
| 650C00 | 2E | 650C00 | `` Sexy::`dynamic atexit destructor for 'DIALOG_CANCEL_STRING'' `` |
| 650C30 | 5 | 650C30 | `` Sexy::`dynamic atexit destructor for 'gSEHCatcher'' `` |
| 650C40 | 8 | 650C40 | `` `int __stdcall ChangeDisplayWindowEnumProc(HWND__ *,long)'::`2'::`dynamic atexit destructor for 'aMap'' `` |
| 650C50 | A | 650C50 | `` `void __cdecl CalculateFPS(void)'::`2'::`dynamic atexit destructor for 'aFont'' `` |
| 650C60 | A | 650C60 | `` `void __cdecl FPSDrawCoords(int,int)'::`2'::`dynamic atexit destructor for 'aFont'' `` |
| 650C70 | A | 650C70 | `` `void __cdecl CalculateDemoTimeLeft(void)'::`2'::`dynamic atexit destructor for 'aFont'' `` |
| 650C80 | 2E | 650C80 | `` `dynamic atexit destructor for 'public: static std::string Sexy::D3DInterface::mErrorString'' `` |
| 650CB0 | A | 650CB0 | `` `dynamic atexit destructor for 'public: static Sexy::Image Sexy::GraphicsState::mStaticImage'' `` |
| 650CC0 | A | 650CC0 | `` `dynamic atexit destructor for 'gRenderCritSec'' `` |
| 650CD0 | 2E | 650CD0 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mErrorTitle'' `` |
| 650D00 | 2E | 650D00 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mErrorText'' `` |
| 650D30 | 2E | 650D30 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mUserText'' `` |
| 650D60 | 2E | 650D60 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mUploadFileName'' `` |
| 650D90 | A | 650D90 | `` `dynamic atexit destructor for 'public: static Sexy::HTTPTransfer Sexy::SEHCatcher::mSubmitReportTransfer'' `` |
| 650DA0 | 2F | 650DA0 | `` `dynamic atexit destructor for 'public: static std::wstring Sexy::SEHCatcher::mCrashMessage'' `` |
| 650DD0 | 2E | 650DD0 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mSubmitHost'' `` |
| 650E00 | 2F | 650E00 | `` `dynamic atexit destructor for 'public: static std::wstring Sexy::SEHCatcher::mSubmitMessage'' `` |
| 650E30 | 2F | 650E30 | `` `dynamic atexit destructor for 'public: static std::wstring Sexy::SEHCatcher::mSubmitErrorMessage'' `` |
| 650E60 | 5 | 650E60 | `` `dynamic atexit destructor for 'gPerfInfoSet'' `` |
| 650E70 | 31 | 650E70 | `` `dynamic atexit destructor for 'gPerfRecordVector'' `` |
| 650EB0 | 24 | 650EB0 | `` `dynamic atexit destructor for 'gSexyAllocMap'' `` |
| 650EE0 | 2E | 650EE0 | `` Sexy::`dynamic atexit destructor for 'gAppDataFolder'' `` |
| 650F10 | 2E | 650F10 | `` Sexy::NumberLocale::`dynamic atexit destructor for 'gLocaleString'' `` |
| 650F40 | A | 650F40 | `` Sexy::NumberLocale::`dynamic atexit destructor for 'gLocaleObject'' `` |
| 650F50 | A | 650F50 | `` `dynamic atexit destructor for 'gStringToIntMap'' `` |
| 650F60 | 5 | 650F60 | `` Sexy::`dynamic atexit destructor for 'gSexyCache'' `` |
| 650F70 | 2E | 650F70 | `` `dynamic atexit destructor for 'gJ2KCodecKey'' `` |
| 650FA0 | 2E | 650FA0 | `` ImageLib::`dynamic atexit destructor for 'gColorFileName'' `` |
| 650FD0 | 2E | 650FD0 | `` ImageLib::`dynamic atexit destructor for 'gAlphaFileName'' `` |
| 651000 | 5 | 651000 | `` `dynamic atexit destructor for 'gPakInterfaceStat'' `` |
| 651010 | 14 | 651010 | `` `dynamic atexit destructor for 'gSmallPrimes'' `` |
| 651024 | A | 651024 | `` std::`dynamic atexit destructor for 'classic_locale'' `` |
| 65102E | A | 65102E | `` std::`dynamic atexit destructor for 'initlocks'' `` |
| 651038 | 14 | 651038 | `` `private: static void __cdecl std::locale::_Locimp::_Locimp_Addfac(locale::_Locimp::_Locimp_Addfac *,locale::_Locimp::facet *,unsigned int)'::`11'::`dynamic atexit destructor for 'nomem'' `` |
| 65104C | A | 65104C | `` std::`dynamic atexit destructor for 'initlocks'' `` |
| 651056 | A | 651056 | `` `dynamic atexit destructor for 'init_atexit'' `` |
| 651060 | 14 | 651060 | `` `void * __cdecl operator new(unsigned int)'::`6'::`dynamic atexit destructor for 'nomem'' `` |
| 651080 | C | 651080 | `` `dynamic atexit destructor for 'vtMissing'' `` |
