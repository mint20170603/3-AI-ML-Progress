# ML3 的函数地址

先在这里把 ML3 的地址换成 1051 的，再到[函数表（1051）](../../docs/address-tables/functions.md)查参数、返回值和说明。这张表按 ML3 的地址排列，共 6,231 个函数；地址和大小都是十六进制。

除了里面引用的地址以外，每个函数的机器码都和 1051 相同，大小也相同；其中 694 个连位置也相同。ML3 也代表 ML2，两者是同一个文件。这里说的 ML3 是第 464 轮的成品，程序文件的 SHA-256 是 `17dd9e2c149daa4056f4f790b6f88b82ebbe81c1bf4047ad3a792ff6e02d27f7`。

地址不是某一行的起点时：

- 找它前面最近的一行，确认距离小于那一行的大小，再把同样的距离加到那一行的 1051 地址上。
- 距离不小于大小的，是函数之间的空隙、函数放在别处的片段，或异常处理的代码，这张表没有列。
- 有 8 个运行库函数里面还有另一个入口，后面的入口另有一行，所以这几行的大小会超过下一行的起点：`_ceil`、`__ftol2_sse`、`__CIpow`、`__CIlog10`、`_floor`、`__CIcos`、`__CIsin`、`__check_overflow_exit`。地址在后面那个入口之后时，两行算出来的结果相同。

## 机器码相同，别的地方不同的函数

下面这些函数的机器码和 1051 相同，不同的是它们用到的表旁边的内容、异常处理的资料，或合并时留下的是哪一份。

| ML3 地址 | 1051 地址 | 函数 | 说明 |
|---|---|---|---|
| 435B20 | 435B60 | `CreditScreen::Draw` | 本体相同；异常处理的状态表有 6 项，不是 14 项，少的属于从不执行的代码 |
| 63431F | 63431F | `_write_string` | 运行库的两个目标文件里有相同的函数，链接器留下另一份 |

## 全部函数

| ML3 地址 | 大小 | 1051 地址 | 函数 |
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
| 4064C0 | 5 | 4064C0 | `AwardScreen::Resize` |
| 4064D0 | 1C1 | 4064D0 | `AwardScreen::DrawBottom` |
| 4066A0 | 222 | 4066A0 | `AwardScreen::DrawAwardSeed` |
| 4068D0 | DC5 | 4068D0 | `AwardScreen::Draw` |
| 4076A0 | 9C | 4076A0 | `AwardScreen::Update` |
| 407740 | 5 | 407740 | `AwardScreen::AddedToManager` |
| 407750 | 5 | 407750 | `AwardScreen::RemovedFromManager` |
| 407760 | 1C | 407760 | `AwardScreen::KeyChar` |
| 407780 | 26A | 407780 | `AwardScreen::StartButtonPressed` |
| 4079F0 | 71 | 4079F0 | `AwardScreen::MouseDown` |
| 407A70 | 62 | 407A70 | `AwardScreen::MouseUp` |
| 407AE0 | 27 | 407AE0 | `FloatRoundToInt` |
| 407B10 | 36 | 407B10 | `Distance2D` |
| 407B50 | B1E | 407B50 | `Board::Board` |
| 408670 | 1E | 408670 | `` Board::`scalar deleting destructor' `` |
| 408690 | 36D | 408690 | `Board::~Board` |
| 408A00 | 62 | 408A00 | `ToolTipWidget::~ToolTipWidget` |
| 408A70 | 81 | 408A70 | `Board::DisposeBoard` |
| 408B00 | 58 | 408B00 | `Board::AreEnemyZombiesOnScreen` |
| 408B60 | 82 | 408B60 | `Board::CountZombiesOnScreen` |
| 408BF0 | 3D | 408BF0 | `Board::CountUntriggerLawnMowers` |
| 408C30 | 16C | 408C30 | `Board::TryToSaveGame` |
| 408DA0 | 33 | 408DA0 | `Board::NeedSaveGame` |
| 408DE0 | 54 | 408DE0 | `Board::LoadGame` |
| 408E40 | 47 | 408E40 | `Board::GetGridItemAt` |
| 408E90 | 3C | 408E90 | `Board::GetRake` |
| 408ED0 | 67 | 408ED0 | `Board::CanAddGraveStoneAt` |
| 408F40 | 34 | 408F40 | `Board::AddALadder` |
| 408F80 | 34 | 408F80 | `Board::AddACrater` |
| 408FC0 | 8A | 408FC0 | `Board::AddGraveStones` |
| 409050 | 30 | 409050 | `Board::GetNumWavesPerFlag` |
| 409080 | 6A | 409080 | `Board::IsFlagWave` |
| 4090F0 | 74 | 4090F0 | `ZombiePickerInitForWave` |
| 409170 | CE | 409170 | `ZombiePickerInit` |
| 409240 | 4C | 409240 | `Board::PutZombieInWave` |
| 409290 | 48 | 409290 | `Board::PutInMissingZombies` |
| 4092E0 | E30 | 4092E0 | `Board::PickZombieWaves` |
| 40A110 | 4E | 40A110 | `Board::GetLevelRandSeed` |
| 40A160 | 3E6 | 40A160 | `Board::LoadBackgroundImages` |
| 40A550 | 548 | 40A550 | `Board::PickBackground` |
| 40AB10 | 98 | 40AB10 | `Board::InitZombieWavesForLevel` |
| 40ABB0 | F7 | 40ABB0 | `Board::InitZombieWaves` |
| 40ACB0 | A1 | 40ACB0 | `Board::FreezeEffectsForCutscene` |
| 40AD60 | 10F | 40AD60 | `Board::InitSurvivalStage` |
| 40AE70 | 85 | 40AE70 | `Board::GetShovelButtonRect` |
| 40AF00 | 8F | 40AF00 | `Board::GetZenButtonRect` |
| 40AF90 | A2C | 40AF90 | `Board::InitLevel` |
| 40B9C0 | 2AA | 40B9C0 | `Board::PlaceRake` |
| 40BC70 | BE | 40BC70 | `Board::InitLawnMowers` |
| 40BD30 | C8 | 40BD30 | `Board::ChooseSeedsOnCurrentLevel` |
| 40BE00 | 10F | 40BE00 | `Board::StartLevel` |
| 40BF10 | 48 | 40BF10 | `Board::GetBottomLawnMower` |
| 40BF60 | 351 | 40BF60 | `Board::UpdateLevelEndSequence` |
| 40C2C0 | 11A | 40C2C0 | `Board::CompleteEndLevelSequenceForSaving` |
| 40C3E0 | 624 | 40C3E0 | `Board::FadeOutLevel` |
| 40CA10 | 38 | 40CA10 | `Board::DisplayAdviceAgain` |
| 40CA50 | 51 | 40CA50 | `Board::ClearAdviceImmediately` |
| 40CAB0 | 57 | 40CAB0 | `Board::ClearAdvice` |
| 40CB10 | 1CD | 40CB10 | `Board::AddCoin` |
| 40CCE0 | 28 | 40CCE0 | `Board::IsPlantInCursor` |
| 40CD10 | 64 | 40CD10 | `Board::GetSeedTypeInCursor` |
| 40CD80 | 76 | 40CD80 | `Board::RefreshSeedPacketFromCursor` |
| 40CE00 | 1A | 40CE00 | `Board::IsPoolSquare` |
| 40CE20 | 35 | 40CE20 | `Board::NewPlant` |
| 40CE60 | 2B6 | 40CE60 | `Board::DoPlantingEffects` |
| 40D120 | 80 | 40D120 | `Board::AddPlant` |
| 40D1A0 | 7C | 40D1A0 | `Board::GetPumpkinAt` |
| 40D220 | 7C | 40D220 | `Board::GetFlowerPotAt` |
| 40D2A0 | FF | 40D2A0 | `Board::GetPlantsOnLawn` |
| 40D3A0 | 42 | 40D3A0 | `Board::CountSunFlowers` |
| 40D3F0 | 35 | 40D3F0 | `Board::CountPlantByType` |
| 40D430 | BD | 40D430 | `Board::CountEmptyPotsOrLilies` |
| 40D4F0 | 60 | 40D4F0 | `Board::IsValidCobCannonSpotHelper` |
| 40D550 | 6C | 40D550 | `Board::IsValidCobCannonSpot` |
| 40D5C0 | 56 | 40D5C0 | `Board::HasValidCobCannonSpot` |
| 40D620 | 36 | 40D620 | `Board::AddProjectile` |
| 40D660 | 82 | 40D660 | `Board::CanZombieSpawnOnLevel` |
| 40D6F0 | 7B | 40D6F0 | `Board::GetIntroducedZombieType` |
| 40D770 | 12A | 40D770 | `Board::PickGraveRisingZombieType` |
| 40D8A0 | 278 | 40D8A0 | `Board::PickZombieType` |
| 40DB20 | 127 | 40DB20 | `Board::RowCanHaveZombieType` |
| 40DC50 | 13D | 40DC50 | `Board::PickRowForNewZombie` |
| 40DD90 | 26 | 40DD90 | `Board::CanAddBobSled` |
| 40DDC0 | D3 | 40DDC0 | `Board::AddZombieInRow` |
| 40DEA0 | 56 | 40DEA0 | `Board::RemoveAllZombies` |
| 40DF00 | 6F | 40DF00 | `Board::RemoveZombiesForRepick` |
| 40DF70 | 41 | 40DF70 | `Board::RemoveCutsceneZombies` |
| 40DFC0 | 54 | 40DFC0 | `Board::IsIceAt` |
| 40E020 | 500 | 40E020 | `Board::CanPlantAt` |
| 40E520 | 238 | 40E520 | `Board::UpdateCursor` |
| 40E760 | FE | 40E780 | `Board::ZombieHitTest` |
| 40E860 | BA | 40E880 | `Board::IsPlantInGoldWateringCanRange` |
| 40E920 | 167 | 40E940 | `Board::HighlightPlantsForMouse` |
| 40EA90 | 447 | 40EAB0 | `Board::UpdateMousePosition` |
| 40EEE0 | D68 | 40EF00 | `Board::UpdateToolTip` |
| 40FC50 | BD | 40FC70 | `Board::MouseDownCobcannonFire` |
| 40FD10 | 123D | 40FD30 | `Board::MouseDownWithPlant` |
| 410F50 | 21 | 410F70 | `Board::ToolHitTest` |
| 410F80 | 74 | 410FA0 | `Board::TutorialArrowShow` |
| 411000 | 3B | 411020 | `Board::TutorialArrowRemove` |
| 411040 | 217 | 411060 | `Board::MouseDownWithTool` |
| 411260 | 1E2 | 411280 | `Board::SpecialPlantHitTest` |
| 411450 | 2B9 | 411470 | `Board::MouseHitTestPlant` |
| 411710 | 4DC | 411730 | `Board::MouseHitTest` |
| 411BF0 | 301 | 411C10 | `Board::PickUpTool` |
| 411F00 | 40E | 411F20 | `Board::MouseDown` |
| 412310 | 157 | 412330 | `Board::ClearCursor` |
| 412470 | AE | 412490 | `Board::CanInteractWithBoardButtons` |
| 412520 | 25F | 412540 | `Board::MouseUp` |
| 412780 | 18 | 40E760 | `Board::MouseMove` |
| 4127A0 | AF | 4127A0 | `Board::Pause` |
| 412850 | 36 | 412850 | `Board::GetGraveStoneCount` |
| 412890 | 5D | 412890 | `Board::PickSpecialGraveStone` |
| 4128F0 | 19E | 4128F0 | `Board::SpawnZombiesFromPool` |
| 412A90 | CA | 412A90 | `Board::SetupBungeeDrop` |
| 412B60 | CD | 412B60 | `Board::BungeeDropZombie` |
| 412C30 | AE | 412C30 | `Board::SpawnZombiesFromSky` |
| 412CE0 | 150 | 412CE0 | `Board::SpawnZombiesFromGraves` |
| 412E30 | AA | 412E30 | `Board::TotalZombiesHealthInWave` |
| 412EE0 | 1EA | 412EE0 | `Board::SpawnZombieWave` |
| 4130D0 | 141 | 4130D0 | `Board::UpdateGameObjects` |
| 413220 | 3C | 413220 | `Board::StopAllZombieSounds` |
| 413260 | B8 | 413260 | `Board::GetSurvivalFlagsCompleted` |
| 413320 | 61 | 413320 | `Board::SurvivalSaveScore` |
| 413390 | 66 | 413390 | `Board::PuzzleSaveStreak` |
| 413400 | 4CC | 413400 | `Board::ZombiesWon` |
| 4138D0 | 48 | 4138D0 | `Board::IsFinalScaryPotterStage` |
| 413920 | B5 | 413920 | `Board::IsFinalSurvivalStage` |
| 4139E0 | 2A | 4139E0 | `Board::IsSurvivalStageWithRepick` |
| 413A10 | 21 | 413A10 | `Board::IsLastStandStageWithRepick` |
| 413A40 | 21 | 413A40 | `Board::HasLevelAwardDropped` |
| 413A70 | 184 | 413A70 | `Board::UpdateSunSpawning` |
| 413C00 | F6 | 413C00 | `Board::NextWaveComing` |
| 413D00 | 3FE | 413D00 | `Board::UpdateZombieSpawning` |
| 414100 | 170 | 414100 | `Board::UpdateIce` |
| 414270 | 266 | 414270 | `Board::UpdateProgressMeter` |
| 4144E0 | 7C5 | 4144E0 | `Board::UpdateTutorial` |
| 414CB0 | C66 | 414CB0 | `Board::SetTutorialState` |
| 415920 | 41C | 415920 | `Board::UpdateGame` |
| 415D40 | 33D | 415D40 | `Board::Update` |
| 416080 | 8D | 416080 | `Board::UpdateLayers` |
| 416110 | 2B | 416110 | `Board::RowCanHaveZombies` |
| 416140 | 142 | 416140 | `Board::DrawIce` |
| 416290 | 3D4 | 416290 | `Board::DrawBackdrop` |
| 416690 | 2A | 416690 | `RenderItemSortFunc` |
| 4166C0 | 1B8 | 4166C0 | `Board::AddBossRenderItem` |
| 416880 | AD6 | 416880 | `Board::DrawGameObjects` |
| 4173C0 | 8B | 4173C0 | `Board::HasProgressMeter` |
| 417450 | B0 | 417450 | `Board::ProgressMeterHasFlags` |
| 417500 | 771 | 417500 | `Board::DrawProgressMeter` |
| 417C80 | 70 | 417C80 | `Board::DrawHouseDoorBottom` |
| 417CF0 | A5 | 417CF0 | `Board::DrawHouseDoorTop` |
| 417DA0 | 523 | 417DA0 | `Board::DrawLevel` |
| 4182D0 | 22D | 4182D0 | `Board::DrawZenWheelBarrowButton` |
| 418500 | 666 | 418500 | `Board::DrawZenButtons` |
| 418B70 | F5 | 418B70 | `Board::DrawShovel` |
| 418C70 | E57 | 418C70 | `Board::DrawDebugText` |
| 419AE0 | 3C2 | 419AE0 | `Board::DrawDebugObjectRects` |
| 419EB0 | AE | 419EB0 | `Board::DrawFadeOut` |
| 419F60 | 13C | 419F60 | `Board::DrawTopRightUI` |
| 41A0A0 | 1FB | 41A0A0 | `Board::DrawUIBottom` |
| 41A2A0 | 18C | 41A2A0 | `Board::DrawUICoinBank` |
| 41A430 | 19D | 41A430 | `Board::ClearFogAroundPlant` |
| 41A5D0 | 15D | 41A5D0 | `Board::UpdateFog` |
| 41A730 | 2D0 | 41A730 | `Board::DrawFog` |
| 41AA00 | 3E | 41AA00 | `Board::IsScaryPotterDaveTalking` |
| 41AA40 | 2A2 | 41AA40 | `Board::DrawUITop` |
| 41ACF0 | 161 | 41ACF0 | `Board::Draw` |
| 41AE60 | 9F | 41AE60 | `Board::SetMustacheMode` |
| 41AF00 | 5E | 41AF00 | `Board::SetFutureMode` |
| 41AF60 | 6E | 41AF60 | `Board::SetPinataMode` |
| 41AFD0 | F5 | 41AFD0 | `Board::SetDanceMode` |
| 41B0D0 | F5 | 41B0D0 | `Board::SetSuperMowerMode` |
| 41B1D0 | 64D | 41B1D0 | `Board::DoTypingCheck` |
| 41B820 | 129 | 41B820 | `Board::KeyDown` |
| 41B950 | C | 41B950 | `Board::KeyChar` |
| 41B960 | 3 | 42FB50 | `ChallengeScreen::KeyChar` |
| 41B970 | 1F | 41B960 | `Board::AddSunMoney` |
| 41B990 | 6F | 41B980 | `Board::CountSunBeingCollected` |
| 41BA00 | 6F | 41B9F0 | `Board::CountCoinsBeingCollected` |
| 41BA70 | 45 | 41BA60 | `Board::TakeSunMoney` |
| 41BAC0 | 15 | 41BAB0 | `Board::CanTakeSunMoney` |
| 41BAE0 | 37E | 41BAD0 | `Board::ProcessDeleteQueue` |
| 41BE60 | 82 | 41BE50 | `Board::HasConveyorBeltSeedBank` |
| 41BEF0 | 124 | 41BEE0 | `Board::GetNumSeedsInBank` |
| 41C020 | 25 | 41C010 | `Board::StageIsNight` |
| 41C050 | 70 | 41C040 | `Board::StageHasGraveStones` |
| 41C0C0 | 16 | 41C0D0 | `Board::StageHasPool` |
| 41C0E0 | 16 | 41C0B0 | `Board::StageHasRoof` |
| 41C100 | 72 | 41C0F0 | `Board::StageHasZombieWalkInFromRight` |
| 41C180 | 41 | 41C170 | `Board::StageHasFog` |
| 41C1D0 | 46 | 41C1C0 | `Board::LeftFogColumn` |
| 41C220 | 79 | 41C210 | `Board::GetSeedPacketPositionX` |
| 41C2A0 | 35 | 41C290 | `Board::GetSeedBankExtraWidth` |
| 41C2E0 | 45 | 41C2D0 | `Board::PlantingPixelToGridX` |
| 41C330 | 191 | 41C320 | `Board::PlantingPixelToGridY` |
| 41C4D0 | 66 | 41C4C0 | `Board::PixelToGridX` |
| 41C540 | 1F | 41C530 | `Board::PixelToGridXKeepOnBoard` |
| 41C560 | F8 | 41C550 | `Board::PixelToGridY` |
| 41C660 | 2C | 41C650 | `Board::PixelToGridYKeepOnBoard` |
| 41C690 | 3F | 41C680 | `Board::GridToPixelX` |
| 41C6D0 | 79 | 41C6C0 | `Board::GetPosYBasedOnRow` |
| 41C750 | AF | 41C740 | `Board::GridToPixelY` |
| 41C800 | 2F | 41C7F0 | `Board::ZombieTryToGet` |
| 41C830 | 2F | 41C820 | `GetRectOverlap` |
| 41C860 | 93 | 41C850 | `GetCircleRectOverlap` |
| 41C900 | 5A | 41C8F0 | `Board::IterateZombies` |
| 41C960 | 5A | 41C950 | `Board::IteratePlants` |
| 41C9C0 | 57 | 41C9B0 | `Board::IterateProjectiles` |
| 41CA20 | 57 | 41CA10 | `Board::IterateCoins` |
| 41CA80 | 54 | 41CA70 | `Board::IterateLawnMowers` |
| 41CAE0 | 57 | 41CAD0 | `Board::IterateGridItems` |
| 41CB40 | 52 | 41CB30 | `Board::IterateParticles` |
| 41CBA0 | 5A | 41CB90 | `Board::IterateReanimations` |
| 41CC00 | 65 | 41CBF0 | `Board::KillAllPlantsInRadius` |
| 41CC70 | 105 | 41CC60 | `Board::SeedNotRecommendedForLevel` |
| 41CD80 | 35 | 41CD70 | `Board::CountCoinByType` |
| 41CDC0 | 509 | 41CDB0 | `Board::DropLootPiece` |
| 41D2D0 | 53 | 41D2C0 | `Board::CanDropLoot` |
| 41D330 | 69 | 41D320 | `Board::BungeeIsTargetingCell` |
| 41D3A0 | 3C | 41D390 | `Board::GetBossZombie` |
| 41D3E0 | 79 | 41D3D0 | `Board::FindUmbrellaPlant` |
| 41D460 | 1D3 | 41D450 | `Board::DoFwoosh` |
| 41D640 | 100 | 41D630 | `Board::UpdateFwoosh` |
| 41D740 | 91 | 41D730 | `Board::UpdateGridItems` |
| 41D7E0 | C5 | 41D7D0 | `Board::PlantingRequirementsMet` |
| 41D8B0 | 16C | 41D8A0 | `Board::KillAllZombiesInRadius` |
| 41DA20 | 35 | 41DA10 | `Board::GetNumWavesPerSurvivalStage` |
| 41DA60 | 40 | 41DA50 | `Board::RemoveParticleByType` |
| 41DAA0 | 49 | 41DA90 | `Board::PlantUsesAcceleratedPricing` |
| 41DAF0 | 58 | 41DAE0 | `Board::GetCurrentPlantCost` |
| 41DB50 | FD | 41DB40 | `Board::CanUseGameObject` |
| 41DC50 | 2A | 41DC40 | `Sexy::TRect<int>::Contains` |
| 41DC80 | FB | 41DC70 | `std::string::append` |
| 41DD80 | 2E | 41DD70 | `DataArray<Zombie>::~DataArray<Zombie>` |
| 41DDB0 | 74 | 41DDA0 | `DataArray<Zombie>::DataArrayAlloc` |
| 41DE30 | 28 | 41DE20 | `DataArray<Zombie>::DataArrayTryToGet` |
| 41DE60 | 2C | 41DE50 | `DataArray<Plant>::~DataArray<Plant>` |
| 41DE90 | 76 | 41DE80 | `DataArray<Plant>::DataArrayAlloc` |
| 41DF10 | 28 | 41DF00 | `DataArray<Plant>::DataArrayTryToGet` |
| 41DF40 | 2E | 41DF30 | `DataArray<Projectile>::~DataArray<Projectile>` |
| 41DF70 | A2 | 41DF60 | `DataArray<Projectile>::DataArrayAlloc` |
| 41E020 | 2E | 41E010 | `DataArray<Coin>::~DataArray<Coin>` |
| 41E050 | A2 | 41E040 | `DataArray<Coin>::DataArrayAlloc` |
| 41E100 | 2C | 41E0F0 | `DataArray<LawnMower>::~DataArray<LawnMower>` |
| 41E130 | 61 | 41E120 | `DataArray<LawnMower>::DataArrayAlloc` |
| 41E1A0 | 2C | 41E190 | `DataArray<GridItem>::~DataArray<GridItem>` |
| 41E1D0 | 74 | 41E1C0 | `DataArray<GridItem>::DataArrayAlloc` |
| 41E250 | 42 | 41E240 | `DataArray<Reanimation>::IterateNext` |
| 41E2A0 | A5 | 41E290 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |
| 41E350 | 93 | 41E340 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |
| 41E3F0 | ED | 41E3E0 | `std::string::append` |
| 41E4E0 | B7 | 41E4D0 | `DataArray<Zombie>::DataArrayFreeAll` |
| 41E5A0 | 70 | 41E590 | `DataArray<Plant>::DataArrayFreeAll` |
| 41E610 | AB | 41E600 | `DataArray<Projectile>::DataArrayFreeAll` |
| 41E6C0 | AB | 41E6B0 | `DataArray<Coin>::DataArrayFreeAll` |
| 41E770 | 65 | 41E760 | `DataArray<LawnMower>::DataArrayFreeAll` |
| 41E7E0 | 140 | 41E840 | `std::_Sort<RenderItem*, int, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41E920 | 2B6 | 41E980 | `std::_Unguarded_partition<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EBE0 | 8E | 41EC40 | `std::_Insertion_sort<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EC70 | AF | 41ECD0 | `std::_Median<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41ED20 | 65 | 41ED80 | `std::_Make_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41ED90 | 8C | 41EDF0 | `std::_Sort_heap<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EE20 | 8E | 41EE80 | `std::_Med3<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EEB0 | A9 | 41EF10 | `std::_Adjust_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EF60 | 81 | 41EFC0 | `std::_Push_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |
| 41EFF0 | 109 | 41F050 | `std::_Rotate<RenderItem*, int, RenderItem>` |
| 41F100 | 25 | 41F160 | `std::string::string` |
| 41F130 | 1D | 41F190 | `sin` |
| 41F150 | 165 | 41F1B0 | `Challenge::Challenge` |
| 41F2C0 | 5C | 41F320 | `Challenge::LoadBeghouledBoardState` |
| 41F320 | 35C | 41F380 | `Challenge::InitLevel` |
| 41F680 | A65 | 41F6E0 | `Challenge::StartLevel` |
| 4200F0 | 36 | 420150 | `Challenge::BeghouledTwistValidMove` |
| 420130 | 8A | 420190 | `Challenge::BeghouledTwistMoveCausesMatch` |
| 4201C0 | 5E | 420220 | `Challenge::BeghouledTwistSquareFromMouse` |
| 420220 | 3E1 | 420280 | `Challenge::BeghouledTwistMouseDown` |
| 420610 | 6A | 420670 | `Challenge::BeghouledStartFalling` |
| 420680 | 75 | 4206E0 | `Challenge::BeghouledIsValidMove` |
| 420700 | 2EA | 420760 | `Challenge::BeghouledDragUpdate` |
| 4209F0 | 107 | 420A50 | `Challenge::BeghouledRemoveHorizontalMatch` |
| 420B00 | F8 | 420B60 | `Challenge::BeghouledRemoveVerticalMatch` |
| 420C00 | EF | 420C60 | `Challenge::BeghouledFallIntoSquare` |
| 420CF0 | 52 | 420D50 | `Challenge::BeghouledMakePlantsFall` |
| 420D50 | 5D | 420DB0 | `Challenge::BeghouledUpdateCraters` |
| 420DB0 | DC | 420E10 | `Challenge::BeghouledClearCrater` |
| 420E90 | 53C | 420EF0 | `Challenge::BeghouledScore` |
| 4213D0 | 83 | 421430 | `Challenge::BeghouledRemoveMatches` |
| 421460 | 60 | 4214C0 | `Challenge::BeghouledHorizontalMatchLength` |
| 4214C0 | 6B | 421520 | `Challenge::BeghouledVerticalMatchLength` |
| 421530 | 4A | 421590 | `Challenge::BeghouledBoardHasMatch` |
| 421580 | DD | 4215E0 | `Challenge::BeghouledPickSeed` |
| 421680 | 64 | 4216E0 | `Challenge::BeghouledFillHoles` |
| 4216F0 | BA | 421750 | `Challenge::BeghouledCreatePlants` |
| 4217B0 | 75 | 421810 | `Challenge::BeghouledPopulateBoard` |
| 421830 | 81 | 421890 | `Challenge::BeghouledCheckForPossibleMoves` |
| 4218C0 | 8D | 421920 | `Challenge::MouseMove` |
| 421950 | 159 | 4219B0 | `Challenge::UpdateToolTip` |
| 421AB0 | 2F2 | 421B10 | `Challenge::MouseDownWhackAZombie` |
| 421DB0 | F8 | 421E10 | `Challenge::AdvanceCrazyDaveDialog` |
| 421EB0 | 29F | 421F10 | `Challenge::MouseDown` |
| 422150 | 29 | 4221B0 | `Challenge::ShotMachineGetHandleRect` |
| 422180 | AA | 4221E0 | `Challenge::MouseUp` |
| 422230 | 5F | 422290 | `Challenge::ClearCursor` |
| 422290 | 186 | 4222F0 | `Challenge::UpdateBeghouledPlant` |
| 422420 | 8F | 422480 | `Challenge::BeghouledFlashPlant` |
| 4224B0 | 258 | 422510 | `Challenge::BeghouledTwistFlashMatch` |
| 422710 | 169 | 422770 | `Challenge::BeghouledFlashFromBoardState` |
| 422880 | 4D | 4228E0 | `Challenge::BeghouledCancelMatchFlashing` |
| 4228D0 | BE | 422930 | `Challenge::BeghouledFlashAMatch` |
| 422990 | 2DA | 4229F0 | `Challenge::UpdateBeghouled` |
| 422C70 | 7C1 | 422CD0 | `Challenge::UpdateConveyorBelt` |
| 423440 | 1C7 | 4234A0 | `Challenge::UpdateRainingSeeds` |
| 423610 | 188 | 423670 | `Challenge::UpdateStormyNight` |
| 4237A0 | CB1 | 423800 | `Challenge::UpdateSlotMachine` |
| 424460 | C5 | 4244C0 | `Challenge::BeghouledCheckStuckState` |
| 424530 | 11F | 424590 | `Challenge::ZombieAtePlant` |
| 424650 | 33D | 4246B0 | `Challenge::Update` |
| 424990 | 47 | 4249F0 | `Challenge::GetArtChallengeSeed` |
| 4249E0 | 245 | 424A40 | `Challenge::SpawnLevelAward` |
| 424C30 | 14C | 424C90 | `Challenge::CheckForCompleteArtChallenge` |
| 424D80 | 1C9 | 424DE0 | `Challenge::DrawArtChallenge` |
| 424F50 | 22E | 424FB0 | `Challenge::DrawBeghouled` |
| 425180 | 117 | 4251E0 | `Challenge::DrawSlotMachine` |
| 4252A0 | 15A | 425300 | `Challenge::DrawBackdrop` |
| 425400 | EC | 425460 | `Challenge::PlantAdded` |
| 4254F0 | 13A | 425550 | `Challenge::CanPlantAt` |
| 425630 | 1B0 | 425690 | `Challenge::InitZombieWavesSurvival` |
| 4257E0 | 553 | 425840 | `Challenge::InitZombieWaves` |
| 425D40 | 250 | 425DA0 | `Challenge::WhackAZombiePlaceGraves` |
| 425F90 | 58F | 425FF0 | `Challenge::WhackAZombieSpawning` |
| 426520 | 9A | 426580 | `Challenge::UpdateZombieSpawning` |
| 4265C0 | 96 | 426620 | `Challenge::GraveDangerSpawnGraveAt` |
| 426660 | 184 | 4266C0 | `Challenge::GraveDangerSpawnRandomGrave` |
| 4267F0 | 1C9 | 426850 | `Challenge::SpawnZombieWave` |
| 4269C0 | F5 | 426A20 | `Challenge::DrawStormFlash` |
| 426AC0 | 67 | 426B20 | `Challenge::DrawWeather` |
| 426B30 | 2FF | 426B90 | `Challenge::DrawRain` |
| 426E30 | D0 | 426E90 | `Challenge::DrawStormNight` |
| 426F00 | 57 | 426F60 | `Challenge::PlayBossEnter` |
| 426F60 | DE | 426FC0 | `Challenge::PortalStart` |
| 427040 | 311 | 4270A0 | `Challenge::UpdatePortal` |
| 427360 | 45 | 4273C0 | `Challenge::GetOtherPortal` |
| 4273B0 | 58 | 427410 | `Challenge::GetPortalAt` |
| 427410 | 16D | 427470 | `Challenge::MoveAPortal` |
| 427580 | 213 | 4275E0 | `Challenge::UpdatePortalCombat` |
| 4277A0 | 6A | 427800 | `Challenge::PortalCombatRowSpawnWeight` |
| 427810 | 6A | 427870 | `Challenge::GetPortalToLeft` |
| 427880 | 8C | 4278E0 | `Challenge::GetPortalDistanceToMower` |
| 427910 | 6A | 427970 | `Challenge::GetPortalToRight` |
| 427980 | 7A | 4279E0 | `Challenge::CanTargetZombieWithPortals` |
| 427A00 | 204 | 427A60 | `Challenge::BeghouledPacketClicked` |
| 427C10 | 8A | 427C70 | `Challenge::BeghouledShuffle` |
| 427CA0 | 26 | 427D00 | `Challenge::BeghouledCanClearCrater` |
| 427CD0 | 91 | 427D30 | `Challenge::ZombiquariumSpawnSnorkle` |
| 427D70 | 18B | 427DD0 | `Challenge::ZombiquariumPacketClicked` |
| 427F00 | A1 | 427F60 | `Challenge::ZombiquariumDropBrain` |
| 427FB0 | 8A | 428010 | `Challenge::ZombiquariumMouseDown` |
| 428040 | 46E | 4280A0 | `Challenge::ZombiquariumUpdate` |
| 4284B0 | 2B | 428510 | `Challenge::ShovelAddWallnuts` |
| 4284E0 | D6 | 428540 | `Challenge::ScaryPotterPlacePot` |
| 4285C0 | CB | 428620 | `Challenge::ScaryPotterChangePotType` |
| 428690 | E0B | 4286F0 | `Challenge::ScaryPotterPopulate` |
| 4294A0 | 195 | 429500 | `Challenge::ScaryPotterStart` |
| 429640 | 4F | 4296A0 | `Challenge::ScaryPotterIsCompleted` |
| 429690 | 6A | 4296F0 | `Challenge::ScaryPotterUpdate` |
| 429700 | 171 | 429760 | `Challenge::ScaryPotterMalletPot` |
| 429880 | 43 | 4298E0 | `Challenge::ScaryPotterCountPots` |
| 4298D0 | 46 | 429930 | `Challenge::PuzzleIsAwardStage` |
| 429920 | 13D | 429980 | `Challenge::PuzzlePhaseComplete` |
| 429A60 | 2E4 | 429AC0 | `Challenge::ScaryPotterOpenPot` |
| 429D50 | 9A | 429DB0 | `Challenge::ScaryPotterJackExplode` |
| 429DF0 | 1EE | 429E50 | `Challenge::PuzzleNextStageClear` |
| 429FE0 | A2 | 42A040 | `Challenge::IZombieSeedTypeToZombieType` |
| 42A090 | 11D | 42A0F0 | `Challenge::IZombiePlaceZombie` |
| 42A1B0 | 31F | 42A210 | `Challenge::IZombieMouseDownWithZombie` |
| 42A4D0 | 12E | 42A530 | `Challenge::IZombieSetupPlant` |
| 42A600 | 52 | 42A660 | `Challenge::IZombiePlacePlantInSquare` |
| 42A660 | 1CC | 42A6C0 | `Challenge::IZombiePlacePlants` |
| 42A830 | 9FD | 42A890 | `Challenge::IZombieInitLevel` |
| 42B230 | A3 | 42B290 | `Challenge::IZombieStart` |
| 42B2E0 | 1EE | 42B340 | `Challenge::IZombieUpdate` |
| 42B4D0 | 51 | 42B530 | `Challenge::IsZombieSeedType` |
| 42B530 | 100 | 42B590 | `Challenge::IZombieSetPlantFilterEffect` |
| 42B630 | 17A | 42B690 | `Challenge::IZombieDrawPlant` |
| 42B7B0 | 93 | 42B810 | `Challenge::IZombieGetBrainTarget` |
| 42B850 | B8 | 42B8B0 | `Challenge::IZombieScoreBrain` |
| 42B910 | 5B | 42B970 | `Challenge::IZombieEatBrain` |
| 42B970 | 54 | 42B9D0 | `Challenge::IZombiePlantDropRemainingSun` |
| 42B9D0 | 8B | 42BA30 | `Challenge::IZombieSquishBrain` |
| 42BA60 | 50 | 42BAC0 | `Challenge::SquirrelCountUncaught` |
| 42BAB0 | 19F | 42BB10 | `Challenge::SquirrelStart` |
| 42BC50 | 15C | 42BCB0 | `Challenge::SquirrelChew` |
| 42BDB0 | 389 | 42BE10 | `Challenge::SquirrelFound` |
| 42C150 | 10B | 42C1B0 | `Challenge::SquirrelUpdateOne` |
| 42C260 | 7D | 42C2C0 | `Challenge::SquirrelUpdate` |
| 42C2E0 | 27F | 42C340 | `Challenge::UpdateRain` |
| 42C560 | 12B | 42C5C0 | `Challenge::LastStandUpate` |
| 42C690 | 2B8 | 42C6F0 | `Challenge::LastStandCompletedStage` |
| 42C950 | 80 | 42C9B0 | `Challenge::WhackAZombieUpdate` |
| 42C9D0 | 4AE | 42CA30 | `Challenge::TreeOfWisdomDraw` |
| 42CE80 | 30B | 42CEE0 | `Challenge::TreeOfWisdomInit` |
| 42D190 | 166 | 42D1F0 | `Challenge::TreeOfWisdomGrow` |
| 42D300 | 116 | 42D360 | `Challenge::TreeOfWisdomFertilize` |
| 42D420 | A6 | 42D480 | `Challenge::TreeOfWisdomBabble` |
| 42D4D0 | 82 | 42D530 | `Challenge::TreeOfWisdomGiveWisdom` |
| 42D560 | BB | 42D5C0 | `Challenge::TreeOfWisdomSayRepeat` |
| 42D620 | 160 | 42D680 | `Challenge::TreeOfWisdomUpdate` |
| 42D780 | 48 | 42D7E0 | `Challenge::TreeOfWisdomLeave` |
| 42D7D0 | 8D | 42D830 | `Challenge::TreeOfWisdomNextGarden` |
| 42D860 | DE | 42D8C0 | `Challenge::TreeOfWisdomOpenStore` |
| 42D940 | 40 | 42D9A0 | `Challenge::TreeOfWisdomTool` |
| 42D980 | A2 | 42D9E0 | `Challenge::TreeOfWisdomHitTest` |
| 42DA30 | 48 | 42DA90 | `Challenge::TreeOfWisdomCanFeed` |
| 42DA80 | 793 | 42DAE0 | `ChallengeScreen::ChallengeScreen` |
| 42E220 | 1E | 42E280 | `` ChallengeScreen::`scalar deleting destructor' `` |
| 42E240 | 11C | 42E2A0 | `ChallengeScreen::~ChallengeScreen` |
| 42E360 | 71 | 42E3C0 | `ChallengeScreen::SetUnlockChallengeIndex` |
| 42E3E0 | 299 | 42E440 | `ChallengeScreen::MoreTrophiesNeeded` |
| 42E680 | 24 | 42E6E0 | `ChallengeScreen::ShowPageButtons` |
| 42E6B0 | 186 | 42E710 | `ChallengeScreen::UpdateButtons` |
| 42E840 | 7A | 42E8A0 | `ChallengeScreen::AccomplishmentsNeeded` |
| 42E8C0 | 83D | 42E920 | `ChallengeScreen::DrawButton` |
| 42F100 | 3AD | 42F160 | `ChallengeScreen::Draw` |
| 42F4B0 | 122 | 42F510 | `ChallengeScreen::Update` |
| 42F5E0 | 6A | 42F640 | `ChallengeScreen::AddedToManager` |
| 42F650 | 6A | 42F6B0 | `ChallengeScreen::RemovedFromManager` |
| 42F6C0 | 1A | 42F720 | `ChallengeScreen::ButtonPress` |
| 42F6E0 | A0 | 42F740 | `ChallengeScreen::ButtonDepress` |
| 42F780 | 36B | 42F7E0 | `ChallengeScreen::UpdateToolTip` |
| 42FAF0 | 27 | 42FB60 | `std::string::substr` |
| 42FB20 | 21 | 42FB90 | `std::vector<Sexy::Color>::operator[]` |
| 42FB50 | 5 | 447AE0 | `Sexy::ButtonWidget::MouseUp` |
| 42FB60 | 5 | 42FBC0 | `Sexy::EditListener::AllowKey` |
| 42FB70 | 38A | 42FBD0 | `CheatDialog::ApplyCheat` |
| 42FF00 | 9E6 | 42FF60 | `Coin::CoinInitialize` |
| 430910 | 18 | 430970 | `Coin::IsMoney` |
| 430930 | 18 | 430990 | `Coin::IsSun` |
| 430950 | 18 | 4309B0 | `Coin::IsPresentWithAdvice` |
| 430970 | E5 | 4309D0 | `Coin::ScoreCoin` |
| 430A60 | 37D | 430AC0 | `Coin::UpdateFall` |
| 430DE0 | 6BA | 430E40 | `Coin::UpdateCollected` |
| 4314A0 | 1E4 | 431500 | `Coin::Update` |
| 431690 | D8 | 4316F0 | `Coin::GetColor` |
| 431770 | 36 | 4317D0 | `Coin::GetFinalSeedPacketType` |
| 4317B0 | 71A | 431810 | `Coin::Draw` |
| 431ED0 | C5 | 431F30 | `Coin::FanOutCoins` |
| 431FA0 | 51 | 432000 | `Coin::TryAutoCollectAfterLevelAward` |
| 432000 | 939 | 432060 | `Coin::Collect` |
| 432940 | 2A | 4329A0 | `Coin::GetSunValue` |
| 432970 | 22 | 4329D0 | `Coin::GetCoinValue` |
| 4329A0 | 84 | 432A00 | `Coin::PlayLaunchSound` |
| 432A30 | 63 | 432A90 | `Coin::PlayGroundSound` |
| 432AA0 | FB | 432B00 | `Coin::PlayCollectSound` |
| 432BA0 | 1CF | 432C00 | `Coin::MouseDown` |
| 432D70 | 4A | 432DD0 | `Coin::Die` |
| 432DC0 | 15E | 432E20 | `Coin::MouseHitTest` |
| 432F20 | 54 | 432F80 | `Coin::IsLevelAward` |
| 432F80 | 61 | 432FE0 | `Coin::CoinGetsBouncyArrow` |
| 432FF0 | 74 | 433050 | `Coin::GetDisappearTime` |
| 433070 | 2FC | 4330D0 | `ContinueDialog::ContinueDialog` |
| 433370 | 1E | 4333D0 | `` ContinueDialog::`scalar deleting destructor' `` |
| 433390 | 78 | 4333F0 | `ContinueDialog::~ContinueDialog` |
| 433410 | 10 | 433470 | `ContinueDialog::GetPreferredHeight` |
| 433420 | 9B | 433480 | `ContinueDialog::Resize` |
| 4334C0 | 69 | 433520 | `ContinueDialog::AddedToManager` |
| 433530 | 31 | 433590 | `ContinueDialog::RemovedFromManager` |
| 433570 | E5 | 4335D0 | `ContinueDialog::RestartLoopingSounds` |
| 433660 | 3A9 | 4336C0 | `ContinueDialog::ButtonDepress` |
| 433A10 | 1E | 448C90 | `` GameSelectorOverlay::`scalar deleting destructor' `` |
| 433A30 | 3B0 | 433A70 | `CreditScreen::CreditScreen` |
| 433DE0 | 1E | 433E20 | `` CreditScreen::`scalar deleting destructor' `` |
| 433E00 | 9E | 433E40 | `CreditScreen::~CreditScreen` |
| 433EA0 | 41 | 433EE0 | `CreditScreen::AddedToManager` |
| 433EF0 | 41 | 433F30 | `CreditScreen::RemovedFromManager` |
| 433F40 | CE5 | 433F80 | `CreditScreen::PreLoadCredits` |
| 434C30 | E7 | 434C70 | `CreditScreen::GetTiming` |
| 434D20 | 1B1 | 434D60 | `CreditScreen::PlayReanim` |
| 434EE0 | 2B6 | 434F20 | `DrawDisco` |
| 4351A0 | 2F8 | 4351E0 | `CreditScreen::DrawFogEffect` |
| 4354A0 | 6A | 4354E0 | `CreditScreen::DrawOverlay` |
| 435510 | 532 | 435550 | `CreditScreen::DrawFinalCredits` |
| 435A50 | CA | 435A90 | `DrawReanimToPreload` |
| 435B20 | DDE | 435B60 | `CreditScreen::Draw` |
| 436900 | E4 | 436940 | `CreditScreen::UpdateBlink` |
| 4369F0 | 1A4 | 436A30 | `CreditScreen::Update` |
| 436BA0 | 1335 | 436BE0 | `CreditScreen::UpdateMovie` |
| 437EE0 | 94 | 437F20 | `CreditScreen::TurnOffTongues` |
| 437F80 | 43 | 437FC0 | `TodsHackyUnprotectedPerfTimer::SetStartTime` |
| 437FD0 | 419 | 438010 | `CreditScreen::JumpToFrame` |
| 4383F0 | FB | 438430 | `CreditScreen::PauseCredits` |
| 4384F0 | 28 | 438530 | `CreditScreen::KeyDown` |
| 438520 | 3D | 438560 | `CreditScreen::ButtonPress` |
| 438560 | 9B | 4385A0 | `CreditScreen::ButtonDepress` |
| 438600 | 133 | 438640 | `CursorObject::CursorObject` |
| 438740 | 98 | 438780 | `CursorObject::Update` |
| 4387E0 | 52D | 438820 | `CursorObject::Draw` |
| 438D10 | 4C | 438D50 | `CursorPreview::CursorPreview` |
| 438D60 | 10B | 438DA0 | `CursorPreview::Update` |
| 438E70 | 228 | 438EB0 | `CursorPreview::Draw` |
| 4390A0 | 52 | 4390E0 | `CutScene::CutScene` |
| 439100 | 286 | 439140 | `CutScene::PlaceAZombie` |
| 439390 | CF | 4393D0 | `CutScene::CanZombieGoInGridSpot` |
| 439460 | E9 | 4394A0 | `CutScene::FindPlaceForStreetZombies` |
| 439550 | A1 | 439590 | `CutScene::FindAndPlaceZombie` |
| 439600 | AF3 | 439640 | `CutScene::PreloadResources` |
| 43A100 | 54B | 43A140 | `CutScene::PlaceStreetZombies` |
| 43A650 | 79 | 43A690 | `CutScene::PlaceLawnItems` |
| 43A6D0 | 30 | 43A710 | `CutScene::IsSurvivalRepick` |
| 43A700 | 61 | 43A740 | `CutScene::IsNonScrollingCutscene` |
| 43A770 | 61 | 43A7B0 | `CutScene::IsScrolledLeftAtStart` |
| 43A7E0 | 62 | 43A820 | `CutScene::CanGetPacketUpgrade` |
| 43A850 | 62 | 43A890 | `CutScene::CanGetSecondPacketUpgrade` |
| 43A8C0 | A95 | 43A900 | `CutScene::StartLevelIntro` |
| 43B360 | 19 | 43B3A0 | `CutScene::IsBeforePreloading` |
| 43B380 | 2D6 | 43B3C0 | `CutScene::CancelIntro` |
| 43B660 | 45 | 43B6A0 | `CutScene::AddGraveStoneParticles` |
| 43B6B0 | D2 | 43B6F0 | `CutScene::AddFlowerPots` |
| 43B790 | 96E | 43B7D0 | `CutScene::AnimateBoard` |
| 43C100 | 9F | 43C140 | `CutScene::ShowShovel` |
| 43C1A0 | 1E | 43C1E0 | `CutScene::IsInShovelTutorial` |
| 43C1C0 | 1BE | 43C200 | `CutScene::Update` |
| 43C380 | 4B | 43C3C0 | `CutScene::StartZombiesWon` |
| 43C3D0 | 4F9 | 43C410 | `CutScene::UpdateZombiesWon` |
| 43C8D0 | 38 | 43C910 | `CutScene::ZombieWonClick` |
| 43C910 | 4A2 | 43C950 | `CutScene::AdvanceCrazyDaveDialog` |
| 43CDC0 | 47A | 43CE00 | `CutScene::MouseDown` |
| 43D240 | 5AC | 43D280 | `CutScene::KeyDown` |
| 43D7F0 | 10D | 43D830 | `CutScene::ParseDelayTimeFromMessage` |
| 43D900 | 10D | 43D940 | `CutScene::ParseTalkTimeFromMessage` |
| 43DA10 | 14E | 43DA50 | `CutScene::ClearUpsellBoard` |
| 43DB60 | CE8 | 43DBA0 | `CutScene::LoadIntroBoard` |
| 43E850 | A75 | 43E890 | `CutScene::LoadUpsellBoardPool` |
| 43F2D0 | A01 | 43F310 | `CutScene::LoadUpsellBoardFog` |
| 43FCE0 | 6E | 43FD20 | `CutScene::LoadUpsellChallengeScreen` |
| 43FD50 | F82 | 43FD90 | `CutScene::LoadUpsellBoardRoof` |
| 440CE0 | 5F9 | 440D20 | `CutScene::UpdateUpsell` |
| 4412E0 | 160 | 441320 | `CutScene::DrawUpsell` |
| 441440 | 110 | 441480 | `CutScene::UpdateIntro` |
| 441550 | 3D4 | 441590 | `CutScene::DrawIntro` |
| 441930 | 25 | 441970 | `std::string::find` |
| 441960 | B9 | 4419A0 | `std::string::find` |
| 441A20 | 8E | 441A60 | `std::char_traits<char>::compare` |
| 441AB0 | 1E | 441AF0 | `` DataReaderException::`scalar deleting destructor' `` |
| 441AD0 | 5 | 441B10 | `DataReaderException::~DataReaderException` |
| 441AE0 | 53 | 441B20 | `` DataReader::`scalar deleting destructor' `` |
| 441B40 | 3F | 441B80 | `DataReader::~DataReader` |
| 441B80 | A3 | 441BE0 | `DataReader::ReadBytes` |
| 441C30 | 19 | 441BC0 | `DataReaderException::DataReaderException` |
| 441C50 | 58 | 441C90 | `DataReader::ReadString` |
| 441CB0 | 2E | 441CF0 | `std::string::resize` |
| 441CE0 | A6 | 441D20 | `std::string::append` |
| 441D90 | 58 | 441DD0 | `std::string::_Chassign` |
| 441DF0 | 9D | 441E70 | `DataSync::DataSync` |
| 441E90 | 1E | 441E30 | `` DataSync::`scalar deleting destructor' `` |
| 441EB0 | 8 | 441E50 | `std::map<void*, int, std::less<void*>>::~map<void*, int, std::less<void*>>` |
| 441EC0 | 8 | 441E60 | `std::map<int, void*>::~map<int, void*>` |
| 441ED0 | 9D | 441F10 | `DataSync::DataSync` |
| 441F70 | 6E | 441FB0 | `DataSync::~DataSync` |
| 441FE0 | E1 | 442020 | `DataSync::ResetPointerTable` |
| 4420D0 | 77 | 442110 | `std::map<void*, int, std::less<void*>>::operator[]` |
| 442150 | 77 | 442270 | `std::map<int, void*>::operator[]` |
| 4421D0 | 1C0 | 4422F0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::insert` |
| 442390 | 38 | 4426A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Tidy` |
| 4423D0 | 1C0 | 4426E0 | `std::_Tree<std::_Tmap_traits<int, void*>>::insert` |
| 442590 | 38 | 4428E0 | `std::_Tree<std::_Tmap_traits<int, void*>>::_Tidy` |
| 4425D0 | 5D | 442920 | `std::vector<void**>::erase` |
| 442630 | DC | 442190 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::insert` |
| 442710 | C7 | 4429A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::erase` |
| 4427E0 | 1E1 | 4424B0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Insert` |
| 4429D0 | DC | 442A70 | `std::_Tree<std::_Tmap_traits<int, void*>>::insert` |
| 442AB0 | C7 | 442B50 | `std::_Tree<std::_Tmap_traits<int, void*>>::erase` |
| 442B80 | 1E1 | 442C20 | `std::_Tree<std::_Tmap_traits<int, void*>>::_Insert` |
| 442D70 | 19 | 442980 | `std::length_error::length_error` |
| 442D90 | 2BA | 442E10 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::erase` |
| 443050 | 2BA | 4430D0 | `std::_Tree<std::_Tmap_traits<int, void*>>::erase` |
| 443310 | 4C | 443390 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Lrotate` |
| 443360 | 37 | 481130 | `std::_Tree<std::_Tmap_traits<int, int>>::_Buynode` |
| 4433A0 | 38 | 443430 | `std::_Tree<std::_Tmap_traits<int, int>>::_Buynode` |
| 4433E0 | 1C | 4434F0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Max` |
| 443400 | 77 | 443470 | `std::_Tree<std::_Tmap_traits<int, int>>::const_iterator::_Dec` |
| 443480 | 51 | 481370 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::_Node>` |
| 4434E0 | 47 | 443550 | `` std::logic_error::`scalar deleting destructor' `` |
| 443530 | E | 4435A0 | `std::logic_error::what` |
| 443540 | 19 | 4435B0 | `std::out_of_range::out_of_range` |
| 443560 | 5F | 4435D0 | `std::logic_error::logic_error` |
| 4435C0 | 65 | 443630 | `std::logic_error::logic_error` |
| 443630 | 32 | 443510 | `std::out_of_range::~out_of_range` |
| 443670 | 4B | 4436A0 | `` DataWriter::`scalar deleting destructor' `` |
| 4436C0 | 37 | 4436F0 | `DataWriter::~DataWriter` |
| 443700 | 37 | 443730 | `DataWriter::EnsureCapacity` |
| 443740 | 45 | 443770 | `DataWriter::WriteLong` |
| 443790 | 47 | 4437C0 | `DataWriter::WriteShort` |
| 4437E0 | A4 | 443810 | `DataWriter::WriteString` |
| 443890 | 42 | 4438C0 | `TodAllocator::Grow` |
| 4438E0 | 8 | 443910 | `std::map<std::string, std::string>::~map<std::string, std::string>` |
| 4438F0 | 70 | 443920 | `GetPakPtr` |
| 443960 | 60 | 443990 | `p_fopen` |
| 4439C0 | E4 | 4439F0 | `Sexy::XMLElement::XMLElement` |
| 443AB0 | FB | 443AE0 | `Sexy::XMLElement::~XMLElement` |
| 443BB0 | 379 | 443BE0 | `DefinitionLoadImage` |
| 443F30 | B4 | 443F60 | `DefinitionLoadFont` |
| 443FF0 | 8C | 444020 | `DefReadFromCacheArray` |
| 444080 | 59 | 4440B0 | `DefReadFromCacheFloatTrack` |
| 4440E0 | 65 | 444110 | `DefReadFromCacheString` |
| 444150 | 97 | 444180 | `DefReadFromCacheImage` |
| 4441F0 | 96 | 444220 | `DefReadFromCacheFont` |
| 444290 | 93 | 4442C0 | `DefMapReadFromCache` |
| 444350 | 47 | 444380 | `DefinitionCalcHashSymbolMap` |
| 4443A0 | B8 | 4443D0 | `DefinitionCalcHashDefMap` |
| 444460 | 6D | 444490 | `DefinitionCalcHash` |
| 4444D0 | 5A | 444500 | `DefinitionUncompressCompiledBuffer` |
| 444530 | 207 | 444560 | `DefinitionReadCompiledFile` |
| 444740 | 74 | 444770 | `DefinitionGetCompiledFilePathFromXMLFilePath` |
| 4447C0 | E4 | 4447F0 | `DefinitionCompileAndLoad` |
| 4448B0 | 101 | 4448E0 | `FloatTrackEvaluate` |
| 4449C0 | 58 | 4449F0 | `FloatTrackSetDefault` |
| 444A20 | 35 | 444A50 | `DefinitionFreeArrayField` |
| 444A60 | 66 | 444A90 | `DefinitionFreeMap` |
| 444AD0 | 38 | 444B20 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Tidy` |
| 444B10 | 1A | 444B60 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Buynode` |
| 444B30 | C7 | 444B80 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::erase` |
| 444C00 | 2FE | 444C50 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::erase` |
| 444F00 | 37 | 444F50 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Buynode` |
| 444F40 | 7D | 444F90 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Erase` |
| 444FC0 | 4C | 445010 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Lrotate` |
| 445010 | 1C | 445060 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Max` |
| 445030 | 13 | 445080 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Min` |
| 445050 | 50 | 4450A0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Rrotate` |
| 4450A0 | 61 | 4450F0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::const_iterator::_Inc` |
| 445110 | 9F | 445160 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |
| 4451B0 | 5 | 445200 | `TodList<DefMap*>::~TodList<DefMap*>` |
| 4451C0 | 74 | 445210 | `TodList<DefMap*>::AddTail` |
| 445240 | 4B | 445290 | `std::_Allocate<std::_List_nod<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Node>` |
| 445290 | 152 | 445330 | `EffectSystem::EffectSystemInitialize` |
| 4453F0 | 10A | 445490 | `EffectSystem::EffectSystemDispose` |
| 445500 | 37 | 4455A0 | `` TrailHolder::`scalar deleting destructor' `` |
| 445540 | 98 | 4455E0 | `EffectSystem::EffectSystemFreeAll` |
| 4455E0 | 201 | 445680 | `EffectSystem::ProcessDeleteQueue` |
| 4457F0 | 11A | 445890 | `EffectSystem::Update` |
| 445910 | 19C | 4459B0 | `Tod_Tod_lClip` |
| 445AB0 | 1A3 | 445B50 | `Tod_tClip` |
| 445C60 | FE | 445D00 | `Tod_leClip` |
| 445D60 | FE | 445E00 | `Tod_reClip` |
| 445E60 | 100 | 445F00 | `Tod_teClip` |
| 445F60 | 100 | 446000 | `Tod_beClip` |
| 446060 | AA | 446100 | `Tod_clipShape` |
| 446110 | 39 | 4461B0 | `TodTriangleGroup::TodTriangleGroup` |
| 446150 | 10E | 4461F0 | `TodTriangleGroup::DrawGroup` |
| 446260 | 5CE | 446300 | `TodTriangleGroup::AddTriangle` |
| 446830 | 8F | 4468D0 | `DataArray<TodParticleSystem>::DataArrayFreeAll` |
| 4468C0 | A8 | 446960 | `DataArray<TodParticleEmitter>::DataArrayFreeAll` |
| 446970 | 70 | 446A10 | `DataArray<TodParticle>::DataArrayFreeAll` |
| 4469E0 | 70 | 41E7D0 | `DataArray<GridItem>::DataArrayFreeAll` |
| 446A50 | A8 | 446A80 | `DataArray<Reanimation>::DataArrayFreeAll` |
| 446B00 | 4C | 446B30 | `DataArray<Reanimation>::DataArrayFree` |
| 446B50 | 1FF | 446B80 | `RGB_to_HSL` |
| 446D50 | 128 | 446D80 | `HSL_to_RGB` |
| 446E90 | 38 | 446EC0 | `std::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>::~map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>` |
| 446ED0 | C4 | 446F00 | `FilterEffectDisposeForApp` |
| 446FA0 | 1B1 | 446FD0 | `FilterEffectDoLumSat` |
| 447160 | 3F | 447190 | `FilterEffectDoWhite` |
| 4471A0 | 169 | 4471D0 | `FilterEffectCreateImage` |
| 447310 | 93 | 447340 | `FilterEffectGetImage` |
| 4473B0 | 2B | 4473E0 | `std::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>` |
| 4473E0 | DC | 447410 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::insert` |
| 4474C0 | 6A | 4474F0 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::find` |
| 447530 | 1E1 | 447560 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::_Insert` |
| 447720 | C7 | 447750 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::erase` |
| 4477F0 | 50 | 4433E0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Rrotate` |
| 447840 | 2BA | 447820 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::erase` |
| 447B00 | 61 | 481300 | `std::_Tree<std::_Tmap_traits<int, int>>::const_iterator::_Inc` |
| 447B70 | 8 | 447AF0 | `Sexy::DialogButton::~DialogButton` |
| 447B80 | 151 | 447B00 | `DrawStoneButton` |
| 447CE0 | 173 | 447C60 | `GameButton::GameButton` |
| 447E60 | 79 | 447DE0 | `GameButton::~GameButton` |
| 447EE0 | 54 | 447E60 | `GameButton::DrawButtonImage` |
| 447F40 | 443 | 447EC0 | `GameButton::Draw` |
| 448390 | 1B | 448310 | `GameButton::IsMouseOver` |
| 4483B0 | 13D | 448330 | `GameButton::Update` |
| 4484F0 | 64 | 448470 | `GameButton::SetLabel` |
| 448560 | 64 | 4484E0 | `NewLawnButton::SetLabel` |
| 4485D0 | 64 | 448550 | `LawnStoneButton::SetLabel` |
| 448640 | 53 | 4485C0 | `LawnStoneButton::Draw` |
| 4486A0 | 93 | 448620 | `MakeButton` |
| 448740 | AA | 4486C0 | `NewLawnButton::NewLawnButton` |
| 4487F0 | 1E | 448770 | `` NewLawnButton::`scalar deleting destructor' `` |
| 448810 | 3D9 | 448790 | `NewLawnButton::Draw` |
| 448BF0 | 50 | 448B70 | `NewLawnButton::IsPointVisible` |
| 448C40 | BC | 448BC0 | `MakeNewButton` |
| 448D00 | 1047 | 448CB0 | `GameSelector::GameSelector` |
| 449D50 | 1E | 449D00 | `` GameSelector::`scalar deleting destructor' `` |
| 449D70 | 13E | 449D20 | `GameSelector::~GameSelector` |
| 449EB0 | 47F | 449E60 | `GameSelector::SyncButtons` |
| 44A330 | 3C | 44A2E0 | `GameSelector::AddTrophySparkle` |
| 44A370 | 32A | 44A320 | `GameSelector::SyncProfile` |
| 44A6A0 | 4F1 | 44A650 | `GameSelector::Draw` |
| 44ABA0 | 576 | 44AB50 | `GameSelector::DrawOverlay` |
| 44B120 | 1C9 | 44B0D0 | `GameSelector::UpdateTooltip` |
| 44B2F0 | 87C | 44B2A0 | `GameSelector::Update` |
| 44BB70 | 9F | 44BB20 | `GameSelector::TrackButton` |
| 44BC10 | D3 | 44BBC0 | `GameSelector::AddedToManager` |
| 44BCF0 | D3 | 44BCA0 | `GameSelector::RemovedFromManager` |
| 44BDD0 | DD | 44BD80 | `GameSelector::OrderInManagerChanged` |
| 44BEB0 | 391 | 44BE60 | `GameSelector::KeyDown` |
| 44C250 | 158 | 44C200 | `GameSelector::KeyChar` |
| 44C3B0 | 152 | 44C360 | `GameSelector::MouseDown` |
| 44C510 | 7F | 44C4C0 | `GameSelector::ButtonMouseEnter` |
| 44C590 | 45 | 44C540 | `GameSelector::ButtonPress` |
| 44C5E0 | 2F8 | 44C590 | `GameSelector::ClickedAdventure` |
| 44C8E0 | 2D | 44C890 | `GameSelector::ShouldDoZenTuturialBeforeAdventure` |
| 44C910 | 20A | 44C8C0 | `GameSelector::ButtonDepress` |
| 44CB50 | 49C | 44CB00 | `GameSelector::AddPreviewProfiles` |
| 44CFF0 | 57 | 44CFA0 | `GridItem::GridItem` |
| 44D050 | 6B | 44D000 | `GridItem::GridItemDie` |
| 44D0C0 | C7 | 44D070 | `GridItem::DrawGridItemOverlay` |
| 44D190 | D7 | 44D140 | `GridItem::DrawGridItem` |
| 44D2A0 | 145 | 44D250 | `GridItem::DrawIZombieBrain` |
| 44D3F0 | 2E5 | 44D3A0 | `GridItem::DrawGraveStone` |
| 44D6E0 | 1D0 | 44D690 | `GridItem::DrawStinky` |
| 44D8B0 | 298 | 44D860 | `GridItem::DrawCrater` |
| 44DB50 | 4B1 | 44DB00 | `GridItem::DrawScaryPot` |
| 44E020 | B5 | 44DFD0 | `GridItem::DrawLadder` |
| 44E0E0 | 11E | 44E090 | `GridItem::AddGraveStoneParticles` |
| 44E200 | 1A5 | 44E1B0 | `GridItem::OpenPortal` |
| 44E3B0 | 9E | 44E360 | `GridItem::ClosePortal` |
| 44E450 | 118 | 44E400 | `GridItem::UpdatePortal` |
| 44E570 | B9 | 44E520 | `GridItem::UpdateScaryPot` |
| 44E630 | B5 | 44E5E0 | `GridItem::Update` |
| 44E6F0 | D3 | 44E6A0 | `GridItem::RakeFindZombie` |
| 44E7D0 | 11B | 44E780 | `GridItem::UpdateRake` |
| 44E8F0 | 13 | 44E8A0 | `LawnGetCloseRequest` |
| 44E910 | 24 | 44E8C0 | `LawnHasUsedCheatKeys` |
| 44E940 | 1A1 | 44E8F0 | `_WinMain@16` |
| 44EAF0 | 327 | 44EAA0 | `LawnApp::LawnApp` |
| 44EE20 | 1E | 44EDD0 | `` LawnApp::`scalar deleting destructor' `` |
| 44EE40 | 3BA | 44EDF0 | `LawnApp::~LawnApp` |
| 44F200 | 4E | 44F1B0 | `` TypingCheck::`scalar deleting destructor' `` |
| 44F250 | 173 | 44F200 | `LawnApp::Shutdown` |
| 44F3D0 | 80 | 44F380 | `LawnApp::KillBoard` |
| 44F450 | 1 | 44F400 | `LawnApp::GotFocus` |
| 44F460 | 4F | 44F410 | `LawnApp::CanPauseNow` |
| 44F4B0 | 1F | 44F460 | `LawnApp::LostFocus` |
| 44F4D0 | AC | 44F480 | `LawnApp::WriteToRegistry` |
| 44F580 | 5 | 44F530 | `LawnApp::ReadFromRegistry` |
| 44F590 | 15 | 44F540 | `LawnApp::WriteCurrentUserConfig` |
| 44F5B0 | 8F | 44F560 | `LawnApp::PreNewGame` |
| 44F640 | BF | 44F5F0 | `LawnApp::MakeNewBoard` |
| 44F700 | 4B | 44F6B0 | `LawnApp::StartPlaying` |
| 44F750 | 91 | 44F700 | `LawnApp::SaveFileExists` |
| 44F7F0 | E1 | 44F7A0 | `LawnApp::TryLoadGame` |
| 44F8E0 | 4A | 44F890 | `LawnApp::NewGame` |
| 44F930 | F3 | 44F8E0 | `LawnApp::ShowGameSelector` |
| 44FA30 | 36 | 44F9E0 | `LawnApp::KillGameSelector` |
| 44FA70 | C6 | 44FA20 | `LawnApp::ShowAwardScreen` |
| 44FB40 | 36 | 44FAF0 | `LawnApp::KillAwardScreen` |
| 44FB80 | BF | 44FB30 | `LawnApp::ShowCreditScreen` |
| 44FC40 | 36 | 44FBF0 | `LawnApp::KillCreditScreen` |
| 44FC80 | C5 | 44FC30 | `LawnApp::ShowChallengeScreen` |
| 44FD50 | 36 | 44FD00 | `LawnApp::KillChallengeScreen` |
| 44FD90 | 72 | 44FD40 | `LawnApp::ShowStoreScreen` |
| 44FE10 | A2 | 44FDC0 | `LawnApp::ShowSeedChooserScreen` |
| 44FEC0 | 36 | 44FE70 | `LawnApp::KillSeedChooserScreen` |
| 44FF00 | 42 | 44FEB0 | `LawnApp::DoBackToMain` |
| 44FF50 | 1CE | 44FF00 | `LawnApp::DoConfirmBackToMain` |
| 450120 | AE | 4500D0 | `LawnApp::DoNewOptions` |
| 4501D0 | 9F | 450180 | `LawnApp::DoAlmanacDialog` |
| 450270 | 94 | 450220 | `LawnApp::DoContinueDialog` |
| 450310 | 1E5 | 4502C0 | `LawnApp::DoPauseDialog` |
| 450500 | 2B6 | 4504B0 | `LawnApp::LawnMessageBox` |
| 4507C0 | 10A | 450770 | `LawnApp::DoDialog` |
| 4508D0 | B0 | 450880 | `LawnApp::DoUserDialog` |
| 450980 | DB | 450930 | `LawnApp::FinishUserDialog` |
| 450A60 | A3 | 450A10 | `LawnApp::DoCreateUserDialog` |
| 450B10 | 352 | 450AC0 | `LawnApp::FinishCreateUserDialog` |
| 450E70 | 120 | 450E20 | `LawnApp::DoConfirmDeleteUserDialog` |
| 450F90 | 231 | 450F40 | `LawnApp::FinishConfirmDeleteUserDialog` |
| 4511D0 | DB | 451180 | `LawnApp::DoRenameUserDialog` |
| 4512B0 | 222 | 451260 | `LawnApp::FinishRenameUserDialog` |
| 4514E0 | 3F | 451490 | `LawnApp::FinishNameError` |
| 451520 | A9 | 4514D0 | `LawnApp::FinishRestartConfirmDialog` |
| 4515D0 | AE | 451580 | `LawnApp::NewDialog` |
| 451680 | 83 | 451630 | `LawnApp::KillNewOptionsDialog` |
| 451710 | 30 | 4516C0 | `LawnApp::KillAlmanacDialog` |
| 451740 | 81 | 4516F0 | `LawnApp::NeedPauseGame` |
| 4517D0 | 7D | 451780 | `LawnApp::ModalOpen` |
| 451850 | 65 | 451800 | `LawnApp::KillDialog` |
| 4518C0 | 5 | 451870 | `LawnApp::ShowResourceError` |
| 4518D0 | A18 | 451880 | `LawnApp::Init` |
| 4522F0 | 5 | 4522A0 | `LawnApp::ChangeDirHook` |
| 452300 | F | 4522B0 | `LawnApp::Start` |
| 452310 | 12 | 4522C0 | `LawnApp::DebugKeyDown` |
| 452330 | 2E | 4522E0 | `LawnApp::HandleCmdLineParam` |
| 452360 | 1D7 | 452310 | `LawnApp::UpdatePlayerProfileForFinishingLevel` |
| 452540 | 153 | 4524F0 | `LawnApp::CheckForGameEnd` |
| 4526A0 | E3 | 452650 | `LawnApp::UpdateFrames` |
| 452790 | 199 | 452740 | `LawnApp::LoadGroup` |
| 452930 | 375 | 4528E0 | `LawnApp::LoadingThreadProc` |
| 452CB0 | 4D | 452C60 | `LawnApp::FastLoad` |
| 452D00 | C2 | 452CB0 | `LawnApp::LoadingCompleted` |
| 452DD0 | 15E | 452D80 | `LawnApp::URLOpenFailed` |
| 452F30 | 1F | 452EE0 | `LawnApp::URLOpenSucceeded` |
| 452F50 | 13C | 452F00 | `LawnApp::OpenURL` |
| 453090 | 185 | 453040 | `LawnApp::ConfirmQuit` |
| 453220 | 5 | 4531D0 | `LawnApp::PreDisplayHook` |
| 453230 | 3AD | 4531E0 | `LawnApp::ButtonDepress` |
| 453680 | 18 | 453630 | `LawnApp::PlayFoley` |
| 4536A0 | 1F | 453650 | `LawnApp::PlayFoleyPitch` |
| 4536C0 | 56 | 453670 | `LawnApp::GetStageString` |
| 453720 | 16 | 4536D0 | `LawnApp::IsSurvivalMode` |
| 453740 | 20 | 4536F0 | `LawnApp::IsPuzzleMode` |
| 453760 | 2E | 453710 | `LawnApp::IsChallengeMode` |
| 453790 | 63 | 453740 | `LawnApp::IsContinuousChallenge` |
| 453800 | 17 | 4537B0 | `LawnApp::IsSquirrelLevel` |
| 453820 | 47 | 4537D0 | `LawnApp::IsIZombieLevel` |
| 453870 | 17 | 453820 | `LawnApp::IsShovelLevel` |
| 453890 | 2F | 453840 | `LawnApp::IsWallnutBowlingLevel` |
| 4538C0 | 17 | 453870 | `LawnApp::IsSlotMachineLevel` |
| 4538E0 | 2A | 453890 | `LawnApp::IsWhackAZombieLevel` |
| 453910 | 2A | 4538C0 | `LawnApp::IsLittleTroubleLevel` |
| 453940 | 26 | 4538F0 | `LawnApp::IsScaryPotterLevel` |
| 453970 | 2A | 453920 | `LawnApp::IsStormyNightLevel` |
| 4539A0 | 2A | 453950 | `LawnApp::IsBungeeBlitzLevel` |
| 4539D0 | 41 | 453980 | `LawnApp::IsMiniBossLevel` |
| 453A20 | 2A | 4539D0 | `LawnApp::IsFinalBossLevel` |
| 453A50 | 43 | 453A00 | `LawnApp::IsChallengeWithoutSeedBank` |
| 453AA0 | 1B | 453A50 | `LawnApp::UpdateApp` |
| 453AC0 | 20 | 453A70 | `LawnApp::CloseRequestAsync` |
| 453AE0 | 2E | 453A90 | `LawnApp::GetAwardSeedForLevel` |
| 453B10 | 51 | 453AC0 | `LawnApp::GetSeedsAvailable` |
| 453B70 | 105 | 453B20 | `LawnApp::HasSeedType` |
| 453C80 | 4D | 453C30 | `LawnApp::AddReanimation` |
| 453CD0 | 26 | 453C80 | `LawnApp::AddTodParticle` |
| 453D00 | 31 | 453CB0 | `LawnApp::ReanimationTryToGet` |
| 453D40 | 2E | 453CF0 | `LawnApp::RemoveReanimation` |
| 453D70 | 9E | 453D20 | `LawnApp::AdvanceCrazyDaveText` |
| 453E10 | 2A1 | 453DC0 | `LawnApp::GetCrazyDaveText` |
| 4540C0 | 1E | 454070 | `LawnApp::CanShowAlmanac` |
| 4540E0 | 27 | 454090 | `LawnApp::CanShowStore` |
| 454110 | 5A | 4540C0 | `LawnApp::CanShowZenGarden` |
| 454170 | 4A | 454120 | `LawnApp::HasBeatenChallenge` |
| 4541C0 | 16 | 454170 | `LawnApp::HasFinishedAdventure` |
| 4541E0 | 1F | 454190 | `LawnApp::IsFirstTimeAdventureMode` |
| 454200 | 13F | 4541B0 | `LawnApp::CrazyDaveEnter` |
| 454340 | 5D | 4542F0 | `LawnApp::CrazyDaveDie` |
| 4543A0 | D4 | 454350 | `LawnApp::CrazyDaveLeave` |
| 454480 | 66 | 454430 | `LawnApp::CrazyDaveTalkIndex` |
| 4544F0 | 80 | 4544A0 | `LawnApp::CrazyDaveDoneHanding` |
| 454570 | 43 | 454520 | `LawnApp::CrazyDaveStopSound` |
| 4545C0 | 957 | 454570 | `LawnApp::CrazyDaveTalkMessage` |
| 454F20 | 169 | 454ED0 | `LawnApp::CrazyDaveStopTalking` |
| 455090 | 2A7 | 455040 | `LawnApp::UpdateCrazyDave` |
| 455340 | 377 | 4552F0 | `LawnApp::DrawCrazyDave` |
| 4556C0 | B0 | 455670 | `LawnApp::GetNumPreloadingTasks` |
| 455770 | 20C | 455720 | `LawnApp::PreloadForUser` |
| 455980 | 168 | 455930 | `LawnApp::EnforceCursor` |
| 455AF0 | F5 | 455AA0 | `LawnApp::Pluralize` |
| 455BF0 | 74 | 455BA0 | `LawnApp::GetNumTrophies` |
| 455C70 | 29 | 455C20 | `LawnApp::TrophiesNeedForGoldSunflower` |
| 455CA0 | 40 | 455C50 | `LawnApp::EarnedGoldTrophy` |
| 455CE0 | 30 | 455C90 | `LawnApp::IsTrialStageLocked` |
| 455D10 | 141 | 455CC0 | `LawnApp::InitHook` |
| 455E60 | C1 | 455E10 | `LawnApp::GetMoneyString` |
| 455F30 | 171 | 455EE0 | `LawnGetCurrentLevelName` |
| 4560B0 | 1B | 456060 | `LawnApp::CanDoPinataMode` |
| 4560D0 | 1B | 456080 | `LawnApp::CanDoDanceMode` |
| 4560F0 | 18 | 4560A0 | `LawnApp::CanDoDaisyMode` |
| 456110 | 11 | 4560C0 | `LawnApp::PlaySample` |
| 456130 | 4C | 4560E0 | `LawnApp::SwitchScreenMode` |
| 456180 | 61 | 456130 | `std::string::clear` |
| 4561F0 | 1D | 444B00 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::~list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>` |
| 456210 | 26 | 4561A0 | `std::list<std::string>::push_back` |
| 456240 | A8 | 4561D0 | `std::string::erase` |
| 4562F0 | 1A | 456280 | `std::list<Sexy::ButtonWidget*>::_Buynode` |
| 456310 | 34 | 4562A0 | `std::list<Sexy::Image*>::clear` |
| 456350 | 70 | 4562E0 | `std::list<std::string>::_Buynode` |
| 4563E0 | 8E | 456370 | `std::list<std::string>::_Incsize` |
| 456470 | 27 | 456400 | `std::operator==<char,std::char_traits<char>,std::allocator<char>>` |
| 4564A0 | 4F | 456430 | `std::_Allocate<std::_List_nod<Sexy::ButtonWidget*>::_Node>` |
| 4564F0 | 52 | 456480 | `std::_Construct<std::string, std::string>` |
| 456550 | 33 | 456530 | `TodList<ReanimCacheImageVariation>::RemoveAll` |
| 456590 | 2D | 456570 | `std::string::compare` |
| 4565C0 | 6E | 4565A0 | `std::string::compare` |
| 456630 | 52 | 456610 | `std::_String_const_iterator<char>::_String_const_iterator<char>` |
| 456690 | 34 | 456670 | `std::string::begin` |
| 4566D0 | 27 | 4566B0 | `std::string::end` |
| 456700 | 5 | 4566E0 | `Sexy::EditWidget::MouseDown` |
| 456710 | 3 | 4566F0 | `Sexy::EditListener::EditWidgetText` |
| 456720 | 1E | 456700 | `` LawnEditWidget::`scalar deleting destructor' `` |
| 456740 | 31 | 456720 | `LawnEditWidget::KeyDown` |
| 456780 | 44 | 456760 | `LawnEditWidget::KeyChar` |
| 4567D0 | A7 | 4567B0 | `CreateEditWidget` |
| 456880 | 6A | 456860 | `MakeNewCheckbox` |
| 4568F0 | AA | 4568D0 | `GetSavedGameName` |
| 4569A0 | 75 | 456980 | `GetCurrentDaysSince2000` |
| 456A20 | 3F4 | 456A80 | `LawnDialog::LawnDialog` |
| 456E20 | 8A | 456EA0 | `LawnDialog::~LawnDialog` |
| 456EB0 | 22E | 456F30 | `LawnDialog::CalcSize` |
| 4570E0 | 49 | 457160 | `LawnDialog::AddedToManager` |
| 457130 | 7B | 4571B0 | `LawnDialog::RemovedFromManager` |
| 4571B0 | 43 | 457230 | `LawnDialog::SetButtonDelay` |
| 457200 | 53 | 457280 | `LawnDialog::Update` |
| 457260 | 1A | 4572E0 | `LawnDialog::ButtonPress` |
| 457280 | 13 | 457300 | `LawnDialog::ButtonDepress` |
| 4572A0 | 1A | 457320 | `LawnDialog::CheckboxChecked` |
| 4572C0 | 87 | 457340 | `LawnDialog::KeyDown` |
| 457350 | 1CD | 4573D0 | `LawnDialog::Resize` |
| 457520 | 3F8 | 4575A0 | `LawnDialog::Draw` |
| 457920 | 42 | 4579A0 | `ReanimationWidget::ReanimationWidget` |
| 457970 | 1F | 4579F0 | `` ReanimationWidget::`scalar deleting destructor' `` |
| 457990 | 6D | 457A10 | `ReanimationWidget::~ReanimationWidget` |
| 457A00 | F7 | 457A80 | `ReanimationWidget::AddReanimation` |
| 457B00 | 19 | 457B80 | `ReanimationWidget::Draw` |
| 457B20 | 1F | 457BA0 | `ReanimationWidget::Update` |
| 457B40 | 286 | 457BC0 | `GameOverDialog::GameOverDialog` |
| 457DD0 | 1E | 456E80 | `` LawnDialog::`scalar deleting destructor' `` |
| 457DF0 | CA | 457E50 | `GameOverDialog::ButtonDepress` |
| 457EC0 | 5D | 457F20 | `GameOverDialog::AddedToManager` |
| 457F20 | 25 | 457F80 | `GameOverDialog::RemovedFromManager` |
| 457F50 | 4A | 457FB0 | `GameOverDialog::MouseDrag` |
| 457FA0 | 1D6 | 458000 | `LawnMower::LawnMowerInitialize` |
| 458180 | 355 | 4581E0 | `LawnMower::UpdatePool` |
| 4584E0 | 19F | 458540 | `LawnMower::MowZombie` |
| 458680 | 398 | 4586E0 | `LawnMower::Update` |
| 458A20 | 287 | 458A80 | `LawnMower::Draw` |
| 458CB0 | 8A | 458D10 | `LawnMower::Die` |
| 458D40 | 103 | 458DA0 | `LawnMower::StartMower` |
| 458E50 | AA | 458EB0 | `LawnMower::SquishMower` |
| 458F00 | 53 | 458F60 | `LawnMower::EnableSuperMower` |
| 458F60 | 4F | 458FC0 | `MessageWidget::ClearReanim` |
| 458FB0 | 1C9 | 459010 | `MessageWidget::SetLabel` |
| 459180 | 2B3 | 4591E0 | `MessageWidget::LayoutReanimText` |
| 459450 | 255 | 4594B0 | `MessageWidget::Update` |
| 4596B0 | 27C | 459710 | `MessageWidget::DrawReanimatedText` |
| 459930 | 28 | 459990 | `MessageWidget::GetFont` |
| 459980 | 67A | 4599E0 | `MessageWidget::Draw` |
| 45A030 | 29 | 45A090 | `std::string::string` |
| 45A060 | 70 | 45A0C0 | `GetPakPtr` |
| 45A0D0 | 60 | 45A130 | `p_fopen` |
| 45A130 | 32 | 45A190 | `p_fclose` |
| 45A170 | 29 | 45A1D0 | `p_fseek` |
| 45A1A0 | 26 | 45A200 | `p_ftell` |
| 45A1D0 | 2E | 45A230 | `p_fread` |
| 45A200 | 51 | 45A260 | `Music::Music` |
| 45A260 | 3F1 | 45A2C0 | `Music::TodLoadMusic` |
| 45A660 | 1DF | 45A6C0 | `Music::SetupMusicFileForTune` |
| 45A840 | D3 | 45A8A0 | `Music::MusicTitleScreenInit` |
| 45A920 | 135 | 45A980 | `Music::MusicInit` |
| 45AA60 | E2 | 45AAC0 | `Music::MusicCreditScreenInit` |
| 45AB50 | 65 | 45ABB0 | `Music::StopAllMusic` |
| 45ABC0 | 47 | 45AC20 | `Music::GetBassMusicHandle` |
| 45AC10 | 131 | 45AC70 | `Music::PlayFromOffset` |
| 45AD50 | 3C8 | 45ADB0 | `Music::PlayMusic` |
| 45B150 | 88 | 45B1B0 | `Music::MusicResyncChannel` |
| 45B1E0 | 15 | 45B240 | `Music::StartBurst` |
| 45B200 | 406 | 45B260 | `Music::UpdateMusicBurst` |
| 45B610 | D5 | 45B670 | `Music::MusicUpdate` |
| 45B6F0 | 1B | 45B750 | `Music::MakeSureMusicIsPlaying` |
| 45B710 | 1B3 | 45B770 | `Music::StartGameMusic` |
| 45B8D0 | 16E | 45B930 | `Music::GameMusicPause` |
| 45BA40 | DE | 45BAA0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::insert` |
| 45BB20 | 6A | 45BB80 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::find` |
| 45BB90 | 94 | 45BBF0 | `std::string::rfind` |
| 45BC30 | 1DC | 45BC90 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Insert` |
| 45BE10 | 4C | 45BE70 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Lrotate` |
| 45BE60 | 50 | 45BEC0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Rrotate` |
| 45BEB0 | 3F | 45BF10 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Buynode` |
| 45BEF0 | 77 | 45BF50 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::const_iterator::_Dec` |
| 45BF70 | 1C | 45BFD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Max` |
| 45BF90 | 51 | 45BFF0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Node>` |
| 45BFF0 | 70E | 45C050 | `NewOptionsDialog::NewOptionsDialog` |
| 45C700 | 1E | 45C760 | `` NewOptionsDialog::`scalar deleting destructor' `` |
| 45C720 | F8 | 45C780 | `NewOptionsDialog::~NewOptionsDialog` |
| 45C820 | B | 45C880 | `NewOptionsDialog::GetPreferredHeight` |
| 45C830 | 91 | 45C890 | `NewOptionsDialog::AddedToManager` |
| 45C8D0 | 91 | 45C930 | `NewOptionsDialog::RemovedFromManager` |
| 45C970 | 17D | 45C9D0 | `NewOptionsDialog::Resize` |
| 45CAF0 | 3F4 | 45CB50 | `NewOptionsDialog::Draw` |
| 45CEF0 | 94 | 45CF50 | `NewOptionsDialog::SliderVal` |
| 45CF90 | 29F | 45CFF0 | `NewOptionsDialog::CheckboxChecked` |
| 45D230 | 58 | 45D290 | `NewOptionsDialog::KeyDown` |
| 45D290 | 1A | 45D2F0 | `NewOptionsDialog::ButtonPress` |
| 45D2B0 | 2E9 | 45D310 | `NewOptionsDialog::ButtonDepress` |
| 45D5B0 | 1C2 | 45D610 | `NewUserDialog::NewUserDialog` |
| 45D780 | 1E | 45D7E0 | `` NewUserDialog::`scalar deleting destructor' `` |
| 45D7A0 | 70 | 45D800 | `NewUserDialog::~NewUserDialog` |
| 45D810 | 6B | 45D870 | `NewUserDialog::AddedToManager` |
| 45D880 | 21 | 45D8E0 | `NewUserDialog::RemovedFromManager` |
| 45D8B0 | 59 | 45D910 | `NewUserDialog::Resize` |
| 45D910 | 5D | 45D970 | `NewUserDialog::Draw` |
| 45D970 | 18 | 45D9D0 | `NewUserDialog::EditWidgetText` |
| 45D990 | 26 | 45D9F0 | `NewUserDialog::AllowChar` |
| 45D9C0 | 104 | 45DA20 | `NewUserDialog::GetName` |
| 45DAD0 | 2C | 45DB30 | `std::string::operator[]` |
| 45DB00 | C53 | 45DB60 | `Plant::PlantInitialize` |
| 45E760 | 97 | 45E7C0 | `Plant::CalcRenderOrder` |
| 45E800 | 2A7 | 45E860 | `Plant::SetSleeping` |
| 45EAB0 | B5 | 45EB10 | `Plant::GetDamageRangeFlags` |
| 45EB70 | 21 | 45EBD0 | `Plant::IsOnHighGround` |
| 45EBA0 | F6 | 45EC00 | `Plant::SpikeRockTakeDamage` |
| 45ECA0 | 194 | 45ED00 | `Plant::DoRowAreaDamage` |
| 45EE40 | 69 | 45EEA0 | `Plant::AddAttachedParticle` |
| 45EEB0 | 381 | 45EF10 | `Plant::FindTargetAndFire` |
| 45F240 | 1C3 | 45F2A0 | `Plant::LaunchThreepeater` |
| 45F410 | 26C | 45F470 | `Plant::FindStarFruitTarget` |
| 45F680 | 34 | 45F6E0 | `Plant::LaunchStarFruit` |
| 45F6C0 | 16A | 45F720 | `Plant::StarFruitFire` |
| 45F840 | E0 | 45F8A0 | `Plant::UpdateShooter` |
| 45F920 | 18 | 45F980 | `Plant::MakesSun` |
| 45F940 | 1C6 | 45F9A0 | `Plant::UpdateProductionPlant` |
| 45FB10 | FF | 45FB70 | `Plant::UpdateSunShroom` |
| 45FC10 | 11F | 45FC70 | `Plant::UpdateGraveBuster` |
| 45FD30 | 88 | 45FD90 | `Plant::PlayBodyReanim` |
| 45FDC0 | 239 | 45FE20 | `Plant::UpdatePotato` |
| 460000 | 2BF | 460060 | `Plant::UpdateTanglekelp` |
| 4602C0 | 47 | 460320 | `Plant::SpikeweedAttack` |
| 460310 | A8 | 460370 | `Plant::UpdateSpikeweed` |
| 4603C0 | 1E2 | 460420 | `Plant::UpdateScaredyShroom` |
| 4605B0 | E0 | 460610 | `Plant::UpdateTorchwood` |
| 460690 | E9 | 4606F0 | `Plant::DoSquashDamage` |
| 460780 | 1ED | 4607E0 | `Plant::FindSquashTarget` |
| 460970 | 3FB | 4609D0 | `Plant::UpdateSquash` |
| 460D70 | 126 | 460DD0 | `Plant::UpdateDoomShroom` |
| 460EA0 | 52 | 460F00 | `Plant::UpdateBlover` |
| 460F00 | 32 | 460F60 | `Plant::UpdateCoffeeBean` |
| 460F40 | 79 | 460FA0 | `Plant::UpdateUmbrella` |
| 460FC0 | 1C3 | 461020 | `Plant::UpdateCobCannon` |
| 461190 | 12C | 4611F0 | `Plant::UpdateCactus` |
| 4612C0 | 2AD | 461320 | `Plant::UpdateChomper` |
| 461570 | 32 | 4615D0 | `Plant::GetFreeMagnetItem` |
| 4615B0 | 6BF | 461610 | `Plant::MagnetShroomAttactItem` |
| 461C70 | B5 | 461CD0 | `Plant::DrawMagnetItemsOnTop` |
| 461D30 | 5FC | 461D90 | `Plant::UpdateMagnetShroom` |
| 462330 | 118 | 462390 | `Plant::FindGoldMagnetTarget` |
| 462450 | 118 | 4624B0 | `Plant::GoldMagnetFindTargets` |
| 462570 | AF | 4625D0 | `Plant::IsAGoldMagnetAboutToSuck` |
| 462620 | 36B | 462680 | `Plant::UpdateGoldMagnetShroom` |
| 462990 | 18B | 4629F0 | `Plant::RemoveEffects` |
| 462B20 | 153 | 462B80 | `Plant::Squish` |
| 462C80 | 465 | 462CE0 | `Plant::UpdateBowling` |
| 4630F0 | 2C4 | 463150 | `Plant::UpdateAbilities` |
| 4633C0 | 43 | 463420 | `Plant::IsPartOfUpgradableTo` |
| 463410 | 14F | 463470 | `Plant::IsUpgradableTo` |
| 463560 | 329 | 4635C0 | `Plant::UpdateReanimColor` |
| 463890 | 21 | 4638F0 | `Plant::IsInPlay` |
| 4638C0 | 513 | 463920 | `Plant::UpdateReanim` |
| 463DE0 | AA | 463E40 | `Plant::Update` |
| 463E90 | 38 | 463EF0 | `Plant::NotOnGround` |
| 463ED0 | 2FF | 463F30 | `Plant::AttachBlinkAnim` |
| 4641D0 | 157 | 464230 | `Plant::DoBlink` |
| 464330 | 79 | 464390 | `Plant::EndBlink` |
| 4643B0 | 63 | 464410 | `Plant::UpdateBlink` |
| 464420 | 1F5 | 464480 | `Plant::AnimateNuts` |
| 464620 | DC | 464680 | `Plant::AnimateGarlic` |
| 464700 | B2 | 464760 | `Plant::AnimatePumpkin` |
| 4647C0 | 586 | 464820 | `Plant::UpdateShooting` |
| 464D50 | 13F | 464DB0 | `Plant::Animate` |
| 464E90 | 14B | 464EF0 | `PlantFlowerPotHeightOffset` |
| 464FE0 | 33E | 465040 | `PlantDrawHeightOffset` |
| 465320 | DB | 465380 | `Plant::GetPeaHeadOffset` |
| 465400 | 214 | 465460 | `Plant::DrawMagnetItems` |
| 465620 | 40B | 465680 | `Plant::DrawShadow` |
| 465A30 | 618 | 465A90 | `Plant::Draw` |
| 466050 | 2D9 | 4660B0 | `Plant::DrawSeedType` |
| 466330 | 87 | 466390 | `Plant::MouseDown` |
| 4663C0 | 8A | 466420 | `Plant::IceZombies` |
| 466450 | FC | 4664B0 | `Plant::BurnRow` |
| 466550 | 9F | 4665B0 | `Plant::BlowAwayFliers` |
| 4665F0 | 4F | 466650 | `Plant::KillAllPlantsNearDoom` |
| 466640 | 4D6 | 4666A0 | `Plant::DoSpecial` |
| 466B20 | 118 | 466B80 | `Plant::ImitaterMorph` |
| 466C40 | B0 | 466CA0 | `Plant::UpdateImitater` |
| 466CF0 | AF | 466D50 | `Plant::CobCannonFire` |
| 466DA0 | 756 | 466E00 | `Plant::Fire` |
| 467560 | 2F0 | 4675C0 | `Plant::FindTargetZombie` |
| 467850 | F6 | 4678B0 | `Plant::DistanceToClosestZombie` |
| 467950 | 14C | 4679B0 | `Plant::Die` |
| 467AA0 | A9 | 467B00 | `Plant::GetCost` |
| 467BA0 | 1AF | 467C00 | `Plant::GetNameString` |
| 467D50 | 7D | 467DB0 | `Plant::GetToolTip` |
| 467DD0 | 2E | 467E30 | `Plant::GetRefreshTime` |
| 467E00 | 38 | 467E60 | `Plant::IsNocturnal` |
| 467E40 | 1A | 467EA0 | `Plant::IsAquatic` |
| 467E60 | 2E | 467EC0 | `Plant::IsUpgrade` |
| 467E90 | 96 | 467EF0 | `Plant::GetPlantRect` |
| 467F30 | 24A | 467F90 | `Plant::GetPlantAttackRect` |
| 468180 | 9B | 4681E0 | `Plant::PreloadPlantResources` |
| 468220 | 5F | 468280 | `Plant::PlayIdleAnim` |
| 468280 | 2F | 4682E0 | `Sexy::SexyVector2::Magnitude` |
| 4682B0 | 80 | 468310 | `PlayerInfo::SyncSummary` |
| 468330 | 1064 | 468390 | `PlayerInfo::SyncDetails` |
| 4693A0 | 1A1 | 469400 | `PlayerInfo::LoadDetails` |
| 469590 | 220 | 4695F0 | `PlayerInfo::SaveDetails` |
| 4697B0 | 123 | 469810 | `PlayerInfo::DeleteUserFiles` |
| 4698E0 | C0 | 469940 | `PlayerInfo::Reset` |
| 4699A0 | 59 | 469A00 | `PottedPlant::InitializePottedPlant` |
| 469A00 | 151 | 469A60 | `PoolEffect::PoolEffectInitialize` |
| 469B60 | E0 | 469BC0 | `PoolEffect::BilinearLookupFixedPoint` |
| 469C40 | 13E | 469CA0 | `PoolEffect::UpdateWaterEffect` |
| 469D80 | 8C3 | 469DE0 | `PoolEffect::PoolEffectDraw` |
| 46A650 | 9C | 46A6E0 | `ProfileMgr::ProfileMgr` |
| 46A6F0 | 27 | 46A780 | `` ProfileMgr::`scalar deleting destructor' `` |
| 46A720 | 5 | 46A7B0 | `std::map<std::string, PlayerInfo, Sexy::StringLessNoCase>::~map<std::string, PlayerInfo, Sexy::StringLessNoCase>` |
| 46A730 | 30 | 46A7C0 | `ProfileMgr::GetAnyProfile` |
| 46A760 | 37 | 46A7F0 | `ProfileMgr::Clear` |
| 46A7A0 | 1FF | 46A830 | `ProfileMgr::SyncState` |
| 46A9A0 | 18A | 46AA30 | `PlayerInfo::operator=` |
| 46AB30 | 171 | 46ABC0 | `ProfileMgr::Load` |
| 46ACF0 | 1E9 | 46AD80 | `ProfileMgr::Save` |
| 46AEE0 | 71 | 46AF70 | `ProfileMgr::DeleteProfile` |
| 46AF60 | 174 | 46AFF0 | `ProfileMgr::RenameProfile` |
| 46B0E0 | 43 | 46B170 | `std::pair<const std::string, PlayerInfo>::~pair<const std::string, PlayerInfo>` |
| 46B130 | C8 | 46B1C0 | `ProfileMgr::DeleteOldestProfile` |
| 46B200 | 72 | 46B290 | `ProfileMgr::GetProfile` |
| 46B280 | 1B4 | 46B310 | `ProfileMgr::AddProfile` |
| 46B440 | 16E | 46B4D0 | `std::map<std::string, PlayerInfo, Sexy::StringLessNoCase>::operator[]` |
| 46B5B0 | F5 | 46B640 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::insert` |
| 46B6B0 | 38F | 46B740 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::erase` |
| 46BA40 | 61 | 46BAD0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::find` |
| 46BAB0 | 5F | 46BB60 | `std::pair<const std::string, PlayerInfo>::pair<const std::string, PlayerInfo>` |
| 46BB10 | 17E | 46BBC0 | `PlayerInfo::PlayerInfo` |
| 46BC90 | 218 | 46BD40 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::insert` |
| 46BEB0 | 80 | 46BF60 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Erase` |
| 46BF30 | 1BA | 46BFE0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Insert` |
| 46C0F0 | 4F | 46C1A0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Lrotate` |
| 46C140 | 1F | 46C1F0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Max` |
| 46C160 | 1E | 46C210 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Min` |
| 46C180 | 53 | 46C230 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Rrotate` |
| 46C1E0 | 38 | 46C290 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Tidy` |
| 46C220 | C7 | 46C2D0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::erase` |
| 46C2F0 | 66 | 46C3A0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Lbound` |
| 46C360 | 81 | 46C410 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Buynode` |
| 46C400 | 6D | 46C4B0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::const_iterator::_Inc` |
| 46C470 | 3D | 46C520 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Buynode` |
| 46C4B0 | 8D | 46C560 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::const_iterator::_Dec` |
| 46C540 | 5E | 46C5F0 | `std::pair<const std::string, PlayerInfo>::pair<const std::string, PlayerInfo>` |
| 46C5A0 | 50 | 46C650 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Node>` |
| 46C5F0 | 45 | 46C6A0 | `Sexy::StringLessNoCase::operator()` |
| 46C640 | 3D | 46C6F0 | `FloatApproxEqual` |
| 46C680 | 362 | 46C730 | `Projectile::ProjectileInitialize` |
| 46C9F0 | 18E | 46CAA0 | `Projectile::FindCollisionTargetPlant` |
| 46CB80 | 105 | 46CC30 | `Projectile::PeaAboutToHitTorchwood` |
| 46CC90 | 13A | 46CD40 | `Projectile::FindCollisionTarget` |
| 46CDD0 | 20A | 46CE80 | `Projectile::CheckForCollision` |
| 46CFE0 | 33 | 46D090 | `Projectile::CantHitHighGround` |
| 46D020 | 117 | 46D0D0 | `Projectile::CheckForHighGround` |
| 46D140 | 3E | 46D1F0 | `Projectile::IsSplashDamage` |
| 46D180 | 76 | 46D230 | `Projectile::GetDamageFlags` |
| 46D200 | E0 | 46D2B0 | `Projectile::IsZombieHitBySplash` |
| 46D2E0 | F7 | 46D390 | `Projectile::DoSplashDamage` |
| 46D3E0 | 3FB | 46D490 | `Projectile::UpdateLobMotion` |
| 46D7E0 | 3D3 | 46D890 | `Projectile::UpdateNormalMotion` |
| 46DBC0 | B6 | 46DC70 | `Projectile::UpdateMotion` |
| 46DC80 | 2CA | 46DD30 | `Projectile::PlayImpactSound` |
| 46DF50 | 45F | 46E000 | `Projectile::DoImpact` |
| 46E3B0 | D6 | 46E460 | `Projectile::Update` |
| 46E490 | 372 | 46E540 | `Projectile::Draw` |
| 46E810 | 25C | 46E8C0 | `Projectile::DrawShadow` |
| 46EA70 | 9A | 46EB20 | `Projectile::Die` |
| 46EB10 | E8 | 46EBC0 | `Projectile::GetProjectileRect` |
| 46EC00 | 146 | 46ECB0 | `Projectile::ConvertToFireball` |
| 46ED50 | 74 | 46EE00 | `Projectile::ConvertToPea` |
| 46EDD0 | 7A | 46EE80 | `Sexy::SexyVector2::Normalize` |
| 46EE50 | 1F7 | 46EF00 | `ReanimatorCache::UpdateReanimationForVariation` |
| 46F050 | 177 | 46F100 | `ReanimatorCache::DrawReanimatorFrame` |
| 46F1D0 | A7 | 46F280 | `ReanimatorCache::MakeBlankMemoryImage` |
| 46F280 | 20F | 46F330 | `ReanimatorCache::MakeCachedMowerFrame` |
| 46F4A0 | 344 | 46F550 | `ReanimatorCache::MakeCachedPlantFrame` |
| 46F7F0 | 51A | 46F8A0 | `ReanimatorCache::MakeCachedZombieFrame` |
| 46FD10 | 103 | 46FDC0 | `ReanimatorCache::ReanimatorCacheInitialize` |
| 46FE20 | D2 | 46FED0 | `ReanimatorCache::ReanimatorCacheDispose` |
| 46FF00 | 156 | 46FFB0 | `ReanimatorCache::DrawCachedPlant` |
| 470060 | 5B | 470110 | `ReanimatorCache::DrawCachedMower` |
| 4700C0 | 4E | 470170 | `ReanimatorCache::DrawCachedZombie` |
| 470110 | 87 | 4701C0 | `TodList<ReanimCacheImageVariation>::AddHead` |
| 4701A0 | 34 | 470250 | `ReanimAtlas::ReanimAtlas` |
| 4701E0 | A7 | 470290 | `ReanimAtlasMakeBlankMemoryImage` |
| 470290 | 30 | 470340 | `sSortByNonIncreasingHeight` |
| 4702C0 | AF | 470370 | `ReanimAtlas::PickAtlasWidth` |
| 470370 | 93 | 470420 | `ReanimAtlas::ImageFits` |
| 470410 | BF | 4704C0 | `ReanimAtlas::ImageFindPlaceOnSide` |
| 4704D0 | F5 | 470580 | `ReanimAtlas::ArrangeImages` |
| 4705D0 | 243 | 470680 | `ReanimAtlas::ReanimAtlasCreate` |
| 470820 | 143 | 4708D0 | `std::_Sort<ReanimAtlasImage*, int, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 470970 | 43F | 470A20 | `std::_Unguarded_partition<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 470DB0 | 8E | 470E60 | `std::_Insertion_sort<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 470E40 | 1C5 | 470EF0 | `std::_Median<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 471010 | 4F | 4710C0 | `std::iter_swap<ReanimAtlasImage*, ReanimAtlasImage*>` |
| 471060 | 71 | 471110 | `std::_Make_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 4710E0 | 82 | 471190 | `std::_Sort_heap<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 471170 | D0 | 471220 | `std::_Adjust_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 471240 | 9D | 4712F0 | `std::_Push_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 4712E0 | 132 | 471390 | `std::_Rotate<ReanimAtlasImage*, int, ReanimAtlasImage>` |
| 471420 | 6B | 4714D0 | `std::_Pop_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |
| 471490 | 43 | 4452E0 | `AttacherInfo::~AttacherInfo` |
| 4714E0 | 2D | 471540 | `ReanimatorTransform::ReanimatorTransform` |
| 471510 | 38 | 471570 | `ReanimatorTransformConstructor` |
| 471550 | 1A | 4715B0 | `ReanimatorTrackConstructor` |
| 471570 | 1F | 4715D0 | `ReanimatorDefinitionConstructor` |
| 471590 | 1D5 | 4715F0 | `ReanimationLoadDefinition` |
| 471770 | B3 | 4717D0 | `ReanimationFreeDefinition` |
| 471830 | 85 | 471890 | `ReanimatorTrackInstance::ReanimatorTrackInstance` |
| 4718C0 | F8 | 471920 | `Reanimation::Reanimation` |
| 4719C0 | 35 | 471A20 | `Reanimation::~Reanimation` |
| 471A00 | 2F | 471A60 | `Reanimation::ReanimationInitializeType` |
| 471A30 | 70 | 471A90 | `ReanimationCreateAtlas` |
| 471AA0 | B5 | 471B00 | `Reanimation::ReanimationInitialize` |
| 471B60 | 285 | 471BC0 | `Reanimation::Update` |
| 471DF0 | 13E | 471E50 | `BlendTransform` |
| 471F30 | 8D | 471F90 | `Reanimation::GetCurrentTransform` |
| 471FC0 | D0 | 472020 | `Reanimation::GetTransformAtTime` |
| 472090 | 9C | 4720F0 | `Reanimation::MatrixFromTransform` |
| 472130 | 21A | 472190 | `Reanimation::ReanimBltMatrix` |
| 472350 | 7B2 | 4723B0 | `Reanimation::DrawTrack` |
| 472B10 | 86 | 472B70 | `Reanimation::GetCurrentTrackImage` |
| 472BA0 | 18D | 472C00 | `Reanimation::GetTrackMatrix` |
| 472D30 | A5 | 472D90 | `Reanimation::GetFrameTime` |
| 472DE0 | E1 | 472E40 | `Reanimation::DrawRenderGroup` |
| 472ED0 | 44 | 472F30 | `Reanimation::FindTrackIndex` |
| 472F20 | 50 | 472F80 | `Reanimation::AttachToAnotherReanimation` |
| 472F70 | 91 | 472FD0 | `Reanimation::GetTrackBasePoseMatrix` |
| 473010 | 93 | 473070 | `Reanimation::AttachParticleToTrack` |
| 4730B0 | C0 | 473110 | `Reanimation::GetAttachmentOverlayMatrix` |
| 473170 | AA | 4731D0 | `Reanimation::GetFramesForLayer` |
| 473220 | 39 | 473280 | `Reanimation::SetFramesForLayer` |
| 473260 | 44 | 4732C0 | `Reanimation::TrackExists` |
| 4732B0 | D5 | 473310 | `Reanimation::StartBlend` |
| 473390 | 7E | 4733F0 | `Reanimation::ReanimationDie` |
| 473410 | 18 | 473470 | `Reanimation::GetImageOverride` |
| 473430 | 1E | 473490 | `Reanimation::SetImageOverride` |
| 473450 | 44 | 4734B0 | `Reanimation::SetTruncateDisappearingFrames` |
| 4734A0 | 86 | 473500 | `ReanimationHolder::~ReanimationHolder` |
| 473530 | 46 | 473590 | `ReanimationHolder::AllocReanimation` |
| 473580 | 16A | 4735E0 | `ReanimatorEnsureDefinitionLoaded` |
| 4736F0 | 11F | 473750 | `ReanimatorLoadDefinitions` |
| 473810 | 59 | 473870 | `ReanimatorFreeDefinitions` |
| 473870 | 53 | 4738D0 | `Reanimation::GetTrackVelocity` |
| 4738D0 | 4A | 473930 | `Reanimation::IsTrackShowing` |
| 473920 | 57 | 473980 | `Reanimation::ShowOnlyTrack` |
| 473980 | 52 | 4739E0 | `Reanimation::AssignRenderGroupToTrack` |
| 4739E0 | 92 | 473A40 | `Reanimation::AssignRenderGroupToPrefix` |
| 473A80 | 86 | 473AE0 | `Reanimation::PropogateColorToAttachments` |
| 473B10 | 79 | 473B70 | `Reanimation::ShouldTriggerTimedEvent` |
| 473B90 | 6A | 473BF0 | `Reanimation::PlayReanim` |
| 473C00 | 24D | 473C60 | `Reanimation::ParseAttacherTrack` |
| 473E50 | 1F8 | 473EB0 | `Reanimation::AttacherSynchWalkSpeed` |
| 474050 | 4FA | 4740B0 | `Reanimation::UpdateAttacherTrack` |
| 474550 | 31 | 4745B0 | `Reanimation::IsAnimPlaying` |
| 474590 | 54 | 4745F0 | `Reanimation::FindSubReanim` |
| 4745F0 | 2E | 474650 | `DataArray<Reanimation>::~DataArray<Reanimation>` |
| 474620 | 74 | 474680 | `DataArray<Reanimation>::DataArrayAlloc` |
| 4746A0 | 26 | 46A6B0 | `_floorf` |
| 4746D0 | 34E | 474700 | `Sexy::ExtractResourcesByName` |
| 474A20 | 8 | 474A50 | `std::map<std::string, int>::~map<std::string, int>` |
| 474A30 | 693 | 474A60 | `Sexy::ExtractDelayLoad_AlmanacResources` |
| 4750E0 | 99 | 475110 | `Sexy::ExtractDelayLoad_AwardScreenResources` |
| 4751A0 | 14D | 4751D0 | `Sexy::ExtractDelayLoad_Background1Resources` |
| 475310 | 14D | 475340 | `Sexy::ExtractDelayLoad_Background2Resources` |
| 475480 | 14D | 4754B0 | `Sexy::ExtractDelayLoad_Background3Resources` |
| 4755F0 | 201 | 475620 | `Sexy::ExtractDelayLoad_Background4Resources` |
| 475810 | F3 | 475840 | `Sexy::ExtractDelayLoad_Background5Resources` |
| 475920 | F3 | 475950 | `Sexy::ExtractDelayLoad_Background6Resources` |
| 475A30 | 14D | 475A60 | `Sexy::ExtractDelayLoad_BackgroundUnsoddedResources` |
| 475BA0 | 30F | 475BD0 | `Sexy::ExtractDelayLoad_ChallengeScreenResources` |
| 475ED0 | 454 | 475F00 | `Sexy::ExtractDelayLoad_CreditsResources` |
| 476340 | 99 | 476370 | `Sexy::ExtractDelayLoad_GreenHouseGardenResources` |
| 476400 | 99 | 476430 | `Sexy::ExtractDelayLoad_GreenHouseOverlayResources` |
| 4764C0 | 99 | 4764F0 | `Sexy::ExtractDelayLoad_MushroomGardenResources` |
| 476580 | 8AF | 4765B0 | `Sexy::ExtractDelayLoad_StoreResources` |
| 476E50 | 8 | 476E80 | `Sexy::ExtractDelayLoad_TreeOfWisdomResources` |
| 476E60 | 99 | 476E90 | `Sexy::ExtractDelayLoad_ZombieFinalNoteResources` |
| 476F20 | 99 | 476F50 | `Sexy::ExtractDelayLoad_ZombieNoteResources` |
| 476FE0 | 99 | 477010 | `Sexy::ExtractDelayLoad_ZombieNote1Resources` |
| 4770A0 | 99 | 4770D0 | `Sexy::ExtractDelayLoad_ZombieNote2Resources` |
| 477160 | 99 | 477190 | `Sexy::ExtractDelayLoad_ZombieNote3Resources` |
| 477220 | 99 | 477250 | `Sexy::ExtractDelayLoad_ZombieNote4Resources` |
| 4772E0 | 99 | 477310 | `Sexy::ExtractDelayLoad_ZombieNoteHelpResources` |
| 4773A0 | 14D | 4773D0 | `Sexy::ExtractDelayLoad_ZombiquariumResources` |
| 477510 | 14D | 477540 | `Sexy::ExtractInitResources` |
| 477680 | 313 | 4776B0 | `Sexy::ExtractLoaderBarResources` |
| 4779B0 | 548 | 4779E0 | `Sexy::ExtractLoadingFontsResources` |
| 477F20 | 5A2B | 477F50 | `Sexy::ExtractLoadingImagesResources` |
| 47D970 | 21F9 | 47D9A0 | `Sexy::ExtractLoadingSoundsResources` |
| 47FB90 | 14F | 47FBC0 | `GetIdByVariable` |
| 47FCE0 | 78 | 47FD10 | `std::_Tree<std::_Tmap_traits<std::string, int>>::find` |
| 47FD60 | 7B | 47FD90 | `std::map<int, int>::operator[]` |
| 47FDE0 | 35 | 47FE10 | `std::_Tree<std::_Tmap_traits<int, int>>::clear` |
| 47FE20 | 73 | 47FE50 | `std::_Tree<std::_Tmap_traits<int, int>>::find` |
| 47FEA0 | 1D | 46BB40 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::const_iterator::operator==` |
| 47FEC0 | 28 | 47FED0 | `std::less<std::string>::operator()` |
| 47FEF0 | 38 | 47FF00 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Tidy` |
| 47FF30 | 1C6 | 47FF40 | `std::_Tree<std::_Tmap_traits<int, int>>::insert` |
| 480100 | 37 | 480110 | `std::_Tree<std::_Tmap_traits<int, int>>::lower_bound` |
| 480140 | 35 | 4428A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Erase` |
| 480180 | 46 | 480150 | `std::_Tree<std::_Tmap_traits<int, int>>::_Tidy` |
| 4801D0 | 15F | 4801A0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::insert` |
| 480330 | C7 | 480300 | `std::_Tree<std::_Tmap_traits<std::string, int>>::erase` |
| 480400 | 1E5 | 4803D0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Insert` |
| 4805F0 | 8A | 4805C0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Lbound` |
| 480680 | B2 | 480650 | `std::_Tree<std::_Tmap_traits<int, int>>::insert` |
| 480740 | B7 | 480710 | `std::_Tree<std::_Tmap_traits<int, int>>::erase` |
| 480800 | 212 | 4807D0 | `std::_Tree<std::_Tmap_traits<int, int>>::_Insert` |
| 480A20 | 2E0 | 4809F0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::erase` |
| 480D00 | 37 | 480CD0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Buynode` |
| 480D40 | 99 | 480D10 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Buynode` |
| 480DF0 | 2C2 | 480DC0 | `std::_Tree<std::_Tmap_traits<int, int>>::erase` |
| 4810C0 | 45 | 481090 | `std::_Tree<std::_Tmap_traits<int, int>>::_Lrotate` |
| 481110 | 49 | 4810E0 | `std::_Tree<std::_Tmap_traits<int, int>>::_Rrotate` |
| 481160 | 56 | 481170 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Erase` |
| 4811C0 | 13 | 4811F0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Min` |
| 4811E0 | 4E | 514E50 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Node>` |
| 481230 | 9A | 4813D0 | `SaveGameContext::SyncBytes` |
| 4812D0 | 46 | 481470 | `SaveGameContext::SyncInt` |
| 481320 | 9C | 4814C0 | `SaveGameContext::SyncReanimationDef` |
| 4813C0 | 89 | 481560 | `SaveGameContext::SyncParticleDef` |
| 481450 | 91 | 4815F0 | `SaveGameContext::SyncTrailDef` |
| 4814F0 | 76 | 481690 | `SaveGameContext::SyncImage` |
| 481570 | AA | 481710 | `SyncDataIDList` |
| 481620 | BB | 4817C0 | `SyncParticleEmitter` |
| 4816E0 | 6D | 481880 | `SyncParticleSystem` |
| 481750 | DE | 4818F0 | `SyncReanimation` |
| 481830 | 30C | 4819D0 | `SyncBoard` |
| 481B40 | 2FC | 481CE0 | `FixBoardAfterLoad` |
| 481E40 | DC | 481FE0 | `LawnLoadGame` |
| 481F20 | 5 | 4820C0 | `SaveGameContext::~SaveGameContext` |
| 481F30 | B5 | 4820D0 | `LawnSaveGame` |
| 481FF0 | EE | 482190 | `SyncDataArray<Zombie>` |
| 4820E0 | EE | 482280 | `SyncDataArray<Plant>` |
| 4821D0 | EE | 482370 | `SyncDataArray<Projectile>` |
| 4822C0 | EE | 482460 | `SyncDataArray<Coin>` |
| 4823B0 | F1 | 482550 | `SyncDataArray<LawnMower>` |
| 4824B0 | EB | 482740 | `SyncDataArray<TodParticleSystem>` |
| 4825A0 | EE | 482830 | `SyncDataArray<TodParticleEmitter>` |
| 482690 | EE | 482920 | `SyncDataArray<TodParticle>` |
| 482780 | EE | 482650 | `SyncDataArray<GridItem>` |
| 482870 | EE | 482A10 | `SyncDataArray<Attachment>` |
| 482960 | 1D9 | 482B00 | `ImitaterDialog::ImitaterDialog` |
| 482B40 | 4A | 482CE0 | `` ImitaterDialog::`scalar deleting destructor' `` |
| 482B90 | 9B | 482D30 | `ImitaterDialog::SeedHitTest` |
| 482C30 | 7A | 482DD0 | `ImitaterDialog::UpdateCursor` |
| 482CB0 | 15 | 482E50 | `ImitaterDialog::Update` |
| 482CD0 | 43 | 482E70 | `ImitaterDialog::GetSeedPosition` |
| 482D20 | 16A | 482EC0 | `ImitaterDialog::Draw` |
| 482E90 | 233 | 483030 | `ImitaterDialog::ShowToolTip` |
| 4830D0 | FF | 483270 | `ImitaterDialog::MouseDown` |
| 4831D0 | BCF | 483380 | `SeedChooserScreen::SeedChooserScreen` |
| 483DA0 | 1E | 483F50 | `` SeedChooserScreen::`scalar deleting destructor' `` |
| 483DC0 | 2AB | 483F70 | `SeedChooserScreen::CrazyDavePickSeeds` |
| 484070 | 1D6 | 484220 | `SeedChooserScreen::Has7Rows` |
| 484250 | 71 | 484400 | `SeedChooserScreen::GetSeedPositionInChooser` |
| 4842D0 | 41 | 484480 | `SeedChooserScreen::GetSeedPositionInBank` |
| 484320 | 10B | 4844D0 | `SeedChooserScreen::~SeedChooserScreen` |
| 484430 | 34 | 4845E0 | `SeedChooserScreen::SeedNotRecommendedToPick` |
| 484470 | 1F | 484620 | `SeedChooserScreen::SeedNotAllowedToPick` |
| 484490 | 41 | 484640 | `SeedChooserScreen::SeedNotAllowedDuringTrial` |
| 4844E0 | 59F | 484690 | `SeedChooserScreen::Draw` |
| 484A80 | 396 | 484C30 | `SeedChooserScreen::UpdateViewLawn` |
| 484E20 | 69 | 484FD0 | `SeedChooserScreen::LandFlyingSeed` |
| 484E90 | 151 | 485040 | `SeedChooserScreen::UpdateCursor` |
| 484FF0 | 19D | 4851A0 | `SeedChooserScreen::Update` |
| 485190 | 29 | 485340 | `SeedChooserScreen::DisplayRepickWarningDialog` |
| 4851C0 | 54 | 485370 | `SeedChooserScreen::FlyersAreComing` |
| 485220 | 4E | 4853D0 | `SeedChooserScreen::FlyProtectionCurrentlyPlanted` |
| 485270 | 1D9 | 485420 | `SeedChooserScreen::CheckSeedUpgrade` |
| 485450 | 3A4 | 485600 | `SeedChooserScreen::OnStartButton` |
| 485800 | 1F8 | 4859B0 | `SeedChooserScreen::PickRandomSeeds` |
| 485A00 | 1D0 | 485BB0 | `SeedChooserScreen::ButtonDepress` |
| 485BD0 | 96 | 485D80 | `SeedChooserScreen::SeedHitTest` |
| 485C70 | 62 | 485E20 | `SeedChooserScreen::FindSeedInBank` |
| 485CE0 | 19B | 485E90 | `SeedChooserScreen::ClickedSeedInBank` |
| 485E80 | 11C | 486030 | `SeedChooserScreen::ClickedSeedInChooser` |
| 485FA0 | 4A8 | 486150 | `SeedChooserScreen::ShowToolTip` |
| 486450 | 26 | 486600 | `SeedChooserScreen::CancelLawnView` |
| 486480 | A7 | 486630 | `SeedChooserScreen::MouseUp` |
| 486530 | 8C | 4866E0 | `SeedChooserScreen::UpdateImitaterButton` |
| 4865C0 | 56A | 486770 | `SeedChooserScreen::MouseDown` |
| 486B30 | 33 | 486CE0 | `SeedChooserScreen::PickedPlantType` |
| 486B70 | 15C | 486D20 | `SeedChooserScreen::CloseSeedChooser` |
| 486CD0 | 14 | 486E80 | `SeedChooserScreen::KeyDown` |
| 486CF0 | 68 | 486EA0 | `SeedChooserScreen::KeyChar` |
| 486D60 | 154 | 486F10 | `SeedChooserScreen::UpdateAfterPurchase` |
| 486EC0 | 113 | 487070 | `SeedPacket::PickNextSlotMachineSeed` |
| 486FE0 | BF | 487190 | `SeedPacket::FlashIfReady` |
| 4870A0 | 12A | 487250 | `SeedPacket::Update` |
| 4871D0 | 36E | 487380 | `SeedPacketDrawSeed` |
| 487540 | B2C | 4876F0 | `DrawSeedPacket` |
| 488070 | 2DA | 488220 | `SeedPacket::Draw` |
| 488350 | 8F | 488500 | `SeedPacket::CanPickUp` |
| 4883E0 | 92B | 488590 | `SeedPacket::MouseDown` |
| 488D10 | C4 | 488EC0 | `SeedPacket::WasPlanted` |
| 488DE0 | 63 | 488F90 | `SeedPacket::MouseHitTest` |
| 488E50 | 622 | 489000 | `SeedBank::SeedBank` |
| 489480 | 33B | 489630 | `SeedBank::Draw` |
| 4897C0 | A1 | 489970 | `SeedBank::MouseHitTest` |
| 489870 | 2B | 489A20 | `SeedBank::ContainsPoint` |
| 4898A0 | 6E | 489A50 | `SeedBank::AddSeed` |
| 489910 | 55 | 489AC0 | `SeedBank::RemoveSeed` |
| 489970 | 22 | 489B20 | `SeedBank::GetNumSeedsOnConveyorBelt` |
| 4899A0 | 113 | 489B50 | `SeedPacket::SetPacketType` |
| 489AC0 | 53 | 489C70 | `SeedBank::UpdateConveyorBelt` |
| 489B20 | 78 | 489CD0 | `SeedBank::UpdateWidth` |
| 489BA0 | 4F | 489D50 | `SeedBank::RefreshAllPackets` |
| 489BF0 | 10 | 448C80 | `GameSelectorOverlay::Draw` |
| 489C00 | 862 | 489DA0 | `StoreScreen::StoreScreen` |
| 48A470 | 1E | 48A610 | `` StoreScreen::`scalar deleting destructor' `` |
| 48A490 | 125 | 48A630 | `StoreScreen::~StoreScreen` |
| 48A5C0 | 168 | 48A760 | `StoreScreen::GetStoreItemType` |
| 48A730 | 61 | 48A8D0 | `StoreScreen::IsFullVersionOnly` |
| 48A7A0 | 86 | 48A940 | `StoreScreen::IsComingSoon` |
| 48A830 | FB | 48A9D0 | `StoreScreen::IsItemSoldOut` |
| 48A930 | 178 | 48AAD0 | `StoreScreen::IsItemUnavailable` |
| 48AAB0 | 520 | 48AC50 | `StoreScreen::DrawItemIcon` |
| 48AFD0 | 34E | 48B170 | `StoreScreen::DrawItem` |
| 48B320 | 56B | 48B4C0 | `StoreScreen::Draw` |
| 48B890 | 6E | 48BA30 | `StoreScreen::DrawOverlay` |
| 48B900 | 25 | 48BAA0 | `StoreScreen::SetBubbleText` |
| 48B930 | 2D5 | 48BAD0 | `StoreScreen::UpdateMouse` |
| 48BC90 | 121 | 48BE30 | `StoreScreen::StorePreLoad` |
| 48BDC0 | 3F0 | 48BF60 | `StoreScreen::Update` |
| 48C1B0 | 51 | 48C350 | `StoreScreen::AddedToManager` |
| 48C210 | 5E | 48C3B0 | `StoreScreen::RemovedFromManager` |
| 48C270 | 2B | 48C410 | `StoreScreen::ButtonPress` |
| 48C2A0 | 88 | 48C440 | `StoreScreen::IsPageShown` |
| 48C330 | 112 | 48C4D0 | `StoreScreen::ButtonDepress` |
| 48C450 | 21 | 48C5F0 | `StoreScreen::KeyChar` |
| 48C480 | A4 | 48C620 | `StoreScreen::GetItemCost` |
| 48C5A0 | 804 | 48C740 | `StoreScreen::PurchaseItem` |
| 48CDB0 | 1DD | 48CF50 | `StoreScreen::AdvanceCrazyDaveDialog` |
| 48CF90 | 1AC | 48D130 | `StoreScreen::MouseDown` |
| 48D140 | BB | 48D2E0 | `StoreScreen::EnableButtons` |
| 48D200 | 10A | 48D3A0 | `StoreScreen::SetupForIntro` |
| 48D310 | 1F4 | 48D4B0 | `TitleScreen::TitleScreen` |
| 48D510 | 1E | 48D6B0 | `` TitleScreen::`scalar deleting destructor' `` |
| 48D530 | 5E | 48D6D0 | `TitleScreen::~TitleScreen` |
| 48D590 | 574 | 48D730 | `TitleScreen::Draw` |
| 48DB10 | 8EB | 48DCB0 | `TitleScreen::Update` |
| 48E400 | 23 | 48E5A0 | `TitleScreen::AddedToManager` |
| 48E430 | 23 | 48E5D0 | `TitleScreen::RemovedFromManager` |
| 48E460 | 17 | 48E600 | `TitleScreen::ButtonPress` |
| 48E480 | 25 | 48E620 | `TitleScreen::ButtonDepress` |
| 48E4B0 | 37 | 48E650 | `TitleScreen::MouseDown` |
| 48E4F0 | 5D | 48E690 | `TitleScreen::KeyDown` |
| 48E550 | A02 | 4A59B0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |
| 48EF60 | F53 | 48F9C0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |
| 48FEC0 | 1872 | 490920 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |
| 491740 | 17C1 | 4921A0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |
| 492F10 | 2236 | 493970 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |
| 495150 | 18CE | 495BB0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |
| 496A20 | 2346 | 497480 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |
| 498D70 | E3B | 4997D0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |
| 499BB0 | 1674 | 49A610 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |
| 49B230 | F19 | 49BC90 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |
| 49C150 | 1841 | 49CBB0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |
| 49D9A0 | 180C | 49E400 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |
| 49F1B0 | 21DF | 49FC10 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |
| 4A1390 | 1915 | 4A1DF0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |
| 4A2CB0 | 2293 | 4A3710 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |
| 4A4F50 | 12C5 | 48E6F0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |
| 4A6220 | D09 | 4A63C0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |
| 4A6F30 | C96 | 4A70D0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0_ADDITIVE` |
| 4A7BD0 | 16B7 | 4A7D70 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |
| 4A9290 | 166D | 4A9430 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1_ADDITIVE` |
| 4AA900 | 15F1 | 4AAAA0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |
| 4ABF00 | 14E8 | 4AC0A0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0_ADDITIVE` |
| 4AD3F0 | 2042 | 4AD590 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |
| 4AF440 | 1F97 | 4AF5E0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1_ADDITIVE` |
| 4B13E0 | 16CE | 4B1580 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |
| 4B2AB0 | 1671 | 4B2C50 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0_ADDITIVE` |
| 4B4130 | 2118 | 4B42D0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |
| 4B6250 | 2100 | 4B63F0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1_ADDITIVE` |
| 4B8350 | C6F | 4B84F0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |
| 4B8FC0 | BCF | 4B9160 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0_ADDITIVE` |
| 4B9B90 | 14C7 | 4B9D30 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |
| 4BB060 | 1470 | 4BB200 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1_ADDITIVE` |
| 4BC4D0 | D05 | 4BC670 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |
| 4BD1E0 | CBD | 4BD380 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0_ADDITIVE` |
| 4BDEA0 | 16C1 | 4BE040 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |
| 4BF570 | 164A | 4BF710 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1_ADDITIVE` |
| 4C0BC0 | 161C | 4C0D60 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |
| 4C21E0 | 153A | 4C2380 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0_ADDITIVE` |
| 4C3720 | 2047 | 4C38C0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |
| 4C5770 | 1EAE | 4C5910 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1_ADDITIVE` |
| 4C7620 | 1701 | 4C77C0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |
| 4C8D30 | 16A2 | 4C8ED0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0_ADDITIVE` |
| 4CA3E0 | 2178 | 4CA580 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |
| 4CC560 | 1FF9 | 4CC700 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1_ADDITIVE` |
| 4CE560 | A66 | 4CE700 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |
| 4CEFD0 | 1384 | 4CF170 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |
| 4D0360 | E48 | 4D0500 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |
| 4D11B0 | D5B | 4D1350 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND0_ADDITIVE` |
| 4D1F10 | 17C7 | 4D20B0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |
| 4D36E0 | 16B4 | 4D3880 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND1_ADDITIVE` |
| 4D4DA0 | 172B | 4D4F40 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |
| 4D64D0 | 15A9 | 4D6670 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND0_ADDITIVE` |
| 4D7A80 | 21A7 | 4D7C20 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |
| 4D9C30 | 2015 | 4D9DD0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND1_ADDITIVE` |
| 4DBC50 | 183B | 4DBDF0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |
| 4DD490 | 1704 | 4DD630 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND0_ADDITIVE` |
| 4DEBA0 | 228E | 4DED40 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |
| 4E0E30 | 2175 | 4E0FD0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND1_ADDITIVE` |
| 4E2FB0 | D7C | 4E3150 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |
| 4E3D30 | CB5 | 4E3ED0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND0_ADDITIVE` |
| 4E49F0 | 1608 | 4E4B90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |
| 4E6000 | 151B | 4E61A0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND1_ADDITIVE` |
| 4E7520 | E4B | 4E76C0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |
| 4E8370 | D95 | 4E8510 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND0_ADDITIVE` |
| 4E9110 | 17DC | 4E92B0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |
| 4EA8F0 | 16E0 | 4EAA90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND1_ADDITIVE` |
| 4EBFD0 | 176E | 4EC170 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |
| 4ED740 | 1584 | 4ED8E0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND0_ADDITIVE` |
| 4EECD0 | 21C4 | 4EEE70 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |
| 4F0EA0 | 1F69 | 4F1040 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND1_ADDITIVE` |
| 4F2E10 | 1864 | 4F2FB0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |
| 4F4680 | 1765 | 4F4820 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND0_ADDITIVE` |
| 4F5DF0 | 2285 | 4F5F90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |
| 4F8080 | 205D | 4F8220 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND1_ADDITIVE` |
| 4FA0E0 | A66 | 4FA280 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |
| 4FAB50 | 1384 | 4FACF0 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |
| 4FBEE0 | DC3 | 4FC080 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |
| 4FCCB0 | 1702 | 4FCE50 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |
| 4FE3C0 | 1617 | 4FE560 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |
| 4FF9E0 | 20F4 | 4FFB80 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |
| 501AE0 | 1706 | 501C80 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |
| 5031F0 | 213E | 503390 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |
| 505330 | D06 | 5054D0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |
| 506040 | 1529 | 5061E0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |
| 507570 | D9F | 507710 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |
| 508310 | 171C | 5084B0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |
| 509A30 | 165B | 509BD0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |
| 50B090 | 20B9 | 50B230 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |
| 50D150 | 1715 | 50D2F0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |
| 50E870 | 21A3 | 50EA10 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |
| 510A20 | 5DB | 510BC0 | `Tod_SWTri_AddAllDrawTriFuncs` |
| 511000 | A6 | 5111A0 | `Sexy::ResourceManager::BaseRes::~BaseRes` |
| 5110B0 | 94 | 511250 | `Sexy::ResourceManager::ImageRes::ImageRes` |
| 511150 | 1E | 5112F0 | `` Sexy::ResourceManager::BaseRes::`scalar deleting destructor' `` |
| 511170 | 1F | 511310 | `` Sexy::ResourceManager::ImageRes::`scalar deleting destructor' `` |
| 511190 | 81 | 511330 | `Sexy::ResourceManager::BaseRes::BaseRes` |
| 511220 | 114 | 5113C0 | `Sexy::ResourceManager::ImageRes::~ImageRes` |
| 511340 | 2C | 5114E0 | `TodGetCurrentLevelName` |
| 511370 | 3 | 511510 | `TodAppHasUsedCheatKeys` |
| 511380 | 47 | 511520 | `TodPickArrayItemFromWeightedArray` |
| 5113D0 | 4A | 511570 | `TodPickFromWeightedGridArray` |
| 511420 | E6 | 5115C0 | `TodCalcSmoothWeight` |
| 511510 | 133 | 5116B0 | `TodPickFromSmoothArray` |
| 511650 | CB | 5117F0 | `TodUpdateSmoothArrayPick` |
| 511720 | 21 | 5118C0 | `TodCurveS` |
| 511750 | 73 | 5118F0 | `TodCurveInvQuadS` |
| 5117D0 | 38 | 511970 | `TodCurveBounce` |
| 511810 | 145 | 5119B0 | `TodCurveEvaluate` |
| 511990 | 64 | 511B30 | `TodCurveEvaluateClamped` |
| 511A00 | 4D | 511BA0 | `TodAnimateCurveFloatTime` |
| 511A50 | 42 | 511BF0 | `TodAnimateCurveFloat` |
| 511AA0 | 69 | 511C40 | `TodAnimateCurve` |
| 511B10 | 29 | 511CB0 | `RandRangeFloat` |
| 511B40 | A7 | 511CE0 | `TodDrawString` |
| 511BF0 | BB | 511D90 | `TodDrawImageCelScaled` |
| 511CB0 | 71B | 511E50 | `TodDrawStringMatrix` |
| 5123D0 | 51 | 512570 | `TodDrawImageCelF` |
| 512430 | 7F | 5125D0 | `TodScaleRotateTransformMatrix` |
| 5124B0 | 16C | 512650 | `TodBltMatrix` |
| 512620 | BC | 5127C0 | `TodDrawImageCelCenterScaledF` |
| 5126E0 | C9 | 512880 | `TodDrawImageCelScaledF` |
| 5127B0 | B2 | 512950 | `TodDrawImageScaledF` |
| 512870 | A8 | 512A10 | `TodDrawImageCenterScaledF` |
| 512920 | 19B | 512AC0 | `AverageNearByPixels` |
| 512AC0 | 9D | 512C60 | `FixPixelsOnAlphaEdgeForBlending` |
| 512B60 | 118 | 512D00 | `SexyMatrix3Inverse` |
| 512C80 | FC | 512E20 | `SexyMatrix3Multiply` |
| 512D80 | 5B | 512F20 | `GetFlashingColor` |
| 512DE0 | 94 | 512F80 | `ColorAdd` |
| 512E80 | 2E | 513020 | `ColorComponentMultiply` |
| 512EB0 | CF | 513050 | `ColorsMultiply` |
| 512F80 | 14 | 513120 | `TodLoadResources` |
| 512FA0 | EB | 513140 | `TodResourceManager::TodLoadResources` |
| 513090 | C8 | 513230 | `TodResourceManager::AddImageToMap` |
| 513160 | 22 | 513300 | `std::allocator<std::string>::destroy` |
| 513190 | 23B | 513330 | `TodResourceManager::TodLoadNextResource` |
| 5133D0 | 8B | 513570 | `FindGlobalAllocator` |
| 513460 | 52 | 513600 | `FreeGlobalAllocators` |
| 5134C0 | BF | 513660 | `TodReplaceString` |
| 513580 | C8 | 513720 | `TodReplaceNumberString` |
| 513650 | B2 | 5137F0 | `TodIsPointInPolygon` |
| 513710 | 68 | 5138B0 | `std::_Tree<std::_Tmap_traits<char, int>>::find` |
| 513780 | 91 | 513920 | `std::map<char, Sexy::TRect<int>>::operator[]` |
| 513820 | 26 | 5139C0 | `std::vector<int>::~vector<int>` |
| 513850 | F8 | 5139F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::insert` |
| 513950 | 15F | 513AF0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::insert` |
| 513AB0 | 1D | 513C50 | `std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>::operator!=` |
| 513AD0 | 3AB | 513C70 | `std::string::replace` |
| 513E80 | 1C0 | 514020 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::insert` |
| 514040 | 1DC | 5141E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Insert` |
| 514220 | 1DC | 5143C0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Insert` |
| 514400 | DC | 5145D0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::insert` |
| 5144E0 | 1E9 | 5146B0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Insert` |
| 5146D0 | 4C | 5148A0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Lrotate` |
| 514720 | 50 | 5148F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Rrotate` |
| 514770 | 8B | 514940 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Buynode` |
| 514820 | 4C | 5149F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Lrotate` |
| 514870 | 50 | 514A40 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Rrotate` |
| 5148C0 | 96 | 514A90 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Buynode` |
| 514970 | 24 | 5145A0 | `std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>::operator++` |
| 5149A0 | 4C | 514B40 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Lrotate` |
| 5149F0 | 50 | 514B90 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Rrotate` |
| 514A40 | 4D | 514BE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Buynode` |
| 514A90 | 77 | 514C30 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::const_iterator::_Dec` |
| 514B10 | 77 | 481210 | `std::_Tree<std::_Tmap_traits<std::string, int>>::const_iterator::_Dec` |
| 514B90 | 61 | 481290 | `std::_Tree<std::_Tmap_traits<std::string, int>>::const_iterator::_Inc` |
| 514C00 | 1C | 514CB0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Max` |
| 514C20 | 1C | 4811D0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Max` |
| 514C40 | 77 | 514CD0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::const_iterator::_Dec` |
| 514CC0 | 61 | 514D50 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::const_iterator::_Inc` |
| 514D30 | 1C | 514DC0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Max` |
| 514D50 | 13 | 514DE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Min` |
| 514D70 | 4B | 514E00 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Node>` |
| 514DC0 | 4F | 4564E0 | `std::_Allocate<std::_List_nod<std::string>::_Node>` |
| 514E10 | 2D | 514EA0 | `TodErrorMessageBox` |
| 514E40 | 9E | 514ED0 | `FoleyTypeData::FoleyTypeData` |
| 514EE0 | 6D | 514F70 | `SoundSystemReleaseFinishedInstances` |
| 514F50 | 3C | 514FE0 | `SoundSystemHasFoleyPlayedTooRecently` |
| 514F90 | 216 | 515020 | `TodFoley::PlayFoleyPitch` |
| 5151B0 | 44 | 515240 | `TodFoley::PlayFoley` |
| 515200 | 40 | 515290 | `TodFoley::StopFoley` |
| 515240 | 11B | 5152D0 | `TodFoley::GamePause` |
| 515360 | 67 | 5153F0 | `TodFoley::CancelPausedFoley` |
| 5153D0 | 40 | 515460 | `TodFoley::ApplyMusicVolume` |
| 515410 | B3 | 5154A0 | `TodFoley::RehookupSoundWithMusicVolume` |
| 5154D0 | 36 | 515560 | `TodFoley::IsFoleyPlaying` |
| 515510 | 1C | 5155A0 | `ParticleFieldConstructor` |
| 515530 | 52 | 5155C0 | `TodEmitterDefinitionConstructor` |
| 515590 | 19 | 515620 | `TodParticleDefinitionConstructor` |
| 5155B0 | 697 | 515640 | `TodParticleLoadADef` |
| 515C50 | 144 | 515CE0 | `TodParticleLoadDefinitions` |
| 515DA0 | 5B | 515E30 | `TodParticleFreeDefinitions` |
| 515E00 | DF | 515E90 | `TodParticleSystem::TodParticleInitializeFromDef` |
| 515EE0 | 14D | 515F70 | `TodParticleEmitter::TodEmitterInitialize` |
| 516030 | 93 | 5160C0 | `TodParticleSystem::ParticleSystemDie` |
| 5160D0 | 686 | 516160 | `TodParticleEmitter::SpawnParticle` |
| 516760 | 2F | 5167F0 | `FloatTrackEvaluateFromLastTime` |
| 516790 | 524 | 516820 | `TodParticleEmitter::UpdateParticleField` |
| 516CE0 | FC | 516D70 | `TodParticleEmitter::UpdateSystemField` |
| 516DE0 | 8C | 516E70 | `TodParticleEmitter::CrossFadeParticleToName` |
| 516E70 | 260 | 516F00 | `TodParticleEmitter::UpdateParticle` |
| 5170D0 | 155 | 517160 | `TodParticleEmitter::UpdateSpawning` |
| 517230 | 37 | 5172C0 | `TodParticleEmitter::DeleteNonCrossFading` |
| 517270 | 6B | 517300 | `TodParticleEmitter::DeleteAll` |
| 5172E0 | 6D | 517370 | `TodParticleSystem::Update` |
| 517350 | A6 | 5173E0 | `TodParticleEmitter::CrossFadeParticle` |
| 517400 | BE | 517490 | `TodParticleEmitter::DeleteParticle` |
| 5174C0 | 147 | 517550 | `TodParticleEmitter::Update` |
| 517610 | 776 | 5176A0 | `TodParticleEmitter::GetRenderParams` |
| 517D90 | 3E5 | 517E20 | `RenderParticle` |
| 518180 | 15C | 518210 | `TodParticleEmitter::DrawParticle` |
| 5182E0 | 2D | 518370 | `TodParticleSystem::Draw` |
| 518310 | 99 | 5183A0 | `TodParticleEmitter::Draw` |
| 5183B0 | 40 | 518440 | `TodParticleSystem::SystemMove` |
| 5183F0 | DA | 518480 | `TodParticleEmitter::SystemMove` |
| 5184D0 | 65 | 518560 | `TodParticleSystem::OverrideColor` |
| 518540 | 29 | 5185D0 | `TodParticleSystem::OverrideExtraAdditiveDraw` |
| 518570 | 29 | 518600 | `TodParticleSystem::OverrideImage` |
| 5185A0 | 31 | 518630 | `TodParticleSystem::OverrideScale` |
| 5185E0 | 51 | 518670 | `TodParticleSystem::FindEmitterDefByName` |
| 518640 | BF | 5186D0 | `TodParticleEmitter::CrossFadeEmitter` |
| 518700 | DC | 518790 | `TodParticleSystem::CrossFade` |
| 5187E0 | 8A | 518870 | `TodParticleHolder::~TodParticleHolder` |
| 518870 | 9B | 518900 | `TodParticleHolder::InitializeHolder` |
| 518910 | C4 | 5189A0 | `TodParticleHolder::DisposeHolder` |
| 5189E0 | 5D | 518A70 | `TodParticleHolder::AllocParticleSystem` |
| 518A40 | 71 | 518AD0 | `TodList<ParticleID>::AddHead` |
| 518AC0 | 33 | 518B50 | `TodList<ParticleEmitterID>::RemoveAll` |
| 518B00 | 8B | 518B90 | `DataArray<TodParticleSystem>::DataArrayAlloc` |
| 518B90 | 8E | 518C20 | `DataArray<TodParticleEmitter>::DataArrayAlloc` |
| 518C20 | 7B | 518CB0 | `DataArray<TodParticle>::DataArrayAlloc` |
| 518CA0 | 28 | 518D30 | `DataArray<TodParticle>::DataArrayTryToGet` |
| 518CD0 | 70 | 518D60 | `GetPakPtr` |
| 518D40 | 6B | 518DD0 | `p_fopen` |
| 518DB0 | 11C | 518E40 | `TodStringListReadName` |
| 518ED0 | 45 | 518F60 | `TodStringRemoveReturnChars` |
| 518F20 | C6 | 518FB0 | `TodStringListReadValue` |
| 518FF0 | 1B9 | 519080 | `TodStringListReadItems` |
| 5191B0 | 141 | 519240 | `TodStringListReadFile` |
| 519300 | 73 | 519390 | `TodStringListLoad` |
| 519380 | 10B | 519410 | `TodStringListFind` |
| 519490 | AE | 519520 | `TodStringTranslate` |
| 519540 | E8 | 5195D0 | `TodStringTranslate` |
| 519630 | ED | 5196C0 | `TodStringListExists` |
| 519720 | BC | 5197B0 | `TodWriteStringSetFormat` |
| 5197E0 | 2C9 | 519870 | `TodWriteString` |
| 519AC0 | 4E4 | 519B50 | `TodDrawStringWrappedHelper` |
| 519FB0 | 102 | 51A040 | `TodDrawStringWrapped` |
| 51A0C0 | 27 | 51A150 | `std::wstring::~wstring` |
| 51A0F0 | 78 | 51A180 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::find` |
| 51A170 | 1F4 | 51A200 | `std::string::replace` |
| 51A370 | 4F | 51A400 | `std::wstring::_Tidy` |
| 51A3C0 | 8A | 51A450 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Lbound` |
| 51A450 | 1B | 51A4E0 | `_wmemcpy_s` |
| 51A470 | 23 | 51A500 | `std::wstring::_Eos` |
| 51A4A0 | 1D4 | 51A530 | `ToolTipWidget::GetLines` |
| 51A680 | 1BB | 51A710 | `ToolTipWidget::CalculateSize` |
| 51A840 | 7E | 51A8D0 | `ToolTipWidget::SetLabel` |
| 51A8C0 | 7D | 51A950 | `ToolTipWidget::SetTitle` |
| 51A940 | 7E | 51A9D0 | `ToolTipWidget::SetWarningText` |
| 51A9C0 | 3E0 | 51AA50 | `ToolTipWidget::Draw` |
| 51ADA0 | 39 | 51B050 | `std::vector<std::string>::~vector<std::string>` |
| 51ADE0 | 21 | 51AE30 | `std::vector<std::string>::size` |
| 51AE10 | 38 | 51AE60 | `std::vector<std::string>::operator[]` |
| 51AE50 | A6 | 51AEA0 | `std::vector<std::string>::push_back` |
| 51AF00 | B1 | 51AF50 | `std::vector<std::string>::insert` |
| 51AFC0 | 3C | 51B010 | `std::vector<std::string>::_Buy` |
| 51B000 | 26 | 51B090 | `std::vector<std::string>::_Ufill` |
| 51B030 | 202 | 51B0C0 | `std::vector<std::string>::_Insert_n` |
| 51B340 | 70 | 51B3D0 | `std::vector<std::string>::_Xlen` |
| 51B3C0 | 55 | 51B450 | `std::_Allocate<std::string>` |
| 51B420 | 23 | 51B4B0 | `std::vector<std::string>::_Umove<std::string*>` |
| 51B450 | 1C | 51B4E0 | `std::fill<std::string*, std::string>` |
| 51B470 | 4E | 51B500 | `stdext::_Unchecked_move_backward<std::string*, std::string*>` |
| 51B4C0 | 6B | 51B550 | `std::_Uninit_fill_n<std::string*, unsigned int, std::string, std::allocator<std::string>>` |
| 51B560 | 39 | 51B5F0 | `std::_Destroy_range<std::string, std::allocator<std::string>>` |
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
| 538420 | 14A | 5384A0 | `Sexy::WidgetManager::WidgetManager` |
| 538570 | 1E | 5385F0 | `` Sexy::WidgetManager::`scalar deleting destructor' `` |
| 538590 | 4A | 538610 | `Sexy::WidgetManager::~WidgetManager` |
| 5385E0 | 78 | 538660 | `Sexy::WidgetManager::DisableWidget` |
| 538660 | 20 | 5386E0 | `Sexy::WidgetManager::GetWidgetFlags` |
| 538680 | 23 | 538700 | `Sexy::WidgetManager::GetAnyWidgetAt` |
| 5386B0 | 20 | 538730 | `Sexy::WidgetManager::GetWidgetAt` |
| 5386D0 | 33 | 538750 | `Sexy::WidgetManager::DoMouseUps` |
| 538710 | 1FE | 538790 | `Sexy::WidgetManager::FlushDeferredOverlayWidgets` |
| 538910 | 69 | 538990 | `Sexy::WidgetManager::DoMouseUps` |
| 538980 | 57 | 538A00 | `Sexy::WidgetManager::RemapMouse` |
| 5389E0 | 25 | 538A60 | `Sexy::WidgetManager::MouseEnter` |
| 538A10 | 25 | 538A90 | `Sexy::WidgetManager::MouseLeave` |
| 538A40 | DA | 538AC0 | `Sexy::WidgetManager::SetBaseModal` |
| 538B20 | 7B | 538BA0 | `Sexy::WidgetManager::AddBaseModal` |
| 538BA0 | 10 | 538C20 | `Sexy::WidgetManager::AddBaseModal` |
| 538BB0 | E1 | 538C30 | `Sexy::WidgetManager::RemoveBaseModal` |
| 538CA0 | 62 | 538D20 | `Sexy::WidgetManager::Resize` |
| 538D10 | 58 | 538D90 | `Sexy::WidgetManager::SetFocus` |
| 538D70 | 25 | 538DF0 | `Sexy::WidgetManager::GotFocus` |
| 538DA0 | 51 | 538E20 | `Sexy::WidgetManager::LostFocus` |
| 538E00 | 2C | 538E80 | `Sexy::WidgetManager::InitModalFlags` |
| 538E30 | 286 | 538EB0 | `Sexy::WidgetManager::DrawScreen` |
| 5390C0 | 2D | 539140 | `Sexy::WidgetManager::UpdateFrame` |
| 5390F0 | 2D | 539170 | `Sexy::WidgetManager::UpdateFrameF` |
| 539120 | 17 | 5391A0 | `Sexy::WidgetManager::RemovePopupCommandWidget` |
| 539140 | A6 | 5391C0 | `Sexy::WidgetManager::MousePosition` |
| 5391F0 | 6F | 539270 | `Sexy::WidgetManager::RehupMouse` |
| 539260 | A9 | 5392E0 | `Sexy::WidgetManager::MouseUp` |
| 539310 | 107 | 539390 | `Sexy::WidgetManager::MouseDown` |
| 539420 | 37 | 5394A0 | `Sexy::WidgetManager::MouseMove` |
| 539460 | DF | 5394E0 | `Sexy::WidgetManager::MouseDrag` |
| 539540 | 2E | 5395C0 | `Sexy::WidgetManager::MouseExit` |
| 539570 | 20 | 5395F0 | `Sexy::WidgetManager::MouseWheel` |
| 539590 | 49 | 539610 | `Sexy::WidgetManager::KeyChar` |
| 5395E0 | 33 | 539660 | `Sexy::WidgetManager::KeyDown` |
| 539620 | 41 | 5396A0 | `Sexy::WidgetManager::KeyUp` |
| 539670 | 85 | 5396F0 | `Sexy::Widget::Widget` |
| 539700 | 40 | 5397A0 | `Sexy::Widget::~Widget` |
| 539740 | DF | 5397E0 | `Sexy::Widget::WidgetRemovedHelper` |
| 539820 | 5 | 5398C0 | `Sexy::Widget::IsPointVisible` |
| 539830 | 2F | 5398D0 | `Sexy::Widget::SetVisible` |
| 539860 | 12 | 539900 | `Sexy::Widget::DrawOverlay` |
| 539880 | 95 | 539920 | `Sexy::Widget::SetColors` |
| 539920 | 99 | 5399C0 | `Sexy::Widget::SetColors` |
| 5399C0 | 74 | 539A60 | `Sexy::Widget::SetColor` |
| 539A40 | 68 | 539AE0 | `Sexy::Widget::GetColor` |
| 539AB0 | 7C | 539B50 | `Sexy::Widget::GetColor` |
| 539B30 | 5F | 539BD0 | `Sexy::Widget::Resize` |
| 539B90 | 22 | 539C30 | `Sexy::Widget::Resize` |
| 539BC0 | 1F | 539C60 | `Sexy::Widget::Move` |
| 539BE0 | 4 | 539C80 | `Sexy::Widget::WantsFocus` |
| 539BF0 | 74 | 539C90 | `Sexy::Widget::SetDisabled` |
| 539C70 | 5 | 539D10 | `Sexy::Widget::GotFocus` |
| 539C80 | 5 | 539D20 | `Sexy::Widget::LostFocus` |
| 539C90 | 5 | 539D30 | `Sexy::Widget::Update` |
| 539CA0 | 46 | 539D40 | `Sexy::Widget::KeyDown` |
| 539CF0 | 28 | 539DA0 | `Sexy::Widget::ShowFinger` |
| 539D20 | 56 | 539DD0 | `Sexy::Widget::MouseDown` |
| 539D80 | 3 | 539E30 | `Sexy::Widget::MouseDown` |
| 539D90 | 3 | 539E40 | `Sexy::Widget::MouseUp` |
| 539DA0 | 68 | 539E50 | `Sexy::Widget::MouseUp` |
| 539E10 | 73 | 539EC0 | `Sexy::Widget::WriteCenteredLine` |
| 539E90 | 110 | 539F40 | `Sexy::Widget::WriteCenteredLine` |
| 539FA0 | 46 | 53A050 | `Sexy::Widget::WriteString` |
| 539FF0 | 37 | 53A0A0 | `Sexy::Widget::WriteWordWrapped` |
| 53A030 | 1D | 53A0E0 | `Sexy::Widget::GetWordWrappedHeight` |
| 53A050 | 1F | 53A100 | `Sexy::Widget::GetNumDigits` |
| 53A070 | 104 | 53A120 | `Sexy::Widget::WriteNumberFromStrip` |
| 53A180 | 37 | 53A230 | `Sexy::Widget::Contains` |
| 53A1C0 | 36 | 53A270 | `Sexy::Widget::GetInsetRect` |
| 53A200 | 203 | 53A2B0 | `Sexy::Widget::Layout` |
| 53A460 | 64 | 53A510 | `Sexy::Slider::Slider` |
| 53A4D0 | 1E | 539780 | `` Sexy::Widget::`scalar deleting destructor' `` |
| 53A4F0 | 46 | 53A580 | `Sexy::Slider::SetValue` |
| 53A540 | 3 | 543290 | `std::codecvt_base::do_always_noconv` |
| 53A550 | 367 | 53A5D0 | `Sexy::Slider::Draw` |
| 53A8C0 | 10E | 53A940 | `Sexy::Slider::MouseDown` |
| 53A9D0 | CB | 53AA50 | `Sexy::Slider::MouseMove` |
| 53AAA0 | EC | 53AB20 | `Sexy::Slider::MouseDrag` |
| 53AB90 | 3A | 53AC10 | `Sexy::Slider::MouseUp` |
| 53ABD0 | 17 | 53AC50 | `Sexy::Slider::MouseLeave` |
| 53ABF0 | 5 | 53EF40 | `Sexy::Checkbox::MouseDown` |
| 53AC00 | 11F | 53AC70 | `Sexy::ListWidget::ListWidget` |
| 53AD20 | 1E | 53AD90 | `` Sexy::ListWidget::`scalar deleting destructor' `` |
| 53AD40 | 85 | 53ADB0 | `Sexy::ListWidget::~ListWidget` |
| 53ADD0 | 32 | 53AE40 | `Sexy::ListWidget::RemovedFromManager` |
| 53AE10 | 239 | 53AE80 | `Sexy::ListWidget::GetSortKey` |
| 53B050 | 4A1 | 53B0C0 | `Sexy::ListWidget::Sort` |
| 53B500 | 7B | 53B570 | `Sexy::ListWidget::GetStringAt` |
| 53B580 | 9D | 53B5F0 | `Sexy::ListWidget::Resize` |
| 53B620 | 460 | 53B690 | `Sexy::ListWidget::AddLine` |
| 53BA80 | 64 | 53BAF0 | `Sexy::ListWidget::SetLine` |
| 53BAF0 | 27 | 53BB60 | `Sexy::ListWidget::GetLineCount` |
| 53BB20 | D7 | 53BB90 | `Sexy::ListWidget::GetLineIdx` |
| 53BC00 | 2A | 53BC70 | `Sexy::ListWidget::SetColor` |
| 53BC30 | 5 | 53BCA0 | `Sexy::ListWidget::SetColor` |
| 53BC40 | B7 | 53BCB0 | `Sexy::ListWidget::SetLineColor` |
| 53BD00 | 1C4 | 53BD70 | `Sexy::ListWidget::RemoveLine` |
| 53BED0 | 1BE | 53BF40 | `Sexy::ListWidget::RemoveAll` |
| 53C090 | E2 | 53C100 | `Sexy::ListWidget::GetOptimalWidth` |
| 53C180 | 55 | 53C1F0 | `Sexy::ListWidget::GetOptimalHeight` |
| 53C1E0 | 43 | 53C250 | `Sexy::ListWidget::OrderInManagerChanged` |
| 53C230 | 48F | 53C2A0 | `Sexy::ListWidget::Draw` |
| 53C6C0 | 41 | 53C730 | `Sexy::ListWidget::ScrollPosition` |
| 53C710 | 2F | 53C780 | `Sexy::ListWidget::SetHilite` |
| 53C740 | EA | 53C7B0 | `Sexy::ListWidget::MouseMove` |
| 53C830 | 36 | 53C8A0 | `Sexy::ListWidget::MouseDown` |
| 53C870 | 4C | 53C8E0 | `Sexy::ListWidget::MouseLeave` |
| 53C8C0 | 3E | 53C930 | `Sexy::ListWidget::SetSelect` |
| 53C900 | 5D | 53C970 | `Sexy::ListWidget::MouseWheel` |
| 53C960 | E | 53C9D0 | `Sexy::Insets::Insets` |
| 53C970 | 16 | 5643F0 | `Sexy::Color::Color` |
| 53C990 | 51 | 53C9E0 | `Sexy::HyperlinkWidget::HyperlinkWidget` |
| 53C9F0 | 1A0 | 53CA60 | `Sexy::HyperlinkWidget::Draw` |
| 53CB90 | 12 | 53CC00 | `Sexy::HyperlinkWidget::MouseEnter` |
| 53CBB0 | 12 | 53CC20 | `Sexy::HyperlinkWidget::MouseLeave` |
| 53CBD0 | 12B | 53CC40 | `Sexy::EditWidget::EditWidget` |
| 53CD00 | 1E | 53CD70 | `` Sexy::EditWidget::`scalar deleting destructor' `` |
| 53CD20 | 116 | 53CD90 | `Sexy::EditWidget::~EditWidget` |
| 53CE40 | 89 | 53CEB0 | `Sexy::EditWidget::ClearWidthCheckFonts` |
| 53CED0 | 78 | 53CF40 | `Sexy::EditWidget::AddWidthCheckFont` |
| 53CF50 | 66 | 53CFC0 | `Sexy::EditWidget::SetText` |
| 53CFC0 | C1 | 53D030 | `Sexy::EditWidget::GetDisplayString` |
| 53D090 | 30 | 53D100 | `Sexy::EditWidget::Resize` |
| 53D0C0 | 4B | 53D130 | `Sexy::EditWidget::SetFont` |
| 53D110 | 526 | 53D180 | `Sexy::EditWidget::Draw` |
| 53D640 | 78 | 53D6B0 | `Sexy::EditWidget::UpdateCaretPos` |
| 53D6C0 | 5F | 53D730 | `Sexy::EditWidget::GotFocus` |
| 53D720 | 3F | 53D790 | `Sexy::EditWidget::LostFocus` |
| 53D760 | 5E | 53D7D0 | `Sexy::EditWidget::Update` |
| 53D7C0 | 1D4 | 53D830 | `Sexy::EditWidget::EnforceMaxPixels` |
| 53D9A0 | 35 | 53DA10 | `Sexy::EditWidget::IsPartOfWord` |
| 53D9E0 | EA8 | 53DA50 | `Sexy::EditWidget::ProcessKey` |
| 53E890 | 47 | 53E900 | `Sexy::EditWidget::KeyDown` |
| 53E8E0 | 14 | 53E950 | `Sexy::EditWidget::KeyChar` |
| 53E900 | 146 | 53E970 | `Sexy::EditWidget::GetCharAt` |
| 53EA50 | 1F1 | 53EAC0 | `Sexy::EditWidget::FocusCursor` |
| 53EC50 | 61 | 53ECC0 | `Sexy::EditWidget::MouseDown` |
| 53ECC0 | 65 | 53ED30 | `Sexy::EditWidget::MouseUp` |
| 53ED30 | E6 | 53EDA0 | `Sexy::EditWidget::HiliteWord` |
| 53EE20 | 4F | 53EE90 | `Sexy::EditWidget::MouseDrag` |
| 53EE70 | 10 | 53EEE0 | `Sexy::EditWidget::MouseEnter` |
| 53EE80 | D | 53EEF0 | `Sexy::EditWidget::MouseLeave` |
| 53EE90 | 39 | 53EF00 | `Sexy::EditWidget::MarkDirty` |
| 53EED0 | D5 | 53EF50 | `Sexy::Checkbox::Checkbox` |
| 53EFB0 | 39 | 53F030 | `Sexy::Checkbox::SetChecked` |
| 53EFF0 | 7 | 53F070 | `Sexy::Checkbox::IsChecked` |
| 53F000 | 13C | 53F080 | `Sexy::Checkbox::Draw` |
| 53F140 | 38 | 53F1C0 | `Sexy::Checkbox::MouseDown` |
| 53F180 | 138 | 53F200 | `Sexy::ButtonWidget::ButtonWidget` |
| 53F2C0 | 95 | 53F340 | `Sexy::ButtonWidget::~ButtonWidget` |
| 53F360 | 2A | 53F3E0 | `Sexy::ButtonWidget::SetFont` |
| 53F390 | 1B | 53F410 | `Sexy::ButtonWidget::IsButtonDown` |
| 53F3B0 | 1A | 53F430 | `Sexy::ButtonWidget::HaveButtonImage` |
| 53F3D0 | 50 | 53F450 | `Sexy::ButtonWidget::DrawButtonImage` |
| 53F420 | 658 | 53F4A0 | `Sexy::ButtonWidget::Draw` |
| 53FA80 | 30 | 53FB00 | `Sexy::ButtonWidget::SetDisabled` |
| 53FAB0 | AA | 53FB30 | `Sexy::ButtonWidget::MouseEnter` |
| 53FB60 | D2 | 53FBE0 | `Sexy::ButtonWidget::MouseLeave` |
| 53FC40 | 25 | 53FCC0 | `Sexy::ButtonWidget::MouseMove` |
| 53FC70 | 28 | 53FCF0 | `Sexy::ButtonWidget::MouseDown` |
| 53FCA0 | 36 | 53FD20 | `Sexy::ButtonWidget::MouseUp` |
| 53FCE0 | D8 | 53FD60 | `Sexy::ButtonWidget::Update` |
| 53FDC0 | 515 | 53FE40 | `Sexy::Dialog::Dialog` |
| 5402E0 | 1E | 540360 | `` Sexy::Dialog::`scalar deleting destructor' `` |
| 540300 | 12E | 540380 | `Sexy::Dialog::~Dialog` |
| 540430 | 86 | 5404B0 | `Sexy::Dialog::SetColor` |
| 5404C0 | 41 | 540540 | `Sexy::Dialog::SetButtonFont` |
| 540510 | 2A | 540590 | `Sexy::Dialog::SetHeaderFont` |
| 540540 | 2A | 5405C0 | `Sexy::Dialog::SetLinesFont` |
| 540570 | 157 | 5405F0 | `Sexy::Dialog::EnsureFonts` |
| 5406D0 | 191 | 540750 | `Sexy::Dialog::GetPreferredHeight` |
| 540870 | 30C | 5408F0 | `Sexy::Dialog::Draw` |
| 540B80 | 3B | 540C00 | `Sexy::Dialog::AddedToManager` |
| 540BC0 | 3B | 540C40 | `Sexy::Dialog::RemovedFromManager` |
| 540C00 | 31 | 540C80 | `Sexy::Dialog::OrderInManagerChanged` |
| 540C40 | 146 | 540CC0 | `Sexy::Dialog::Resize` |
| 540D90 | 39 | 540E10 | `Sexy::Dialog::MouseDown` |
| 540DD0 | 10B | 540E50 | `Sexy::Dialog::MouseDrag` |
| 540EE0 | 24 | 540F60 | `Sexy::Dialog::MouseUp` |
| 540F10 | 5 | 540F90 | `Sexy::Dialog::Update` |
| 540F20 | 7 | 540FA0 | `Sexy::Dialog::IsModal` |
| 540F30 | 60 | 540FB0 | `Sexy::Dialog::WaitForResult` |
| 540F90 | 2C | 541010 | `Sexy::Dialog::ButtonPress` |
| 540FC0 | 33 | 541040 | `Sexy::Dialog::ButtonDepress` |
| 541000 | 86 | 541080 | `Sexy::DialogButton::DialogButton` |
| 541090 | 1E | 53CA40 | `` Sexy::ButtonWidget::`scalar deleting destructor' `` |
| 5410B0 | 3D6 | 541110 | `Sexy::DialogButton::Draw` |
| 541490 | 4A | 541540 | `std::list<Sexy::Widget*>::insert` |
| 5414E0 | 76 | 456A00 | `Sexy::TRect<int>::Intersection` |
| 541560 | 1F | 541960 | `std::vector<Sexy::DataElement*>::operator[]` |
| 541580 | 59 | 5415C0 | `std::vector<int>::push_back` |
| 5415E0 | 5D | 541620 | `std::vector<int>::erase` |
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
| 541DB0 | 23 | 59C600 | `std::vector<Sexy::DataElement*>::_Ufill` |
| 541DE0 | AF | 541ED0 | `std::vector<Sexy::Color>::resize` |
| 541E90 | 44 | 541F80 | `std::vector<Sexy::Color>::erase` |
| 541EE0 | 49 | 541FD0 | `std::vector<Sexy::Color>::_Buy` |
| 541F30 | 1A5 | 542020 | `std::vector<Sexy::Color>::_Insert_n` |
| 542180 | 21 | 542270 | `std::vector<Sexy::Color>::_Ufill` |
| 5421B0 | 1A | 5422A0 | `std::list<Sexy::EditWidget::WidthCheck>::_Buynode` |
| 5421D0 | 9A | 542300 | `std::list<Sexy::Widget*>::_Incsize` |
| 542270 | 6C | 5423A0 | `std::vector<std::pair<Sexy::Widget*, int>>::erase` |
| 5422E0 | 47 | 542410 | `std::list<Sexy::PreModalInfo>::_Buynode` |
| 542330 | 9A | 542460 | `std::list<Sexy::PreModalInfo>::_Incsize` |
| 5423D0 | 228 | 542500 | `std::vector<int>::_Insert_n` |
| 542600 | 75 | 542730 | `std::vector<int>::_Xlen` |
| 542680 | 7B | 5427B0 | `std::vector<Sexy::Color>::_Xlen` |
| 542700 | 9A | 542830 | `std::list<Sexy::EditWidget::WidthCheck>::_Incsize` |
| 5427A0 | 36 | 5428D0 | `stdext::unchecked_copy<Sexy::Color*, Sexy::Color*>` |
| 5427E0 | 2E | 542940 | `std::vector<std::string>::_Ucopy<std::_Vector_const_iterator<std::string>>` |
| 542810 | 24 | 542970 | `stdext::unchecked_copy<std::string*, std::string*>` |
| 542840 | 23 | 5429A0 | `std::vector<std::string>::_Ucopy<std::string*>` |
| 542870 | 21 | 542910 | `std::vector<Sexy::Color>::_Ucopy<Sexy::Color*>` |
| 5428A0 | 24 | 5429D0 | `std::fill<Sexy::Color*, Sexy::Color>` |
| 5428D0 | 3B | 542A00 | `stdext::_Unchecked_move_backward<Sexy::Color*, Sexy::Color*>` |
| 542910 | 4B | 5A0940 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, char>>::_Node>` |
| 542960 | 4A | 542B90 | `std::_Copy_opt<std::string*, std::string*>` |
| 5429B0 | 2B | 542BE0 | `std::_Uninit_fill_n<Sexy::Color*, unsigned int, Sexy::Color, std::allocator<Sexy::Color>>` |
| 5429E0 | 2B | 542C10 | `std::_Uninit_copy<Sexy::Color*, Sexy::Color*, std::allocator<Sexy::Color>>` |
| 542A10 | 71 | 542C40 | `std::_Uninit_copy<const std::string*, std::string*, std::allocator<std::string>>` |
| 542AC0 | 71 | 542CF0 | `std::_Uninit_copy<std::string*, std::string*, std::allocator<std::string>>` |
| 542B70 | 1B | 542DA0 | `_wmemmove_s` |
| 542B90 | 27 | 542DC0 | `std::char_traits<wchar_t>::_Move_s` |
| 542BC0 | 6B | 542DF0 | `std::runtime_error::runtime_error` |
| 542C30 | E | 542E60 | `std::runtime_error::what` |
| 542C40 | CA | 542EC0 | `std::_Locinfo::_Locinfo` |
| 542D10 | D3 | 542F90 | `std::_Locinfo::~_Locinfo` |
| 542DF0 | 2E | 543070 | `std::_Locinfo::_Getctype` |
| 542E20 | 71 | 5430A0 | `std::runtime_error::runtime_error` |
| 542EA0 | 36 | 543120 | `std::locale::id::operator unsigned int` |
| 542EE0 | 29 | 543160 | `std::locale::facet::_Incref` |
| 542F10 | 3C | 543190 | `std::locale::facet::_Decref` |
| 542F50 | 4C | 5431D0 | `std::locale::~locale` |
| 542FA0 | 3A | 543220 | `std::locale::_Getfacet` |
| 542FE0 | 1F | 543260 | `` std::locale::facet::`scalar deleting destructor' `` |
| 543000 | 7 | 543280 | `std::codecvt_base::~codecvt_base` |
| 543010 | 6 | 5432A0 | `std::codecvt_base::do_encoding` |
| 543020 | FB | 5432B0 | `std::ctype<char>::ctype<char>` |
| 543120 | 72 | 5433B0 | `std::ctype<char>::_Getcat` |
| 5431A0 | 31 | 543430 | `std::ctype<char>::_Init` |
| 5431E0 | 15 | 543470 | `std::ctype<char>::do_tolower` |
| 543200 | 30 | 543490 | `std::ctype<char>::do_tolower` |
| 543230 | 15 | 5434C0 | `std::ctype<char>::do_toupper` |
| 543250 | 30 | 5434E0 | `std::ctype<char>::do_toupper` |
| 543280 | 7 | 543510 | `std::ctype<char>::do_widen` |
| 543290 | 22 | 543520 | `std::ctype<char>::do_widen` |
| 5432C0 | 36 | 543550 | `std::ctype<char>::_Do_widen_s` |
| 543300 | 7 | 543590 | `std::ctype<char>::do_narrow` |
| 543310 | 27 | 5435A0 | `std::ctype<char>::do_narrow` |
| 543340 | 36 | 5435D0 | `std::ctype<char>::_Do_narrow_s` |
| 543380 | 45 | 543610 | `` std::ctype<char>::`scalar deleting destructor' `` |
| 5433D0 | 32 | 543660 | `std::ios_base::failure::~failure` |
| 543410 | 12B | 5436A0 | `std::ios_base::clear` |
| 543540 | 36 | 5437D0 | `std::ios_base::getloc` |
| 543580 | 81 | 543810 | `std::ios_base::_Init` |
| 543610 | 47 | 542E70 | `` std::runtime_error::`scalar deleting destructor' `` |
| 543660 | 19 | 5438A0 | `std::ios_base::failure::failure` |
| 543680 | 28 | 558050 | `` std::basic_ios<char>::`scalar deleting destructor' `` |
| 5436B0 | 9 | 5438C0 | `Sexy::MTAutoDisallowRand::~MTAutoDisallowRand` |
| 5436C0 | 18 | 5438D0 | `std::_Fputc<char>` |
| 5436E0 | A | 5438F0 | `Sexy::AutoCrit::~AutoCrit` |
| 5436F0 | 9A | 543900 | `GetPakPtr` |
| 543790 | 60 | 5439A0 | `p_fopen` |
| 5437F0 | 32 | 543A00 | `p_fclose` |
| 543830 | 29 | 543A40 | `p_fseek` |
| 543860 | 26 | 543A70 | `p_ftell` |
| 543890 | 2E | 543AA0 | `p_fread` |
| 5438C0 | 3C | 543AD0 | `GetSHGetFolderPath` |
| 543900 | E2C | 543B10 | `Sexy::SexyAppBase::SexyAppBase` |
| 544730 | 1E | 544940 | `` Sexy::SexyAppBase::`scalar deleting destructor' `` |
| 544750 | 8 | 544960 | `std::map<int, Sexy::Dialog*>::~map<int, Sexy::Dialog*>` |
| 544760 | 8 | 544970 | `std::set<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>::~set<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>` |
| 544770 | 8 | 544980 | `std::map<std::pair<std::string, std::string>, Sexy::SharedImage>::~map<std::pair<std::string, std::string>, Sexy::SharedImage>` |
| 544780 | 8 | 544990 | `std::map<std::string, std::wstring>::~map<std::string, std::wstring>` |
| 544790 | 8 | 5449A0 | `std::map<std::string, bool>::~map<std::string, bool>` |
| 5447A0 | 8 | 5449B0 | `std::map<std::string, double>::~map<std::string, double>` |
| 5447B0 | 8 | 5449C0 | `std::map<std::string, std::vector<std::string>>::~map<std::string, std::vector<std::string>>` |
| 5447C0 | B2F | 5449D0 | `Sexy::SexyAppBase::~SexyAppBase` |
| 5452F0 | 199 | 545500 | `ChangeDisplayWindowEnumProc` |
| 545490 | 15 | 5456A0 | `Sexy::SexyAppBase::ClearUpdateBacklog` |
| 5454B0 | 7 | 5456C0 | `Sexy::SexyAppBase::IsScreenSaver` |
| 5454C0 | C | 5456D0 | `Sexy::SexyAppBase::AppCanRestore` |
| 5454D0 | 517 | 5456E0 | `Sexy::SexyAppBase::ReadDemoBuffer` |
| 5459F0 | 3 | 545C00 | `` `public: bool __thiscall Sexy::SexyAppBase::ReadDemoBuffer(std::string &)'::`5'::AutoFile::AutoFile `` |
| 545A00 | A | 545C10 | `` `public: bool __thiscall Sexy::SexyAppBase::ReadDemoBuffer(std::string &)'::`5'::AutoFile::~AutoFile `` |
| 545A10 | 21D | 545C20 | `Sexy::SexyAppBase::WriteDemoBuffer` |
| 545C30 | B0 | 545E40 | `Sexy::SexyAppBase::DemoSyncBuffer` |
| 545CE0 | 9E | 545EF0 | `Sexy::SexyAppBase::DemoSyncString` |
| 545D80 | 74 | 545F90 | `Sexy::SexyAppBase::DemoSyncBool` |
| 545E00 | 88 | 546010 | `Sexy::SexyAppBase::NewDialog` |
| 545E90 | 4F | 5460A0 | `Sexy::SexyAppBase::DoDialog` |
| 545EE0 | 64 | 5460F0 | `Sexy::SexyAppBase::GetDialog` |
| 545F50 | 163 | 546160 | `Sexy::SexyAppBase::KillDialog` |
| 5460C0 | 16 | 5462D0 | `Sexy::SexyAppBase::KillDialog` |
| 5460E0 | 18 | 5462F0 | `Sexy::SexyAppBase::KillDialog` |
| 546100 | 7 | 546310 | `Sexy::SexyAppBase::GetDialogCount` |
| 546110 | 109 | 546320 | `Sexy::SexyAppBase::AddDialog` |
| 546220 | 19 | 546430 | `Sexy::SexyAppBase::AddDialog` |
| 546240 | 43 | 546450 | `Sexy::SexyAppBase::DialogButtonPress` |
| 546290 | 43 | 5464A0 | `Sexy::SexyAppBase::DialogButtonDepress` |
| 5462E0 | A | 5464F0 | `Sexy::SexyAppBase::URLOpenFailed` |
| 5462F0 | 1D | 546500 | `Sexy::SexyAppBase::URLOpenSucceeded` |
| 546310 | B0 | 546520 | `Sexy::SexyAppBase::OpenURL` |
| 5463C0 | 175 | 5465D0 | `Sexy::SexyAppBase::GetProductVersion` |
| 546540 | 28 | 546750 | `Sexy::SexyAppBase::WaitForLoadingThread` |
| 546570 | 4C0 | 546780 | `Sexy::SexyAppBase::TakeScreenshot` |
| 546A30 | 27DD | 546C40 | `Sexy::SexyAppBase::DumpProgramInfo` |
| 549230 | 1E | 549440 | `` std::basic_fstream<char>::`vbase destructor' `` |
| 549250 | 38 | 549460 | `std::multimap<int, Sexy::MemoryImage*, std::greater<int>>::~multimap<int, Sexy::MemoryImage*, std::greater<int>>` |
| 549290 | 4C | 5494A0 | `Sexy::SexyAppBase::GetLoadingThreadProgress` |
| 5492E0 | 3C2 | 5494F0 | `Sexy::SexyAppBase::RegistryWrite` |
| 5496B0 | 31 | 5498C0 | `Sexy::SexyAppBase::RegistryWriteString` |
| 5496F0 | 12 | 549900 | `Sexy::SexyAppBase::RegistryWriteInteger` |
| 549710 | 1F | 549920 | `Sexy::SexyAppBase::RegistryWriteBoolean` |
| 549730 | 34E | 549940 | `Sexy::SexyAppBase::WriteToRegistry` |
| 549A80 | 2BF | 549C90 | `Sexy::SexyAppBase::RegistryEraseValue` |
| 549D40 | 1A | 549F50 | `Sexy::SexyAppBase::RegistryRead` |
| 549D60 | 3E7 | 549F70 | `Sexy::SexyAppBase::RegistryReadKey` |
| 54A150 | 8F | 54A360 | `Sexy::SexyAppBase::RegistryReadString` |
| 54A1E0 | 47 | 54A3F0 | `Sexy::SexyAppBase::RegistryReadInteger` |
| 54A230 | 2E | 54A440 | `Sexy::SexyAppBase::RegistryReadBoolean` |
| 54A260 | 55D | 54A470 | `Sexy::SexyAppBase::ReadFromRegistry` |
| 54A7C0 | 283 | 54A9D0 | `Sexy::SexyAppBase::WriteBytesToFile` |
| 54AA50 | 1E | 54AC60 | `Sexy::SexyAppBase::WriteBufferToFile` |
| 54AA70 | 535 | 54AC80 | `Sexy::SexyAppBase::ReadBufferFromFile` |
| 54AFB0 | 9C | 54B1C0 | `Sexy::SexyAppBase::FileExists` |
| 54B050 | 34 | 54B260 | `Sexy::SexyAppBase::EraseFile` |
| 54B090 | 35 | 54B2A0 | `Sexy::SexyAppBase::SEHOccured` |
| 54B0D0 | 526 | 54B2E0 | `Sexy::SexyAppBase::GetGameSEHInfo` |
| 54B600 | 117 | 54B810 | `Sexy::SexyAppBase::Shutdown` |
| 54B720 | 35 | 54B930 | `Sexy::SexyAppBase::RestoreScreenResolution` |
| 54B760 | F | 54B970 | `Sexy::SexyAppBase::DoExit` |
| 54B770 | 40 | 54B980 | `Sexy::SexyAppBase::UpdateFrames` |
| 54B7B0 | 2A | 54B9C0 | `Sexy::SexyAppBase::DoUpdateFramesF` |
| 54B7E0 | E3 | 54B9F0 | `Sexy::SexyAppBase::DoUpdateFrames` |
| 54B8D0 | 196 | 54BAE0 | `Sexy::SexyAppBase::Redraw` |
| 54BA70 | 411 | 54BC80 | `CalculateFPS` |
| 54BE90 | 27D | 54C0A0 | `FPSDrawCoords` |
| 54C110 | 321 | 54C320 | `CalculateDemoTimeLeft` |
| 54C440 | 2FC | 54C650 | `Sexy::SexyAppBase::DrawDirtyStuff` |
| 54C740 | 17A | 54C950 | `Sexy::SexyAppBase::LogScreenSaverError` |
| 54C8C0 | 30 | 54CAD0 | `Sexy::SexyAppBase::BeginPopup` |
| 54C8F0 | 40 | 54CB00 | `Sexy::SexyAppBase::EndPopup` |
| 54C930 | 7B | 54CB40 | `Sexy::SexyAppBase::MsgBox` |
| 54C9B0 | E7 | 54CBC0 | `Sexy::SexyAppBase::MsgBox` |
| 54CAA0 | 1BD | 54CCB0 | `Sexy::SexyAppBase::Popup` |
| 54CC60 | 20B | 54CE70 | `Sexy::SexyAppBase::Popup` |
| 54CE70 | 51 | 54D080 | `Sexy::SexyAppBase::SafeDeleteWidget` |
| 54CED0 | 35E | 54D0E0 | `MarkerListDialogProc` |
| 54D230 | 7 | 54D440 | `lpdwAlign` |
| 54D240 | 127 | 54D450 | `ListDemoMarkers` |
| 54D370 | 2FB | 54D580 | `JumpToTimeDialogProc` |
| 54D670 | 1E0 | 54D880 | `DemoJumpToTime` |
| 54D850 | 97 | 54DA60 | `ToggleDemoSoundVolume` |
| 54D8F0 | 358 | 54DB00 | `ScreenSaverWindowProc` |
| 54DD50 | 9B8 | 54DF60 | `Sexy::SexyAppBase::WindowProc` |
| 54E8D0 | 95 | 54EAE0 | `Sexy::SexyAppBase::HandleNotifyGameMessage` |
| 54E970 | 9A | 54EB80 | `Sexy::SexyAppBase::RehupFocus` |
| 54EA10 | 35 | 54EC20 | `Sexy::SexyAppBase::ClearKeysDown` |
| 54EA50 | 89 | 54EC60 | `Sexy::SexyAppBase::WriteDemoTimingBlock` |
| 54EAE0 | 78 | 54ECF0 | `Sexy::SexyAppBase::PrepareDemoCommand` |
| 54EB60 | 31A | 54ED70 | `Sexy::SexyAppBase::ProcessDemo` |
| 54EED0 | 95B | 54F0E0 | `Sexy::SexyAppBase::ShowMemoryUsage` |
| 54F830 | 38 | 54FA40 | `std::map<Sexy::PixelFormat, std::pair<int, int>>::~map<Sexy::PixelFormat, std::pair<int, int>>` |
| 54F870 | 21 | 54FA80 | `Sexy::SexyAppBase::IsAltKeyUsed` |
| 54F8A0 | 2AA | 54FAB0 | `Sexy::SexyAppBase::DebugKeyDown` |
| 54FB50 | 5 | 54FD60 | `Sexy::SexyAppBase::DebugKeyDownAsync` |
| 54FB60 | B2A | 54FD70 | `Sexy::SexyAppBase::ProcessDeferredMessages` |
| 550790 | 2D | 5509B0 | `Sexy::SexyAppBase::NotifyCrashHook` |
| 5507C0 | 79E | 5509E0 | `Sexy::SexyAppBase::MakeWindow` |
| 550F60 | 71 | 551180 | `Sexy::SexyAppBase::DeleteNativeImageData` |
| 550FE0 | C6 | 551200 | `Sexy::SexyAppBase::DeleteExtraImageData` |
| 5510B0 | 71 | 5512D0 | `Sexy::SexyAppBase::ReInitImages` |
| 551130 | 6C | 551350 | `Sexy::SexyAppBase::LoadingThreadProcStub` |
| 5511A0 | 37 | 5513C0 | `Sexy::SexyAppBase::StartLoadingThread` |
| 5511E0 | 11A | 551400 | `Sexy::SexyAppBase::CursorThreadProc` |
| 551300 | 14 | 551520 | `Sexy::SexyAppBase::CursorThreadProcStub` |
| 551320 | 30 | 551540 | `Sexy::SexyAppBase::StartCursorThread` |
| 551350 | B9 | 551570 | `Sexy::SexyAppBase::SwitchScreenMode` |
| 551410 | 22 | 551630 | `Sexy::SexyAppBase::SwitchScreenMode` |
| 551440 | 23 | 551660 | `Sexy::SexyAppBase::SwitchScreenMode` |
| 551470 | 46 | 551690 | `Sexy::SexyAppBase::SetAlphaDisabled` |
| 5514C0 | 20F | 5516E0 | `Sexy::SexyAppBase::EnforceCursor` |
| 5516D0 | F9 | 5518F0 | `Sexy::SexyAppBase::ProcessSafeDeleteList` |
| 5517D0 | 6C | 5519F0 | `Sexy::SexyAppBase::UpdateFTimeAcc` |
| 551840 | 57D | 551A60 | `Sexy::SexyAppBase::Process` |
| 551DC0 | 37 | 551FE0 | `Sexy::SexyAppBase::DoMainLoop` |
| 551E00 | 174 | 552020 | `Sexy::SexyAppBase::UpdateAppStep` |
| 551F80 | 46 | 5521A0 | `Sexy::SexyAppBase::UpdateApp` |
| 551FD0 | CE | 5521F0 | `Sexy::SexyAppBase::InitDDInterface` |
| 5520A0 | 1EF | 5522C0 | `Sexy::SexyAppBase::Start` |
| 552290 | 5 | 5524B0 | `Sexy::SexyAppBase::CheckSignature` |
| 5522A0 | 2ED | 5524C0 | `Sexy::SexyAppBase::LoadProperties` |
| 552590 | 81 | 5527B0 | `Sexy::SexyAppBase::ShowResourceError` |
| 552620 | 62 | 552840 | `Sexy::SexyAppBase::GetBoolean` |
| 552690 | 62 | 5528B0 | `Sexy::SexyAppBase::GetInteger` |
| 552700 | 9B | 552920 | `Sexy::SexyAppBase::GetString` |
| 5527A0 | E8 | 5529C0 | `Sexy::SexyAppBase::SetString` |
| 552890 | 44 | 552AB0 | `std::pair<const std::string, std::wstring>::~pair<const std::string, std::wstring>` |
| 5528E0 | BF | 552B00 | `Sexy::SexyAppBase::SetBoolean` |
| 5529A0 | BE | 552BC0 | `Sexy::SexyAppBase::SetInteger` |
| 552A60 | C0 | 552C80 | `Sexy::SexyAppBase::SetDouble` |
| 552B20 | AF | 552D70 | `Sexy::SexyAppBase::DoParseCmdLine` |
| 552BD0 | 1A3 | 552E20 | `Sexy::SexyAppBase::ParseCmdLine` |
| 552D80 | 2D5 | 552FD0 | `GetMaxDemoFileNum` |
| 553060 | 38 | 5532B0 | `std::set<int>::~set<int>` |
| 5530A0 | 677 | 5532F0 | `Sexy::SexyAppBase::HandleCmdLineParam` |
| 553720 | E7 | 553980 | `Sexy::SexyAppBase::CreateMusicInterface` |
| 553810 | C44 | 553A70 | `Sexy::SexyAppBase::Init` |
| 554460 | 2F | 5546C0 | `Sexy::SexyAppBase::HandleGameAlreadyRunning` |
| 554490 | 104 | 5546F0 | `Sexy::SexyAppBase::CopyToClipboard` |
| 5545A0 | B3 | 554800 | `Sexy::SexyAppBase::GetClipboard` |
| 554660 | D | 5548C0 | `Sexy::SexyAppBase::SetCursor` |
| 554670 | D | 5548D0 | `Sexy::SexyAppBase::EnableCustomCursors` |
| 554680 | 22A | 5548E0 | `Sexy::SexyAppBase::GetImage` |
| 5548B0 | CE | 554B10 | `Sexy::SexyAppBase::CopyImage` |
| 554980 | 39 | 554BE0 | `Sexy::SexyAppBase::CopyImage` |
| 5549C0 | 2F | 554C20 | `Sexy::SexyAppBase::PlaySample` |
| 5549F0 | 41 | 554C50 | `Sexy::SexyAppBase::PlaySample` |
| 554A40 | C | 554CA0 | `Sexy::SexyAppBase::IsMuted` |
| 554A50 | 4D | 554CB0 | `Sexy::SexyAppBase::Mute` |
| 554AA0 | 56 | 554D00 | `Sexy::SexyAppBase::Unmute` |
| 554B00 | 7 | 554D60 | `Sexy::SexyAppBase::GetMusicVolume` |
| 554B10 | 38 | 554D70 | `Sexy::SexyAppBase::SetMusicVolume` |
| 554B50 | 7 | 554DB0 | `Sexy::SexyAppBase::GetSfxVolume` |
| 554B60 | 38 | 554DC0 | `Sexy::SexyAppBase::SetSfxVolume` |
| 554BA0 | D | 554E00 | `Sexy::SexyAppBase::GetMasterVolume` |
| 554BB0 | 20 | 554E10 | `Sexy::SexyAppBase::SetMasterVolume` |
| 554BD0 | 75 | 554E30 | `Sexy::SexyAppBase::AddMemoryImage` |
| 554C50 | B4 | 554EB0 | `Sexy::SexyAppBase::RemoveMemoryImage` |
| 554D10 | 16 | 554F70 | `Sexy::SexyAppBase::Remove3DData` |
| 554D30 | A | 554F90 | `Sexy::SexyAppBase::Is3DAccelerated` |
| 554D40 | 1E | 554FA0 | `Sexy::SexyAppBase::Is3DAccelerationSupported` |
| 554D60 | 2B | 554FC0 | `Sexy::SexyAppBase::Is3DAccelerationRecommended` |
| 554D90 | 5E | 554FF0 | `Sexy::SexyAppBase::DemoSyncRefreshRate` |
| 554DF0 | 215 | 555050 | `Sexy::SexyAppBase::Set3DAcclerated` |
| 555010 | 2A6 | 555270 | `Sexy::SexyAppBase::SetSharedImage` |
| 5552C0 | 43 | 5414F0 | `std::pair<std::string, std::string>::~pair<std::string, std::string>` |
| 555310 | 326 | 555520 | `Sexy::SexyAppBase::GetSharedImage` |
| 555640 | 121 | 555850 | `Sexy::SexyAppBase::CleanSharedImages` |
| 555770 | 5 | 555980 | `Sexy::SexyAppBase::OverrideWindowProc` |
| 555780 | CB | 555990 | `std::basic_ostream<char>::operator<<` |
| 5558D0 | 9D | 555AE0 | `std::basic_ostream<char>::put` |
| 5559F0 | 52 | 555C00 | `std::basic_ostream<char>::flush` |
| 555A50 | E | 555C60 | `std::basic_ios<char>::~basic_ios<char>` |
| 555A60 | F | 555C70 | `std::basic_istream<char>::~basic_istream<char>` |
| 555A70 | 2B | 555C80 | `std::basic_streambuf<char>::~basic_streambuf<char>` |
| 555AA0 | 6 | 555CB0 | `std::basic_streambuf<char>::overflow` |
| 555AB0 | 3 | 5F7710 | `_jpeg_mem_init` |
| 555AC0 | 4 | 555CC0 | `std::basic_streambuf<char>::underflow` |
| 555AD0 | 28 | 555CD0 | `std::basic_streambuf<char>::uflow` |
| 555B00 | 16 | 555D00 | `std::basic_streambuf<char>::xsgetn` |
| 555B20 | 94 | 555D20 | `std::basic_streambuf<char>::_Xsgetn_s` |
| 555BC0 | 92 | 555DC0 | `std::basic_streambuf<char>::xsputn` |
| 555C60 | 1A | 555E60 | `std::basic_streambuf<char>::seekoff` |
| 555C80 | 1A | 555E80 | `std::basic_streambuf<char>::seekpos` |
| 555CA0 | 5 | 555EA0 | `std::basic_streambuf<char>::setbuf` |
| 555CB0 | 3 | 539D90 | `Sexy::Widget::KeyUp` |
| 555CC0 | 40 | 555EB0 | `std::wstring::wstring` |
| 555D00 | 97 | 555EF0 | `std::wstring::erase` |
| 555DA0 | DC | 555F90 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::insert` |
| 555E80 | 2BF | 556070 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::erase` |
| 556140 | 6A | 556330 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::find` |
| 5561B0 | 5A | 5C4B70 | `std::list<Sexy::ResourceManager::BaseRes*>::erase` |
| 556210 | 1D | 5563C0 | `std::list<tagMSG>::~list<tagMSG>` |
| 556230 | E0 | 5563E0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::insert` |
| 556310 | 2BF | 5564C0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |
| 5565D0 | D8 | 5567F0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::insert` |
| 5566B0 | 322 | 5568D0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::erase` |
| 5569E0 | 26 | 556C00 | `std::list<std::pair<std::string, int>>::push_back` |
| 556A10 | 15F | 556C30 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::insert` |
| 556B70 | 15F | 556D90 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::insert` |
| 556CD0 | 15F | 556F70 | `std::_Tree<std::_Tmap_traits<std::string, double>>::insert` |
| 556E30 | 7B | 541D20 | `std::pair<std::string, std::string>::pair<std::string, std::string>` |
| 556EB0 | 85 | 5570D0 | `std::map<HWND__*, tagRECT, std::less<HWND__*>>::operator[]` |
| 556F40 | 73 | 557160 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::find` |
| 556FC0 | 1D | 5BEF00 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::const_iterator::operator==` |
| 556FE0 | DF | 5571E0 | `std::basic_fstream<char>::basic_fstream<char>` |
| 5570C0 | 8F | 5572C0 | `std::basic_fstream<char>::~basic_fstream<char>` |
| 557150 | 37 | 557350 | `std::basic_iostream<char>::~basic_iostream<char>` |
| 557190 | 81 | 557390 | `std::basic_filebuf<char>::~basic_filebuf<char>` |
| 557220 | 32B | 557420 | `std::basic_filebuf<char>::overflow` |
| 557550 | 6E | 557750 | `std::basic_filebuf<char>::pbackfail` |
| 5575C0 | 45 | 5577C0 | `std::basic_filebuf<char>::underflow` |
| 557610 | 355 | 557810 | `std::basic_filebuf<char>::uflow` |
| 557970 | DB | 557B70 | `std::basic_filebuf<char>::seekoff` |
| 557A50 | EB | 557C50 | `std::basic_filebuf<char>::seekpos` |
| 557B40 | 7F | 557D40 | `std::basic_filebuf<char>::setbuf` |
| 557BC0 | 30 | 557DC0 | `std::basic_filebuf<char>::sync` |
| 557BF0 | 3B | 557DF0 | `std::basic_filebuf<char>::imbue` |
| 557C30 | 7F | 557E30 | `std::map<Sexy::PixelFormat, std::pair<int, int>>::operator[]` |
| 557CB0 | 7C | 557EB0 | `std::pair<const std::string, std::wstring>::pair<const std::string, std::wstring>` |
| 557D30 | DE | 557F30 | `std::_Tree<std::_Tset_traits<int>>::insert` |
| 557E10 | 39 | 558010 | `` std::basic_ostream<char>::`vector deleting destructor' `` |
| 557E50 | 39 | 558080 | `` std::basic_istream<char>::`scalar deleting destructor' `` |
| 557E90 | 40 | 5580C0 | `` std::basic_streambuf<char>::`scalar deleting destructor' `` |
| 557ED0 | 76 | 542B10 | `std::pair<std::string, std::string>::pair<std::string, std::string>` |
| 557F50 | 35 | 558100 | `` std::basic_fstream<char>::`vector deleting destructor' `` |
| 557F90 | 61 | 558140 | `` std::basic_iostream<char>::`scalar deleting destructor' `` |
| 558000 | 1E | 5581B0 | `` std::basic_filebuf<char>::`vector deleting destructor' `` |
| 558020 | 11 | 5581D0 | `std::basic_streambuf<char>::_Gnavail` |
| 558040 | 11 | 5581F0 | `std::basic_streambuf<char>::_Pnavail` |
| 558060 | 26 | 558210 | `std::wstring::wstring` |
| 558090 | 35 | 5A01C0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Erase` |
| 5580D0 | 1ED | 558240 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Insert` |
| 5582C0 | 38 | 558430 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Tidy` |
| 558300 | 1A | 541DA0 | `std::list<Sexy::Widget*>::_Buynode` |
| 558320 | 1A | 558470 | `std::list<tagMSG>::_Buynode` |
| 558340 | 1E8 | 558490 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Insert` |
| 558530 | 1C | 558680 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Max` |
| 558550 | 38 | 5586F0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Tidy` |
| 558590 | 1E6 | 558730 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Insert` |
| 558780 | 4C | 558920 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Lrotate` |
| 5587D0 | 1C | 558970 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Max` |
| 5587F0 | 50 | 558990 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Rrotate` |
| 558840 | 38 | 5589E0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Tidy` |
| 558880 | 1A | 558A20 | `std::list<std::pair<std::string, int>>::_Buynode` |
| 5588A0 | 1E8 | 558A40 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Insert` |
| 558A90 | 38 | 558C30 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Tidy` |
| 558AD0 | 1E8 | 558C70 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Insert` |
| 558CC0 | 38 | 558E60 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Tidy` |
| 558D00 | 1E8 | 558EA0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Insert` |
| 558EF0 | 38 | 559090 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Tidy` |
| 558F30 | 38 | 5590D0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Tidy` |
| 558F70 | 1C6 | 559110 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::insert` |
| 559140 | 37 | 5592E0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::lower_bound` |
| 559180 | 46 | 559320 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Tidy` |
| 5591D0 | 6A | 559370 | `std::basic_iostream<char>::basic_iostream<char>` |
| 559240 | 104 | 5593E0 | `std::basic_filebuf<char>::open` |
| 559350 | 4B | 5594F0 | `std::basic_filebuf<char>::close` |
| 5593A0 | 312 | 559540 | `std::basic_filebuf<char>::_Endwrite` |
| 5596C0 | 64 | 559860 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::insert` |
| 559730 | 1C0 | 5598D0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::insert` |
| 5598F0 | 1E8 | 559A90 | `std::_Tree<std::_Tset_traits<int>>::_Insert` |
| 559AE0 | 85 | 559C80 | `std::basic_ostream<char>::sentry::sentry` |
| 559B70 | 70 | 559D10 | `std::basic_ostream<char>::sentry::~sentry` |
| 559BE0 | 24D | 559D80 | `std::num_put<char>::do_put` |
| 559E30 | 92 | 559FD0 | `std::num_put<char>::do_put` |
| 559ED0 | 92 | 55A070 | `std::num_put<char>::do_put` |
| 559F70 | 92 | 55A110 | `std::num_put<char>::do_put` |
| 55A010 | 92 | 55A1B0 | `std::num_put<char>::do_put` |
| 55A0B0 | 1CE | 55A250 | `std::num_put<char>::do_put` |
| 55A280 | 1D4 | 55A420 | `std::num_put<char>::do_put` |
| 55A460 | 79 | 55A600 | `std::num_put<char>::do_put` |
| 55A4E0 | 1C | 55A680 | `std::codecvt<char, char, int>::do_out` |
| 55A500 | 12 | 55A6A0 | `std::codecvt<char, char, int>::do_unshift` |
| 55A520 | 15 | 55A6C0 | `std::codecvt<char, char, int>::do_length` |
| 55A540 | 53 | 55A6E0 | `std::basic_ostream<char>::_Osfx` |
| 55A5A0 | 8F | 55A740 | `std::basic_istream<char>::basic_istream<char>` |
| 55A630 | A3 | 55A7D0 | `std::basic_streambuf<char>::basic_streambuf<char>` |
| 55A6E0 | 30 | 55A880 | `std::basic_streambuf<char>::getloc` |
| 55A710 | 58 | 55A8B0 | `std::basic_streambuf<char>::_Init` |
| 55A770 | EF | 55A910 | `std::wstring::assign` |
| 55A860 | DA | 55AA00 | `std::wstring::assign` |
| 55A940 | 37 | 55AAE0 | `std::_String_const_iterator<char>::operator*` |
| 55A980 | C7 | 55AB20 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::erase` |
| 55AA50 | 9A | 55AC70 | `std::list<Sexy::Dialog*>::_Incsize` |
| 55AAF0 | 3A | 55AD10 | `std::list<tagMSG>::_Buynode` |
| 55AB30 | 9A | 55AD50 | `std::list<tagMSG>::_Incsize` |
| 55ABD0 | C7 | 55ADF0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |
| 55ACA0 | 36 | 55C690 | `std::_Tree<std::_Tset_traits<int>>::_Buynode` |
| 55ACE0 | C7 | 55AEC0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::erase` |
| 55ADB0 | 95 | 55AF90 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Buynode` |
| 55AE60 | 35 | 55B040 | `std::list<Sexy::WidgetSafeDeleteInfo>::_Buynode` |
| 55AEA0 | 9A | 55B080 | `std::list<Sexy::WidgetSafeDeleteInfo>::_Incsize` |
| 55AF40 | 77 | 55B120 | `std::list<std::pair<std::string, int>>::_Buynode` |
| 55AFD0 | 9A | 55B1B0 | `std::list<std::pair<std::string, int>>::_Incsize` |
| 55B070 | C7 | 55B250 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::erase` |
| 55B140 | 4C | 55B320 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Lrotate` |
| 55B190 | 50 | 55B370 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Rrotate` |
| 55B1E0 | 86 | 55B3C0 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Buynode` |
| 55B280 | C7 | 55B460 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::erase` |
| 55B350 | 8A | 55B530 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Lbound` |
| 55B3E0 | 4C | 55B5C0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Lrotate` |
| 55B430 | 50 | 55B610 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Rrotate` |
| 55B480 | A1 | 55B660 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Buynode` |
| 55B540 | C7 | 55B720 | `std::_Tree<std::_Tmap_traits<std::string, double>>::erase` |
| 55B610 | 4C | 55B7F0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Lrotate` |
| 55B660 | A1 | 55B890 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Buynode` |
| 55B720 | C7 | 55B950 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::erase` |
| 55B7F0 | 61 | 55BA90 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::const_iterator::_Inc` |
| 55B860 | B2 | 55BB00 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::insert` |
| 55B920 | B7 | 55BBC0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::erase` |
| 55B9E0 | 220 | 55BC80 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Insert` |
| 55BC00 | C7 | 55BEA0 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::erase` |
| 55BCD0 | 1ED | 55BF70 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::_Insert` |
| 55BEC0 | DC | 55C1D0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::insert` |
| 55BFA0 | C7 | 55C2B0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::erase` |
| 55C070 | 1ED | 55C380 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Insert` |
| 55C260 | C7 | 55C570 | `std::_Tree<std::_Tset_traits<int>>::erase` |
| 55C330 | 4C | 55C640 | `std::_Tree<std::_Tset_traits<int>>::_Lrotate` |
| 55C380 | 6D4 | 55C6D0 | `std::num_put<char>::_Fput` |
| 55CA60 | 91 | 55CDB0 | `std::num_put<char>::_Ifmt` |
| 55CB00 | 31C | 55CE50 | `std::num_put<char>::_Iput` |
| 55CE20 | 71 | 55D1F0 | `std::num_put<char>::_Rep` |
| 55CEA0 | 1D | 55D270 | `std::numpunct<char>::falsename` |
| 55CEC0 | 1D | 55D290 | `std::numpunct<char>::truename` |
| 55CEE0 | 4 | 55D2B0 | `std::numpunct<char>::do_decimal_point` |
| 55CEF0 | 4 | 55D2C0 | `std::numpunct<char>::do_thousands_sep` |
| 55CF00 | 4C | 55D2D0 | `std::numpunct<char>::do_grouping` |
| 55CF50 | 4C | 55D320 | `std::numpunct<char>::do_falsename` |
| 55CFA0 | 4C | 55D370 | `std::numpunct<char>::do_truename` |
| 55CFF0 | 43 | 55D3C0 | `` std::numpunct<char>::`scalar deleting destructor' `` |
| 55D040 | FD | 55D410 | `std::string::insert` |
| 55D140 | C7 | 55D510 | `std::wstring::_Grow` |
| 55D210 | 37 | 55D620 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Buynode` |
| 55D250 | 31A | 55D660 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::erase` |
| 55D570 | 37 | 55D980 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Buynode` |
| 55D5B0 | 30F | 55D9C0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::erase` |
| 55D8C0 | 30F | 55DCD0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::erase` |
| 55DBD0 | 37 | 55DFE0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Buynode` |
| 55DC10 | 323 | 55E020 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::erase` |
| 55DF40 | 37 | 55E350 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Buynode` |
| 55DF80 | 77 | 55E390 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::const_iterator::_Dec` |
| 55E000 | 2C6 | 55E410 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::erase` |
| 55E2D0 | 35 | 55E6E0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::clear` |
| 55E310 | 45 | 55E720 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Lrotate` |
| 55E360 | 49 | 55E770 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Rrotate` |
| 55E3B0 | 37 | 55E7C0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Buynode` |
| 55E3F0 | 4A | 55E800 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Buynode` |
| 55E440 | 2BF | 55E850 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::erase` |
| 55E700 | 4C | 59DE70 | `std::_Tree<std::_Tmap_traits<char, int>>::_Lrotate` |
| 55E750 | 37 | 59F200 | `std::_Tree<std::_Tmap_traits<char, int>>::_Buynode` |
| 55E790 | 38 | 55ABF0 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Buynode` |
| 55E7D0 | 77 | 55EB60 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::const_iterator::_Dec` |
| 55E850 | 2BF | 55EBE0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::erase` |
| 55EB10 | 4C | 55EEA0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Lrotate` |
| 55EB60 | 50 | 55EEF0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Rrotate` |
| 55EBB0 | 37 | 55EF40 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Buynode` |
| 55EBF0 | 3E | 55EF80 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Buynode` |
| 55EC30 | 77 | 55EFC0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::const_iterator::_Dec` |
| 55ECB0 | 2BF | 55F040 | `std::_Tree<std::_Tset_traits<int>>::erase` |
| 55EF70 | 37 | 55D5E0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Buynode` |
| 55EFB0 | 7A | 55D170 | `std::num_put<char>::_Put` |
| 55F030 | CB | 55F300 | `std::num_put<char>::_Putgrouped` |
| 55F100 | 50 | 55F3D0 | `std::ostreambuf_iterator<char, std::char_traits<char>>::operator=` |
| 55F150 | 1D | 55F420 | `std::numpunct<char>::grouping` |
| 55F170 | 23 | 55F440 | `std::numpunct<char>::_Tidy` |
| 55F1A0 | 77 | 55F470 | `std::pair<const std::string, std::wstring>::pair<const std::string, std::wstring>` |
| 55F220 | 71 | 55F4F0 | `std::basic_ios<char>::widen` |
| 55F2A0 | 80 | 55F570 | `std::wstring::_Copy` |
| 55F3F0 | 7D | 55F6C0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Erase` |
| 55F470 | 76 | 55F740 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Erase` |
| 55F4F0 | 1C | 55F7C0 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Max` |
| 55F510 | 1C | 59C820 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Max` |
| 55F530 | 56 | 55F7E0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Erase` |
| 55F590 | 86 | 55F840 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Erase` |
| 55F620 | 1C | 55F8D0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Max` |
| 55F640 | 50 | 55B840 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Rrotate` |
| 55F690 | 1C | 55F930 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Max` |
| 55F6B0 | 77 | 55F950 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::const_iterator::_Dec` |
| 55F730 | 61 | 55F9D0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::const_iterator::_Inc` |
| 55F7A0 | 35 | 55FA40 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Erase` |
| 55F7E0 | 1C | 55FA80 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Max` |
| 55F800 | 77 | 55FAA0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::const_iterator::_Dec` |
| 55F880 | 61 | 55FB20 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::const_iterator::_Inc` |
| 55F8F0 | 61 | 55FB90 | `std::_Tree<std::_Tmap_traits<std::string, double>>::const_iterator::_Inc` |
| 55F960 | 61 | 55FC00 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::const_iterator::_Inc` |
| 55F9D0 | 12B | 55FC70 | `std::use_facet<std::ctype<char>>` |
| 55FB00 | 1D4 | 55FDA0 | `std::operator<<<std::char_traits<char>>` |
| 55FD10 | 20C | 55FFB0 | `std::operator<<<char,std::char_traits<char>,std::allocator<char>>` |
| 55FF60 | 12B | 560200 | `std::use_facet<std::num_put<char>>` |
| 560090 | 12B | 560330 | `std::use_facet<std::codecvt<char, char, int>>` |
| 5601C0 | 7B | 560460 | `std::operator<<std::string,std::string>` |
| 560240 | 12B | 5604E0 | `std::use_facet<std::numpunct<char>>` |
| 560370 | 51 | 560660 | `std::_Allocate<std::_List_nod<std::pair<std::string, int>>::_Node>` |
| 5603D0 | 4E | 5606C0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Node>` |
| 560420 | 63 | 560710 | `std::_Construct<std::pair<std::string, int>, std::pair<std::string, int>>` |
| 560490 | 53 | 5607D0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Node>` |
| 5604F0 | 4F | 560610 | `std::_Allocate<std::_List_nod<tagMSG>::_Node>` |
| 560540 | 55 | 560830 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Node>` |
| 5605A0 | 56 | 560890 | `std::_Allocate<wchar_t>` |
| 560600 | 51 | 5608F0 | `std::pair<const std::string, std::vector<std::string>>::~pair<const std::string, std::vector<std::string>>` |
| 560660 | 6E | 560950 | `std::num_put<char>::_Getcat` |
| 5606D0 | 6E | 5609C0 | `std::codecvt<char, char, int>::_Getcat` |
| 560740 | 6E | 560A30 | `std::numpunct<char>::_Getcat` |
| 5607B0 | A4 | 560AA0 | `std::num_put<char>::num_put<char>` |
| 560860 | 99 | 560B50 | `std::codecvt<char, char, int>::codecvt<char, char, int>` |
| 560900 | C4 | 560BF0 | `std::numpunct<char>::numpunct<char>` |
| 5609D0 | BF | 560CC0 | `std::numpunct<char>::_Init` |
| 560AB0 | 44 | 560DA0 | `std::_Maklocstr<char>` |
| 560B00 | 29 | 560DF0 | `Sexy::Ratio::operator!=` |
| 560B30 | 34 | 560E20 | `Sexy::Ratio::operator>` |
| 560B70 | 6A | 560E60 | `Sexy::D3DTester::TestException::TestException` |
| 560BE0 | 1F5 | 560F50 | `Sexy::DDInterface::DDInterface` |
| 560DE0 | 1E | 561150 | `` Sexy::DDInterface::`scalar deleting destructor' `` |
| 560E00 | 5 | 561170 | `std::set<Sexy::DDImage*, std::less<Sexy::DDImage*>>::~set<Sexy::DDImage*, std::less<Sexy::DDImage*>>` |
| 560E10 | E3 | 561180 | `Sexy::DDInterface::~DDInterface` |
| 560F00 | A1 | 561270 | `Sexy::DDInterface::ResultToString` |
| 560FC0 | CF | 561330 | `Sexy::DDInterface::GotDXError` |
| 561090 | 7 | 561400 | `Sexy::DDInterface::GetScreenImage` |
| 5610A0 | 206 | 561410 | `Sexy::DDInterface::CreateSurface` |
| 5612B0 | 8B | 561620 | `Sexy::DDInterface::ClearSurface` |
| 561340 | C3 | 5616B0 | `Sexy::DDInterface::Do3DTest` |
| 561410 | 1224 | 561780 | `Sexy::DDInterface::Init` |
| 562640 | 17D | 5629B0 | `Sexy::DDInterface::WindowResize` |
| 5627C0 | 16D | 562B30 | `Sexy::DDInterface::SetVideoOnlyDraw` |
| 562930 | 6F | 562CA0 | `Sexy::DDInterface::AddDDImage` |
| 5629A0 | A1 | 562D10 | `Sexy::DDInterface::RemoveDDImage` |
| 562A50 | D | 562DC0 | `Sexy::DDInterface::Remove3DData` |
| 562A60 | 184 | 562DD0 | `Sexy::DDInterface::Cleanup` |
| 562BF0 | 770 | 562F60 | `Sexy::DDInterface::Redraw` |
| 563360 | 11C | 5636D0 | `Sexy::DDInterface::RestoreOldCursorAreaFrom` |
| 563480 | 432 | 5637F0 | `Sexy::DDInterface::DrawCursorTo` |
| 5638C0 | 670 | 563C30 | `Sexy::DDInterface::MoveCursorTo` |
| 563F30 | 2E | 5642A0 | `Sexy::DDInterface::SetCursorImage` |
| 563F60 | 93 | 5642D0 | `Sexy::DDInterface::SetCursorPos` |
| 564000 | 14 | 564370 | `Sexy::Color::Color` |
| 564020 | 34 | 564390 | `Sexy::Color::Color` |
| 564060 | 16 | 5643D0 | `Sexy::Color::Color` |
| 564080 | 18 | 564410 | `Sexy::Color::Color` |
| 5640A0 | 3 | 564430 | `Sexy::Color::GetRed` |
| 5640B0 | 4 | 564440 | `Sexy::Color::GetGreen` |
| 5640C0 | 4 | 5CC2B0 | `ImageLib::Image::GetHeight` |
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
| 570C90 | 3 | 588F10 | `Sexy::Image::BltMatrix` |
| 570CA0 | 21E | 571010 | `Sexy::DDImage::DrawLineAA` |
| 570EC0 | C | 571230 | `Sexy::DDImage::CommitBits` |
| 570ED0 | 31 | 571240 | `Sexy::DDImage::Create` |
| 570F10 | 20 | 571280 | `Sexy::DDImage::BitsChanged` |
| 570F30 | 248 | 5712A0 | `Sexy::DDImage::GetBits` |
| 571180 | 47C | 5714F0 | `Sexy::DDImage::NormalFillRect` |
| 571600 | 413 | 571970 | `Sexy::DDImage::AdditiveFillRect` |
| 571A20 | 3A99 | 571D90 | `Sexy::DDImage::NormalBlt` |
| 5754C0 | 23B3 | 575830 | `Sexy::DDImage::NormalBltMirror` |
| 577880 | 125E | 577BF0 | `Sexy::DDImage::AdditiveBlt` |
| 578AE0 | 130A | 578E50 | `Sexy::DDImage::AdditiveBltMirror` |
| 579DF0 | 267 | 57A160 | `Sexy::DDImage::Blt` |
| 57A060 | B2 | 57A3D0 | `Sexy::DDImage::BltMirror` |
| 57A120 | 171 | 57A490 | `Sexy::DDImage::BltF` |
| 57A2A0 | 7318 | 57A610 | `Sexy::DDImage::BltRotated` |
| 5815C0 | 21B5 | 581930 | `Sexy::DDImage::StretchBlt` |
| 583780 | 1DC6 | 583AF0 | `Sexy::DDImage::StretchBltMirror` |
| 585550 | 12C | 5858C0 | `Sexy::DDImage::BltMatrix` |
| 585680 | 128 | 5859F0 | `Sexy::DDImage::BltTrianglesTex` |
| 5857B0 | 19 | 585B20 | `Sexy::DDImage::Palletize` |
| 5857D0 | 505 | 585B40 | `Sexy::DDImage::FillScanLinesWithCoverage` |
| 585CE0 | 1D6 | 586050 | `Sexy::DDImage::ReadFromCache` |
| 585EC0 | 541 | 586230 | `Sexy::DDImage::WriteToCache` |
| 586410 | 15 | 586780 | `Sexy::Font::Font` |
| 586430 | 1E | 5867A0 | `` Sexy::Font::`scalar deleting destructor' `` |
| 586450 | 1F | 5867C0 | `Sexy::Font::Font` |
| 586470 | 7 | 5867E0 | `Sexy::Font::~Font` |
| 586480 | 4 | 5867F0 | `Sexy::Font::GetAscent` |
| 586490 | 4 | 586800 | `Sexy::Font::GetAscentPadding` |
| 5864A0 | 7 | 586810 | `Sexy::Font::GetDescent` |
| 5864B0 | 4 | 586820 | `Sexy::Font::GetHeight` |
| 5864C0 | 4 | 586830 | `Sexy::Font::GetLineSpacingOffset` |
| 5864D0 | 7 | 586840 | `Sexy::Font::GetLineSpacing` |
| 5864E0 | 5 | 586850 | `Sexy::Font::StringWidth` |
| 5864F0 | 93 | 586860 | `Sexy::Font::CharWidth` |
| 586590 | F | 586900 | `Sexy::Font::CharWidthKern` |
| 5865A0 | 87 | 586920 | `Sexy::GraphicsState::CopyStateFrom` |
| 586630 | 58 | 5869B0 | `Sexy::Graphics::Graphics` |
| 586690 | 1E | 586A10 | `` Sexy::Graphics::`scalar deleting destructor' `` |
| 5866B0 | D2 | 586A30 | `Sexy::Graphics::Graphics` |
| 586790 | 24 | 586B10 | `Sexy::Graphics::~Graphics` |
| 5867C0 | 84 | 586B40 | `Sexy::Graphics::PushState` |
| 586850 | 53 | 586BD0 | `Sexy::Graphics::PopState` |
| 5868B0 | 70 | 586C30 | `Sexy::Graphics::Create` |
| 586920 | 4 | 586CA0 | `Sexy::Graphics::GetFont` |
| 586930 | 4 | 586CB0 | `Sexy::Graphics::SetFont` |
| 586940 | 18 | 586CC0 | `Sexy::Graphics::SetColor` |
| 586960 | 4 | 586CE0 | `Sexy::Graphics::GetColor` |
| 586970 | 4 | 586CF0 | `Sexy::Graphics::SetDrawMode` |
| 586980 | 4 | 586D00 | `Sexy::Graphics::GetDrawMode` |
| 586990 | 4 | 586D10 | `Sexy::Graphics::SetColorizeImages` |
| 5869A0 | 4 | 586D20 | `Sexy::Graphics::GetColorizeImages` |
| 5869B0 | 4 | 586D30 | `Sexy::Graphics::SetFastStretch` |
| 5869C0 | 4 | 586D40 | `Sexy::Graphics::SetLinearBlend` |
| 5869D0 | 6C | 586D50 | `Sexy::Graphics::FillRect` |
| 586A40 | 1B | 586DC0 | `Sexy::Graphics::FillRect` |
| 586A60 | 105 | 586DE0 | `Sexy::Graphics::DrawRect` |
| 586B70 | 1B | 586EF0 | `Sexy::Graphics::DrawRect` |
| 586B90 | 170 | 586F10 | `Sexy::Graphics::DrawLineClipHelper` |
| 586D00 | 93 | 587080 | `Sexy::Graphics::DrawLine` |
| 586DA0 | 2D | 587120 | `Sexy::Graphics::DrawString` |
| 586DD0 | 119 | 587150 | `Sexy::Graphics::DrawImage` |
| 586EF0 | 217 | 587270 | `Sexy::Graphics::DrawImage` |
| 587110 | 85 | 587490 | `Sexy::Graphics::DrawImageMirror` |
| 5871A0 | 87 | 587520 | `Sexy::Graphics::DrawImage` |
| 587230 | 73 | 5875B0 | `Sexy::Graphics::DrawImage` |
| 5872B0 | 75 | 587630 | `Sexy::Graphics::DrawImageF` |
| 587330 | 5A | 5876B0 | `Sexy::Graphics::DrawImageF` |
| 587390 | 4E | 587710 | `Sexy::Graphics::DrawTrianglesTex` |
| 5873E0 | 2A | 587760 | `Sexy::Graphics::ClearClipRect` |
| 587410 | 86 | 587790 | `Sexy::Graphics::SetClipRect` |
| 5874A0 | 17 | 587820 | `Sexy::Graphics::SetClipRect` |
| 5874C0 | 61 | 587840 | `Sexy::Graphics::ClipRect` |
| 587530 | 17 | 5878B0 | `Sexy::Graphics::Translate` |
| 587550 | 25 | 5878D0 | `Sexy::Graphics::SetScale` |
| 587580 | 30 | 587900 | `Sexy::Graphics::DrawImageBox` |
| 5875B0 | 51B | 587930 | `Sexy::Graphics::DrawImageBox` |
| 587AD0 | 24 | 587E50 | `Sexy::Graphics::DrawImageCel` |
| 587B00 | 69 | 587E80 | `Sexy::Graphics::DrawImageCel` |
| 587B70 | 3C7 | 587EF0 | `Sexy::Graphics::WriteString` |
| 587F40 | 42 | 5882C0 | `WriteWordWrappedHelper` |
| 587F90 | 39A | 588310 | `Sexy::Graphics::WriteWordWrapped` |
| 588330 | 4F | 5886B0 | `Sexy::Graphics::DrawStringWordWrapped` |
| 588380 | 9E | 588700 | `Sexy::Graphics::GetWordWrappedHeight` |
| 588420 | 27 | 5887A0 | `Sexy::NativeDisplay::NativeDisplay` |
| 588450 | 1E | 5887D0 | `` Sexy::NativeDisplay::`scalar deleting destructor' `` |
| 588470 | 7 | 5887F0 | `Sexy::NativeDisplay::~NativeDisplay` |
| 588480 | 2D | 588800 | `Sexy::Image::Image` |
| 5884B0 | 1E | 588830 | `` Sexy::Image::`scalar deleting destructor' `` |
| 5884D0 | A8 | 588850 | `Sexy::Image::Image` |
| 588580 | 79 | 588900 | `Sexy::AnimInfo::AnimInfo` |
| 588600 | 3D | 588980 | `Sexy::Image::~Image` |
| 588640 | 42 | 5889C0 | `` Sexy::AnimInfo::`scalar deleting destructor' `` |
| 588690 | 4 | 588A10 | `Sexy::Image::GetWidth` |
| 5886A0 | 4 | 588A20 | `Sexy::Image::GetHeight` |
| 5886B0 | 8 | 588A30 | `Sexy::Image::GetCelHeight` |
| 5886C0 | 8 | 588A40 | `Sexy::Image::GetCelWidth` |
| 5886D0 | 57 | 588A50 | `Sexy::AnimInfo::AnimInfo` |
| 588730 | 4F | 588AB0 | `Sexy::AnimInfo::SetPerFrameDelay` |
| 588780 | 1B8 | 588B00 | `Sexy::AnimInfo::Compute` |
| 588940 | 97 | 588CC0 | `Sexy::Image::CopyAttributes` |
| 5889E0 | F1 | 588D60 | `Sexy::Image::DrawRect` |
| 588AE0 | 3 | 588E60 | `Sexy::Image::DrawLine` |
| 588AF0 | 63 | 588E70 | `Sexy::Image::FillScanLines` |
| 588B60 | 5 | 588EE0 | `Sexy::Image::PolyFill3D` |
| 588B70 | 3 | 588F00 | `Sexy::Image::StretchBlt` |
| 588B80 | 3 | 588EF0 | `Sexy::Image::BltRotated` |
| 588B90 | 3 | 586910 | `Sexy::Font::DrawString` |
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
| 58C4E0 | 22 | 552D40 | `std::pair<std::string, int>::~pair<std::string, int>` |
| 58C510 | 112 | 58C860 | `Sexy::FontLayer::~FontLayer` |
| 58C630 | 12A | 58C980 | `Sexy::FontData::Load` |
| 58C760 | 3E2 | 58CAB0 | `Sexy::FontData::LoadLegacy` |
| 58CB50 | 31 | 58CEA0 | `Sexy::ActiveFontLayer::ActiveFontLayer` |
| 58CB90 | 1E | 58CEE0 | `` Sexy::ActiveFontLayer::`scalar deleting destructor' `` |
| 58CBB0 | 8 | 58CF00 | `std::map<char, Sexy::TRect<int>>::~map<char, Sexy::TRect<int>>` |
| 58CBC0 | 85 | 58CF10 | `Sexy::ActiveFontLayer::ActiveFontLayer` |
| 58CC50 | 6E | 58CFA0 | `Sexy::ActiveFontLayer::~ActiveFontLayer` |
| 58CCC0 | A5 | 58D010 | `Sexy::ImageFont::ImageFont` |
| 58CD70 | 1E | 58D0C0 | `` Sexy::ImageFont::`scalar deleting destructor' `` |
| 58CD90 | D8 | 58D0E0 | `Sexy::ImageFont::ImageFont` |
| 58CE70 | B9 | 58D1C0 | `Sexy::ImageFont::ImageFont` |
| 58CF30 | D2 | 58D280 | `Sexy::ImageFont::ImageFont` |
| 58D010 | A1 | 58D360 | `Sexy::ImageFont::~ImageFont` |
| 58D0C0 | AEB | 58D410 | `Sexy::ImageFont::GenerateActiveFontLayers` |
| 58DBB0 | 6D | 58DF00 | `Sexy::ImageFont::GetMappedChar` |
| 58DC20 | 7C | 58DF70 | `Sexy::ImageFont::StringWidth` |
| 58DCA0 | 277 | 58DFF0 | `Sexy::ImageFont::CharWidthKern` |
| 58DF20 | 11 | 58E270 | `Sexy::ImageFont::CharWidth` |
| 58DF40 | 81A | 58E290 | `Sexy::ImageFont::DrawStringEx` |
| 58E760 | 2C | 58EAB0 | `Sexy::ImageFont::DrawString` |
| 58E790 | 6A | 58EAE0 | `Sexy::ImageFont::Duplicate` |
| 58E800 | E | 58EB50 | `Sexy::ImageFont::SetPointSize` |
| 58E810 | E | 58EB60 | `Sexy::ImageFont::SetScale` |
| 58E820 | 4 | 58EB70 | `Sexy::ImageFont::GetPointSize` |
| 58E830 | 7 | 58EB80 | `Sexy::ImageFont::GetDefaultPointSize` |
| 58E840 | 9D | 58EB90 | `Sexy::ImageFont::AddTag` |
| 58E8E0 | 104 | 58EC30 | `Sexy::ImageFont::RemoveTag` |
| 58E9F0 | 6D | 58ED40 | `Sexy::ImageFont::HasTag` |
| 58EA60 | 5D | 58EDB0 | `Sexy::ImageFont::GetDefine` |
| 58EAC0 | 16 | 58EE10 | `Sexy::ImageFont::Prepare` |
| 58EAE0 | 8F8 | 58EE30 | `Sexy::ImageFont::ReadFromCache` |
| 58F3E0 | 9BC | 58F730 | `Sexy::ImageFont::WriteToCache` |
| 58FDA0 | 5F | 5900F0 | `Sexy::MemoryImage::MemoryImage` |
| 58FE00 | 1E | 590150 | `` Sexy::MemoryImage::`scalar deleting destructor' `` |
| 58FE20 | 5D | 590170 | `Sexy::MemoryImage::MemoryImage` |
| 58FE80 | 259 | 5901D0 | `Sexy::MemoryImage::MemoryImage` |
| 5900E0 | 91 | 590430 | `Sexy::MemoryImage::~MemoryImage` |
| 590180 | 3E | 5904D0 | `Sexy::MemoryImage::Init` |
| 5901C0 | 43 | 590510 | `Sexy::MemoryImage::BitsChanged` |
| 590210 | 8A3 | 590560 | `Sexy::MemoryImage::NormalDrawLine` |
| 590AC0 | 512 | 590E10 | `Sexy::MemoryImage::AdditiveDrawLine` |
| 590FE0 | 19E | 591330 | `Sexy::MemoryImage::DrawLine` |
| 591180 | E8A | 5914D0 | `Sexy::MemoryImage::NormalDrawLineAA` |
| 592010 | 16A | 592360 | `Sexy::MemoryImage::DrawLineAA` |
| 592180 | D9 | 5924D0 | `Sexy::MemoryImage::CommitBits` |
| 592260 | 15 | 5925B0 | `Sexy::MemoryImage::SetImageMode` |
| 592280 | A | 5925D0 | `Sexy::MemoryImage::SetVolatile` |
| 592290 | 225 | 5925E0 | `Sexy::MemoryImage::GetNativeAlphaData` |
| 5924C0 | 254 | 592810 | `Sexy::MemoryImage::GetRLAlphaData` |
| 592720 | 230 | 592A70 | `Sexy::MemoryImage::GetRLAdditiveData` |
| 592950 | 7B | 592CA0 | `Sexy::MemoryImage::PurgeBits` |
| 5929D0 | 4B | 592D20 | `Sexy::MemoryImage::DeleteSWBuffers` |
| 592A20 | A | 592D70 | `Sexy::MemoryImage::Delete3DBuffers` |
| 592A30 | 14 | 592D80 | `Sexy::MemoryImage::DeleteExtraBuffers` |
| 592A50 | 25 | 592DA0 | `Sexy::MemoryImage::ReInit` |
| 592A80 | 3B | 592DD0 | `Sexy::MemoryImage::DeleteNativeData` |
| 592AC0 | C7 | 592E10 | `Sexy::MemoryImage::SetBits` |
| 592B90 | 39 | 592EE0 | `Sexy::MemoryImage::Create` |
| 592BD0 | 1DD | 592F20 | `Sexy::MemoryImage::GetBits` |
| 592DB0 | 1D5 | 593100 | `Sexy::MemoryImage::FillRect` |
| 592F90 | 63 | 5932E0 | `Sexy::MemoryImage::ClearRect` |
| 593000 | 43 | 593350 | `Sexy::MemoryImage::Clear` |
| 593050 | ACB | 5933A0 | `Sexy::MemoryImage::AdditiveBlt` |
| 593B20 | E71 | 593E70 | `Sexy::MemoryImage::NormalBlt` |
| 5949A0 | 62 | 594CF0 | `Sexy::MemoryImage::Blt` |
| 594A10 | 4D | 594D60 | `Sexy::MemoryImage::BltF` |
| 594A60 | 3A4 | 594DB0 | `Sexy::MemoryImage::BltRotatedClipHelper` |
| 594E10 | F6 | 595160 | `Sexy::MemoryImage::StretchBltClipHelper` |
| 594F10 | FD | 595260 | `Sexy::MemoryImage::StretchBltMirrorClipHelper` |
| 595010 | 2B37 | 595360 | `Sexy::MemoryImage::BltRotated` |
| 597B50 | 1469 | 597EA0 | `Sexy::MemoryImage::SlowStretchBlt` |
| 598FC0 | 210 | 599310 | `Sexy::MemoryImage::FastStretchBlt` |
| 5991D0 | 97 | 599520 | `Sexy::MemoryImage::StretchBlt` |
| 599270 | 213 | 5995C0 | `Sexy::MemoryImage::BltMatrixHelper` |
| 599490 | 7A | 5997E0 | `Sexy::MemoryImage::BltMatrix` |
| 599510 | 10B | 599860 | `Sexy::MemoryImage::BltTrianglesTexHelper` |
| 599620 | 18B | 599970 | `Sexy::MemoryImage::FillScanLinesWithCoverage` |
| 5997B0 | 7A | 599B00 | `Sexy::MemoryImage::BltTrianglesTex` |
| 599830 | A3 | 599B80 | `Sexy::MemoryImage::Palletize` |
| 5998E0 | 36 | 599C30 | `Sexy::SysFont::SysFont` |
| 599920 | 1E | 599C70 | `` Sexy::SysFont::`scalar deleting destructor' `` |
| 599940 | 30 | 599C90 | `Sexy::SysFont::SysFont` |
| 599970 | E0 | 599CC0 | `Sexy::SysFont::Init` |
| 599A50 | 63 | 599DA0 | `Sexy::SysFont::SysFont` |
| 599AC0 | 1B | 599E10 | `Sexy::SysFont::~SysFont` |
| 599AE0 | 88 | 599E30 | `Sexy::SysFont::StringWidth` |
| 599B70 | 814 | 599EC0 | `Sexy::SysFont::DrawString` |
| 59A390 | 20 | 59A6E0 | `Sexy::SysFont::Duplicate` |
| 59A3B0 | 17A | 59A700 | `Sexy::Quantize8Bit` |
| 59A530 | E | 59A880 | `Sexy::SharedImage::SharedImage` |
| 59A540 | 17 | 59A890 | `Sexy::SharedImageRef::SharedImageRef` |
| 59A560 | B | 59A8B0 | `Sexy::SharedImageRef::SharedImageRef` |
| 59A570 | 5 | 59A8C0 | `Sexy::SharedImageRef::~SharedImageRef` |
| 59A580 | 42 | 59A8D0 | `Sexy::SharedImageRef::Release` |
| 59A5D0 | 1E | 59A920 | `Sexy::SharedImageRef::operator=` |
| 59A5F0 | 12 | 59A940 | `Sexy::SharedImageRef::operator=` |
| 59A610 | 15 | 59A960 | `Sexy::SharedImageRef::operator=` |
| 59A630 | 5 | 59A980 | `Sexy::SharedImageRef::operator Sexy::Image *` |
| 59A640 | F | 59A990 | `Sexy::SharedImageRef::operator Sexy::MemoryImage *` |
| 59A650 | C | 59A9A0 | `Sexy::SharedImageRef::operator Sexy::DDImage *` |
| 59A660 | F1 | 59A9B0 | `GetD3D8AdapterInfo2` |
| 59A760 | 51 | 59AAB0 | `Sexy::GetD3D8AdapterInfo` |
| 59A7C0 | 31 | 59AB10 | `std::wstring::operator=` |
| 59A800 | E0 | 59AB50 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::insert` |
| 59A8E0 | 2BF | 59AC30 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::erase` |
| 59ABA0 | 6A | 556780 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::find` |
| 59AC10 | A5 | 59AEF0 | `std::vector<int>::vector<int>` |
| 59ACC0 | 1E | 59AFA0 | `std::vector<Sexy::TextureDataPiece>::size` |
| 59ACE0 | 3B | 59AFC0 | `std::vector<Sexy::TextureDataPiece>::clear` |
| 59AD20 | 69 | 59B000 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |
| 59AD90 | 1F | 59BC30 | `std::list<Sexy::FontLayer>::back` |
| 59ADB0 | 1D | 5563A0 | `std::list<Sexy::ResourceManager::BaseRes*>::_Tidy` |
| 59ADD0 | B6 | 59B070 | `Sexy::TRect<double>::Intersection` |
| 59AE90 | 13 | 541940 | `std::vector<Sexy::DataElement*>::size` |
| 59AEB0 | 5F | 59B130 | `std::vector<Sexy::DataElement*>::push_back` |
| 59AF10 | 15F | 59B190 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::insert` |
| 59B070 | 30F | 59B2F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::erase` |
| 59B380 | DC | 59B600 | `std::_Tree<std::_Tmap_traits<char, int>>::insert` |
| 59B460 | 77 | 59B6E0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Tree<std::_Tmap_traits<std::string, std::string>>` |
| 59B4F0 | 167 | 59B770 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::insert` |
| 59B660 | 77 | 59B8E0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Tree<std::_Tmap_traits<char, Sexy::CharData>>` |
| 59B6F0 | DE | 59B970 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::insert` |
| 59B7D0 | 68 | 59BA50 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::find` |
| 59B840 | DE | 59BAC0 | `std::_Tree<std::_Tmap_traits<char, char>>::insert` |
| 59B920 | 68 | 59BBA0 | `std::_Tree<std::_Tmap_traits<char, char>>::find` |
| 59B990 | 1D | 59BC10 | `std::list<Sexy::FontLayer>::~list<Sexy::FontLayer>` |
| 59B9B0 | 26 | 59BC50 | `std::list<Sexy::FontLayer>::push_back` |
| 59B9E0 | 15F | 59BC80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::insert` |
| 59BB40 | 78 | 556EF0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::find` |
| 59BBC0 | 77 | 59BDE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>` |
| 59BC50 | 1D | 59BE70 | `std::list<Sexy::ActiveFontLayer>::~list<Sexy::ActiveFontLayer>` |
| 59BC70 | 41 | 59BE90 | `std::list<Sexy::ActiveFontLayer>::operator=` |
| 59BCC0 | 3E | 59BEE0 | `std::list<Sexy::ActiveFontLayer>::clear` |
| 59BD00 | 1D | 59BF20 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::operator!=` |
| 59BD20 | 20 | 59BF40 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator::operator->` |
| 59BD40 | 2C | 59BF60 | `std::pair<const std::string, Sexy::DataElement*>::pair<const std::string, Sexy::DataElement*>` |
| 59BD70 | 7B | 59BF90 | `std::pair<const std::string, std::string>::pair<const std::string, std::string>` |
| 59BDF0 | 7E | 59C010 | `std::string::find_first_of` |
| 59BE70 | 1E8 | 59C090 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Insert` |
| 59C060 | 50 | 5586A0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Rrotate` |
| 59C0B0 | 38 | 59C280 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Tidy` |
| 59C0F0 | D3 | 59C2C0 | `std::vector<int>::resize` |
| 59C1D0 | D6 | 59C3A0 | `std::vector<Sexy::TextureDataPiece>::resize` |
| 59C2B0 | 44 | 59C480 | `std::vector<Sexy::TextureDataPiece>::erase` |
| 59C300 | 56 | 59C4D0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::equal_range` |
| 59C360 | 1A | 59C530 | `std::list<Sexy::SexyMatrix3>::_Buynode` |
| 59C380 | 1A | 59C550 | `std::list<Sexy::GraphicsState>::_Buynode` |
| 59C3A0 | 86 | 59C570 | `std::vector<Sexy::DataElement*>::insert` |
| 59C430 | 1E8 | 59C630 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Insert` |
| 59C620 | 77 | 59C840 | `std::_Tree<std::_Tmap_traits<char, int>>::_Tree<std::_Tmap_traits<char, int>>` |
| 59C6B0 | 1EF | 59C8D0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Insert` |
| 59C8A0 | 38 | 59CAC0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Tidy` |
| 59C8E0 | 6C | 59CB00 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Copy` |
| 59C950 | 1EA | 59CB70 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Insert` |
| 59CB40 | 6F | 59CD60 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Copy` |
| 59CBB0 | 1EA | 59CDD0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Insert` |
| 59CDA0 | 38 | 59CFC0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Tidy` |
| 59CDE0 | 1E8 | 59D000 | `std::_Tree<std::_Tmap_traits<char, char>>::_Insert` |
| 59CFD0 | 38 | 59D1F0 | `std::_Tree<std::_Tmap_traits<char, char>>::_Tidy` |
| 59D010 | 1A | 59D230 | `std::list<Sexy::FontLayer>::_Buynode` |
| 59D030 | 1E8 | 59D250 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Insert` |
| 59D220 | 38 | 59D440 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Tidy` |
| 59D260 | 6C | 59D480 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Copy` |
| 59D2D0 | 38 | 59D4F0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Tidy` |
| 59D310 | 22 | 59D530 | `std::list<Sexy::ActiveFontLayer>::_Iterator<1>::operator--` |
| 59D340 | C7 | 59D560 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::erase` |
| 59D410 | 1DA | 59D630 | `std::vector<Sexy::TextureDataPiece>::_Insert_n` |
| 59D6D0 | 7B | 59D8F0 | `std::vector<Sexy::TextureDataPiece>::_Xlen` |
| 59D750 | 34 | 5422C0 | `std::list<Sexy::Widget*>::clear` |
| 59D790 | 3A | 59D970 | `std::list<Sexy::GraphicsState>::_Buynode` |
| 59D7D0 | 9A | 59D9B0 | `std::list<Sexy::GraphicsState>::_Incsize` |
| 59D870 | 218 | 59DA50 | `std::vector<Sexy::DataElement*>::_Insert_n` |
| 59DA90 | A1 | 59DC70 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Buynode` |
| 59DB50 | C7 | 59DD30 | `std::_Tree<std::_Tmap_traits<char, int>>::erase` |
| 59DC20 | 6C | 59DE00 | `std::_Tree<std::_Tmap_traits<char, int>>::_Copy` |
| 59DC90 | 50 | 55EB10 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::_Rrotate` |
| 59DCE0 | 3B | 59DEC0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Buynode` |
| 59DD20 | 9B | 59DF00 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Copy` |
| 59DDE0 | 8C | 59DFC0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Buynode` |
| 59DE90 | C7 | 59E070 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::erase` |
| 59DF60 | 9B | 59E140 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Copy` |
| 59E020 | 4C | 59E200 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Lrotate` |
| 59E070 | 1C | 59E250 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Max` |
| 59E090 | 13 | 59E270 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Min` |
| 59E0B0 | 50 | 59E290 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Rrotate` |
| 59E100 | 37 | 59E2E0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Buynode` |
| 59E140 | 7B | 59E320 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Buynode` |
| 59E1E0 | C7 | 59E3C0 | `std::_Tree<std::_Tmap_traits<char, char>>::erase` |
| 59E2B0 | 4C | 59E490 | `std::_Tree<std::_Tmap_traits<char, char>>::_Lrotate` |
| 59E300 | 50 | 59E4E0 | `std::_Tree<std::_Tmap_traits<char, char>>::_Rrotate` |
| 59E350 | 38 | 59E530 | `std::_Tree<std::_Tmap_traits<char, char>>::_Buynode` |
| 59E390 | 3F | 59E570 | `std::list<Sexy::FontLayer>::clear` |
| 59E3D0 | 7B | 59E5B0 | `std::list<Sexy::FontLayer>::_Buynode` |
| 59E470 | 9A | 59E650 | `std::list<Sexy::FontLayer>::_Incsize` |
| 59E510 | C7 | 59E6F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::erase` |
| 59E5E0 | A1 | 59E7C0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Buynode` |
| 59E6A0 | C7 | 59E880 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::erase` |
| 59E770 | 9A | 59E950 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Copy` |
| 59E820 | 37 | 59EA00 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Buynode` |
| 59E860 | 7B | 59EA40 | `std::list<Sexy::ActiveFontLayer>::_Buynode` |
| 59E900 | 9A | 59EAE0 | `std::list<Sexy::ActiveFontLayer>::_Incsize` |
| 59E9A0 | 61 | 59EB80 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::_Inc` |
| 59EA10 | 75 | 59EBF0 | `std::vector<double>::_Xlen` |
| 59EA90 | 61 | 59EC70 | `std::_Tree<std::_Tmap_traits<char, char>>::const_iterator::_Inc` |
| 59EB00 | 41 | 59ECE0 | `std::list<Sexy::TRect<int>>::_Buynode` |
| 59EB50 | 9A | 59ED30 | `std::list<Sexy::TRect<int>>::_Incsize` |
| 59EBF0 | 20 | 59EDD0 | `std::vector<Sexy::TextureDataPiece>::_Ufill` |
| 59EC10 | 61 | 55C160 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::const_iterator::_Inc` |
| 59EC80 | 7B | 59EDF0 | `std::vector<Sexy::DataElement*>::_Xlen` |
| 59ED00 | 2B8 | 59EE70 | `std::_Tree<std::_Tmap_traits<char, int>>::erase` |
| 59EFC0 | 9A | 59F130 | `std::_Tree<std::_Tmap_traits<char, int>>::_Copy` |
| 59F070 | 1C | 5BF2A0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Max` |
| 59F090 | 13 | 59F1E0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Min` |
| 59F0B0 | 2D0 | 59F240 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::erase` |
| 59F380 | 3F | 59F510 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Erase` |
| 59F3C0 | 2BF | 59F550 | `std::_Tree<std::_Tmap_traits<char, char>>::erase` |
| 59F680 | 37 | 59F810 | `std::_Tree<std::_Tmap_traits<char, char>>::_Buynode` |
| 59F6C0 | 30F | 59F850 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::erase` |
| 59F9D0 | 2B8 | 59FB60 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::erase` |
| 59FC90 | 35 | 55F8F0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Erase` |
| 59FCD0 | 77 | 59FE20 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::_Dec` |
| 59FD50 | 77 | 59FEA0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::const_iterator::_Dec` |
| 59FDD0 | 77 | 59FF20 | `std::_Tree<std::_Tmap_traits<char, char>>::const_iterator::_Dec` |
| 59FE50 | 77 | 5A0020 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::const_iterator::_Dec` |
| 59FED0 | 60 | 5A00A0 | `std::_Tree_nod<std::_Tmap_traits<char, Sexy::CharData>>::_Node::_Node` |
| 59FF30 | 76 | 5A0100 | `std::pair<const std::string, std::string>::pair<const std::string, std::string>` |
| 59FFB0 | 35 | 5A0180 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Erase` |
| 59FFF0 | 35 | 5A0200 | `std::_Tree<std::_Tmap_traits<char, char>>::_Erase` |
| 5A0030 | 1C | 5A0240 | `std::_Tree<std::_Tmap_traits<char, char>>::_Max` |
| 5A0050 | 61 | 5A0260 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::const_iterator::_Inc` |
| 5A00C0 | 8A | 5A02D0 | `PointClipper<std::less<float>>::ClipPoints` |
| 5A0150 | 8A | 5A0360 | `PointClipper<std::greater_equal<float>>::ClipPoints` |
| 5A01E0 | 12F | 5A03F0 | `D3DTestPixelConvert<unsigned long>` |
| 5A0310 | 133 | 5A0520 | `D3DTestPixelConvert<unsigned short>` |
| 5A0450 | 41 | 5A0660 | `stdext::unchecked_copy<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*>` |
| 5A04A0 | 21 | 5A06B0 | `std::vector<Sexy::TextureDataPiece>::_Umove<Sexy::TextureDataPiece*>` |
| 5A04D0 | 1E | 5A06E0 | `std::fill<Sexy::TextureDataPiece*, Sexy::TextureDataPiece>` |
| 5A04F0 | 4F | 542A40 | `std::_Allocate<std::_List_nod<Sexy::Widget*>::_Node>` |
| 5A0540 | 4B | 5A0700 | `std::_Allocate<std::_List_nod<Sexy::SexyMatrix3>::_Node>` |
| 5A0590 | 4B | 5A0750 | `std::_Allocate<std::_List_nod<Sexy::GraphicsState>::_Node>` |
| 5A05E0 | 22 | 542A90 | `std::vector<int>::_Umove<int*>` |
| 5A0610 | 50 | 5A07A0 | `std::_Allocate<std::_List_nod<Sexy::FontLayer>::_Node>` |
| 5A0660 | 4F | 5A07F0 | `std::_Allocate<double>` |
| 5A06B0 | 4F | 542AC0 | `std::_Allocate<int>` |
| 5A0700 | 4E | 5A0840 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Node>` |
| 5A0750 | 4B | 5A08F0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, Sexy::CharData>>::_Node>` |
| 5A07A0 | 51 | 5A0990 | `std::_Construct<Sexy::FontLayer, Sexy::FontLayer>` |
| 5A0800 | 52 | 5A09F0 | `std::_Construct<Sexy::ActiveFontLayer, Sexy::ActiveFontLayer>` |
| 5A0860 | 51 | 5A0890 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, int>>::_Node>` |
| 5A08C0 | 87 | 5A0A50 | `Sexy::GraphicsState::GraphicsState` |
| 5A0950 | 1E0 | 5A0AE0 | `PointClipper<std::less<float>>::ClipPoint` |
| 5A0B70 | 1E0 | 5A0D00 | `PointClipper<std::greater_equal<float>>::ClipPoint` |
| 5A0D90 | 36 | 5A0F20 | `std::_Find<std::string*, std::string>` |
| 5A0DD0 | 39 | 5A0F60 | `std::_Distance2<std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::iterator, unsigned int>` |
| 5A0E10 | 25 | 5A0FA0 | `std::_Uninit_fill_n<Sexy::TextureDataPiece*, unsigned int, Sexy::TextureDataPiece, std::allocator<Sexy::TextureDataPiece>>` |
| 5A0E40 | 4D | 5A0FD0 | `std::_Copy_backward_opt<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*>` |
| 5A0E90 | A1 | 5A1020 | `std::list<Sexy::ActiveFontLayer>::_Insert<std::list<Sexy::ActiveFontLayer>::_Const_iterator<1>>` |
| 5A0FA0 | 62 | 5A1130 | `std::list<Sexy::ActiveFontLayer>::erase` |
| 5A1010 | 25 | 5A11A0 | `std::_Uninit_copy<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*, std::allocator<Sexy::TextureDataPiece>>` |
| 5A1040 | 32 | 5A11D0 | `_wmemset` |
| 5A1080 | C8 | 5A1210 | `std::_Locinfo::_Locinfo` |
| 5A1150 | 2E | 5A12E0 | `std::_Locinfo::_Getname` |
| 5A1180 | 77 | 5A1310 | `std::locale::_Locimp::~_Locimp` |
| 5A1200 | 7C | 5A1390 | `std::locale::_Locimp::_Locimp` |
| 5A1280 | 167 | 5A1410 | `std::locale::locale` |
| 5A1410 | 7F | 5A15A0 | `std::locale::operator=` |
| 5A1490 | 1E | 5A1620 | `` std::locale::_Locimp::`vector deleting destructor' `` |
| 5A14B0 | 18 | 5BBB90 | `std::basic_istream<char>::_Sentry_base::~_Sentry_base` |
| 5A14D0 | 9A | 5A1640 | `GetPakPtr` |
| 5A1570 | 60 | 5A16E0 | `p_fopen` |
| 5A15D0 | 32 | 5A1740 | `p_fclose` |
| 5A1610 | 29 | 5A1780 | `p_fseek` |
| 5A1640 | 26 | 5A17B0 | `p_ftell` |
| 5A1670 | 2E | 5A17E0 | `p_fread` |
| 5A16A0 | 26 | 5A1810 | `p_fgetc` |
| 5A16D0 | 28 | 5A1840 | `p_ungetc` |
| 5A1700 | 26 | 5A1870 | `p_feof` |
| 5A1730 | 39 | 5A18A0 | `Sexy::XMLParser::XMLParser` |
| 5A1770 | 1E | 5A18E0 | `` Sexy::XMLParser::`scalar deleting destructor' `` |
| 5A1790 | 72 | 5A1900 | `Sexy::XMLParser::~XMLParser` |
| 5A1810 | 12 | 5A1980 | `Sexy::XMLParser::Fail` |
| 5A1830 | 2A | 5A19A0 | `Sexy::XMLParser::Init` |
| 5A1860 | 14E | 5A19D0 | `Sexy::XMLParser::AddAttribute` |
| 5A19B0 | 151 | 5A1B20 | `Sexy::XMLParser::AddAttributeEncoded` |
| 5A1B10 | D5 | 5A1C80 | `Sexy::XMLParser::OpenFile` |
| 5A1BF0 | 17F7 | 5A1D60 | `Sexy::XMLParser::NextElement` |
| 5A33F0 | 4 | 5A3560 | `Sexy::XMLParser::HasFailed` |
| 5A3400 | 26 | 5A3570 | `Sexy::XMLParser::GetErrorText` |
| 5A3430 | 4 | 5A35A0 | `Sexy::XMLParser::GetCurrentLineNum` |
| 5A3440 | 26 | 5A35B0 | `Sexy::XMLParser::GetFileName` |
| 5A3470 | 18 | 5A35E0 | `Sexy::XMLParser::SetStringSource` |
| 5A3490 | 1F | 5A3600 | `Sexy::SexyMatrix3::LoadIdentity` |
| 5A34B0 | 64 | 5A3620 | `Sexy::SexyMatrix3::operator*` |
| 5A3520 | 25 | 5A3690 | `Sexy::SexyMatrix3::operator*` |
| 5A3550 | 47 | 5A36C0 | `Sexy::SexyMatrix3::operator*` |
| 5A35A0 | 5 | 5A3710 | `Sexy::SexyTransform2D::SexyTransform2D` |
| 5A35B0 | 10 | 5A3720 | `Sexy::SexyTransform2D::operator=` |
| 5A35C0 | 3E | 5A3730 | `Sexy::SexyTransform2D::Translate` |
| 5A3600 | 71 | 5A3770 | `Sexy::SexyTransform2D::RotateRad` |
| 5A3680 | 37 | 5A37F0 | `Sexy::SexyTransform2D::Scale` |
| 5A36C0 | 16 | 5A3830 | `Sexy::SEHCatcher::SEHCatcher` |
| 5A36E0 | D | 5A3850 | `Sexy::SEHCatcher::~SEHCatcher` |
| 5A36F0 | 37 | 5A3860 | `Sexy::SEHCatcher::UnhandledExceptionFilter` |
| 5A3730 | 1B1 | 5A38A0 | `Sexy::SEHCatcher::LoadImageHelp` |
| 5A38F0 | 11 | 5A3A60 | `Sexy::SEHCatcher::UnloadImageHelp` |
| 5A3910 | 80 | 5A3A80 | `StrToLongHex` |
| 5A3990 | BDE | 5A3B00 | `Sexy::SEHCatcher::GetSymbolsFromMapFile` |
| 5A4570 | 38 | 5A46E0 | `std::map<std::pair<unsigned long, unsigned long>, std::string>::~map<std::pair<unsigned long, unsigned long>, std::string>` |
| 5A45B0 | 38 | 5A4720 | `std::map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>::~map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>` |
| 5A45F0 | 815 | 5A4760 | `Sexy::SEHCatcher::DoHandleDebugEvent` |
| 5A4E10 | 1DC | 5A4F80 | `Sexy::SEHCatcher::IntelWalk` |
| 5A4FF0 | 417 | 5A5160 | `Sexy::SEHCatcher::ImageHelpWalk` |
| 5A5410 | A7 | 5A5580 | `Sexy::SEHCatcher::GetLogicalAddress` |
| 5A54C0 | 8F | 5A5630 | `Sexy::SEHCatcher::GetFilename` |
| 5A5550 | 1D9 | 5A56C0 | `SEHProgressWindowProc` |
| 5A5730 | 17E | 5A58A0 | `CreateProgressWindow` |
| 5A58B0 | A4 | 5A5A20 | `Sexy::SEHCatcher::SEHWindowProc` |
| 5A5960 | FD | 5A5AD0 | `Sexy::SEHCatcher::SubmitInfoWindowProc` |
| 5A5A60 | B9 | 5A5BD0 | `Sexy::SEHCatcher::WriteToFile` |
| 5A5B20 | 11F9 | 5A5C90 | `Sexy::SEHCatcher::SubmitReportThread` |
| 5A6D20 | 2D2 | 5A6E90 | `Sexy::SEHCatcher::ShowSubmitInfoDialog` |
| 5A7000 | 401 | 5A7170 | `Sexy::SEHCatcher::ShowErrorDialog` |
| 5A7410 | 48E | 5A7580 | `Sexy::SEHCatcher::GetSysInfo` |
| 5A78A0 | 1F | 5A7A10 | `Sexy::PropertiesParser::PropertiesParser` |
| 5A78C0 | 1E | 5A7A30 | `` Sexy::PropertiesParser::`scalar deleting destructor' `` |
| 5A78E0 | 15E | 5A7A50 | `Sexy::PropertiesParser::Fail` |
| 5A7A40 | 2C | 5A7BB0 | `Sexy::PropertiesParser::~PropertiesParser` |
| 5A7A70 | 1D4 | 5A7BE0 | `Sexy::PropertiesParser::ParseSingleElement` |
| 5A7C50 | 371 | 5A7DC0 | `Sexy::PropertiesParser::ParseStringArray` |
| 5A7FD0 | C52 | 5A8140 | `Sexy::PropertiesParser::ParseProperties` |
| 5A8C30 | 2B8 | 5A8DA0 | `Sexy::PropertiesParser::DoParseProperties` |
| 5A8EF0 | BE | 5A9060 | `Sexy::PropertiesParser::ParsePropertiesBuffer` |
| 5A8FB0 | 26 | 5A9120 | `Sexy::PropertiesParser::GetErrorText` |
| 5A8FE0 | D1 | 5A9150 | `CalcCPUSpeed` |
| 5A90C0 | 10 | 5A9230 | `Sexy::PerfTimer::PerfTimer` |
| 5A90D0 | 49 | 5A9240 | `Sexy::PerfTimer::CalcDuration` |
| 5A9120 | C | 5A9290 | `Sexy::PerfTimer::Start` |
| 5A9130 | 1D | 5A92A0 | `Sexy::PerfTimer::Stop` |
| 5A9150 | 13 | 5A92C0 | `Sexy::PerfTimer::GetDuration` |
| 5A9170 | 4B | 5A92E0 | `Sexy::PerfTimer::GetCPUSpeed` |
| 5A91C0 | 147 | 5A9330 | `InsertPerfRecord` |
| 5A9310 | B1 | 5A9480 | `CollatePerfRecords` |
| 5A93D0 | 6 | 5A9540 | `Sexy::SexyPerf::IsPerfOn` |
| 5A93E0 | 5D | 5A9550 | `Sexy::SexyPerf::BeginPerf` |
| 5A9440 | F6 | 5A95B0 | `Sexy::SexyPerf::EndPerf` |
| 5A9540 | 1DE | 5A96B0 | `Sexy::SexyPerf::GetResults` |
| 5A9720 | 5 | 5A9890 | `Sexy::MTRand::MTRand` |
| 5A9730 | 10 | 5A98A0 | `Sexy::MTRand::MTRand` |
| 5A9740 | 20 | 5A98B0 | `Sexy::MTRand::SetRandAllowed` |
| 5A9760 | 51 | 5A98D0 | `Sexy::MTRand::SRand` |
| 5A97C0 | A | 5A9930 | `Sexy::MTRand::Next` |
| 5A97D0 | FD | 5A9940 | `Sexy::MTRand::NextNoAssert` |
| 5A98D0 | 10 | 5A9A40 | `Sexy::MTRand::NextNoAssert` |
| 5A98E0 | 7 | 5A9A50 | `Sexy::MTRand::Next` |
| 5A98F0 | 31 | 5A9A60 | `Sexy::MTRand::NextNoAssert` |
| 5A9930 | 10 | 5A9AA0 | `Sexy::MTRand::Next` |
| 5A9940 | 111 | 5A9AB0 | `Sexy::GetKeyCodeFromName` |
| 5A9A60 | DF | 5A9BD0 | `Sexy::InternetManager::InternetManager` |
| 5A9B40 | 1E | 5A9CB0 | `` Sexy::InternetManager::`scalar deleting destructor' `` |
| 5A9B60 | F5 | 5A9CD0 | `Sexy::InternetManager::~InternetManager` |
| 5A9C60 | 8 | 5A9DD0 | `Sexy::InternetManager::Init` |
| 5A9C70 | 91 | 5A9DE0 | `Sexy::InternetManager::FindAdInstanceInList` |
| 5A9D10 | 27B | 5A9E80 | `Sexy::InternetManager::ConfirmParsed` |
| 5A9F90 | 665 | 5AA100 | `Sexy::InternetManager::ParseAdLine` |
| 5AA600 | 5F | 5AA770 | `Sexy::AdInstance::~AdInstance` |
| 5AA660 | 589 | 5AA7D0 | `Sexy::InternetManager::EnsureSufficientMoreGamesAds` |
| 5AABF0 | 8 | 5AAD60 | `std::set<std::string, Sexy::StringLessNoCase>::~set<std::string, Sexy::StringLessNoCase>` |
| 5AAC00 | 131 | 5AAD70 | `Sexy::InternetManager::LoadAdList` |
| 5AAD40 | 1C9 | 5AAEB0 | `Sexy::InternetManager::GenAdLine` |
| 5AAF10 | 172 | 5AB080 | `Sexy::InternetManager::SaveAdList` |
| 5AB090 | 399 | 5AB200 | `Sexy::InternetManager::Update` |
| 5AB430 | 54 | 5AB5A0 | `Sexy::InternetManager::GetUpdateURL` |
| 5AB490 | 5B | 5AB600 | `Sexy::InternetManager::CheckAdResources` |
| 5AB4F0 | 47 | 5AB660 | `Sexy::InternetManager::CheckAdResources` |
| 5AB540 | 5E | 5AB6B0 | `Sexy::InternetManager::HasNewAds` |
| 5AB5A0 | 328 | 5AB710 | `Sexy::InternetManager::TryShowAd` |
| 5AB8D0 | AE | 5ABA40 | `Sexy::HTTPTransfer::HTTPTransfer` |
| 5AB980 | 1E | 5ABAF0 | `` Sexy::HTTPTransfer::`scalar deleting destructor' `` |
| 5AB9A0 | 14A | 5ABB10 | `Sexy::HTTPTransfer::~HTTPTransfer` |
| 5ABAF0 | 299 | 5ABC60 | `Sexy::HTTPTransfer::GetAbsURL` |
| 5ABD90 | E | 5ABF00 | `Sexy::HTTPTransfer::Fail` |
| 5ABDA0 | 109 | 5ABF10 | `Sexy::HTTPTransfer::SocketWait` |
| 5ABEB0 | 861 | 5AC020 | `Sexy::HTTPTransfer::GetThreadProc` |
| 5AC720 | 9 | 5AC890 | `Sexy::HTTPTransfer::GetThreadProcStub` |
| 5AC730 | 280 | 5AC8A0 | `Sexy::HTTPTransfer::PrepareTransfer` |
| 5AC9B0 | 32 | 5ACB20 | `Sexy::HTTPTransfer::StartTransfer` |
| 5AC9F0 | 1A2 | 5ACB60 | `Sexy::HTTPTransfer::GetHelper` |
| 5ACBA0 | 83 | 5ACD10 | `Sexy::HTTPTransfer::Get` |
| 5ACC30 | 4C | 5ACDA0 | `Sexy::HTTPTransfer::SendRequestString` |
| 5ACC80 | F | 5ACDF0 | `Sexy::HTTPTransfer::Abort` |
| 5ACC90 | 7C | 5ACE00 | `Sexy::HTTPTransfer::Reset` |
| 5ACD10 | 1EF | 5ACE80 | `Sexy::HTTPTransfer::UpdateStatus` |
| 5ACF00 | 25 | 5AD070 | `Sexy::HTTPTransfer::WaitFor` |
| 5ACF30 | F | 5AD0A0 | `Sexy::HTTPTransfer::GetResultCode` |
| 5ACF40 | 5F | 5AD0B0 | `Sexy::HTTPTransfer::GetContent` |
| 5ACFA0 | FC | 5AD110 | `Sexy::WinInetHTTPTransfer::WinInetHTTPTransfer` |
| 5AD0A0 | 1E | 5AD210 | `` Sexy::WinInetHTTPTransfer::`scalar deleting destructor' `` |
| 5AD0C0 | 21E | 5AD230 | `Sexy::WinInetHTTPTransfer::~WinInetHTTPTransfer` |
| 5AD2E0 | 28 | 5AD450 | `Sexy::WinInetHTTPTransfer::Get` |
| 5AD310 | B1 | 5AD480 | `Sexy::WinInetHTTPTransfer::Reset` |
| 5AD3D0 | F | 5AD540 | `Sexy::WinInetHTTPTransfer::Abort` |
| 5AD3E0 | 1F | 5AD550 | `Sexy::WinInetHTTPTransfer::WaitFor` |
| 5AD400 | 195 | 5AD570 | `Sexy::WinInetHTTPTransfer::GetContent` |
| 5AD5A0 | 1A | 5AD710 | `Sexy::WinInetHTTPTransfer::TransferThreadProcStub` |
| 5AD5C0 | 58 | 5AD730 | `Sexy::WinInetHTTPTransfer::GetHelper` |
| 5AD620 | 4D4 | 5AD790 | `Sexy::WinInetHTTPTransfer::PrepareTransfer` |
| 5ADB00 | 53 | 5ADC70 | `Sexy::WinInetHTTPTransfer::StartTransfer` |
| 5ADB60 | 497 | 5ADCD0 | `Sexy::WinInetHTTPTransfer::TransferThreadProc` |
| 5AE000 | E | 5AE170 | `Sexy::WinInetHTTPTransfer::Fail` |
| 5AE010 | 8DB | 5AE180 | `Sexy::GetDirectXErrorString` |
| 5AEF80 | 4B | 5AF0F0 | `SexyAllocMap::SexyAllocMap` |
| 5AEFD0 | 225 | 5AF140 | `SexyDumpUnfreed` |
| 5AF200 | 5D | 5AF370 | `OutputDebug` |
| 5AF260 | A | 5AF3D0 | `Sexy::CritSect::CritSect` |
| 5AF270 | 8 | 5AF3E0 | `Sexy::CritSect::~CritSect` |
| 5AF280 | 5 | 5AF3F0 | `Sexy::Rand` |
| 5AF290 | A | 5AF400 | `Sexy::Rand` |
| 5AF2A0 | E | 5AF410 | `Sexy::Rand` |
| 5AF2B0 | A | 5AF420 | `Sexy::SRand` |
| 5AF2C0 | A4 | 5AF430 | `Sexy::CheckFor98Mill` |
| 5AF370 | A4 | 5AF4E0 | `Sexy::CheckForVista` |
| 5AF420 | 27 | 5AF590 | `Sexy::GetAppDataFolder` |
| 5AF450 | F8 | 5AF5C0 | `Sexy::SetAppDataFolder` |
| 5AF550 | 274 | 5AF6C0 | `Sexy::URLEncode` |
| 5AF810 | A7 | 5AF980 | `Sexy::StringToUpper` |
| 5AF8C0 | A7 | 5AFA30 | `Sexy::StringToLower` |
| 5AF970 | CE | 5AFAE0 | `Sexy::StringToWString` |
| 5AFA40 | 94 | 5AFBB0 | `Sexy::WStringToString` |
| 5AFAE0 | 1A | 5AFC80 | `Sexy::WStringToSexyString` |
| 5AFB00 | 27 | 5AFC50 | `Sexy::SexyStringToString` |
| 5AFB30 | 16 | 5AFCA0 | `Sexy::SexyStringToWString` |
| 5AFB50 | 1A | 5AFCC0 | `Sexy::ToSexyString` |
| 5AFB70 | 94 | 5AFCE0 | `Sexy::Trim` |
| 5AFC10 | 152 | 5AFD80 | `Sexy::StringToInt` |
| 5AFD70 | 162 | 5AFEE0 | `Sexy::StringToInt` |
| 5AFEE0 | 160 | 5B0050 | `Sexy::StringToDouble` |
| 5B0040 | 9A | 5B01B0 | `Sexy::SetNumberLocale` |
| 5B0110 | 1A5 | 5B0280 | `Sexy::CommaSeperate` |
| 5B02C0 | 72 | 5B0430 | `Sexy::GetCurDir` |
| 5B0340 | 6F | 5B04B0 | `Sexy::GetFullPath` |
| 5B03B0 | 17 | 5B0520 | `Sexy::GetPathFrom` |
| 5B03D0 | 2DA | 5B0540 | `Sexy::Deltree` |
| 5B06B0 | 6E | 5B0820 | `Sexy::FileExists` |
| 5B0720 | 112 | 5B0890 | `Sexy::MkDir` |
| 5B0840 | 13 | 5B09B0 | `Sexy::GetFileName` |
| 5B0860 | 13 | 5B09D0 | `Sexy::GetFileDir` |
| 5B0880 | 86 | 5B09F0 | `Sexy::RemoveTrailingSlash` |
| 5B0910 | 89 | 5B0A80 | `Sexy::AddTrailingSlash` |
| 5B09A0 | 183 | 5B0B10 | `Sexy::vformat` |
| 5B0B30 | 1E | 5B0CA0 | `Sexy::StrFormat` |
| 5B0B50 | 4DF | 5B0CC0 | `Sexy::Evaluate` |
| 5B1030 | 2BE | 5B11A0 | `Sexy::XMLDecodeString` |
| 5B12F0 | 2AF | 5B1460 | `Sexy::XMLDecodeString` |
| 5B15A0 | E4 | 5B1710 | `Sexy::Upper` |
| 5B1690 | A9 | 5B1800 | `Sexy::StrFindNoCase` |
| 5B1740 | 198 | 5B18B0 | `Sexy::BetaSupport::BetaSupport` |
| 5B18E0 | 1E | 5B1A50 | `` Sexy::BetaSupport::`scalar deleting destructor' `` |
| 5B1900 | 144 | 5B1A70 | `Sexy::BetaSupport::~BetaSupport` |
| 5B1A50 | 79 | 5B1BC0 | `Sexy::BetaSupport::PositionDialog` |
| 5B1AD0 | 63 | 5B1C40 | `Sexy::BetaSupport::WaitForDialogClose` |
| 5B1B40 | 16E | 5B1CB0 | `Sexy::BetaSupport::ValidateWindowProc` |
| 5B1CB0 | 21F | 5B1E20 | `Sexy::BetaSupport::LoginWindowProc` |
| 5B1ED0 | 130 | 5B2040 | `Sexy::BetaSupport::ReadFromRegistry` |
| 5B2000 | BA | 5B2170 | `Sexy::BetaSupport::WriteToRegistry` |
| 5B20C0 | 44 | 5B2230 | `Sexy::BetaSupport::GetBetaSiteDomainName` |
| 5B2110 | 359 | 5B2280 | `Sexy::BetaSupport::GetLoginInfo` |
| 5B2470 | 121C | 5B25E0 | `Sexy::BetaSupport::ValidateWithServer` |
| 5B3690 | 6B | 5B3800 | `Sexy::BetaSupport::Validate` |
| 5B3700 | 1E | 5B3870 | `` Sexy::ResourceManager::SoundRes::`scalar deleting destructor' `` |
| 5B3720 | 1E | 5B3890 | `` Sexy::ResourceManager::FontRes::`scalar deleting destructor' `` |
| 5B3740 | 61 | 5B38B0 | `Sexy::ResourceManager::FontRes::~FontRes` |
| 5B37B0 | 6A | 5B3920 | `Sexy::ResourceManagerException::ResourceManagerException` |
| 5B3820 | 41 | 560ED0 | `` Sexy::D3DTester::TestException::`scalar deleting destructor' `` |
| 5B3870 | 2C | 560F20 | `Sexy::D3DTester::TestException::~TestException` |
| 5B38A0 | B | 5B3990 | `Sexy::ResourceManager::ImageRes::DeleteResource` |
| 5B38B0 | 27 | 5B39A0 | `Sexy::ResourceManager::SoundRes::DeleteResource` |
| 5B38E0 | 31 | 5B39D0 | `Sexy::ResourceManager::FontRes::DeleteResource` |
| 5B3920 | 169 | 5B3A10 | `Sexy::ResourceManager::ResourceManager` |
| 5B3A90 | 1E | 5B3B80 | `` Sexy::ResourceManager::`scalar deleting destructor' `` |
| 5B3AB0 | 5 | 5B3BA0 | `std::map<std::string, Sexy::ResourceManager::BaseRes*>::~map<std::string, Sexy::ResourceManager::BaseRes*>` |
| 5B3AC0 | 5 | 5B3BB0 | `std::map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>::~map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>` |
| 5B3AD0 | 143 | 5B3BC0 | `Sexy::ResourceManager::~ResourceManager` |
| 5B3C20 | 38 | 5B3D10 | `Sexy::ResourceManager::IsGroupLoaded` |
| 5B3C60 | B0 | 5B3D50 | `Sexy::ResourceManager::DeleteMap` |
| 5B3D10 | C7 | 5B3E00 | `Sexy::ResourceManager::DeleteResources` |
| 5B3DE0 | 41 | 5B3ED0 | `Sexy::ResourceManager::DeleteResources` |
| 5B3E30 | 26 | 5B3F20 | `Sexy::ResourceManager::GetErrorText` |
| 5B3E60 | 4 | 5B3F50 | `Sexy::ResourceManager::HadError` |
| 5B3E70 | 251 | 5B3F60 | `Sexy::ResourceManager::Fail` |
| 5B40D0 | 517 | 5B41C0 | `Sexy::ResourceManager::ParseCommonResource` |
| 5B45F0 | 2F | 5B46E0 | `std::map<std::string, std::string>::operator=` |
| 5B4620 | 2AC | 5B4710 | `Sexy::ResourceManager::ParseSoundResource` |
| 5B48D0 | C8 | 5B49C0 | `ReadIntVector` |
| 5B49A0 | F61 | 5B4A90 | `Sexy::ResourceManager::ParseImageResource` |
| 5B5910 | 5FF | 5B5A00 | `Sexy::ResourceManager::ParseFontResource` |
| 5B5F10 | 275 | 5B6000 | `Sexy::ResourceManager::ParseSetDefaults` |
| 5B6190 | 47C | 5B6280 | `Sexy::ResourceManager::ParseResources` |
| 5B6610 | 320 | 5B6700 | `Sexy::ResourceManager::DoParseResources` |
| 5B6930 | 231 | 5B6A20 | `Sexy::ResourceManager::ParseResourcesFile` |
| 5B6B70 | 239 | 5B6C60 | `Sexy::ResourceManager::LoadAlphaGridImage` |
| 5B6DB0 | 18E | 5B6EA0 | `Sexy::ResourceManager::LoadAlphaImage` |
| 5B6F40 | 45C | 5B7030 | `Sexy::ResourceManager::DoLoadImage` |
| 5B73A0 | 5 | 5B7490 | `Sexy::ResourceManager::DeleteImage` |
| 5B73B0 | A1 | 5B74A0 | `Sexy::ResourceManager::LoadImageA` |
| 5B7460 | 15A | 5B7550 | `Sexy::ResourceManager::DoLoadSound` |
| 5B75C0 | 546 | 5B76B0 | `Sexy::ResourceManager::DoLoadFont` |
| 5B7B10 | 80 | 5B7C00 | `Sexy::ResourceManager::LoadFont` |
| 5B7B90 | 11A | 5B7C80 | `Sexy::ResourceManager::LoadNextResource` |
| 5B7CB0 | 58 | 5B7DA0 | `Sexy::ResourceManager::StartLoadResources` |
| 5B7D10 | 64 | 5B7E00 | `Sexy::ResourceManager::LoadResources` |
| 5B7D80 | BE | 5B7E70 | `Sexy::ResourceManager::GetNumResources` |
| 5B7E40 | D | 5B7F30 | `Sexy::ResourceManager::GetNumImages` |
| 5B7E50 | D | 5B7F40 | `Sexy::ResourceManager::GetNumSounds` |
| 5B7E60 | D | 5B7F50 | `Sexy::ResourceManager::GetNumFonts` |
| 5B7E70 | 24 | 5B7F60 | `Sexy::ResourceManager::GetNumResources` |
| 5B7EA0 | 62 | 5B7F90 | `Sexy::ResourceManager::GetFont` |
| 5B7F10 | 16E | 5B8000 | `Sexy::ResourceManager::GetImageThrow` |
| 5B8080 | 71 | 5B8170 | `Sexy::ResourceManagerException::ResourceManagerException` |
| 5B8100 | 136 | 5B81F0 | `Sexy::ResourceManager::GetSoundThrow` |
| 5B8240 | 135 | 5B8330 | `Sexy::ResourceManager::GetFontThrow` |
| 5B8380 | 95 | 5B8470 | `Sexy::ResourceManager::ReplaceImage` |
| 5B8420 | B | 5B8510 | `Sexy::DataElement::DataElement` |
| 5B8430 | 1E | 5B8520 | `` Sexy::DataElement::`scalar deleting destructor' `` |
| 5B8450 | 7 | 5B8540 | `Sexy::DataElement::~DataElement` |
| 5B8460 | 21 | 5B8550 | `Sexy::SingleDataElement::SingleDataElement` |
| 5B8490 | 1E | 5B8580 | `` Sexy::SingleDataElement::`scalar deleting destructor' `` |
| 5B84B0 | 72 | 5B85A0 | `Sexy::SingleDataElement::SingleDataElement` |
| 5B8530 | 81 | 5B8620 | `Sexy::SingleDataElement::~SingleDataElement` |
| 5B85C0 | 7A | 5B86B0 | `Sexy::SingleDataElement::Duplicate` |
| 5B8640 | 74 | 5B8730 | `Sexy::SingleDataElement::SingleDataElement` |
| 5B86C0 | 50 | 5B87B0 | `Sexy::ListDataElement::ListDataElement` |
| 5B8710 | 1E | 5B8800 | `` Sexy::ListDataElement::`scalar deleting destructor' `` |
| 5B8730 | BC | 5B8820 | `Sexy::ListDataElement::~ListDataElement` |
| 5B87F0 | B6 | 5B88E0 | `Sexy::ListDataElement::ListDataElement` |
| 5B88B0 | 14A | 5B89A0 | `Sexy::ListDataElement::operator=` |
| 5B8A00 | 68 | 5B8AF0 | `Sexy::ListDataElement::Duplicate` |
| 5B8A70 | 96 | 5B8B60 | `Sexy::DescParser::DescParser` |
| 5B8B10 | 1E | 5B8C00 | `` Sexy::DescParser::`scalar deleting destructor' `` |
| 5B8B30 | A1 | 5B8C20 | `Sexy::DescParser::~DescParser` |
| 5B8BE0 | 1C | 5B8CD0 | `Sexy::DescParser::Error` |
| 5B8C00 | DE | 5B8CF0 | `Sexy::DescParser::Dereference` |
| 5B8CE0 | 6B | 5B8DD0 | `Sexy::DescParser::IsImmediate` |
| 5B8D50 | 1EA | 5B8E40 | `Sexy::DescParser::Unquote` |
| 5B8F40 | 423 | 5B9030 | `Sexy::DescParser::GetValues` |
| 5B9370 | 25E | 5B9460 | `Sexy::DescParser::DataElementToString` |
| 5B95D0 | 139 | 5B96C0 | `Sexy::DescParser::DataToString` |
| 5B9710 | EE | 5B9800 | `Sexy::DescParser::DataToInt` |
| 5B9800 | 30D | 5B98F0 | `Sexy::DescParser::DataToStringVector` |
| 5B9B10 | 34 | 5B9C00 | `Sexy::DescParser::DataToList` |
| 5B9B50 | 166 | 5B9C40 | `Sexy::DescParser::DataToIntVector` |
| 5B9CC0 | 164 | 5B9DB0 | `Sexy::DescParser::DataToDoubleVector` |
| 5B9E30 | 377 | 5B9F20 | `Sexy::DescParser::ParseToList` |
| 5BA1B0 | 11C | 5BA2A0 | `Sexy::DescParser::ParseDescriptorLine` |
| 5BA2D0 | 3DD | 5BA3C0 | `Sexy::DescParser::LoadDescriptor` |
| 5BA6B0 | E | 5BA7A0 | `Sexy::Ratio::Ratio` |
| 5BA6C0 | 38 | 5BA7B0 | `Sexy::Ratio::Set` |
| 5BA700 | 55 | 5BA7F0 | `Sexy::SexyCache::~SexyCache` |
| 5BA760 | CC | 5BA850 | `Sexy::SexyCache::SexyCache` |
| 5BA830 | C | 5BA920 | `Sexy::SexyCache::Connected` |
| 5BA840 | B | 5BA930 | `Sexy::SexyCache::Disconnect` |
| 5BA850 | 208 | 5BA940 | `Sexy::SexyCache::GetData` |
| 5BAA60 | DD | 5BAB50 | `Sexy::SexyCache::FreeGetData` |
| 5BAB40 | 6C | 5BAC30 | `Sexy::SexyCache::SetFileDeps` |
| 5BABB0 | 15E | 5BACA0 | `Sexy::SexyCache::AllocSetData` |
| 5BAD10 | E2 | 5BAE00 | `Sexy::SexyCache::FreeSetData` |
| 5BAE00 | 91 | 5BAEF0 | `Sexy::SexyCache::SetData` |
| 5BAEA0 | 10 | 5BAF90 | `Sexy::SMemW` |
| 5BAEB0 | 40 | 5BAFA0 | `Sexy::SMemWStr` |
| 5BAEF0 | 10 | 5BAFE0 | `Sexy::SMemR` |
| 5BAF00 | 56 | 5BAFF0 | `Sexy::SMemRStr` |
| 5BAF60 | 25 | 5BB050 | `Sexy::EncodingParser::EncodingParser` |
| 5BAF90 | 1E | 5BB080 | `` Sexy::EncodingParser::`scalar deleting destructor' `` |
| 5BAFB0 | 6E | 5BB0A0 | `Sexy::EncodingParser::~EncodingParser` |
| 5BB020 | 56 | 5BB110 | `Sexy::EncodingParser::SetEncodingType` |
| 5BB090 | 42 | 5BB180 | `Sexy::EncodingParser::GetAsciiChar` |
| 5BB0E0 | 1DF | 5BB1D0 | `Sexy::EncodingParser::GetUTF8Char` |
| 5BB2E0 | 11F | 5BB3D0 | `Sexy::EncodingParser::GetUTF16Char` |
| 5BB400 | 9E | 5BB4F0 | `Sexy::EncodingParser::GetUTF16LEChar` |
| 5BB4A0 | B1 | 5BB590 | `Sexy::EncodingParser::GetUTF16BEChar` |
| 5BB560 | 12D | 5BB650 | `Sexy::EncodingParser::OpenFile` |
| 5BB690 | 21 | 5BB780 | `Sexy::EncodingParser::CloseFile` |
| 5BB6C0 | 31 | 5BB7B0 | `Sexy::EncodingParser::EndOfFile` |
| 5BB700 | 87 | 5BB7F0 | `Sexy::EncodingParser::SetStringSource` |
| 5BB790 | 96 | 5BB880 | `Sexy::EncodingParser::GetChar` |
| 5BB830 | 15 | 5BB920 | `Sexy::EncodingParser::PutChar` |
| 5BB850 | D5 | 5BB940 | `Sexy::EncodingParser::PutString` |
| 5BB930 | A1 | 5BBA20 | `std::string::insert` |
| 5BB9E0 | 49 | 5BBAD0 | `std::string::push_back` |
| 5BBA30 | 6A | 5BBB20 | `std::basic_istream<char>::sentry::sentry` |
| 5BBAA0 | 1D | 5BBBB0 | `std::basic_streambuf<char>::sgetc` |
| 5BBAC0 | 78 | 5BBBD0 | `std::basic_streambuf<char>::snextc` |
| 5BBB40 | 13 | 5BBC50 | `std::wstring::wstring` |
| 5BBB60 | 34 | 5BBC70 | `std::wstring::begin` |
| 5BBBA0 | 28 | 5BBCB0 | `std::wstring::end` |
| 5BBBD0 | 2C | 5BBCE0 | `std::wstring::operator[]` |
| 5BBC00 | 28 | 5BBD10 | `std::wstring::substr` |
| 5BBC30 | 34 | 5BBD40 | `std::_String_iterator<char>::operator+` |
| 5BBC70 | 43 | 5BBD80 | `std::vector<wchar_t>::back` |
| 5BBCC0 | 5F | 5BBDD0 | `std::vector<wchar_t>::push_back` |
| 5BBD20 | 13E | 5BBE30 | `std::map<std::string, std::string>::operator[]` |
| 5BBE60 | 78 | 5BBF70 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::find` |
| 5BBEE0 | 15F | 5BBFF0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::insert` |
| 5BC040 | 134 | 5BC150 | `std::map<std::pair<unsigned long, unsigned long>, std::string>::operator[]` |
| 5BC180 | 143 | 5BC290 | `std::map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>::operator[]` |
| 5BC2D0 | 72 | 5BC3E0 | `std::pair<const std::string, std::vector<std::string>>::pair<const std::string, std::vector<std::string>>` |
| 5BC350 | CE | 5BC460 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::insert` |
| 5BC420 | 35 | 5BC530 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::clear` |
| 5BC460 | 6E | 5BC570 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::find` |
| 5BC4D0 | 20 | 5BC5E0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::iterator::operator->` |
| 5BC4F0 | 1A | 5BE6B0 | `std::list<std::string>::_Tidy` |
| 5BC510 | 84 | 5BC600 | `std::list<std::string>::erase` |
| 5BC5A0 | 58 | 5BC690 | `std::list<std::string>::clear` |
| 5BC600 | 1A | 5BC6F0 | `std::list<Sexy::AdInstance>::~list<Sexy::AdInstance>` |
| 5BC620 | 3E | 5BC710 | `std::list<Sexy::AdInstance>::operator=` |
| 5BC660 | 62 | 5BC750 | `std::list<Sexy::AdInstance>::erase` |
| 5BC6D0 | 8D | 5BC7C0 | `std::list<Sexy::AdInstance>::clear` |
| 5BC760 | 72 | 5BC850 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |
| 5BC7E0 | 61 | 5BC8D0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::find` |
| 5BC850 | 34D | 5BC940 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::erase` |
| 5BCBA0 | FA | 5BCC90 | `std::map<std::string, Sexy::ResourceManager::BaseRes*>::operator[]` |
| 5BCCA0 | 142 | 5BCD90 | `std::map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>::operator[]` |
| 5BCDF0 | 26 | 541590 | `std::vector<std::pair<Sexy::Widget*, int>>::~vector<std::pair<Sexy::Widget*, int>>` |
| 5BCE20 | F | 5BCEE0 | `std::auto_ptr<ImageLib::Image>::~auto_ptr<ImageLib::Image>` |
| 5BCE30 | 59 | 5BCEF0 | `std::vector<double>::push_back` |
| 5BCE90 | DC | 5BCF50 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::insert` |
| 5BCF70 | 2BF | 5BD030 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::erase` |
| 5BD230 | 6A | 5BD2F0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::find` |
| 5BD2A0 | 22 | 5BD360 | `std::pair<const std::pair<unsigned long, unsigned long>, std::string>::~pair<const std::pair<unsigned long, unsigned long>, std::string>` |
| 5BD2D0 | 42 | 5BD390 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::~pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |
| 5BD320 | 1E | 5BD3E0 | `` Sexy::Buffer::`scalar deleting destructor' `` |
| 5BD340 | 148 | 5BD400 | `std::string::insert` |
| 5BD490 | 6D | 5BD550 | `std::string::find_first_not_of` |
| 5BD500 | 8A | 5BD5C0 | `std::basic_istream<char>::_Ipfx` |
| 5BD590 | 119 | 5BD650 | `std::basic_istream<char>::getline` |
| 5BD740 | 2A | 5BD800 | `std::basic_streambuf<char>::sbumpc` |
| 5BD770 | AF | 5BD830 | `std::wstring::append` |
| 5BD820 | CE | 5BD8E0 | `std::wstring::find` |
| 5BD8F0 | C0 | 5BD9B0 | `std::vector<wchar_t>::resize` |
| 5BD9B0 | 89 | 5BDA70 | `std::vector<wchar_t>::insert` |
| 5BDA40 | 25 | 5BDB00 | `std::vector<wchar_t>::_Ufill` |
| 5BDA70 | 208 | 5BDB30 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::insert` |
| 5BDC80 | 1E8 | 5BDD40 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Insert` |
| 5BDE70 | 21F | 5BDF30 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::insert` |
| 5BE090 | 32 | 5BE150 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Lbound` |
| 5BE0D0 | 1B | 5BE190 | `std::less<std::pair<unsigned long, unsigned long>>::operator()` |
| 5BE0F0 | 21F | 5BE1B0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::insert` |
| 5BE310 | 32 | 5BE3D0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Lbound` |
| 5BE350 | 35 | 5CB770 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Erase` |
| 5BE390 | 225 | 5BE410 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Insert` |
| 5BE5C0 | 46 | 5BE640 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Tidy` |
| 5BE610 | 1A | 5BE690 | `std::list<std::string>::_Buynode` |
| 5BE630 | 1A | 5BE6D0 | `std::list<Sexy::AdInstance>::_Buynode` |
| 5BE650 | 24 | 5BE6F0 | `std::list<Sexy::AdInstance>::_Const_iterator<1>::operator++` |
| 5BE680 | C7 | 5BE720 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |
| 5BE750 | 38 | 5BE7F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Tidy` |
| 5BE790 | 48 | 5BE830 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Lrotate` |
| 5BE7E0 | 1F | 5BE880 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Max` |
| 5BE800 | 1E | 5BE8A0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Min` |
| 5BE820 | 4C | 5BE8C0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Rrotate` |
| 5BE870 | 46 | 5BE910 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Tidy` |
| 5BE8C0 | 38 | 5BE960 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Tidy` |
| 5BE900 | 212 | 5BE9A0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::insert` |
| 5BEB20 | 56 | 5BEBC0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Erase` |
| 5BEB80 | 38 | 5BEC20 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Tidy` |
| 5BEBC0 | 212 | 5BEC60 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::insert` |
| 5BEDE0 | 38 | 5BEE80 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Tidy` |
| 5BEE20 | 38 | 5BEEC0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Tidy` |
| 5BEE60 | 72 | 5BEF20 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |
| 5BEEE0 | 85 | 5BEFA0 | `std::vector<double>::insert` |
| 5BEF70 | 5D | 5BF030 | `std::vector<double>::erase` |
| 5BEFD0 | 1A | 5BF090 | `std::vector<double>::_Ufill` |
| 5BEFF0 | 1ED | 5BF0B0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Insert` |
| 5BF1E0 | 38 | 5BF2C0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Tidy` |
| 5BF220 | 166 | 5BF300 | `std::string::insert` |
| 5BF390 | 6D | 5BF470 | `std::wstring::_Chassign` |
| 5BF400 | 59 | 5BF4E0 | `std::_String_const_iterator<char>::operator+=` |
| 5BF460 | 53 | 5BF540 | `std::_String_const_iterator<wchar_t>::_String_const_iterator<wchar_t>` |
| 5BF4C0 | 58 | 5BF5A0 | `std::vector<wchar_t>::erase` |
| 5BF520 | 1FA | 5BF600 | `std::vector<wchar_t>::_Insert_n` |
| 5BF720 | 7B | 5BF800 | `std::vector<wchar_t>::_Xlen` |
| 5BF7A0 | 8A | 5BF880 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Lbound` |
| 5BF830 | 35 | 5BF910 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Buynode` |
| 5BF870 | 9A | 5BF950 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Incsize` |
| 5BF910 | 53 | 5BF9F0 | `std::vector<unsigned char>::erase` |
| 5BF970 | 7B | 5BFA50 | `std::vector<unsigned char>::_Xlen` |
| 5BF9F0 | 86 | 5BFAD0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Buynode` |
| 5BFA90 | D5 | 5BFB70 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::insert` |
| 5BFB70 | C7 | 5BFC50 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::erase` |
| 5BFC40 | 1E6 | 5BFD20 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Insert` |
| 5BFE30 | D5 | 5BFF10 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::insert` |
| 5BFF10 | C7 | 5BFFF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::erase` |
| 5BFFE0 | 1E8 | 5C00C0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Insert` |
| 5C01D0 | 77 | 5C02B0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::const_iterator::_Dec` |
| 5C0250 | B7 | 5C03B0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::erase` |
| 5C0310 | 39 | 5C0470 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Lbound` |
| 5C0350 | 45 | 5C04B0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Lrotate` |
| 5C03A0 | 49 | 5C0500 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Rrotate` |
| 5C03F0 | 3F | 5C0550 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Buynode` |
| 5C0430 | 61 | 5CBC60 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::const_iterator::_Inc` |
| 5C04A0 | 7B | 5C0590 | `std::list<Sexy::AdInstance>::_Buynode` |
| 5C0540 | 9A | 5C0630 | `std::list<Sexy::AdInstance>::_Incsize` |
| 5C05E0 | 30F | 5C06D0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |
| 5C08F0 | 62 | 5C09E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Lbound` |
| 5C0960 | B7 | 5C0A50 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::erase` |
| 5C0A20 | C7 | 5C0B10 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::erase` |
| 5C0AF0 | 4C | 5C0BE0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Lrotate` |
| 5C0B40 | 50 | 5C0C30 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Rrotate` |
| 5C0B90 | 61 | 5C0C80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::const_iterator::_Inc` |
| 5C0C00 | C7 | 5C0CF0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::erase` |
| 5C0CD0 | F1 | 5C0DC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::insert` |
| 5C0DD0 | C7 | 5C0EC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::erase` |
| 5C0EA0 | 1E8 | 5C0F90 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Insert` |
| 5C1090 | 62 | 5C1180 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Lbound` |
| 5C1100 | 73 | 5C11F0 | `std::list<Sexy::ResourceManager::BaseRes*>::list<Sexy::ResourceManager::BaseRes*>` |
| 5C1190 | 33 | 55AC30 | `std::list<Sexy::Dialog*>::_Buynode` |
| 5C11D0 | 9A | 5C1280 | `std::list<Sexy::ResourceManager::BaseRes*>::_Incsize` |
| 5C1270 | C7 | 5C1320 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::erase` |
| 5C1340 | 207 | 5C13F0 | `std::vector<double>::_Insert_n` |
| 5C1550 | C7 | 5C1600 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::erase` |
| 5C1620 | 10B | 5C16D0 | `std::wstring::append` |
| 5C1730 | 30F | 5C17E0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::erase` |
| 5C1A40 | 4C | 5C1AF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Lrotate` |
| 5C1A90 | 1C | 5C1B40 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Max` |
| 5C1AB0 | 50 | 5C1B60 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Rrotate` |
| 5C1B00 | 37 | 5C1BB0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Buynode` |
| 5C1B40 | A3 | 5C1BF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Buynode` |
| 5C1C00 | 30F | 5C1CB0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::erase` |
| 5C1F10 | 4C | 5C2FF0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Lrotate` |
| 5C1F60 | 77 | 5C2070 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Buynode` |
| 5C1FF0 | 2C6 | 5C2100 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::erase` |
| 5C22C0 | 56 | 5C2410 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Erase` |
| 5C2320 | 62 | 5C2470 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Ubound` |
| 5C2390 | 37 | 5C24E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Buynode` |
| 5C23D0 | 35 | 5C2520 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::clear` |
| 5C2410 | 3D | 5C2560 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Buynode` |
| 5C2450 | 6D | 5C25A0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::const_iterator::_Inc` |
| 5C24C0 | 317 | 5C2610 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::erase` |
| 5C27E0 | 37 | 5C2930 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Buynode` |
| 5C2820 | 30F | 5C2970 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::erase` |
| 5C2B30 | 37 | 5C2C80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Buynode` |
| 5C2B70 | 327 | 5C2CC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::erase` |
| 5C2EA0 | 50 | 5C1FE0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Rrotate` |
| 5C2EF0 | 37 | 5C2030 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Buynode` |
| 5C2F30 | 86 | 5C3040 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Buynode` |
| 5C2FD0 | 37 | 5C30E0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Buynode` |
| 5C3010 | 77 | 59FFA0 | `std::_Tree<std::_Tmap_traits<char, int>>::const_iterator::_Dec` |
| 5C3090 | 61 | 55BA20 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::const_iterator::_Inc` |
| 5C3100 | 6D | 5C3120 | `std::pair<const std::string, std::vector<std::string>>::pair<const std::string, std::vector<std::string>>` |
| 5C3170 | 56 | 5C3190 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Erase` |
| 5C31D0 | 56 | 5C31F0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Erase` |
| 5C3230 | 61 | 5C3250 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::const_iterator::_Inc` |
| 5C32A0 | 1C | 5CC050 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Max` |
| 5C32C0 | 3B | 5C3330 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Erase` |
| 5C3300 | 5E | 5C3370 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Erase` |
| 5C3360 | 1C | 5C33D0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Max` |
| 5C3380 | 98 | 5C33F0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Erase` |
| 5C3420 | 1C | 5C1FC0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Max` |
| 5C3440 | 77 | 5C0330 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::const_iterator::_Dec` |
| 5C34C0 | 61 | 5C32C0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::const_iterator::_Inc` |
| 5C3530 | 4E | 5C3490 | `std::_Tree_nod<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Node::_Node` |
| 5C3580 | 6D | 5C34E0 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |
| 5C35F0 | 61 | 5C3550 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::const_iterator::_Inc` |
| 5C3660 | 29 | 5C35C0 | `std::operator==<wchar_t,std::char_traits<wchar_t>,std::allocator<wchar_t>>` |
| 5C3690 | 3F | 5C35F0 | `std::find<std::list<std::string>::_Iterator<1>, std::string>` |
| 5C36D0 | A06 | 5C3630 | `GetPathFrom_<std::string, CharToCharFunc>` |
| 5C40E0 | AB | 5C4040 | `GetFileName_<std::string, CharToCharFunc>` |
| 5C4190 | 92 | 5C40F0 | `GetFileDir_<std::string, CharToCharFunc>` |
| 5C4230 | 9E | 5C4190 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |
| 5C42D0 | B6 | 5C4230 | `std::operator+<wchar_t,std::char_traits<wchar_t>,std::allocator<wchar_t>>` |
| 5C4390 | 1D | 5C42F0 | `std::vector<wchar_t>::_Umove<wchar_t*>` |
| 5C43B0 | 48 | 5C4310 | `std::_Allocate<unsigned char>` |
| 5C4400 | 22 | 5C4360 | `std::vector<double>::_Umove<double*>` |
| 5C4430 | 51 | 5C43F0 | `std::_Construct<Sexy::AdInstance, Sexy::AdInstance>` |
| 5C4490 | 4B | 5C4450 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Node>` |
| 5C44E0 | 4B | 5C44A0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Node>` |
| 5C4530 | 50 | 5C4550 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Node>` |
| 5C4580 | 57 | 5C44F0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Node>` |
| 5C45E0 | B5 | 5C45A0 | `Sexy::AdInstance::AdInstance` |
| 5C46A0 | 40 | 5C4660 | `std::string::operator=` |
| 5C46E0 | 34 | 5C46A0 | `std::_String_iterator<wchar_t>::operator+` |
| 5C4720 | 73 | 5C46E0 | `std::list<std::string>::list<std::string>` |
| 5C47B0 | 98 | 5C4770 | `std::wstring::assign` |
| 5C4850 | 6D | 5C4810 | `std::wstring::compare` |
| 5C48C0 | 5E | 5C4880 | `std::_String_const_iterator<wchar_t>::operator+=` |
| 5C4920 | 5F | 5C48E0 | `std::_Transform<char*, std::_String_iterator<char>, int (__cdecl*)(int)>` |
| 5C4980 | 4D | 5C4940 | `std::_Find<std::list<std::string>::_Iterator<0>, std::string>` |
| 5C49D0 | 7A | 5C4990 | `std::_Copy_opt<std::reverse_iterator<const wchar_t*>, std::_Vector_iterator<wchar_t>>` |
| 5C4A50 | 39 | 5C4A10 | `std::_Distance2<std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::iterator, unsigned int>` |
| 5C4A90 | A1 | 5C4A50 | `std::list<Sexy::ResourceManager::BaseRes*>::_Insert<std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>>` |
| 5C4BB0 | A1 | 5C4BD0 | `std::list<std::string>::_Insert<std::list<std::string>::_Const_iterator<1>>` |
| 5C4CD0 | B2 | 5C4CF0 | `std::string::_Replace<char*>` |
| 5C4D90 | C3 | 5C4DB0 | `std::string::_Replace<std::_String_iterator<char>>` |
| 5C4E60 | A1 | 5C4E80 | `std::list<Sexy::AdInstance>::_Insert<std::list<Sexy::AdInstance>::_Const_iterator<1>>` |
| 5C4F80 | 89 | 5C4FA0 | `std::string::replace` |
| 5C5010 | 87 | 5C5030 | `std::string::_Construct<char*>` |
| 5C50E0 | 109 | 5C5100 | `std::string::_Construct<std::_String_iterator<char>>` |
| 5C5230 | 41 | 5C5250 | `std::string::reserve` |
| 5C5280 | 3A | 5C52A0 | `std::_String_const_iterator<char>::operator++` |
| 5C52C0 | 2E | 5C52E0 | `std::_String_const_iterator<char>::operator==` |
| 5C52F0 | 7 | 5C5310 | `Sexy::SoundManager::~SoundManager` |
| 5C5300 | 1F | 5C5320 | `` Sexy::SoundManager::`scalar deleting destructor' `` |
| 5C5320 | 7 | 5C5340 | `Sexy::SoundInstance::~SoundInstance` |
| 5C5330 | 1F | 5C5350 | `` Sexy::SoundInstance::`scalar deleting destructor' `` |
| 5C5350 | 9A | 5C5370 | `GetPakPtr` |
| 5C53F0 | 60 | 5C5410 | `p_fopen` |
| 5C5450 | 3C | 5C5470 | `p_fclose` |
| 5C5490 | 28 | 5C54B0 | `p_fseek` |
| 5C54C0 | 2D | 5C54E0 | `p_ftell` |
| 5C54F0 | 3C | 5C5510 | `p_fread` |
| 5C5530 | 26 | 5C5550 | `p_feof` |
| 5C5560 | 2BE | 5C5580 | `Sexy::DSoundManager::DSoundManager` |
| 5C5820 | 1E | 5C5840 | `` Sexy::DSoundManager::`scalar deleting destructor' `` |
| 5C5840 | C0 | 5C5860 | `Sexy::DSoundManager::~DSoundManager` |
| 5C5900 | 75 | 5C5920 | `Sexy::DSoundManager::FindFreeChannel` |
| 5C5980 | C | 5C59A0 | `Sexy::DSoundManager::Initialized` |
| 5C5990 | 35 | 5C59B0 | `Sexy::DSoundManager::VolumeToDB` |
| 5C59D0 | 3B | 5C59F0 | `Sexy::DSoundManager::SetVolume` |
| 5C5A10 | 44C | 5C5A30 | `Sexy::DSoundManager::LoadWAVSound` |
| 5C5E60 | 21D | 5C5E80 | `Sexy::DSoundManager::LoadFModSound` |
| 5C6080 | 21 | 5C60A0 | `p_fseek64_wrap` |
| 5C60B0 | 3C | 5C60D0 | `ov_pak_open` |
| 5C60F0 | 1BA | 5C6110 | `Sexy::DSoundManager::LoadOGGSound` |
| 5C62B0 | 440 | 5C62D0 | `Sexy::DSoundManager::LoadAUSound` |
| 5C66F0 | 475 | 5C6710 | `Sexy::DSoundManager::LoadSound` |
| 5C6B70 | 8B | 5C6B90 | `Sexy::DSoundManager::LoadSound` |
| 5C6C00 | 41 | 5C6C20 | `Sexy::DSoundManager::ReleaseSound` |
| 5C6C50 | 1B | 5C6C70 | `Sexy::DSoundManager::GetFreeSoundId` |
| 5C6C70 | 34 | 5C6C90 | `Sexy::DSoundManager::GetNumSounds` |
| 5C6CB0 | 20 | 5C6CD0 | `Sexy::DSoundManager::SetBaseVolume` |
| 5C6CD0 | 20 | 5C6CF0 | `Sexy::DSoundManager::SetBasePan` |
| 5C6CF0 | 4E | 5C6D10 | `Sexy::DSoundManager::GetTheFileTime` |
| 5C6D40 | 360 | 5C6D60 | `Sexy::DSoundManager::WriteWAV` |
| 5C70A0 | 2E8 | 5C70C0 | `Sexy::DSoundManager::WriteToSexyCache` |
| 5C7390 | 29F | 5C73B0 | `Sexy::DSoundManager::ReadFromSexyCache` |
| 5C7630 | 15D | 5C7650 | `Sexy::DSoundManager::GetSoundInstance` |
| 5C7790 | 2F | 5C77B0 | `Sexy::DSoundManager::ReleaseSounds` |
| 5C77C0 | 2F | 5C77E0 | `Sexy::DSoundManager::ReleaseChannels` |
| 5C77F0 | 40 | 5C7810 | `Sexy::DSoundManager::ReleaseFreeChannels` |
| 5C7830 | 32 | 5C7850 | `Sexy::DSoundManager::StopAllSounds` |
| 5C7870 | 115 | 5C7890 | `Sexy::DSoundManager::GetMasterVolume` |
| 5C7990 | 131 | 5C79B0 | `Sexy::DSoundManager::SetMasterVolume` |
| 5C7AD0 | 21 | 5C7AF0 | `Sexy::DSoundManager::SetCooperativeWindow` |
| 5C7B00 | 140 | 5C7B20 | `Sexy::DSoundInstance::DSoundInstance` |
| 5C7C40 | 1E | 5C7C60 | `` Sexy::DSoundInstance::`scalar deleting destructor' `` |
| 5C7C60 | 5C | 5C7C80 | `Sexy::DSoundInstance::~DSoundInstance` |
| 5C7CC0 | 83 | 5C7CE0 | `Sexy::DSoundInstance::RehupVolume` |
| 5C7D50 | 1B | 5C7D70 | `Sexy::DSoundInstance::RehupPan` |
| 5C7D70 | 10 | 5C7D90 | `Sexy::DSoundInstance::Release` |
| 5C7D80 | 11 | 5C7DA0 | `Sexy::DSoundInstance::SetVolume` |
| 5C7DA0 | 11 | 5C7DC0 | `Sexy::DSoundInstance::SetPan` |
| 5C7DC0 | 11 | 5C7DE0 | `Sexy::DSoundInstance::SetBaseVolume` |
| 5C7DE0 | 11 | 5C7E00 | `Sexy::DSoundInstance::SetBasePan` |
| 5C7E00 | 59 | 5C7E20 | `Sexy::DSoundInstance::Play` |
| 5C7E60 | 25 | 5C7E80 | `Sexy::DSoundInstance::Stop` |
| 5C7E90 | 8D | 5C7EB0 | `Sexy::DSoundInstance::AdjustPitch` |
| 5C7F20 | 2C | 5C7F40 | `Sexy::DSoundInstance::IsPlaying` |
| 5C7F50 | 2E | 5C7F70 | `Sexy::DSoundInstance::IsReleased` |
| 5C7F80 | 4 | 5C7FA0 | `Sexy::DSoundInstance::GetVolume` |
| 5C7F90 | 68 | 5C7FB0 | `CheckBassFunction` |
| 5C8000 | 59A | 5C8020 | `Sexy::BASS_INSTANCE::BASS_INSTANCE` |
| 5C85A0 | 1E | 5C85C0 | `` Sexy::BASS_INSTANCE::`scalar deleting destructor' `` |
| 5C85C0 | 15 | 5C85E0 | `Sexy::BASS_INSTANCE::~BASS_INSTANCE` |
| 5C85E0 | 18 | 5C8600 | `Sexy::BASS_INSTANCE::BASS_MusicSetAmplify` |
| 5C8600 | E | 5C8620 | `Sexy::BASS_INSTANCE::BASS_MusicPlay` |
| 5C8610 | 37 | 5C8630 | `Sexy::BASS_INSTANCE::BASS_MusicPlayEx` |
| 5C8650 | E | 5C8670 | `Sexy::BASS_INSTANCE::BASS_ChannelResume` |
| 5C8660 | 1D | 5C8680 | `Sexy::BASS_INSTANCE::BASS_StreamPlay` |
| 5C8680 | 59 | 5C86A0 | `Sexy::LoadBassDLL` |
| 5C86E0 | 35 | 5C8700 | `Sexy::FreeBassDLL` |
| 5C8720 | 1C | 5C8740 | `Sexy::BassMusicInfo::BassMusicInfo` |
| 5C8740 | 1F8 | 5C8760 | `Sexy::BassMusicInterface::BassMusicInterface` |
| 5C8940 | 1E | 5C8960 | `` Sexy::BassMusicInterface::`scalar deleting destructor' `` |
| 5C8960 | 5 | 5C8980 | `std::map<int, Sexy::BassMusicInfo>::~map<int, Sexy::BassMusicInfo>` |
| 5C8970 | 75 | 5C8990 | `Sexy::BassMusicInterface::~BassMusicInterface` |
| 5C89F0 | 30E | 5C8A10 | `Sexy::BassMusicInterface::LoadMusic` |
| 5C8D00 | 12E | 5C8D20 | `Sexy::BassMusicInterface::PlayMusic` |
| 5C8E30 | 6D | 5C8E50 | `Sexy::BassMusicInterface::StopMusic` |
| 5C8EA0 | 7D | 5C8EC0 | `Sexy::BassMusicInterface::StopAllMusic` |
| 5C8F20 | A2 | 5C8F40 | `Sexy::BassMusicInterface::UnloadMusic` |
| 5C8FD0 | EE | 5C8FF0 | `Sexy::BassMusicInterface::UnloadAllMusic` |
| 5C90C0 | 68 | 5C90E0 | `Sexy::BassMusicInterface::PauseMusic` |
| 5C9130 | 92 | 5C9150 | `Sexy::BassMusicInterface::PauseAllMusic` |
| 5C91D0 | 8E | 5C91F0 | `Sexy::BassMusicInterface::ResumeAllMusic` |
| 5C9260 | 64 | 5C9280 | `Sexy::BassMusicInterface::ResumeMusic` |
| 5C92D0 | 13F | 5C92F0 | `Sexy::BassMusicInterface::FadeIn` |
| 5C9410 | 6D | 5C9430 | `Sexy::BassMusicInterface::FadeOut` |
| 5C9480 | 75 | 5C9520 | `Sexy::BassMusicInterface::SetVolume` |
| 5C9500 | 82 | 5C95A0 | `Sexy::BassMusicInterface::SetSongVolume` |
| 5C9590 | 94 | 5C9630 | `Sexy::BassMusicInterface::SetSongMaxVolume` |
| 5C9630 | 7D | 5C96D0 | `Sexy::BassMusicInterface::IsPlaying` |
| 5C96B0 | 8F | 5C9750 | `Sexy::BassMusicInterface::SetMusicAmplify` |
| 5C9740 | 115 | 5C97E0 | `Sexy::BassMusicInterface::Update` |
| 5C9860 | 74 | 5C9900 | `Sexy::BassMusicInterface::GetMusicOrder` |
| 5C98E0 | 68 | 5C9980 | `CheckFModFunction` |
| 5C9950 | 36C | 5C99F0 | `Sexy::FMOD_INSTANCE::FMOD_INSTANCE` |
| 5C9CC0 | 1E | 5C9D60 | `` Sexy::FMOD_INSTANCE::`scalar deleting destructor' `` |
| 5C9CE0 | 15 | 5C9D80 | `Sexy::FMOD_INSTANCE::~FMOD_INSTANCE` |
| 5C9D00 | 59 | 5C9DA0 | `Sexy::LoadFModDLL` |
| 5C9D60 | 35 | 5C9E00 | `Sexy::FreeFModDLL` |
| 5C9DA0 | 1F | 5C9E40 | `Sexy::FModMusicInfo::FModMusicInfo` |
| 5C9DC0 | 91 | 5C9E60 | `Sexy::FModMusicInterface::FModMusicInterface` |
| 5C9E60 | 1E | 5C9F00 | `` Sexy::FModMusicInterface::`scalar deleting destructor' `` |
| 5C9E80 | 5 | 5C9F20 | `std::map<int, Sexy::FModMusicInfo>::~map<int, Sexy::FModMusicInfo>` |
| 5C9E90 | 60 | 5C9F30 | `Sexy::FModMusicInterface::~FModMusicInterface` |
| 5C9EF0 | 512 | 5C9F90 | `Sexy::FModMusicInterface::LoadFMODSample` |
| 5CA410 | 11F | 5CA4B0 | `Sexy::FModMusicInterface::LoadSample` |
| 5CA530 | 3F9 | 5CA5D0 | `Sexy::FModMusicInterface::LoadSample` |
| 5CA930 | 79 | 5CA9D0 | `Sexy::FModMusicInterface::LoadMusic` |
| 5CA9B0 | 13A | 5CAA50 | `Sexy::FModMusicInterface::PlayMusic` |
| 5CAAF0 | 7E | 5CAB90 | `Sexy::FModMusicInterface::PauseMusic` |
| 5CAB70 | 7E | 5CAC10 | `Sexy::FModMusicInterface::ResumeMusic` |
| 5CABF0 | 7C | 5CAC90 | `Sexy::FModMusicInterface::StopMusic` |
| 5CAC70 | 92 | 5CAD10 | `Sexy::FModMusicInterface::StopAllMusic` |
| 5CAD10 | 15B | 5CADB0 | `Sexy::FModMusicInterface::FadeIn` |
| 5CAE70 | 61 | 5CAF10 | `Sexy::FModMusicInterface::FadeOut` |
| 5CAEE0 | 77 | 5C94A0 | `Sexy::BassMusicInterface::FadeOutAll` |
| 5CAF60 | C5 | 5CAF80 | `Sexy::FModMusicInterface::SetVolume` |
| 5CB030 | BB | 5CB050 | `Sexy::FModMusicInterface::SetSongVolume` |
| 5CB0F0 | 73 | 5CB110 | `Sexy::FModMusicInterface::IsPlaying` |
| 5CB170 | 166 | 5CB190 | `Sexy::FModMusicInterface::Update` |
| 5CB2E0 | 7 | 5CB300 | `Sexy::MusicInterface::MusicInterface` |
| 5CB2F0 | 1E | 5CB310 | `` Sexy::MusicInterface::`scalar deleting destructor' `` |
| 5CB310 | 7 | 5CB330 | `Sexy::MusicInterface::~MusicInterface` |
| 5CB320 | 3 | 5CB340 | `Sexy::MusicInterface::FadeIn` |
| 5CB330 | 3 | 5CB350 | `Sexy::MusicInterface::PlayMusic` |
| 5CB340 | 5 | 553970 | `Sexy::SexyAppBase::ChangeDirHook` |
| 5CB350 | 2BF | 5CB360 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::erase` |
| 5CB610 | DE | 5CB620 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::insert` |
| 5CB6F0 | 6A | 5CB700 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::find` |
| 5CB760 | 38 | 5CB7B0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Tidy` |
| 5CB7A0 | 1E8 | 5CB7F0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Insert` |
| 5CB990 | 38 | 5CB9E0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Tidy` |
| 5CB9D0 | C7 | 5CBA20 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::erase` |
| 5CBAA0 | C7 | 5CBAF0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::erase` |
| 5CBB70 | 4C | 5CBBC0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Lrotate` |
| 5CBBC0 | 50 | 5CBC10 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Rrotate` |
| 5CBC10 | 37 | 5CBCD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Buynode` |
| 5CBC50 | 2BF | 5CBD10 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::erase` |
| 5CBF10 | 37 | 5C23D0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Buynode` |
| 5CBF50 | 77 | 5CBFD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::const_iterator::_Dec` |
| 5CBFD0 | 51 | 5C4390 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<Sexy::PerfInfo>>::_Node>` |
| 5CC030 | 123 | 5D0D40 | `_crc32` |
| 5CC160 | 7C | 5D0E70 | `_uncompress` |
| 5CC1E0 | 271 | 5D0EF0 | `Sexy::SexyApp::SexyApp` |
| 5CC460 | 1E | 5D1170 | `` Sexy::SexyApp::`scalar deleting destructor' `` |
| 5CC480 | 205 | 5D1190 | `Sexy::SexyApp::~SexyApp` |
| 5CC690 | 3EC | 5D13A0 | `Sexy::SexyApp::Validate` |
| 5CCA80 | 3B | 5D1790 | `Sexy::SexyApp::WriteRegistrationInfo` |
| 5CCAC0 | 5B4 | 5D17D0 | `Sexy::SexyApp::ReadRegistrationInfo` |
| 5CD080 | BA9 | 5D1D90 | `Sexy::SexyApp::ReadFromRegistry` |
| 5CDC30 | 127 | 5D2940 | `Sexy::SexyApp::WriteToRegistry` |
| 5CDD60 | 548 | 5D2A70 | `Sexy::SexyApp::OpenHTMLTemplate` |
| 5CE2B0 | D96 | 5D2FC0 | `Sexy::SexyApp::OpenRegisterPage` |
| 5CF050 | 63 | 5D3D60 | `Sexy::SexyApp::ShouldCheckForUpdate` |
| 5CF0C0 | 22 | 5D3DD0 | `Sexy::SexyApp::UpdateCheckQueried` |
| 5CF0F0 | 21 | 5D3E00 | `Sexy::SexyApp::URLOpenSucceeded` |
| 5CF120 | 99 | 5D3E30 | `Sexy::SexyApp::OpenRegisterPage` |
| 5CF1C0 | 3AD | 5D3ED0 | `Sexy::SexyApp::CheckSignature` |
| 5CF570 | 4E | 5D4280 | `Sexy::SexyApp::PreTerminate` |
| 5CF5C0 | 9C | 5D42D0 | `Sexy::SexyApp::OpenUpdateURL` |
| 5CF660 | 401 | 5D4370 | `Sexy::SexyApp::HandleCmdLineParam` |
| 5CFA70 | 489 | 5D4780 | `Sexy::SexyApp::GetGameSEHInfo` |
| 5CFF00 | 3BB | 5D4C10 | `Sexy::SexyApp::GetSEHWebParams` |
| 5D02C0 | 32 | 5D4FD0 | `Sexy::SexyApp::PreDisplayHook` |
| 5D0300 | 4CF | 5D5010 | `Sexy::SexyApp::InitPropertiesHook` |
| 5D07D0 | 4BD | 5D54E0 | `Sexy::SexyApp::Init` |
| 5D0C90 | 14 | 5D59A0 | `Sexy::SexyApp::UpdateFrames` |
| 5D0CB0 | CD | 5D59C0 | `Sexy::SexyApp::OverrideWindowProc` |
| 5D0D80 | 2A | 5D5A90 | `std::wstring::wstring` |
| 5D0DB0 | 9C | 5D5AC0 | `PopDRMComm::PopDRMComm` |
| 5D0E50 | 57 | 5D5B60 | `PopDRMComm::~PopDRMComm` |
| 5D0EB0 | 48 | 5D5BC0 | `PopDRMComm::Start` |
| 5D0F00 | 6C | 5D5C10 | `PopDRMComm::CreateSharedMemory` |
| 5D0F70 | 26 | 5D5C80 | `PopDRMComm::EnableLocking` |
| 5D0FA0 | 2E | 5D5CB0 | `PopDRMComm::QueryData` |
| 5D0FD0 | 77 | 5D5CE0 | `PopDRMComm::BuyGame` |
| 5D1050 | 51 | 5D5D60 | `PopDRMComm::DoIPC` |
| 5D10B0 | FC | 5D5DC0 | `PopDRMComm::EventThreadProc` |
| 5D11B0 | 5A | 5D5EC0 | `PopDRMComm::EventWndProc` |
| 5D1210 | 15F | 5D5F20 | `GetUTF8Char` |
| 5D1390 | 1B | 5D60A0 | `Sexy::Buffer::Buffer` |
| 5D13B0 | 30 | 5D60C0 | `Sexy::Buffer::~Buffer` |
| 5D13E0 | E9 | 5D60F0 | `Sexy::Buffer::UTF8ToWideString` |
| 5D14D0 | 8 | 5D61E0 | `Sexy::Buffer::SeekFront` |
| 5D14E0 | 43 | 5D61F0 | `Sexy::Buffer::Clear` |
| 5D1530 | 9A | 5D6240 | `Sexy::Buffer::WriteByte` |
| 5D15D0 | F7 | 5D62E0 | `Sexy::Buffer::WriteNumBits` |
| 5D16D0 | 12 | 5D63E0 | `Sexy::Buffer::WriteBoolean` |
| 5D16F0 | 16 | 5D6400 | `Sexy::Buffer::WriteShort` |
| 5D1710 | 2E | 5D6420 | `Sexy::Buffer::WriteLong` |
| 5D1740 | 49 | 5D6450 | `Sexy::Buffer::WriteString` |
| 5D1790 | 8E | 5D64A0 | `Sexy::Buffer::WriteLine` |
| 5D1820 | 27 | 5D6530 | `Sexy::Buffer::WriteBytes` |
| 5D1850 | 9A | 5D6560 | `Sexy::Buffer::SetData` |
| 5D18F0 | D9 | 5D6600 | `Sexy::Buffer::ReadByte` |
| 5D19D0 | D1 | 5D66E0 | `Sexy::Buffer::ReadNumBits` |
| 5D1AB0 | C | 5D67C0 | `Sexy::Buffer::ReadBoolean` |
| 5D1AC0 | 21 | 5D67D0 | `Sexy::Buffer::ReadShort` |
| 5D1AF0 | 34 | 5D6800 | `Sexy::Buffer::ReadLong` |
| 5D1B30 | 90 | 5D6840 | `Sexy::Buffer::ReadString` |
| 5D1BC0 | 8E | 5D68D0 | `Sexy::Buffer::ReadLine` |
| 5D1C50 | 25 | 5D6960 | `Sexy::Buffer::ReadBytes` |
| 5D1C80 | 28 | 5D6990 | `Sexy::Buffer::GetDataPtr` |
| 5D1CB0 | 10 | 5D69C0 | `Sexy::Buffer::GetDataLen` |
| 5D1CC0 | E | 5D69D0 | `Sexy::Buffer::AtEnd` |
| 5D1CD0 | 53 | 5D69E0 | `std::vector<unsigned char>::push_back` |
| 5D1D30 | 7F | 5D6A40 | `std::vector<unsigned char>::insert` |
| 5D1DB0 | 25 | 5D6AC0 | `std::vector<unsigned char>::_Ufill` |
| 5D1DE0 | 1E4 | 5D6AF0 | `std::vector<unsigned char>::_Insert_n` |
| 5D1FD0 | 241 | 5D6CE0 | `std::vector<unsigned char>::_Insert<unsigned char*>` |
| 5D2220 | 128 | 5D6F30 | `lClip` |
| 5D2350 | 12F | 5D7060 | `bClip` |
| 5D2480 | FE | 5D7190 | `leClip` |
| 5D2580 | FE | 5D7290 | `reClip` |
| 5D2680 | 100 | 5D7390 | `teClip` |
| 5D2780 | 100 | 5D7490 | `beClip` |
| 5D2880 | AC | 5D7590 | `clipShape` |
| 5D2930 | 3A5 | 5D7640 | `Sexy::SWHelper::SWDrawShape` |
| 5D2CE0 | 67 | 5D79F0 | `Sexy::SWTri_AddDrawTriFunc` |
| 5D2D50 | 87 | 5D7A60 | `Sexy::SWHelper::SWDrawTriangle` |
| 5D2DE0 | 9A | 5CC070 | `GetPakPtr` |
| 5D2E80 | 60 | 5CC110 | `p_fopen` |
| 5D2EE0 | 32 | 5CC170 | `p_fclose` |
| 5D2F20 | 29 | 5CC1B0 | `p_fseek` |
| 5D2F50 | 26 | 5CC1E0 | `p_ftell` |
| 5D2F80 | 33 | 5CC210 | `p_fread` |
| 5D2FC0 | 12 | 5CC250 | `ImageLib::Image::Image` |
| 5D2FE0 | 1E | 5CC270 | `` ImageLib::Image::`scalar deleting destructor' `` |
| 5D3000 | 11 | 5CC290 | `ImageLib::Image::~Image` |
| 5D3020 | 4 | 5CC2C0 | `ImageLib::Image::GetBits` |
| 5D3030 | 36 | 5CC2D0 | `png_pak_read_data` |
| 5D3070 | 199 | 5CC310 | `GetPNGImage` |
| 5D3210 | 159 | 5CC4B0 | `GetTGAImage` |
| 5D3370 | 38 | 5CC610 | `ReadBlobBlock` |
| 5D33B0 | 864 | 5CC650 | `GetGIFImage` |
| 5D3C20 | 1F | 5CCEC0 | `my_error_exit` |
| 5D3C40 | 209 | 5CCEE0 | `SetJpegTable` |
| 5D3E50 | 2933 | 5CD0F0 | `ImageLib::WriteJPEGImage` |
| 5D6790 | 1B1 | 5CFA30 | `ImageLib::WritePNGImage` |
| 5D6950 | C | 5CFBF0 | `init_source` |
| 5D6960 | 81 | 5CFC00 | `fill_input_buffer` |
| 5D69F0 | 31 | 5CFC90 | `skip_input_data` |
| 5D6A30 | 69 | 5CFCD0 | `jpeg_pak_src` |
| 5D6AA0 | 26A | 5CFD40 | `GetJPEGImage` |
| 5D6D10 | C3 | 5CFFB0 | `ImageLib::InitJPEG2000` |
| 5D6DE0 | 22 | 5D0080 | `ImageLib::CloseJPEG2000` |
| 5D6E10 | 10 | 5D00B0 | `ImageLib::SetJ2KCodecKey` |
| 5D6E20 | 14 | 5D00C0 | `Pak_seek` |
| 5D6E40 | 23 | 5D00E0 | `Pak_read` |
| 5D6E70 | 3B6 | 5D0110 | `GetJPEG2000Image` |
| 5D7230 | 862 | 5D04D0 | `ImageLib::GetImage` |
| 5D7AA0 | 5 | 5D7AF0 | `PakInterfaceBase::FOpen` |
| 5D7AB0 | 7 | 5D7B00 | `PakInterfaceBase::FGetS` |
| 5D7AC0 | 9A | 5D7B10 | `GetPakPtr` |
| 5D7B60 | A7 | 5D7BB0 | `StringToUpper` |
| 5D7C10 | A7 | 5D7C60 | `PakInterface::PakInterface` |
| 5D7CC0 | 79 | 5D7D10 | `PakInterface::~PakInterface` |
| 5D7D40 | 6B2 | 5D7D90 | `PakInterface::AddPakFile` |
| 5D8400 | 22 | 5D8450 | `PakRecord::~PakRecord` |
| 5D8430 | 43 | 5D8480 | `std::pair<const std::string, PakRecord>::~pair<const std::string, PakRecord>` |
| 5D8480 | EE | 5D84D0 | `FixFileName` |
| 5D8570 | 1B9 | 5D85C0 | `PakInterface::FOpen` |
| 5D8730 | 25 | 5D8780 | `PakInterface::FClose` |
| 5D8760 | 7F | 5D87B0 | `PakInterface::FSeek` |
| 5D87E0 | 1E | 5D8830 | `PakInterface::FTell` |
| 5D8800 | 7F | 5D8850 | `PakInterface::FRead` |
| 5D8880 | 55 | 5D88D0 | `PakInterface::FGetC` |
| 5D88E0 | 39 | 5D8930 | `PakInterface::UnGetC` |
| 5D8920 | 85 | 5D8970 | `PakInterface::FGetS` |
| 5D89B0 | 29 | 5D8A00 | `PakInterface::FEof` |
| 5D89E0 | 2DF | 5D8A30 | `PakInterface::PFindNext` |
| 5D8CC0 | E2 | 5D8D10 | `PakInterface::FindFirstFileA` |
| 5D8DB0 | 4E | 5D8E00 | `` PFindData::`scalar deleting destructor' `` |
| 5D8E00 | 5A | 5D8E50 | `PakInterface::FindNextFileA` |
| 5D8E60 | 21 | 5D8EB0 | `PakInterface::FindClose` |
| 5D8E90 | 27 | 5D8EE0 | `std::list<PakCollection>::push_back` |
| 5D8EC0 | 15F | 5D8F10 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::insert` |
| 5D9020 | 78 | 5D9070 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::find` |
| 5D90A0 | 97 | 5D90F0 | `std::pair<const std::string, PakRecord>::pair<const std::string, PakRecord>` |
| 5D9140 | 1A | 5D9190 | `std::list<PakCollection>::_Buynode` |
| 5D9160 | 1E8 | 5D91B0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Insert` |
| 5D9350 | 38 | 5D93A0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Tidy` |
| 5D9390 | 3B | 5D93E0 | `std::list<PakCollection>::_Buynode` |
| 5D93D0 | 9A | 5D9420 | `std::list<PakCollection>::_Incsize` |
| 5D9470 | C7 | 5D94C0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::erase` |
| 5D9540 | 8A | 5D9590 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Lbound` |
| 5D95D0 | 4C | 5D9620 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Lrotate` |
| 5D9620 | 50 | 5D9670 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Rrotate` |
| 5D9670 | 86 | 5D96C0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Buynode` |
| 5D9710 | 61 | 5D9760 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::const_iterator::_Inc` |
| 5D9780 | 31A | 5D97D0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::erase` |
| 5D9AA0 | 37 | 5D9AF0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Buynode` |
| 5D9AE0 | 77 | 5D9B30 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::const_iterator::_Dec` |
| 5D9B60 | 94 | 5D9BB0 | `std::pair<const std::string, PakRecord>::pair<const std::string, PakRecord>` |
| 5D9C00 | 7D | 5D9C50 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Erase` |
| 5D9C80 | 1C | 5D9CD0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Max` |
| 5D9CA0 | 4F | 560780 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<int>>::_Node>` |
| 5D9CF0 | 4B | 5D9CF0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, PakRecord>>::_Node>` |
| 5D9D40 | 15 | 5D9D40 | `BigInt::BigInt` |
| 5D9D60 | 1E | 5D9D60 | `` BigInt::`scalar deleting destructor' `` |
| 5D9D80 | 4A | 5D9D80 | `BigInt::BigInt` |
| 5D9DD0 | 1D | 5D9DD0 | `BigInt::BigInt` |
| 5D9DF0 | EC | 5D9DF0 | `BigInt::BigInt` |
| 5D9EE0 | 11 | 5D9EE0 | `BigInt::~BigInt` |
| 5D9F00 | 47 | 5D9F00 | `BigInt::Resize` |
| 5D9F50 | 1F | 5D9F50 | `BigInt::DoubleSize` |
| 5D9F70 | 27 | 5D9F70 | `BigInt::Trim` |
| 5D9FA0 | 9 | 5D9FA0 | `BigInt::SetZero` |
| 5D9FB0 | 13 | 5D9FB0 | `BigInt::IsOdd` |
| 5D9FD0 | 4 | 5D9FD0 | `BigInt::IsNegative` |
| 5D9FE0 | 33 | 5D9FE0 | `BigInt::NumBits` |
| 5DA020 | 14 | 5DA020 | `BigInt::HighWord` |
| 5DA040 | 11 | 5DA040 | `BigInt::GetWord` |
| 5DA060 | 69 | 5DA060 | `BigInt::SetWord` |
| 5DA0D0 | 23A | 5DA0D0 | `BigInt::Divide` |
| 5DA310 | E8 | 5DA310 | `BigInt::ShiftLeft` |
| 5DA400 | AB | 5DA400 | `BigInt::ShiftRight` |
| 5DA4B0 | 3D | 5DA4B0 | `BigInt::operator==` |
| 5DA4F0 | A1 | 5DA4F0 | `BigInt::operator<` |
| 5DA5A0 | 23 | 5DA5A0 | `BigInt::operator>` |
| 5DA5D0 | D | 5DA5D0 | `BigInt::operator>=` |
| 5DA5E0 | 1D | 5DA5E0 | `BigInt::operator-` |
| 5DA600 | 54 | 5DA600 | `BigInt::operator=` |
| 5DA660 | 65 | 5DA660 | `BigInt::operator*=` |
| 5DA6D0 | 66 | 5DA6D0 | `BigInt::operator+=` |
| 5DA740 | 66 | 5DA740 | `BigInt::operator<<=` |
| 5DA7B0 | 5F | 5DA7B0 | `BigInt::operator>>=` |
| 5DA810 | 65 | 5DA810 | `BigInt::operator\|=` |
| 5DA880 | 147 | 5DA880 | `BigInt::operator+` |
| 5DA9D0 | 19B | 5DA9D0 | `BigInt::operator-` |
| 5DAB70 | 14E | 5DAB70 | `BigInt::operator*` |
| 5DACC0 | 7F | 5DACC0 | `BigInt::operator%` |
| 5DAD40 | 6D | 5DAD40 | `BigInt::operator<<` |
| 5DADB0 | 6B | 5DADB0 | `BigInt::operator>>` |
| 5DAE20 | B8 | 5DAE20 | `BigInt::operator\|` |
| 5DAEE0 | 1A9 | 5DAEE0 | `BigInt::ModPow` |
| 5DB090 | 10C | 5DB090 | `HashData` |
| 5DB1A0 | 41 | 5DB1A0 | `HashString` |
| 5DB1F0 | 2D5 | 5DB1F0 | `KeyToInt` |
| 5DB4D0 | 24 | 5DB4D0 | `MD5Init` |
| 5DB500 | BF | 5DB500 | `MD5Update` |
| 5DB5C0 | 88 | 5DB5C0 | `MD5Final` |
| 5DB650 | 676 | 5DB650 | `MD5Transform` |
| 5DBCD0 | 5E | 5DBCD0 | `__get_data` |
| 5DBD30 | 35 | 5DBD30 | `__seek_helper` |
| 5DBD70 | AA | 5DBD70 | `__get_next_page` |
| 5DBE20 | 118 | 5DBE20 | `__get_prev_page` |
| 5DBF40 | 250 | 5DBF40 | `__bisect_forward_serialno` |
| 5DC190 | 1BB | 5DC190 | `__fetch_headers` |
| 5DC350 | 368 | 5DC350 | `__prefetch_all_headers` |
| 5DC6C0 | 4E | 5DC6C0 | `__make_decode_ready` |
| 5DC710 | 10C | 5DC710 | `__open_seekable2` |
| 5DC820 | 1F | 5DC820 | `__decode_clear` |
| 5DC840 | 28C | 5DC840 | `__fetch_and_process_packet` |
| 5DCAD0 | D7 | 5DCAD0 | `__ov_open1` |
| 5DCBB0 | 3A | 5DCBB0 | `__ov_open2` |
| 5DCBF0 | F5 | 5DCBF0 | `_ov_clear` |
| 5DCCF0 | 3A | 5DCCF0 | `_ov_open_callbacks` |
| 5DCD30 | 74 | 5DCD30 | `_ov_pcm_total` |
| 5DCDB0 | 308 | 5DCDB0 | `_ov_raw_seek` |
| 5DD0C0 | 1A | 5DD0C0 | `_ov_info` |
| 5DD0E0 | 161 | 5DD0E0 | `_ov_read` |
| 5DD250 | 1A5 | 5E7D90 | `_deflateInit2_` |
| 5DD400 | 69 | 5E7F40 | `_deflateReset` |
| 5DD470 | 27 | 5E7FB0 | `_putShortMSB` |
| 5DD4A0 | 4F | 5E7FE0 | `_flush_pending` |
| 5DD4F0 | 219 | 5E8030 | `_deflate` |
| 5DD710 | B6 | 5E8250 | `_deflateEnd` |
| 5DD7D0 | 4F | 5E8310 | `_read_buf` |
| 5DD820 | 80 | 5E8360 | `_lm_init` |
| 5DD8A0 | 17C | 5E83E0 | `_longest_match` |
| 5DDA20 | FB | 5E8560 | `_fill_window` |
| 5DDB20 | 134 | 5E8660 | `_deflate_stored` |
| 5DDC60 | 2E2 | 5E87A0 | `_deflate_fast` |
| 5DDF50 | 3B7 | 5E8A90 | `_deflate_slow` |
| 5DE310 | 3F | 5E8E50 | `_inflateReset` |
| 5DE350 | 3F | 5E8E90 | `_inflateEnd` |
| 5DE390 | A3 | 5E8ED0 | `_inflateInit2_` |
| 5DE440 | 5 | 5E8F80 | `_inflateInit_` |
| 5DE450 | 3A9 | 5E8F90 | `_inflate` |
| 5DE840 | 99 | 5DEB50 | `_jpeg_CreateDecompress` |
| 5DE8E0 | 5 | 5DEBF0 | `_jpeg_destroy_decompress` |
| 5DE8F0 | 1C5 | 5DEC00 | `_default_decompress_parms` |
| 5DEAC0 | 68 | 5DEDD0 | `_jpeg_read_header` |
| 5DEB30 | 9F | 5DEE40 | `_jpeg_consume_input` |
| 5DEBF0 | C7 | 5DEF00 | `_jpeg_finish_decompress` |
| 5DECC0 | 16E | 5DD960 | `_jpeg_add_quant_table` |
| 5DEE30 | 22 | 5DDAD0 | `_jpeg_set_linear_quality` |
| 5DEE60 | 6 | 5DDB00 | `_jpeg_quality_scaling` |
| 5DEE70 | 13 | 5DDB10 | `_jpeg_set_quality` |
| 5DEE90 | A3 | 5DDB30 | `_add_huff_table` |
| 5DEF40 | 52 | 5DDBE0 | `_std_huff_tables` |
| 5DEFA0 | E5 | 5DDC40 | `_jpeg_set_defaults` |
| 5DF090 | 50 | 5DDD30 | `_jpeg_default_colorspace` |
| 5DF100 | 2CB | 5DDDA0 | `_jpeg_set_colorspace` |
| 5DF3F0 | 5 | 5E5E90 | `_png_set_bgr` |
| 5DF400 | 3E | 5E5EA0 | `_png_set_filler` |
| 5DF440 | 22 | 5E5EE0 | `_png_do_invert` |
| 5DF470 | 28 | 5E5F10 | `_png_do_swap` |
| 5DF4A0 | 45 | 5E5F40 | `_png_do_packswap` |
| 5DF4F0 | 27B | 5E5F90 | `_png_do_strip_filler` |
| 5DF770 | D4 | 5E6210 | `_png_do_bgr` |
| 5DF850 | 74 | 5DD760 | `_jpeg_CreateCompress` |
| 5DF8D0 | 63 | 5DD7E0 | `_jpeg_suppress_tables` |
| 5DF940 | 110 | 5DD850 | `_jpeg_finish_compress` |
| 5DFA50 | 12E | 5E3450 | `_png_create_read_struct` |
| 5DFBA0 | B9D | 5E35A0 | `_png_read_info` |
| 5E0740 | 47E | 5E4140 | `_png_read_row` |
| 5E0BE0 | 16 | 5E45E0 | `_png_read_rows` |
| 5E0C00 | B1D | 5E4600 | `_png_read_end` |
| 5E1720 | 54 | 5E5120 | `_png_destroy_read_struct` |
| 5E1780 | 21B | 5E5180 | `_png_read_destroy` |
| 5E19A0 | 8 | 5DEFD0 | `_png_set_expand` |
| 5E19B0 | 8 | 5DEFE0 | `_png_set_gray_to_rgb` |
| 5E19C0 | B70 | 5DEFF0 | `_png_init_read_transformations` |
| 5E2560 | 43C | 5DFB90 | `_png_do_read_transformations` |
| 5E29A0 | 12D | 5DFFD0 | `_png_do_unpack` |
| 5E2AD0 | 1AB | 5E0100 | `_png_do_unshift` |
| 5E2CA0 | 42 | 5E02D0 | `_png_do_chop` |
| 5E2CF0 | 180 | 5E0320 | `_png_do_read_swap_alpha` |
| 5E2E70 | 15B | 5E04A0 | `_png_do_read_invert_alpha` |
| 5E2FD0 | 31A | 5E0600 | `_png_do_read_filler` |
| 5E32F0 | 19F | 5E0920 | `_png_do_gray_to_rgb` |
| 5E3490 | 6C3 | 5E0AC0 | `_png_do_rgb_to_gray` |
| 5E3B60 | FB3 | 5E1190 | `_png_do_background` |
| 5E4B60 | 397 | 5E2190 | `_png_do_gamma` |
| 5E4F20 | 247 | 5E2550 | `_png_do_expand_palette` |
| 5E5170 | 3C8 | 5E27A0 | `_png_do_expand` |
| 5E5540 | 13D | 5E2B70 | `_png_do_dither` |
| 5E5680 | 6F7 | 5E2CB0 | `_png_build_gamma_table` |
| 5E5D80 | AA | 5E62F0 | `_get_soi` |
| 5E5E30 | 328 | 5E63A0 | `_get_sof` |
| 5E6160 | 315 | 5E66D0 | `_get_sos` |
| 5E6480 | 328 | 5E69F0 | `_get_dht` |
| 5E67B0 | 266 | 5E6D20 | `_get_dqt` |
| 5E6A20 | FF | 5E6F90 | `_get_dri` |
| 5E6B20 | 252 | 5E7090 | `_examine_app0` |
| 5E6D80 | AD | 5E72F0 | `_examine_app14` |
| 5E6E30 | 194 | 5E73A0 | `_get_interesting_appn` |
| 5E6FD0 | AD | 5E7540 | `_skip_variable` |
| 5E7080 | 12D | 5E75F0 | `_next_marker` |
| 5E71B0 | A7 | 5E7720 | `_first_marker` |
| 5E7260 | 23F | 5E77D0 | `_read_markers` |
| 5E75E0 | 8D | 5E7B50 | `_read_restart_marker` |
| 5E7670 | 100 | 5E7BE0 | `_jpeg_resync_to_restart` |
| 5E7770 | 2B | 5E7CE0 | `_reset_marker_reader` |
| 5E77A0 | 78 | 5E7D10 | `_jinit_marker_reader` |
| 5E7820 | 6A | 5DEA10 | `_jpeg_start_compress` |
| 5E7890 | C1 | 5DEA80 | `_jpeg_write_scanlines` |
| 5E7960 | 2BE | 5DE090 | `_png_write_info` |
| 5E7C20 | C0 | 5DE350 | `_png_write_end` |
| 5E7CE0 | BC | 5DE410 | `_png_create_write_struct` |
| 5E7DA0 | E | 5DE4D0 | `_png_write_rows` |
| 5E7DB0 | 1BD | 5DE4E0 | `_png_write_row` |
| 5E7F90 | CC | 5DE6C0 | `_png_write_flush` |
| 5E8060 | BC | 5DE790 | `_png_destroy_write_struct` |
| 5E8120 | ED | 5DE850 | `_png_write_destroy` |
| 5E8210 | CE | 5DE940 | `_png_set_filter_heuristics` |
| 5E82E0 | CE | 5E56F0 | `_jpeg_start_decompress` |
| 5E83B0 | C8 | 5E57C0 | `_output_pass_setup` |
| 5E8480 | 91 | 5E5890 | `_jpeg_read_scanlines` |
| 5E8520 | C7 | 5E53A0 | `_png_sig_cmp` |
| 5E85F0 | 5B | 5E5470 | `_png_zalloc` |
| 5E8650 | 10 | 5E54D0 | `_png_zfree` |
| 5E8660 | 16 | 5E54E0 | `_png_reset_crc` |
| 5E8680 | 38 | 5E5500 | `_png_calculate_crc` |
| 5E86C0 | 24 | 5E5540 | `_png_create_info_struct` |
| 5E86F0 | 11 | 5E5570 | `_png_info_init` |
| 5E8710 | A8 | 5E5590 | `_png_info_destroy` |
| 5E87C0 | 4 | 5E5640 | `_png_init_io` |
| 5E87D0 | 28 | 5E5930 | `_init_destination` |
| 5E8800 | 4B | 5E5960 | `_empty_output_buffer` |
| 5E8850 | 6E | 5E59B0 | `_term_destination` |
| 5E88C0 | 38 | 5E5A20 | `_jpeg_stdio_dest` |
| 5E8900 | 23 | 5DD250 | `_png_set_bKGD` |
| 5E8930 | 60 | 5DD280 | `_png_set_cHRM` |
| 5E8990 | 17 | 5DD2E0 | `_png_set_gAMA` |
| 5E89B0 | 13 | 5DD300 | `_png_set_hIST` |
| 5E89D0 | 92 | 5DD320 | `_png_set_IHDR` |
| 5E8A70 | 20 | 5DD3C0 | `_png_set_oFFs` |
| 5E8A90 | 11E | 5DD3E0 | `_png_set_pCAL` |
| 5E8BB0 | 20 | 5DD500 | `_png_set_pHYs` |
| 5E8BD0 | 1C | 5DD520 | `_png_set_PLTE` |
| 5E8BF0 | 1B | 5DD540 | `_png_set_sBIT` |
| 5E8C10 | 1A | 5DD560 | `_png_set_sRGB` |
| 5E8C30 | 7A | 5DD580 | `_png_set_sRGB_gAMA_and_cHRM` |
| 5E8CB0 | D8 | 5DD600 | `_png_set_text` |
| 5E8D90 | 24 | 5DD6E0 | `_png_set_tIME` |
| 5E8DC0 | 41 | 5DD710 | `_png_set_tRNS` |
| 5E8E10 | 93 | 5E5650 | `_png_get_IHDR` |
| 5E8EB0 | 1F | 5E33B0 | `_png_read_data` |
| 5E8ED0 | 2F | 5E33D0 | `_png_default_read_data` |
| 5E8F00 | 43 | 5E3400 | `_png_set_read_fn` |
| 5E8F50 | 16 | 5E5A60 | `_png_error` |
| 5E8F70 | 14 | 5E5A80 | `_png_warning` |
| 5E8F90 | 99 | 5E5AA0 | `_png_format_buffer` |
| 5E9030 | 24 | 5E5B40 | `_png_chunk_error` |
| 5E9060 | 31 | 5E5B70 | `_png_chunk_warning` |
| 5E90A0 | 23 | 5E5BB0 | `_png_default_error` |
| 5E90D0 | 18 | 5E5BE0 | `_png_default_warning` |
| 5E90F0 | E | 5E5C00 | `_png_set_error_fn` |
| 5E9100 | 1D | 5E5CB0 | `_error_exit` |
| 5E9120 | 59 | 5E5CD0 | `_output_message` |
| 5E9180 | 3A | 5E5D30 | `_emit_message` |
| 5E91C0 | A7 | 5E5D70 | `_format_message` |
| 5E9270 | 11 | 5E5E20 | `_reset_error_mgr` |
| 5E9290 | 48 | 5E5E40 | `_jpeg_std_error` |
| 5E92E0 | 32 | 5E5C10 | `_jpeg_abort` |
| 5E9320 | 1B | 5E5C50 | `_jpeg_destroy` |
| 5E9340 | 1A | 5E5C70 | `_jpeg_alloc_quant_table` |
| 5E9360 | 1A | 5E5C90 | `_jpeg_alloc_huff_table` |
| 5E9380 | 144 | 5EB4A0 | `_vorbis_synthesis` |
| 5E94D0 | 72 | 5EB5F0 | `_vorbis_packet_blocksize` |
| 5E9550 | D | 5EA4C0 | `_ogg_buffer_create` |
| 5E9560 | 7D | 5EA4D0 | `__ogg_buffer_destroy` |
| 5E95E0 | F | 5EA550 | `_ogg_buffer_destroy` |
| 5E95F0 | 68 | 5EA560 | `__fetch_buffer` |
| 5E9660 | 33 | 5EA5D0 | `__fetch_ref` |
| 5E96A0 | 17 | 5EA610 | `_ogg_buffer_alloc` |
| 5E96C0 | 1B | 5EA630 | `_ogg_buffer_realloc` |
| 5E96E0 | 7 | 5EA650 | `__ogg_buffer_mark_one` |
| 5E96F0 | 13 | 5EA660 | `_ogg_buffer_mark` |
| 5E9710 | 4B | 5EA680 | `_ogg_buffer_dup` |
| 5E9760 | BD | 5EA6D0 | `_ogg_buffer_split` |
| 5E9820 | 2D | 5EA790 | `_ogg_buffer_release_one` |
| 5E9850 | 15 | 5EA7C0 | `_ogg_buffer_release` |
| 5E9870 | 2D | 5EA7E0 | `_ogg_buffer_pretruncate` |
| 5E98A0 | 1A | 5EA810 | `_ogg_buffer_walk` |
| 5E98C0 | 22 | 5EA830 | `_ogg_buffer_cat` |
| 5E98F0 | 22 | 5EA860 | `__positionB` |
| 5E9920 | 3C | 5EA890 | `__positionF` |
| 5E9960 | 33 | 5EA8D0 | `_oggbyte_init` |
| 5E99A0 | 32 | 5EA910 | `_oggbyte_set4` |
| 5E99E0 | 18 | 5EA950 | `_oggbyte_read1` |
| 5E9A00 | 60 | 5EA970 | `_oggbyte_read4` |
| 5E9A60 | DB | 5EA9D0 | `_oggbyte_read8` |
| 5E9B40 | 21 | 5EAAB0 | `_ogg_page_version` |
| 5E9B70 | 21 | 5EAAE0 | `_ogg_page_continued` |
| 5E9BA0 | 21 | 5EAB10 | `_ogg_page_bos` |
| 5E9BD0 | 21 | 5EAB40 | `_ogg_page_eos` |
| 5E9C00 | 1A | 5EAB70 | `_ogg_page_granulepos` |
| 5E9C20 | 1E | 5EAB90 | `_ogg_page_serialno` |
| 5E9C40 | 1E | 5EABB0 | `_ogg_page_pageno` |
| 5E9C60 | 2E | 5EABD0 | `_ogg_sync_create` |
| 5E9C90 | 36 | 5EAC00 | `_ogg_sync_destroy` |
| 5E9CD0 | 72 | 5EAC40 | `_ogg_sync_bufferin` |
| 5E9D50 | 27 | 5EACC0 | `_ogg_sync_wrote` |
| 5E9D80 | 58 | 5EACF0 | `__checksum` |
| 5E9DE0 | 216 | 5EAD50 | `_ogg_sync_pageseek` |
| 5EA000 | 1D | 5EAF70 | `_ogg_sync_reset` |
| 5EA020 | 1B | 5EAF90 | `_ogg_stream_create` |
| 5EA040 | 24 | 5EAFB0 | `_ogg_stream_destroy` |
| 5EA070 | 4D | 5EAFE0 | `__next_lace` |
| 5EA0C0 | 179 | 5EB030 | `__span_queued_page` |
| 5EA240 | 9C | 5EB1B0 | `_ogg_stream_pagein` |
| 5EA2E0 | 4C | 5EB250 | `_ogg_stream_reset` |
| 5EA330 | 13 | 5EB2A0 | `_ogg_stream_reset_serialno` |
| 5EA350 | 13D | 5EB2C0 | `__packetout` |
| 5EA490 | 8 | 5EB400 | `_ogg_stream_packetout` |
| 5EA4A0 | 27 | 5EB410 | `_ogg_packet_release` |
| 5EA4D0 | 23 | 5EB440 | `_ogg_page_release` |
| 5EA500 | 21 | 5EB470 | `_ogg_page_dup` |
| 5EA530 | 2A | 5E9380 | `__v_readstring` |
| 5EA560 | E | 5E93B0 | `_vorbis_comment_init` |
| 5EA570 | 6C | 5E93C0 | `_vorbis_comment_clear` |
| 5EA5E0 | 2C | 5E9430 | `_vorbis_info_init` |
| 5EA610 | 156 | 5E9460 | `_vorbis_info_clear` |
| 5EA770 | DB | 5E95C0 | `__vorbis_unpack_info` |
| 5EA850 | D4 | 5E96A0 | `__vorbis_unpack_comment` |
| 5EA930 | 2AF | 5E9780 | `__vorbis_unpack_books` |
| 5EABE0 | 1AB | 5E9A30 | `_vorbis_synthesis_headerin` |
| 5EAD90 | 25 | 5E9C00 | `_vorbis_block_init` |
| 5EADC0 | 5C | 5E9C30 | `__vorbis_block_alloc` |
| 5EAE20 | 60 | 5E9C90 | `__vorbis_block_ripcord` |
| 5EAE80 | 29 | 5E9CF0 | `_vorbis_block_clear` |
| 5EAEB0 | 197 | 5E9D20 | `__vds_init` |
| 5EB050 | 45 | 5E9EC0 | `_vorbis_synthesis_restart` |
| 5EB0A0 | 17 | 5E9F10 | `_vorbis_synthesis_init` |
| 5EB0C0 | EC | 5E9F30 | `_vorbis_dsp_clear` |
| 5EB1B0 | 42E | 5EA020 | `_vorbis_synthesis_blockin` |
| 5EB5E0 | 4B | 5EA450 | `_vorbis_synthesis_pcmout` |
| 5EB630 | 1A | 5EA4A0 | `_vorbis_synthesis_read` |
| 5EB650 | 60 | 5F3620 | `__tr_init` |
| 5EB6B0 | 6E | 5F3680 | `_init_block` |
| 5EB720 | C6 | 5F36F0 | `_pqdownheap` |
| 5EB7F0 | 217 | 5F37C0 | `_gen_bitlen` |
| 5EBA10 | 7D | 5F39E0 | `_gen_codes` |
| 5EBA90 | 1F7 | 5F3A60 | `_build_tree` |
| 5EBC90 | E2 | 5F3C60 | `_scan_tree` |
| 5EBD80 | 50B | 5F3D50 | `_send_tree` |
| 5EC290 | C9 | 5F4260 | `_build_bl_tree` |
| 5EC360 | 25E | 5F4330 | `_send_all_trees` |
| 5EC5C0 | 8E | 5F4590 | `__tr_stored_block` |
| 5EC650 | 1E7 | 5F4620 | `__tr_flush_block` |
| 5EC840 | 40B | 5F4810 | `_compress_block` |
| 5ECC50 | 84 | 5F4C20 | `_set_data_type` |
| 5ECCE0 | 19 | 5F4CB0 | `_bi_reverse` |
| 5ECD00 | 73 | 5F4CD0 | `_bi_windup` |
| 5ECD80 | 7B | 5F4D50 | `_copy_block` |
| 5ECE00 | 137 | 5F4DD0 | `_adler32` |
| 5ECF40 | 13 | 5F4F10 | `_zcalloc` |
| 5ECF60 | C | 5F4F30 | `_zcfree` |
| 5ECF70 | 6A | 5F4F40 | `_inflate_blocks_reset` |
| 5ECFE0 | 99 | 5F4FB0 | `_inflate_blocks_new` |
| 5ED080 | A58 | 5F5050 | `_inflate_blocks` |
| 5EDB10 | 39 | 5F5AE0 | `_inflate_blocks_free` |
| 5EDB50 | 1F5 | 5EFCA0 | `_initial_setup` |
| 5EDD50 | 1A2 | 5EFEA0 | `_per_scan_setup` |
| 5EDF00 | A1 | 5F0050 | `_latch_quant_tables` |
| 5EDFB0 | 3F | 5F0100 | `_start_input_pass` |
| 5EDFF0 | 11 | 5F0140 | `_finish_input_pass` |
| 5EE010 | B7 | 5F0160 | `_consume_markers` |
| 5EE0D0 | 3F | 5F0220 | `_reset_input_controller` |
| 5EE110 | 3D | 5F0260 | `_jinit_input_controller` |
| 5EE150 | 1C | 5EBFF0 | `_out_of_memory` |
| 5EE170 | 115 | 5EC010 | `_alloc_small` |
| 5EE290 | 96 | 5EC130 | `_alloc_large` |
| 5EE330 | AB | 5EC1D0 | `_alloc_sarray` |
| 5EE3E0 | AB | 5EC280 | `_alloc_barray` |
| 5EE490 | 6A | 5EC330 | `_request_virt_sarray` |
| 5EE500 | 6A | 5EC3A0 | `_request_virt_barray` |
| 5EE570 | 175 | 5EC410 | `_realize_virt_arrays` |
| 5EE6F0 | 99 | 5EC590 | `_do_sarray_io` |
| 5EE790 | 99 | 5EC630 | `_do_barray_io` |
| 5EE830 | 139 | 5EC6D0 | `_access_virt_sarray` |
| 5EE970 | 149 | 5EC810 | `_access_virt_barray` |
| 5EEAC0 | DF | 5EC960 | `_free_pool` |
| 5EEBA0 | 31 | 5ECA40 | `_self_destruct` |
| 5EEBE0 | 119 | 5ECA80 | `_jinit_memory_mgr` |
| 5EED00 | 35 | 5EB720 | `_emit_byte` |
| 5EED40 | 1C | 5EB760 | `_emit_marker` |
| 5EED60 | 21 | 5EB780 | `_emit_2bytes` |
| 5EED90 | F9 | 5EB7B0 | `_emit_dqt` |
| 5EEE90 | E1 | 5EB8B0 | `_emit_dht` |
| 5EEF80 | 28 | 5EB9A0 | `_emit_dri` |
| 5EEFB0 | AA | 5EB9D0 | `_emit_sof` |
| 5EF060 | CB | 5EBA80 | `_emit_sos` |
| 5EF130 | 92 | 5EBB50 | `_emit_jfif_app0` |
| 5EF1D0 | 8E | 5EBBF0 | `_emit_adobe_app14` |
| 5EF260 | 40 | 5EBC80 | `_write_marker_header` |
| 5EF2A0 | 14 | 5EBCC0 | `_write_marker_byte` |
| 5EF2C0 | 46 | 5EBCE0 | `_write_file_header` |
| 5EF310 | F1 | 5EBD30 | `_write_frame_header` |
| 5EF410 | C4 | 5EBE30 | `_write_scan_header` |
| 5EF4E0 | 10 | 5EBF00 | `_write_file_trailer` |
| 5EF4F0 | 8A | 5EBF10 | `_write_tables_only` |
| 5EF580 | 4D | 5EBFA0 | `_jinit_marker_writer` |
| 5EF5D0 | 1F | 5F02A0 | `_png_get_int_32` |
| 5EF5F0 | 11 | 5F02C0 | `_png_get_uint_16` |
| 5EF610 | 19 | 5F02E0 | `_png_crc_read` |
| 5EF630 | A2 | 5F0300 | `_png_crc_finish` |
| 5EF6E0 | 5C | 5F03B0 | `_png_crc_error` |
| 5EF740 | 1F9 | 5F0410 | `_png_handle_IHDR` |
| 5EF960 | 159 | 5F0630 | `_png_handle_PLTE` |
| 5EFAC0 | 3F | 5F0790 | `_png_handle_IEND` |
| 5EFB00 | 147 | 5F07D0 | `_png_handle_gAMA` |
| 5EFC50 | 155 | 5F0920 | `_png_handle_sBIT` |
| 5EFDB0 | 648 | 5F0A80 | `_png_handle_cHRM` |
| 5F0400 | 200 | 5F10D0 | `_png_handle_sRGB` |
| 5F0600 | 1BA | 5F12D0 | `_png_handle_tRNS` |
| 5F07C0 | 20C | 5F1490 | `_png_handle_bKGD` |
| 5F09D0 | 127 | 5F16A0 | `_png_handle_hIST` |
| 5F0B00 | CF | 5F17D0 | `_png_handle_pHYs` |
| 5F0BD0 | D2 | 5F18A0 | `_png_handle_oFFs` |
| 5F0CB0 | 1FA | 5F1980 | `_png_handle_pCAL` |
| 5F0EB0 | EE | 5F1B80 | `_png_handle_tIME` |
| 5F0FA0 | AC | 5F1C70 | `_png_handle_tEXt` |
| 5F1050 | 338 | 5F1D20 | `_png_handle_zTXt` |
| 5F1390 | 38 | 5F2060 | `_png_handle_unknown` |
| 5F13D0 | 5A | 5F20A0 | `_png_check_chunk_name` |
| 5F1430 | 2D9 | 5F2100 | `_png_combine_row` |
| 5F1710 | 419 | 5F23E0 | `_png_do_read_interlace` |
| 5F1B30 | 1A8 | 5F2800 | `_png_read_filter_row` |
| 5F1CF0 | 2C2 | 5F29C0 | `_png_read_finish_row` |
| 5F1FC0 | 23D | 5F2C90 | `_png_read_start_row` |
| 5F2200 | 3C | 5EB670 | `_png_create_struct` |
| 5F2240 | C | 5EB6B0 | `_png_destroy_struct` |
| 5F2250 | 27 | 5EB6C0 | `_png_malloc` |
| 5F2280 | 15 | 5EB6F0 | `_png_free` |
| 5F22A0 | C | 5EB710 | `_png_memcpy_check` |
| 5F22B0 | 8 | 5F3590 | `_jdiv_round_up` |
| 5F22C0 | E | 5F35A0 | `_jround_up` |
| 5F22D0 | 41 | 5F35B0 | `_jcopy_sample_rows` |
| 5F2320 | 10 | 5F3600 | `_jcopy_block_row` |
| 5F2330 | D | 5F3610 | `_jzero_far` |
| 5F2340 | A4 | 5EFBF0 | `_jinit_compress_master` |
| 5F23F0 | 1B | 5ECBA0 | `_png_save_uint_32` |
| 5F2410 | 1B | 5ECBC0 | `_png_save_int_32` |
| 5F2430 | B | 5ECBE0 | `_png_save_uint_16` |
| 5F2440 | 22 | 5ECBF0 | `_png_write_chunk` |
| 5F2470 | 40 | 5ECC20 | `_png_write_chunk_start` |
| 5F24B0 | 24 | 5ECC60 | `_png_write_chunk_data` |
| 5F24E0 | 20 | 5ECC90 | `_png_write_chunk_end` |
| 5F2500 | 19 | 5ECCB0 | `_png_write_sig` |
| 5F2520 | 2C3 | 5ECCD0 | `_png_write_IHDR` |
| 5F2830 | B0 | 5ECFE0 | `_png_write_PLTE` |
| 5F28E0 | 19 | 5ED090 | `_png_write_IDAT` |
| 5F2900 | 18 | 5ED0B0 | `_png_write_IEND` |
| 5F2920 | 54 | 5ED0D0 | `_png_write_gAMA` |
| 5F2980 | 30 | 5ED130 | `_png_write_sRGB` |
| 5F29B0 | A8 | 5ED160 | `_png_write_sBIT` |
| 5F2A60 | 3B2 | 5ED210 | `_png_write_cHRM` |
| 5F2E20 | F2 | 5ED5D0 | `_png_write_tRNS` |
| 5F2F20 | C7 | 5ED6D0 | `_png_write_bKGD` |
| 5F2FF0 | 79 | 5ED7A0 | `_png_write_hIST` |
| 5F3070 | 1B6 | 5ED820 | `_png_check_keyword` |
| 5F3230 | 8C | 5ED9E0 | `_png_write_tEXt` |
| 5F32C0 | 3D0 | 5EDA70 | `_png_write_zTXt` |
| 5F3690 | 63 | 5EDE40 | `_png_write_oFFs` |
| 5F3700 | 1B0 | 5EDEB0 | `_png_write_pCAL` |
| 5F38B0 | 63 | 5EE060 | `_png_write_pHYs` |
| 5F3920 | A6 | 5EE0D0 | `_png_write_tIME` |
| 5F39D0 | 181 | 5EE180 | `_png_write_start_row` |
| 5F3B60 | 198 | 5EE310 | `_png_write_finish_row` |
| 5F3D00 | 246 | 5EE4B0 | `_png_do_write_interlace` |
| 5F3F50 | BCE | 5EE700 | `_png_write_find_filter` |
| 5F4B20 | C5 | 5EF2D0 | `_png_write_filtered_row` |
| 5F4BF0 | 1F | 5EFB30 | `_png_write_data` |
| 5F4C10 | 2F | 5EFB50 | `_png_default_write_data` |
| 5F4C40 | F | 5EFB80 | `_png_flush` |
| 5F4C50 | 15 | 5EFB90 | `_png_default_flush` |
| 5F4C70 | 37 | 5EFBB0 | `_png_set_write_fn` |
| 5F4CB0 | 13B | 5EF3A0 | `_png_do_write_transformations` |
| 5F4DF0 | 10B | 5EF4E0 | `_png_do_pack` |
| 5F4F00 | 28F | 5EF5F0 | `_png_do_shift` |
| 5F5190 | 155 | 5EF880 | `_png_do_write_swap_alpha` |
| 5F52F0 | 149 | 5EF9E0 | `_png_do_write_invert_alpha` |
| 5F5440 | 75 | 5F2ED0 | `_use_merged_upsample` |
| 5F54C0 | 202 | 5F2F50 | `_jpeg_calc_output_dimensions` |
| 5F56E0 | 95 | 5F3170 | `_prepare_range_limit_table` |
| 5F5780 | 1BE | 5F3210 | `_master_selection` |
| 5F5940 | 158 | 5F33D0 | `_prepare_for_output_pass` |
| 5F5AA0 | 26 | 5F3530 | `_finish_output_pass` |
| 5F5AD0 | 2D | 5F3560 | `_jinit_master_decompress` |
| 5F5B00 | 1E | 5F5B20 | `__adv_halt` |
| 5F5B20 | 51 | 5F5B40 | `__span` |
| 5F5B80 | 2A | 5F5BA0 | `_oggpack_readinit` |
| 5F5BB0 | 1E9 | 5F5BD0 | `_oggpack_look` |
| 5F5DA0 | 26 | 5F5DC0 | `_oggpack_adv` |
| 5F5DD0 | 41 | 5F5DF0 | `__span_one` |
| 5F5E20 | 12 | 5F5E40 | `__halt_one` |
| 5F5E40 | 214 | 5F5E60 | `_oggpack_read` |
| 5F6060 | 94 | 5F6080 | `_VFLOAT_ADD` |
| 5F6100 | E | 605170 | `_ilog` |
| 5F6110 | 4D | 5F6120 | `__float32_unpack` |
| 5F6160 | 172 | 5F6170 | `__make_words` |
| 5F62E0 | 62 | 5F62F0 | `__book_maptype1_quantvals` |
| 5F6350 | 39E | 5F6360 | `__book_unquantize` |
| 5F66F0 | 3D | 5F6700 | `_vorbis_staticbook_clear` |
| 5F6730 | 13 | 5F6740 | `_vorbis_staticbook_destroy` |
| 5F6750 | 5E | 5F6760 | `_vorbis_book_clear` |
| 5F67B0 | 5D | 5F6DE0 | `_bitreverse` |
| 5F6810 | 1F | 5F67C0 | `_sort32a` |
| 5F6830 | 3A7 | 5F67E0 | `_vorbis_book_init_decode` |
| 5F6BE0 | 24D | 5F6B90 | `_vorbis_staticbook_unpack` |
| 5F6E30 | FE | 5F6E40 | `_decode_packed_entry_number` |
| 5F6F30 | 15 | 5F6F40 | `_vorbis_book_decode` |
| 5F6F50 | 1BB | 5F6F60 | `_vorbis_book_decodevs_add` |
| 5F7110 | E8 | 5F7120 | `_vorbis_book_decodev_add` |
| 5F7200 | DA | 5F7210 | `_vorbis_book_decodev_set` |
| 5F72E0 | 133 | 5F72F0 | `_vorbis_book_decodevv_add` |
| 5F7420 | 69 | 5F7430 | `__vorbis_window` |
| 5F7590 | 127 | 5F75A0 | `__vorbis_apply_window` |
| 5F76C0 | 4A3 | 6032E0 | `_huft_build` |
| 5F7B70 | 95 | 603790 | `_inflate_trees_bits` |
| 5F7C10 | 17F | 603830 | `_inflate_trees_dynamic` |
| 5F7D90 | 1F | 6039B0 | `_inflate_trees_fixed` |
| 5F7DB0 | E4 | 6039D0 | `_inflate_flush` |
| 5F7EA0 | 37 | 603AC0 | `_inflate_codes_new` |
| 5F7EE0 | 668 | 603B00 | `_inflate_codes` |
| 5F8570 | E | 604190 | `_inflate_codes_free` |
| 5F8580 | A | 5F76D0 | `_jpeg_get_small` |
| 5F8590 | 8 | 5F76E0 | `_jpeg_free_large` |
| 5F85A0 | 1 | 5509A0 | `Sexy::SexyAppBase::Done3dTesting` |
| 5F85B0 | 12 | 5F76F0 | `_jpeg_open_backing_store` |
| 5F85D0 | D1 | 5F7720 | `_rgb_ycc_start` |
| 5F86B0 | 112 | 5F7800 | `_rgb_ycc_convert` |
| 5F87D0 | A7 | 5F7920 | `_rgb_gray_convert` |
| 5F8880 | 148 | 5F79D0 | `_cmyk_ycck_convert` |
| 5F89D0 | 5C | 5F7B20 | `_grayscale_convert` |
| 5F8A30 | 80 | 5F7B80 | `_null_convert` |
| 5F8AB0 | 1F3 | 5F7C00 | `_jinit_color_converter` |
| 5F8CD0 | 4C | 5F7E20 | `_start_pass_main` |
| 5F8D20 | A2 | 5F7E70 | `_process_data_simple_main` |
| 5F8DD0 | 6C | 5F7F20 | `_jinit_c_main_controller` |
| 5F8E40 | 1C9 | 5F7F90 | `_initial_setup` |
| 5F9010 | 3FB | 5F8160 | `_validate_script` |
| 5F9410 | E7 | 5F8560 | `_select_scan_parameters` |
| 5F9500 | 1C7 | 5F8650 | `_per_scan_setup` |
| 5F96D0 | 1A5 | 5F8820 | `_prepare_for_pass` |
| 5F9880 | 2C | 5F89D0 | `_pass_startup` |
| 5F98B0 | 6A | 5F8A00 | `_finish_pass_master` |
| 5F9920 | 95 | 5F8A70 | `_jinit_c_master_control` |
| 5F99C0 | 46 | 5F8B10 | `_start_iMCU_row` |
| 5F9A10 | AC | 5F8B60 | `_start_pass_coef` |
| 5F9AC0 | 234 | 5F8C10 | `_compress_data` |
| 5F9D00 | 212 | 5F8E50 | `_compress_first_pass` |
| 5F9F20 | 1B5 | 5F9070 | `_compress_output` |
| 5FA0E0 | F6 | 5F9230 | `_jinit_c_coef_controller` |
| 5FA1E0 | 48 | 5F9330 | `_start_pass_prep` |
| 5FA230 | 30 | 5F9380 | `_expand_bottom_edge` |
| 5FA260 | 18E | 5F93B0 | `_pre_process_data` |
| 5FA3F0 | 1C6 | 5F9540 | `_pre_process_context` |
| 5FA5C0 | 11D | 5F9710 | `_create_context_buffer` |
| 5FA6E0 | 9E | 5F9830 | `_jinit_c_prep_controller` |
| 5FA780 | 30E | 5F98D0 | `_start_pass_fdctmgr` |
| 5FAA90 | 403 | 5F9BE0 | `_forward_DCT` |
| 5FAEA0 | 775 | 5F9FF0 | `_forward_DCT_float` |
| 5FB620 | 8C | 5FA770 | `_jinit_forward_dct` |
| 5FB6B0 | 4C | 5FA800 | `_expand_right_edge` |
| 5FB700 | 89 | 5FA850 | `_sep_downsample` |
| 5FB790 | 129 | 5FA8E0 | `_int_downsample` |
| 5FB8C0 | 48 | 5FAA10 | `_fullsize_downsample` |
| 5FB910 | A4 | 5FAA60 | `_h2v1_downsample` |
| 5FB9C0 | CD | 5FAB10 | `_h2v2_downsample` |
| 5FBA90 | 27E | 5FABE0 | `_h2v2_smooth_downsample` |
| 5FBD10 | 18D | 5FAE60 | `_fullsize_smooth_downsample` |
| 5FBEA0 | 177 | 5FAFF0 | `_jinit_downsampler` |
| 5FC020 | 188 | 5FB170 | `_start_pass_phuff` |
| 5FC1B0 | 3A | 5FB300 | `_dump_buffer` |
| 5FC1F0 | BD | 5FB340 | `_emit_bits` |
| 5FC2B0 | 1A | 5FB400 | `_flush_bits` |
| 5FC2D0 | 29 | 5FB420 | `_emit_symbol` |
| 5FC300 | 2E | 5FB450 | `_emit_buffered_bits` |
| 5FC330 | 77 | 5FB480 | `_emit_eobrun` |
| 5FC3B0 | 81 | 5FB500 | `_emit_restart` |
| 5FC440 | 146 | 5FB590 | `_encode_mcu_DC_first` |
| 5FC590 | 1BF | 5FB6E0 | `_encode_mcu_AC_first` |
| 5FC750 | BC | 5FB8A0 | `_encode_mcu_DC_refine` |
| 5FC810 | 221 | 5FB960 | `_encode_mcu_AC_refine` |
| 5FCA40 | 3D | 5FBB90 | `_finish_pass_phuff` |
| 5FCA80 | C1 | 5FBBD0 | `_finish_pass_gather_phuff` |
| 5FCB50 | 39 | 5FBCA0 | `_jinit_phuff_encoder` |
| 5FCB90 | 183 | 5FBCE0 | `_start_pass_huff` |
| 5FCD20 | 204 | 5FBE70 | `_jpeg_make_c_derived_tbl` |
| 5FCF30 | 24 | 5FC080 | `_dump_buffer` |
| 5FCF60 | AB | 5FC0B0 | `_emit_bits` |
| 5FD010 | 21 | 5FC160 | `_flush_bits` |
| 5FD040 | 19F | 5FC190 | `_encode_one_block` |
| 5FD1E0 | 7D | 5FC330 | `_emit_restart` |
| 5FD260 | 163 | 5FC3B0 | `_encode_mcu_huff` |
| 5FD3D0 | B2 | 5FC520 | `_finish_pass_huff` |
| 5FD490 | E3 | 5FC5E0 | `_htest_one_block` |
| 5FD580 | CF | 5FC6D0 | `_encode_mcu_gather` |
| 5FD650 | 2C2 | 5FC7A0 | `_jpeg_gen_optimal_table` |
| 5FD920 | DA | 5FCA70 | `_finish_pass_gather` |
| 5FDA00 | 4E | 5FCB50 | `_jinit_huff_encoder` |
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
| 607390 | 3D9 | 607D50 | `_jpeg_idct_ifast` |
| 607770 | 51C | 608130 | `_jpeg_idct_islow` |
| 607C90 | 319 | 607030 | `_jpeg_idct_4x4` |
| 607FB0 | 470 | 607350 | `_jpeg_idct_2x2` |
| 608420 | 3B | 6077C0 | `_jpeg_idct_1x1` |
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
| 60D2EB | 28 | 60D2EB | `std::_Mpunct<unsigned short>::_Tidy` |
| 60D313 | 21 | 60D3A7 | `std::codecvt<wchar_t, char, int>::codecvt<wchar_t, char, int>` |
| 60D334 | 94 | 60D5E5 | `std::codecvt<unsigned short, char, int>::do_in` |
| 60D3C8 | F2 | 60D3C8 | `std::codecvt<wchar_t, char, int>::do_out` |
| 60D4BA | 94 | 60D4BA | `std::codecvt<wchar_t, char, int>::do_unshift` |
| 60D54E | 3 | 60D679 | `std::codecvt<unsigned short, char, int>::do_always_noconv` |
| 60D551 | 21 | 60D5C4 | `std::codecvt<unsigned short, char, int>::codecvt<unsigned short, char, int>` |
| 60D572 | 6F | 60D54E | `std::codecvt<wchar_t, char, int>::do_length` |
| 60D5E1 | 4 | 60D5BD | `std::codecvt<wchar_t, char, int>::do_max_length` |
| 60D5E5 | 1F | 60D67C | `std::ctype<wchar_t>::ctype<wchar_t>` |
| 60D604 | 20 | 60D69B | `std::ctype<wchar_t>::~ctype<wchar_t>` |
| 60D624 | 2C | 60D6BB | `std::ctype<wchar_t>::do_scan_is` |
| 60D650 | 2D | 60D880 | `std::ctype<unsigned short>::do_tolower` |
| 60D67D | 12 | 60D8AD | `std::ctype<unsigned short>::do_toupper` |
| 60D68F | 2D | 60D713 | `std::ctype<wchar_t>::do_toupper` |
| 60D6BC | 1C | 60D779 | `std::ctype<wchar_t>::do_widen` |
| 60D6D8 | 41 | 60D8BF | `std::ctype<unsigned short>::_Do_widen_s` |
| 60D719 | 1C | 60D7DA | `` std::ctype<wchar_t>::`scalar deleting destructor' `` |
| 60D735 | 1F | 60D7F6 | `std::ctype<unsigned short>::ctype<unsigned short>` |
| 60D754 | 20 | 60D815 | `std::ctype<unsigned short>::~ctype<unsigned short>` |
| 60D774 | 1E | 60D835 | `std::ctype<unsigned short>::do_is` |
| 60D792 | 1B | 60D853 | `std::ctype<unsigned short>::do_is` |
| 60D7AD | 2C | 60D6E7 | `std::ctype<wchar_t>::do_scan_not` |
| 60D7D9 | 12 | 60D86E | `std::ctype<unsigned short>::do_tolower` |
| 60D7EB | 34 | 60D740 | `std::ctype<wchar_t>::_Dowiden` |
| 60D81F | 5 | 60D774 | `std::ctype<wchar_t>::do_widen` |
| 60D824 | 46 | 60D900 | `std::ctype<unsigned short>::_Donarrow` |
| 60D86A | 5 | 60D946 | `std::ctype<unsigned short>::do_narrow` |
| 60D86F | 21 | 60D94B | `std::ctype<unsigned short>::do_narrow` |
| 60D890 | 45 | 60D795 | `std::ctype<wchar_t>::_Do_narrow_s` |
| 60D8D5 | 1C | 60D96C | `` std::ctype<unsigned short>::`scalar deleting destructor' `` |
| 60D8F1 | 23 | 60D988 | `std::time_put<wchar_t>::time_put<wchar_t>` |
| 60D914 | 1A | 60D9AB | `std::time_put<wchar_t>::~time_put<wchar_t>` |
| 60D92E | 1C | 60D9C5 | `` std::time_put<wchar_t>::`scalar deleting destructor' `` |
| 60D94A | 21 | 60D9E1 | `std::num_get<wchar_t>::num_get<wchar_t>` |
| 60D96B | 28 | 60DA02 | `std::_Maklocbyte<wchar_t>` |
| 60D993 | 21 | 60DA2A | `std::num_put<wchar_t>::num_put<wchar_t>` |
| 60D9B4 | 1D | 60DD0E | `` std::collate<unsigned short>::`scalar deleting destructor' `` |
| 60D9D1 | 74 | 60DAA6 | `std::num_put<wchar_t>::_Ifmt` |
| 60DA45 | 21 | 60DB1A | `std::collate<wchar_t>::collate<wchar_t>` |
| 60DA66 | 1F | 60DB3B | `std::collate<wchar_t>::do_compare` |
| 60DA85 | 1B | 60DCF3 | `std::collate<unsigned short>::do_hash` |
| 60DAA0 | 38 | 60DD2B | `std::_String_const_iterator<unsigned short>::operator*` |
| 60DAD8 | 21 | 60DB5A | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 60DAF9 | 2C | 60DB7B | `std::_String_const_iterator<wchar_t>::operator==` |
| 60DB25 | 21 | 60DBA7 | `std::money_put<wchar_t>::money_put<wchar_t>` |
| 60DB46 | 16 | 60DBC8 | `std::_Mpunct<wchar_t>::~_Mpunct<wchar_t>` |
| 60DB5C | 21 | 60DBE7 | `std::num_get<unsigned short>::num_get<unsigned short>` |
| 60DB7D | 1C | 60DC08 | `std::char_traits<unsigned short>::_Copy_s` |
| 60DB99 | 4C | 60DC24 | `std::_Allocate<unsigned short>` |
| 60DBE6 | 24 | 60DC71 | `std::basic_streambuf<unsigned short>::sgetc` |
| 60DC0A | 21 | 60DC95 | `std::num_put<unsigned short>::num_put<unsigned short>` |
| 60DC2B | 1C | 60DCB6 | `std::char_traits<unsigned short>::_Move_s` |
| 60DC47 | 5B | 60DA4B | `std::num_put<wchar_t>::_Ffmt` |
| 60DCA2 | 21 | 60DCD2 | `std::collate<unsigned short>::collate<unsigned short>` |
| 60DCC3 | 50 | 60DD63 | `std::_String_const_iterator<unsigned short>::_String_const_iterator<unsigned short>` |
| 60DD13 | 41 | 60DDB3 | `std::_LStrcoll<unsigned short>` |
| 60DD54 | 32 | 60DDF4 | `std::_LStrxfrm<unsigned short>` |
| 60DD86 | 1F | 60DE26 | `std::collate<unsigned short>::do_compare` |
| 60DDA5 | 3 | 60DE45 | `std::messages<unsigned short>::do_close` |
| 60DDA8 | 21 | 60DE48 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 60DDC9 | 3B | 60DE69 | `std::_String_const_iterator<unsigned short>::operator++` |
| 60DE04 | 21 | 60DEA4 | `std::money_put<unsigned short>::money_put<unsigned short>` |
| 60DE25 | 35 | 60DEC5 | `std::wstring::_Inside` |
| 60DE5A | 5E | 60DEFA | `std::_String_const_iterator<unsigned short>::operator+=` |
| 60DEB8 | 16 | 60DF58 | `std::_Mpunct<unsigned short>::~_Mpunct<unsigned short>` |
| 60DECE | 5 | 60DBDE | `std::_Mpunct<wchar_t>::do_decimal_point` |
| 60DED3 | 5 | 60E71E | `std::numpunct<unsigned short>::do_thousands_sep` |
| 60DED8 | 4 | 60DBE3 | `std::_Mpunct<wchar_t>::do_frac_digits` |
| 60DEDC | C | 618D02 | `std::_Mpunct<char>::do_neg_format` |
| 60DEE8 | 23 | 60DF7A | `std::time_put<unsigned short>::time_put<unsigned short>` |
| 60DF0B | 1A | 60DF9D | `std::time_put<unsigned short>::~time_put<unsigned short>` |
| 60DF25 | 1C | 60DFB7 | `` std::time_put<unsigned short>::`scalar deleting destructor' `` |
| 60DF41 | 1C | 60DFD3 | `` std::_Mpunct<wchar_t>::`vector deleting destructor' `` |
| 60DF5D | 1C | 60DFEF | `` std::_Mpunct<unsigned short>::`scalar deleting destructor' `` |
| 60DF79 | 3C | 60E03C | `std::basic_streambuf<wchar_t>::sputc` |
| 60DFB5 | 31 | 60E00B | `std::basic_streambuf<wchar_t>::sbumpc` |
| 60DFE6 | C8 | 60E09B | `std::numpunct<wchar_t>::_Init` |
| 60E0C0 | C8 | 60E175 | `std::numpunct<unsigned short>::_Init` |
| 60E19A | 28 | 60E24F | `std::wstring::operator[]` |
| 60E1C2 | 23 | 60E078 | `std::ostreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::operator=` |
| 60E1E5 | 123 | 60E2B2 | `std::_Mpunct<wchar_t>::_Init` |
| 60E31A | 45 | 60E3E7 | `std::num_put<unsigned short>::_Putc` |
| 60E35F | 95 | 60E859 | `std::num_put<wchar_t>::_Putgrouped` |
| 60E3F4 | 3B | 60E277 | `std::money_put<wchar_t>::_Put` |
| 60E42F | 2A | 60E42C | `std::money_put<unsigned short>::_Rep` |
| 60E459 | 4B | 60E456 | `std::wstring::_Chassign` |
| 60E4A4 | 1D | 60E4A1 | `std::wstring::_Eos` |
| 60E4C1 | 123 | 60E4BE | `std::_Mpunct<unsigned short>::_Init` |
| 60E5F6 | 25 | 60E5F3 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::_Inc` |
| 60E61B | 2C | 60E618 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::_Peek` |
| 60E647 | 42 | 60E644 | `std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>::equal` |
| 60E689 | 33 | 60E686 | `std::numpunct<wchar_t>::numpunct<wchar_t>` |
| 60E6BC | 16 | 60E6B9 | `std::numpunct<wchar_t>::~numpunct<wchar_t>` |
| 60E6D2 | 1C | 60E6CF | `` std::numpunct<wchar_t>::`scalar deleting destructor' `` |
| 60E6EE | 33 | 60E6EB | `std::numpunct<unsigned short>::numpunct<unsigned short>` |
| 60E721 | 16 | 60E723 | `std::numpunct<unsigned short>::~numpunct<unsigned short>` |
| 60E737 | 1C | 60E739 | `` std::numpunct<unsigned short>::`scalar deleting destructor' `` |
| 60E753 | 34 | 60E755 | `std::num_put<wchar_t>::_Put` |
| 60E787 | 2A | 60E789 | `std::num_put<wchar_t>::_Rep` |
| 60E7B1 | 39 | 60E7B3 | `std::_Mpunct<wchar_t>::_Mpunct<wchar_t>` |
| 60E7EA | 20 | 60E7EC | `std::wstring::begin` |
| 60E80A | 39 | 60E80C | `std::_Mpunct<unsigned short>::_Mpunct<unsigned short>` |
| 60E843 | 14 | 60E845 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::operator*` |
| 60E857 | 80 | 60E8EE | `std::wstring::erase` |
| 60E8D7 | 26 | 60E96E | `std::wstring::end` |
| 60E8FD | 4B | 60E994 | `std::wstring::_Tidy` |
| 60E948 | 30 | 60E9DF | `std::_String_iterator<wchar_t>::operator-` |
| 60E978 | 2D | 60EA0F | `std::_String_iterator<unsigned short>::operator+` |
| 60E9A5 | 30 | 60EA3C | `std::_String_iterator<unsigned short>::operator-` |
| 60E9D5 | 60 | 60EA6C | `std::wstring::_Copy` |
| 60EABC | 1E | 60EB53 | `std::moneypunct<wchar_t, 0>::moneypunct<wchar_t, 0>` |
| 60EADA | 22 | 60EB71 | `` std::moneypunct<wchar_t, 0>::`vector deleting destructor' `` |
| 60EAFC | 1E | 60EB93 | `std::moneypunct<wchar_t, 1>::moneypunct<wchar_t, 1>` |
| 60EB1A | 22 | 60EBB1 | `` std::moneypunct<wchar_t, 1>::`vector deleting destructor' `` |
| 60EB3C | 1E | 60EBD3 | `std::moneypunct<unsigned short, 0>::moneypunct<unsigned short, 0>` |
| 60EB5A | 22 | 60EBF1 | `` std::moneypunct<unsigned short, 0>::`vector deleting destructor' `` |
| 60EB7C | 1E | 60EC13 | `std::moneypunct<unsigned short, 1>::moneypunct<unsigned short, 1>` |
| 60EB9A | 22 | 60EC31 | `` std::moneypunct<unsigned short, 1>::`scalar deleting destructor' `` |
| 60EBBC | 15 | 60EC53 | `std::wstring::wstring` |
| 60EBD1 | A | 60EC68 | `std::wstring::~wstring` |
| 60EBDB | 61 | 60EC89 | `std::wstring::_Grow` |
| 60EC3C | 17 | 60EC72 | `std::_Mpunct<wchar_t>::grouping` |
| 60EC53 | 17 | 618FED | `std::_Mpunct<char>::negative_sign` |
| 60EC6A | A9 | 60ED01 | `std::wstring::append` |
| 60ED13 | 17 | 60EDAA | `std::numpunct<unsigned short>::truename` |
| 60ED2A | 17 | 60ECEA | `std::_Mpunct<unsigned short>::curr_symbol` |
| 60ED41 | 4E | 60EDC1 | `std::wstring::append` |
| 60ED8F | 9E | 60EE0F | `std::wstring::insert` |
| 60EE2D | 24 | 60EEAD | `std::wstring::resize` |
| 60EE51 | 93 | 60EED1 | `std::wstring::assign` |
| 60EEE4 | 74 | 60EF64 | `std::wstring::assign` |
| 60EF58 | 1D | 60EFD8 | `std::wstring::assign` |
| 60EF75 | 3D | 60EFF5 | `std::wstring::assign` |
| 60EFB2 | 9E | 60F032 | `std::wstring::insert` |
| 60F050 | 24 | 60F0D0 | `std::wstring::resize` |
| 60F074 | 161 | 60F0F4 | `std::_Getloctxt<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 60F1D5 | 161 | 60F255 | `std::_Getloctxt<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 60F336 | 147 | 60F3B6 | `std::time_put<wchar_t>::do_put` |
| 60F47D | 147 | 60F4FD | `std::time_put<unsigned short>::do_put` |
| 60F5C4 | 26 | 60F644 | `std::wstring::wstring` |
| 60F5EA | 26 | 60F66A | `std::wstring::wstring` |
| 60F610 | 22 | 60F690 | `std::wstring::wstring` |
| 60F632 | 26 | 60F6B2 | `std::wstring::wstring` |
| 60F658 | 26 | 60F6D8 | `std::wstring::wstring` |
| 60F67E | AE | 60F718 | `std::collate<wchar_t>::do_transform` |
| 60F72C | 1A | 60F7C6 | `std::messages<wchar_t>::do_get` |
| 60F746 | 1A | 60F6FE | `std::numpunct<wchar_t>::do_falsename` |
| 60F760 | 1A | 60F7E0 | `std::_Mpunct<wchar_t>::do_positive_sign` |
| 60F77A | 1A | 60F7FA | `std::_Mpunct<wchar_t>::do_negative_sign` |
| 60F794 | 1A | 60F8F6 | `std::_Mpunct<unsigned short>::do_curr_symbol` |
| 60F7AE | AE | 60F82E | `std::collate<unsigned short>::do_transform` |
| 60F85C | 1A | 60F8DC | `std::messages<unsigned short>::do_get` |
| 60F876 | 1A | 60F814 | `std::numpunct<unsigned short>::do_truename` |
| 60F890 | 1A | 60F910 | `std::_Mpunct<unsigned short>::do_negative_sign` |
| 60F8AA | 3D | 60F92A | `std::_Locinfo::_Getdays` |
| 60F8E7 | 3D | 60F967 | `std::_Locinfo::_Getmonths` |
| 60F924 | 54 | 60F9A4 | `std::codecvt<wchar_t, char, int>::codecvt<wchar_t, char, int>` |
| 60F978 | 43 | 60F9F8 | `std::codecvt<wchar_t, char, int>::_Getcat` |
| 60F9BB | 54 | 60FA3B | `std::codecvt<unsigned short, char, int>::codecvt<unsigned short, char, int>` |
| 60FA0F | 43 | 60FA8F | `std::codecvt<unsigned short, char, int>::_Getcat` |
| 60FA52 | 57 | 60FAD2 | `std::ctype<wchar_t>::ctype<wchar_t>` |
| 60FAA9 | 43 | 60FB29 | `std::ctype<wchar_t>::_Getcat` |
| 60FAEC | 57 | 60FB6C | `std::ctype<unsigned short>::ctype<unsigned short>` |
| 60FB43 | 43 | 60FBC3 | `std::ctype<unsigned short>::_Getcat` |
| 60FB86 | 5F | 60FC06 | `std::time_put<wchar_t>::time_put<wchar_t>` |
| 60FBE5 | 54 | 60FC65 | `std::num_get<wchar_t>::num_get<wchar_t>` |
| 60FC39 | 54 | 60FCB9 | `std::num_put<wchar_t>::num_put<wchar_t>` |
| 60FC8D | 91 | 60FD0D | `std::numpunct<wchar_t>::numpunct<wchar_t>` |
| 60FD1E | 54 | 60FD9E | `std::collate<wchar_t>::collate<wchar_t>` |
| 60FD72 | 49 | 60FDF2 | `std::messages<wchar_t>::messages<wchar_t>` |
| 60FDBB | 54 | 60FE3B | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 60FE0F | 54 | 60FE8F | `std::money_put<wchar_t>::money_put<wchar_t>` |
| 60FE63 | 65 | 60FEE3 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Init` |
| 60FEDA | 54 | 60FF5A | `std::num_get<unsigned short>::num_get<unsigned short>` |
| 60FF2E | 54 | 60FFAE | `std::num_put<unsigned short>::num_put<unsigned short>` |
| 60FF82 | 91 | 610002 | `std::numpunct<unsigned short>::numpunct<unsigned short>` |
| 610013 | 54 | 610093 | `std::collate<unsigned short>::collate<unsigned short>` |
| 610067 | 49 | 6100E7 | `std::messages<unsigned short>::messages<unsigned short>` |
| 6100B0 | 54 | 610130 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 610104 | 54 | 610184 | `std::money_put<unsigned short>::money_put<unsigned short>` |
| 610158 | 65 | 6101D8 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Init` |
| 6101CF | 5F | 61024F | `std::time_put<unsigned short>::time_put<unsigned short>` |
| 61022E | 65 | 6102AE | `std::_Mpunct<wchar_t>::_Mpunct<wchar_t>` |
| 610293 | 65 | 610313 | `std::_Mpunct<unsigned short>::_Mpunct<unsigned short>` |
| 6102F8 | 99 | 610378 | `std::use_facet<std::ctype<wchar_t>>` |
| 610391 | 99 | 610411 | `std::use_facet<std::ctype<unsigned short>>` |
| 61042A | 99 | 6104AA | `std::use_facet<std::codecvt<wchar_t, char, int>>` |
| 6104C3 | 99 | 610543 | `std::use_facet<std::codecvt<unsigned short, char, int>>` |
| 61055C | 43 | 6105DC | `std::time_put<wchar_t>::_Getcat` |
| 61059F | 43 | 61061F | `std::num_get<wchar_t>::_Getcat` |
| 6105E2 | 43 | 610662 | `std::num_put<wchar_t>::_Getcat` |
| 610625 | 43 | 6106A5 | `std::numpunct<wchar_t>::_Getcat` |
| 610668 | 43 | 6106E8 | `std::collate<wchar_t>::_Getcat` |
| 6106AB | 43 | 61072B | `std::messages<wchar_t>::_Getcat` |
| 6106EE | 43 | 61076E | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getcat` |
| 610731 | 43 | 6107B1 | `std::money_put<wchar_t>::_Getcat` |
| 610774 | 33 | 6107F4 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 6107A7 | 35 | 61082B | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::get_monthname` |
| 6107DC | 16 | 610895 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::~time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 6107F2 | 1C | 6108AB | `` std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::`scalar deleting destructor' `` |
| 61080E | 195 | 6108C7 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getint` |
| 6109A3 | 6D | 610A5C | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_year` |
| 610A10 | 3F | 610AC9 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_weekday` |
| 610A4F | 3F | 610B08 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_monthname` |
| 610A8E | 43 | 610B47 | `std::num_get<unsigned short>::_Getcat` |
| 610AD1 | 43 | 610B8A | `std::num_put<unsigned short>::_Getcat` |
| 610B14 | 43 | 610BCD | `std::numpunct<unsigned short>::_Getcat` |
| 610B57 | 43 | 610C10 | `std::collate<unsigned short>::_Getcat` |
| 610B9A | 43 | 610C53 | `std::messages<unsigned short>::_Getcat` |
| 610BDD | 43 | 610C96 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getcat` |
| 610C20 | 43 | 610CD9 | `std::money_put<unsigned short>::_Getcat` |
| 610C63 | 33 | 610D1C | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 610C96 | 4 | 610827 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_date_order` |
| 610C9A | 35 | 610860 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::get_year` |
| 610CCF | 16 | 610D4F | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::~time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 610CE5 | 1C | 610D65 | `` std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::`scalar deleting destructor' `` |
| 610D01 | D3 | 610D81 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_time` |
| 610DD4 | 489 | 610E54 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_date` |
| 61125D | 3F | 6112DD | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_weekday` |
| 61129C | 3F | 61131C | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_monthname` |
| 6112DB | 43 | 61135B | `std::time_put<unsigned short>::_Getcat` |
| 61131E | 1A | 61139E | `std::moneypunct<wchar_t, 0>::moneypunct<wchar_t, 0>` |
| 611338 | 1A | 6113B8 | `std::moneypunct<wchar_t, 1>::moneypunct<wchar_t, 1>` |
| 611352 | 5F | 6113D2 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |
| 6113B1 | 1A | 611431 | `std::moneypunct<unsigned short, 0>::moneypunct<unsigned short, 0>` |
| 6113CB | 1A | 61144B | `std::moneypunct<unsigned short, 1>::moneypunct<unsigned short, 1>` |
| 6113E5 | 5F | 611465 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |
| 611444 | 99 | 6114C4 | `std::use_facet<std::num_get<wchar_t>>` |
| 6114DD | 99 | 61155D | `std::use_facet<std::num_put<wchar_t>>` |
| 611576 | 99 | 6115F6 | `std::use_facet<std::numpunct<wchar_t>>` |
| 61160F | 99 | 61168F | `std::use_facet<std::collate<wchar_t>>` |
| 6116A8 | 99 | 611728 | `std::use_facet<std::messages<wchar_t>>` |
| 611741 | 99 | 6117C1 | `std::use_facet<std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>>` |
| 6117DA | 99 | 61185A | `std::use_facet<std::money_put<wchar_t>>` |
| 611873 | 99 | 6118F3 | `std::use_facet<std::time_put<wchar_t>>` |
| 61190C | 99 | 61198C | `std::use_facet<std::num_get<unsigned short>>` |
| 6119A5 | 99 | 611A25 | `std::use_facet<std::num_put<unsigned short>>` |
| 611A3E | 99 | 611ABE | `std::use_facet<std::numpunct<unsigned short>>` |
| 611AD7 | 99 | 611B57 | `std::use_facet<std::collate<unsigned short>>` |
| 611B70 | 99 | 611BF0 | `std::use_facet<std::messages<unsigned short>>` |
| 611C09 | 99 | 611C89 | `std::use_facet<std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>>` |
| 611CA2 | 99 | 611D22 | `std::use_facet<std::money_put<unsigned short>>` |
| 611D3B | 99 | 611DBB | `std::use_facet<std::time_put<unsigned short>>` |
| 611DD4 | 16E | 611E54 | `std::num_put<wchar_t>::do_put` |
| 611F42 | 43 | 611FC2 | `std::moneypunct<wchar_t, 0>::_Getcat` |
| 611F85 | 43 | 612005 | `std::moneypunct<wchar_t, 1>::_Getcat` |
| 611FC8 | 43 | 612048 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getcat` |
| 61200B | 16E | 61208B | `std::num_put<unsigned short>::do_put` |
| 612179 | 43 | 6121F9 | `std::moneypunct<unsigned short, 0>::_Getcat` |
| 6121BC | 43 | 61223C | `std::moneypunct<unsigned short, 1>::_Getcat` |
| 6121FF | 43 | 61227F | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getcat` |
| 612242 | 349 | 6122C2 | `std::num_get<wchar_t>::_Getifld` |
| 61258B | 545 | 61260B | `std::num_get<wchar_t>::_Getffld` |
| 612AD0 | 472 | 612B50 | `std::num_put<wchar_t>::_Fput` |
| 612F42 | 1EF | 612FC2 | `std::num_put<wchar_t>::_Iput` |
| 613131 | 349 | 6131B1 | `std::num_get<unsigned short>::_Getifld` |
| 61347A | 545 | 6134FA | `std::num_get<unsigned short>::_Getffld` |
| 6139BF | 472 | 613A3F | `std::num_put<unsigned short>::_Fput` |
| 613E31 | 1EF | 613EB1 | `std::num_put<unsigned short>::_Iput` |
| 614020 | 99 | 6140A0 | `std::use_facet<std::moneypunct<wchar_t, 0>>` |
| 6140B9 | 99 | 614139 | `std::use_facet<std::moneypunct<wchar_t, 1>>` |
| 614152 | 99 | 6141D2 | `std::use_facet<std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>>` |
| 6141EB | 99 | 61426B | `std::use_facet<std::moneypunct<unsigned short, 0>>` |
| 614284 | 99 | 614304 | `std::use_facet<std::moneypunct<unsigned short, 1>>` |
| 61431D | 99 | 61439D | `std::use_facet<std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>>` |
| 6143B6 | 518 | 614436 | `std::locale::_Locimp::_Makewloc` |
| 6148CE | 518 | 61494E | `std::locale::_Locimp::_Makeushloc` |
| 614DE6 | 19A | 614E66 | `std::num_get<wchar_t>::do_get` |
| 614F80 | CC | 615000 | `std::num_get<wchar_t>::do_get` |
| 61504C | C8 | 6150CC | `std::num_get<wchar_t>::do_get` |
| 615114 | AB | 615194 | `std::num_get<wchar_t>::do_get` |
| 6151BF | AB | 61523F | `std::num_get<wchar_t>::do_get` |
| 61526A | A3 | 6152EA | `std::num_get<wchar_t>::do_get` |
| 61530D | A3 | 61538D | `std::num_get<wchar_t>::do_get` |
| 6153B0 | A5 | 615430 | `std::num_get<wchar_t>::do_get` |
| 615455 | A5 | 6154D5 | `std::num_get<wchar_t>::do_get` |
| 6154FA | A5 | 61557A | `std::num_get<wchar_t>::do_get` |
| 61559F | B7 | 61561F | `std::num_get<wchar_t>::do_get` |
| 615656 | 77 | 6156D6 | `std::num_put<wchar_t>::do_put` |
| 6156CD | 77 | 61574D | `std::num_put<wchar_t>::do_put` |
| 615744 | 7A | 6157C4 | `std::num_put<wchar_t>::do_put` |
| 6157BE | 7A | 61583E | `std::num_put<wchar_t>::do_put` |
| 615838 | 165 | 6158B8 | `std::num_put<wchar_t>::do_put` |
| 61599D | 15D | 615A1D | `std::num_put<wchar_t>::do_put` |
| 615AFA | 66 | 615B7A | `std::num_put<wchar_t>::do_put` |
| 615B60 | 19A | 615BE0 | `std::num_get<unsigned short>::do_get` |
| 615CFA | CC | 615D7A | `std::num_get<unsigned short>::do_get` |
| 615DC6 | C8 | 615E46 | `std::num_get<unsigned short>::do_get` |
| 615E8E | AB | 615F0E | `std::num_get<unsigned short>::do_get` |
| 615F39 | AB | 615FB9 | `std::num_get<unsigned short>::do_get` |
| 615FE4 | A3 | 616064 | `std::num_get<unsigned short>::do_get` |
| 616087 | A3 | 616107 | `std::num_get<unsigned short>::do_get` |
| 61612A | A5 | 6161AA | `std::num_get<unsigned short>::do_get` |
| 6161CF | A5 | 61624F | `std::num_get<unsigned short>::do_get` |
| 616274 | A5 | 6162F4 | `std::num_get<unsigned short>::do_get` |
| 616319 | B7 | 616399 | `std::num_get<unsigned short>::do_get` |
| 6163D0 | 77 | 616450 | `std::num_put<unsigned short>::do_put` |
| 616447 | 77 | 6164C7 | `std::num_put<unsigned short>::do_put` |
| 6164BE | 7A | 61653E | `std::num_put<unsigned short>::do_put` |
| 616538 | 7A | 6165B8 | `std::num_put<unsigned short>::do_put` |
| 6165B2 | 165 | 616632 | `std::num_put<unsigned short>::do_put` |
| 616717 | 15D | 616797 | `std::num_put<unsigned short>::do_put` |
| 616874 | 66 | 6168F4 | `std::num_put<unsigned short>::do_put` |
| 6168DA | 800 | 61695A | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getmfld` |
| 6170DA | 59A | 61715A | `std::money_put<wchar_t>::_Putmfld` |
| 617674 | 800 | 6176F4 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getmfld` |
| 617E74 | 59A | 617EF4 | `std::money_put<unsigned short>::_Putmfld` |
| 61840E | 155 | 61848E | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get` |
| 618563 | 7C | 6185E3 | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get` |
| 6185DF | 12E | 61865F | `std::money_put<wchar_t>::do_put` |
| 61870D | DB | 61878D | `std::money_put<wchar_t>::do_put` |
| 6187E8 | 155 | 618868 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get` |
| 61893D | 7C | 6189BD | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get` |
| 6189B9 | 12E | 618A39 | `std::money_put<unsigned short>::do_put` |
| 618AE7 | DB | 618B67 | `std::money_put<unsigned short>::do_put` |
| 618BC2 | 17 | 60D313 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Tidy` |
| 618BD9 | 33 | 60D32A | `std::time_put<unsigned short>::_Init` |
| 618C0C | 4A | 60D35D | `std::_Mpunct<unsigned short>::_Makpat` |
| 618C56 | 21 | 618C42 | `std::collate<char>::collate<char>` |
| 618C77 | 1F | 618C63 | `std::collate<char>::do_compare` |
| 618C96 | 1A | 618C82 | `std::collate<char>::do_hash` |
| 618CB0 | 6 | 618C9C | `std::messages<char>::do_open` |
| 618CB6 | 21 | 618CA2 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
| 618CD7 | 21 | 618CC3 | `std::money_put<char>::money_put<char>` |
| 618CF8 | 16 | 618CE4 | `std::_Mpunct<char>::~_Mpunct<char>` |
| 618D0E | 4 | 618CFA | `std::_Mpunct<char>::do_decimal_point` |
| 618D12 | 4 | 618CFE | `std::_Mpunct<char>::do_thousands_sep` |
| 618D16 | C | 60DF6E | `std::_Mpunct<unsigned short>::do_pos_format` |
| 618D22 | 23 | 618D0E | `std::time_put<char>::time_put<char>` |
| 618D45 | 1A | 618D31 | `std::time_put<char>::~time_put<char>` |
| 618D5F | 1C | 618D4B | `` std::time_put<char>::`scalar deleting destructor' `` |
| 618D7B | 1C | 618D67 | `` std::_Mpunct<char>::`scalar deleting destructor' `` |
| 618D97 | 3B | 618D83 | `std::money_put<char>::_Put` |
| 618DD2 | 2A | 618DBE | `std::money_put<char>::_Rep` |
| 618DFC | 10A | 618DE8 | `std::_Mpunct<char>::_Init` |
| 618F18 | 39 | 618F04 | `std::_Mpunct<char>::_Mpunct<char>` |
| 618F51 | 30 | 618F3D | `std::_String_iterator<char>::operator-` |
| 618F81 | 1E | 618F6D | `std::moneypunct<char, 0>::moneypunct<char, 0>` |
| 618F9F | 22 | 618F8B | `` std::moneypunct<char, 0>::`vector deleting destructor' `` |
| 618FC1 | 1E | 618FAD | `std::moneypunct<char, 1>::moneypunct<char, 1>` |
| 618FDF | 22 | 618FCB | `` std::moneypunct<char, 1>::`vector deleting destructor' `` |
| 619001 | 1A | 619004 | `std::messages<char>::do_get` |
| 61901B | F5 | 61901E | `std::time_put<char>::do_put` |
| 619110 | AB | 619113 | `std::collate<char>::do_transform` |
| 6191BB | 1A | 6191BE | `std::_Mpunct<char>::do_grouping` |
| 6191D5 | 1A | 6191D8 | `std::_Mpunct<char>::do_curr_symbol` |
| 6191EF | 1A | 6191F2 | `std::_Mpunct<char>::do_positive_sign` |
| 619209 | 1A | 61920C | `std::_Mpunct<char>::do_negative_sign` |
| 619223 | 54 | 619226 | `std::collate<char>::collate<char>` |
| 619277 | 49 | 61927A | `std::messages<char>::messages<char>` |
| 6192C0 | 54 | 6192C3 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
| 619314 | 54 | 619317 | `std::money_put<char>::money_put<char>` |
| 619368 | 65 | 61936B | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Init` |
| 6193DF | 5F | 6193E2 | `std::time_put<char>::time_put<char>` |
| 61943E | 65 | 619441 | `std::_Mpunct<char>::_Mpunct<char>` |
| 6194A3 | 43 | 6194A6 | `std::collate<char>::_Getcat` |
| 6194E6 | 43 | 6194E9 | `std::messages<char>::_Getcat` |
| 619529 | 43 | 61952C | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getcat` |
| 61956C | 43 | 61956F | `std::money_put<char>::_Getcat` |
| 6195AF | 33 | 6195B2 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |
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
| 620EB1 | 4F | 6210C2 | `_V6_HeapAlloc` |
| 620F00 | C3 | 621111 | `_malloc` |
| 620FC3 | 3B | 6211D4 | `__get_errno_from_oserr` |
| 620FFE | 13 | 62120F | `__errno` |
| 621011 | 13 | 621222 | `___doserrno` |
| 621024 | 1E | 621235 | `__dosmaperr` |
| 621042 | 11E | 620F65 | `__calloc_impl` |
| 621160 | 3F | 621083 | `_calloc` |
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
| 621FF1 | 3 | 60D5C1 | `std::codecvt<wchar_t, char, int>::do_encoding` |
| 621FF4 | 3E | 622D4E | `__strcats` |
| 622032 | 129 | 622D8C | `___lc_strtolc` |
| 62215B | 6B | 622EB5 | `___lc_lctostr` |
| 6221C6 | 171 | 622F20 | `__setlocale_get_all` |
| 622337 | 1D4 | 623091 | `__expandlocale` |
| 62250B | 2F6 | 623265 | `__setlocale_set_cat` |
| 622801 | 1CE | 62355B | `__setlocale_nolock` |
| 6229CF | F3 | 623729 | `__create_locale` |
| 622AC2 | 170 | 62381C | `_setlocale` |
| 622C32 | 395 | 6240CA | `___init_ctype` |
| 622FC7 | 29 | 62445F | `____mb_cur_max_func` |
| 622FF0 | 16 | 624488 | `____mb_cur_max_l_func` |
| 623006 | 26 | 62449E | `____lc_codepage_func` |
| 62302C | 26 | 6244C4 | `____lc_collate_cp_func` |
| 623052 | 26 | 6244EA | `____lc_handle_func` |
| 623078 | 1B | 623CA1 | `__freea` |
| 623093 | 3A2 | 623CBC | `__crtLCMapStringA_stat` |
| 623435 | 43 | 62405E | `___crtLCMapStringA` |
| 623478 | 29 | 6240A1 | `___pctype_func` |
| 6234A1 | B | 621C9E | `std::bad_exception::~bad_exception` |
| 6234AC | 22 | 621CA9 | `` std::bad_exception::`scalar deleting destructor' `` |
| 6234CE | 5C | 621CCB | `___TypeMatch` |
| 62352A | 44 | 621D27 | `___FrameUnwindFilter` |
| 62356E | E1 | 621D6B | `___FrameUnwindToState` |
| 62364F | 45 | 621E4C | `ExFilterRethrow` |
| 623694 | 54 | 621E91 | `___DestructExceptionObject` |
| 6236E8 | 25 | 621EE5 | `___AdjustPointer` |
| 62370D | 13 | 621F0A | `__uncaught_exception` |
| 623720 | 79 | 621F1D | `IsInExceptionSpec` |
| 623799 | 31 | 621F96 | `CallUnexpected` |
| 6237E2 | 19C | 621FDF | `CallCatchBlock` |
| 62397E | 17F | 62217B | `___BuildCatchObjectHelper` |
| 623AFD | 91 | 6222FA | `___BuildCatchObject` |
| 623B8E | 6C | 62238B | `CatchIt` |
| 623BFA | F2 | 6223F7 | `FindHandlerForForeignException` |
| 623CEC | 356 | 6224E9 | `FindHandler` |
| 624042 | 18 | 62283F | `std::bad_exception::bad_exception` |
| 62405A | E4 | 622857 | `___InternalCxxFrameHandler` |
| 62413E | 246 | 62398C | `__wcstombs_l_helper` |
| 624384 | B1 | 623BD2 | `__wcstombs_s_l` |
| 624435 | 1E | 623C83 | `_wcstombs_s` |
| 624453 | C6 | 620895 | `__wfsopen` |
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
| 626391 | 60 | 626382 | `__cfltcvt_init` |
| 6263F1 | 1E | 6263E2 | `__fpmath` |
| 62640F | F2 | 626400 | `_abort` |
| 626502 | 1E | 6264F3 | `__set_abort_behavior` |
| 626520 | DB | 626511 | `_xtoa_s@20` |
| 6265FB | 28 | 6265EC | `__itoa_s` |
| 626623 | F6 | 626614 | `@x64toa_s@24` |
| 626719 | 1D | 62670A | `__ui64toa_s` |
| 626736 | FE | 626727 | `__Getdays_l` |
| 626834 | 9 | 626825 | `__Getdays` |
| 62683D | FE | 62682E | `__Getmonths_l` |
| 62693B | 9 | 62692C | `__Getmonths` |
| 626944 | 355 | 626935 | `__Gettnames_l` |
| 626C99 | 9 | 626C8A | `__Gettnames` |
| 626CA2 | 20 | 626C93 | `_store_str` |
| 626CC2 | 79 | 626CB3 | `_store_num` |
| 626D3B | 3E6 | 626D2C | `_expandtime` |
| 627121 | 45D | 627112 | `_store_winword` |
| 62757E | 1AF | 62756F | `__Strftime_l` |
| 62772D | 1E | 62771E | `__Strftime` |
| 62774B | 16 | 62773C | `_wcslen` |
| 627761 | 11B | 627752 | `__strtod_l` |
| 62787C | 13 | 62786D | `_strtod` |
| 62788F | 389 | 627880 | `__crtCompareStringA_stat` |
| 627C18 | 40 | 627C09 | `___crtCompareStringA` |
| 627C58 | 224 | 627C49 | `__crtGetStringTypeW_stat` |
| 627E7C | 3E | 627E6D | `___crtGetStringTypeW` |
| 627EBA | 261 | 627EAB | `__crtLCMapStringW_stat` |
| 62811B | 40 | 62810C | `___crtLCMapStringW` |
| 62815B | 1C | 62814C | `wcsncnt` |
| 628177 | 250 | 628168 | `__crtCompareStringW_stat` |
| 6283C7 | 40 | 6283B8 | `___crtCompareStringW` |
| 628407 | 65 | 6283F8 | `_strcpy_s` |
| 62846C | 70 | 62845D | `type_info::_Type_info_dtor` |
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
| 62BD45 | 974 | 62BD35 | `__output_l` |
| 62C6D9 | CA | 62C6C9 | `__vsnprintf_helper` |
| 62C7A3 | 86 | 62C793 | `__vsprintf_s_l` |
| 62C829 | 72 | 62C819 | `__lseek_nolock` |
| 62C89B | DC | 62C88B | `__lseek` |
| 62C977 | 240 | 62C967 | `__ioinit` |
| 62CBC0 | 61 | 62CBB0 | `___ascii_strnicmp` |
| 62CC21 | 1A0 | 62CC11 | `__NMSG_WRITE` |
| 62CDC1 | 39 | 62CDB1 | `__FF_MSGBANNER` |
| 62CDFA | 49 | 62CDEA | `__mtinitlocks` |
| 62CE43 | 55 | 62CE33 | `__mtdeletelocks` |
| 62CE98 | 15 | 62CE88 | `__unlock` |
| 62CEAD | C3 | 62CE9D | `__mtinitlocknum` |
| 62CF70 | 31 | 62CF60 | `__lock` |
| 62CFA1 | 24 | 62CF91 | `__RTC_Initialize` |
| 62CFC5 | 24 | 62CFB5 | `__RTC_Terminate` |
| 62CFE9 | 1F | 62CFD9 | `__initp_misc_cfltcvt_tab` |
| 62D010 | 29 | 62D000 | `__ValidateImageBase` |
| 62D040 | 42 | 62D030 | `__FindPESection` |
| 62D090 | BB | 62D080 | `__IsNonwritableInCurrentImage` |
| 62D14B | 39 | 62D13B | `terminate` |
| 62D184 | 13 | 62D174 | `unexpected` |
| 62D197 | 37 | 62D187 | `_inconsistency` |
| 62D1CE | 11 | 62D1BE | `__initp_eh_hooks` |
| 62D1DF | 1 | 626381 | `__fpclear` |
| 62D1E0 | 15E | 62D1CF | `__XcptFilter` |
| 62D33E | 19 | 62D32D | `__initp_misc_winsig` |
| 62D357 | 34 | 62D346 | `_siglookup` |
| 62D38B | D | 62D37A | `___get_sigabrt` |
| 62D398 | 1B0 | 62D387 | `_raise` |
| 62D548 | A | 62D537 | `__initp_misc_rand_s` |
| 62D552 | 15A | 62D541 | `___getlocaleinfo` |
| 62D6AC | A | 62D69B | `__initp_misc_purevirt` |
| 62D6B6 | A | 62D6A5 | `__initp_misc_initcrit` |
| 62D6C0 | 10 | 62D6AF | `___crtInitCritSecNoSpinCount@8` |
| 62D6D0 | C5 | 62D6BF | `___crtInitCritSecAndSpinCount` |
| 62D795 | A3 | 62D784 | `__msize` |
| 62D838 | 349 | 62D827 | `__tzset_nolock` |
| 62DB81 | 1F5 | 62DB70 | `_cvtdate` |
| 62DD76 | 1AE | 62DD65 | `__isindst_nolock` |
| 62DF24 | 4F | 62DF13 | `___tzset` |
| 62DF73 | 41 | 62DF62 | `__isindst` |
| 62DFB4 | 34 | 62DFA3 | `__get_daylight` |
| 62DFE8 | 34 | 62DFD7 | `__get_dstbias` |
| 62E01C | 34 | 62E00B | `__get_timezone` |
| 62E050 | 6 | 62E03F | `___daylight` |
| 62E056 | 6 | 62E045 | `___dstbias` |
| 62E05C | 6 | 62E04B | `___timezone` |
| 62E062 | 6 | 62E051 | `___tzname` |
| 62E070 | AA | 62E060 | `__alldiv` |
| 62E120 | B2 | 62E110 | `__allrem` |
| 62E1D2 | 48 | 62E1C2 | `___getgmtimebuf` |
| 62E21A | 51 | 62E20A | `x_ismbbtype_l` |
| 62E26B | 13 | 62E25B | `__ismbblead` |
| 62E27E | 3D | 62E333 | `__CxxUnhandledExceptionFilter` |
| 62E2BB | E | 62E370 | `___CxxSetUnhandledExceptionFilter` |
| 62E2C9 | 5D | 62E37E | `__wincmdln` |
| 62E326 | DB | 62E3DB | `__setenvp` |
| 62E401 | 198 | 62E4B6 | `_parse_cmdline` |
| 62E599 | B9 | 62E64E | `__setargv` |
| 62E652 | 135 | 62E707 | `___crtGetEnvironmentStringsA` |
| 62E787 | 5B | 62E83C | `___heap_select` |
| 62E7E2 | 5A | 62E897 | `__heap_init` |
| 62E83C | 94 | 62E8F1 | `___security_init_cookie` |
| 62E8D0 | 104 | 62E985 | `___report_gsfailure` |
| 62E9D4 | 44 | 62EEF2 | `__getbuf` |
| 62EA18 | 48 | 62F25C | `___sbh_heap_init` |
| 62EA60 | 2B | 62F2A4 | `___sbh_find_block` |
| 62EA8B | 314 | 62F2CF | `___sbh_free_block` |
| 62ED9F | B0 | 62F5E3 | `___sbh_alloc_new_region` |
| 62EE4F | 106 | 62F693 | `___sbh_alloc_new_group` |
| 62EF55 | 2DF | 62F799 | `___sbh_resize_block` |
| 62F234 | 2E3 | 62FA78 | `___sbh_alloc_block` |
| 62F517 | 2DC | 62EF36 | `__ftelli64_nolock` |
| 62F7F3 | 4A | 62F212 | `__ftelli64` |
| 62F83D | E1 | 62FD5B | `__commit` |
| 62F91E | 99 | 62EA89 | `__fseeki64_nolock` |
| 62F9B7 | 4F | 62EB22 | `__fseeki64` |
| 62FA06 | 96 | 62E26E | `__stbuf` |
| 62FA9C | 2F | 62E304 | `__ftbuf` |
| 62FACB | 27A | 62EB71 | `___libm_error_support` |
| 62FD7B | D1 | 62EE21 | `__ceil_default` |
| 62FE4C | 82 | 62FE3C | `__iswctype_l` |
| 62FECE | 6E | 62FEBE | `_iswctype` |
| 62FF3C | C6 | 6301B8 | `__getdrive` |
| 630004 | 20 | 630280 | `__global_unwind2` |
| 630024 | 45 | 6302A0 | `__unwind_handler` |
| 630069 | 84 | 6302E5 | `__local_unwind2` |
| 6300ED | 23 | 630369 | `__abnormal_termination` |
| 630110 | 9 | 63038C | `__NLG_Notify1` |
| 630119 | 1F | 630395 | `__NLG_Notify` |
| 630138 | 3 | 6303B4 | `__NLG_Call` |
| 63013B | 4B | 6303B7 | `__rt_probe_read4@4` |
| 630190 | 34 | 630410 | `__allmul` |
| 6301C4 | 9F | 630444 | `__fcloseall` |
| 630263 | EC | 6304E3 | `__mbsnbicoll_l` |
| 63034F | 17 | 6305CF | `__mbsnbicoll` |
| 630366 | 95 | 6305E6 | `___wtomb_environ` |
| 6303FB | 1A | 63067B | `_strnlen` |
| 630420 | 4C | 6306A0 | `__CallSettingFrame@12` |
| 63046C | 419 | 6306F9 | `__get_lc_time` |
| 630885 | 190 | 630B12 | `___free_lc_time` |
| 630A15 | 73 | 630CA2 | `___init_time` |
| 630A88 | 40 | 630D15 | `___free_lconv_num` |
| 630AC8 | 1C8 | 630D55 | `___init_numeric` |
| 630C90 | 89 | 630F1D | `___free_lconv_mon` |
| 630D19 | 2C4 | 630FA6 | `___init_monetary` |
| 630FDD | 71 | 63126A | `_strcat_s` |
| 63104E | B3 | 6312DB | `_strncpy_s` |
| 631101 | 60 | 63138E | `_TranslateName` |
| 631161 | 77 | 6313EE | `_ProcessCodePage` |
| 6311D8 | 1E | 631465 | `_TestDefaultCountry` |
| 6311F6 | 32 | 631483 | `_LcidFromHexString` |
| 631228 | 1B | 6314B5 | `_GetPrimaryLen` |
| 631243 | 96 | 6314D0 | `_CountryEnumProc@4` |
| 6312D9 | 72 | 631566 | `_TestDefaultLanguage` |
| 63134B | 1D0 | 6315D8 | `_LangCountryEnumProc@4` |
| 63151B | BF | 6317A8 | `_LanguageEnumProc@4` |
| 6315DA | 65 | 631867 | `_GetLcidFromLangCountry` |
| 63163F | 3C | 6318CC | `_GetLcidFromLanguage` |
| 63167B | 1E3 | 631908 | `___get_qualified_locale` |
| 63185E | 1B8 | 631AEB | `__crtGetStringTypeA_stat` |
| 631A16 | 40 | 631CA3 | `___crtGetStringTypeA` |
| 631A60 | 40 | 631CF0 | `_strpbrk` |
| 631AA0 | 47 | 631D30 | `___ansicp` |
| 631AE7 | 1B2 | 631D77 | `___convertcp` |
| 631CA0 | 16 | 631F30 | `__alloca_probe_16` |
| 631CCC | D | 6306EC | `_ValidateExecute` |
| 631CD9 | 28C | 62FF2C | `__wopenfile` |
| 631F65 | 57 | 631F5C | `_fastzero_I` |
| 631FBC | 8F | 631FB3 | `__VEC_memzero` |
| 632050 | 95 | 632050 | `__aulldvrm` |
| 6320E5 | 71 | 6320E5 | `__forcdecpt_l` |
| 632156 | 80 | 632156 | `__cropzeros_l` |
| 6321D6 | 16 | 6321D6 | `__positive` |
| 6321EC | 40 | 6321EC | `__fassign_l` |
| 63222C | 17 | 63222C | `__fassign` |
| 632243 | 1D | 632243 | `__shift` |
| 632260 | E | 632260 | `__forcdecpt` |
| 63226E | E | 63226E | `__cropzeros` |
| 63227C | 16D | 63227C | `__cftoe2_l` |
| 6323E9 | CE | 6323E9 | `__cftoe_l` |
| 6324B7 | 1E | 6324B7 | `__cftoe` |
| 6324D5 | 371 | 6324D5 | `__cftoa_l` |
| 632846 | F5 | 632846 | `__cftof2_l` |
| 63293B | B9 | 63293B | `__cftof_l` |
| 6329F4 | F8 | 6329F4 | `__cftog_l` |
| 632AEC | 86 | 632AEC | `__cfltcvt_l` |
| 632B72 | 21 | 632B72 | `__cfltcvt` |
| 632B93 | 29 | 632B93 | `__setdefaultprecision` |
| 632BBC | 3C | 632BBC | `__ms_p5_test_fdiv` |
| 632BF8 | 29 | 632BF8 | `__ms_p5_mp_test_fdiv` |
| 632C30 | A5 | 632C30 | `__fltin2` |
| 632CD5 | 50 | 632CD5 | `_has_osfxsr_set` |
| 632D25 | 60 | 632D25 | `__get_sse2_info` |
| 632D85 | D | 632D85 | `___sse2_available_init` |
| 632D92 | 113 | 632D92 | `__mbtowc_l` |
| 632EA5 | 17 | 632EA5 | `_mbtowc` |
| 632EBC | 759 | 632EBC | `__tsopen_nolock` |
| 633615 | CC | 633615 | `__sopen_helper` |
| 6336E1 | 1E | 6336E1 | `__sopen_s` |
| 6336FF | 21A | 6336FF | `__mbsicmp_l` |
| 633919 | 13 | 633919 | `__mbsicmp` |
| 63392C | 169 | 63392C | `__mbsnbcmp_l` |
| 633A95 | 17 | 633A95 | `__mbsnbcmp` |
| 633AAC | 7D | 633AAC | `__set_osfhnd` |
| 633B29 | 81 | 633B29 | `__free_osfhnd` |
| 633BAA | 71 | 633BAA | `__get_osfhandle` |
| 633C1B | A0 | 633C1B | `___lock_fhandle` |
| 633CBB | 22 | 633CBB | `__unlock_fhandle` |
| 633CDD | 19F | 633CDD | `__alloc_osfhnd` |
| 633E7C | 83 | 633E7C | `__lseeki64_nolock` |
| 633EFF | 119 | 633EFF | `__lseeki64` |
| 634018 | 5E | 634018 | `__isatty` |
| 634076 | C2 | 634076 | `__putwch_nolock` |
| 634138 | 16 | 634138 | `__get_printf_count_output` |
| 63414E | 15F | 63414E | `__wctomb_s_l` |
| 6342AD | 1B | 6342AD | `_wctomb_s` |
| 6342C8 | 33 | 6342C8 | `_write_char` |
| 6342FB | 24 | 6342FB | `_write_multi_char` |
| 63431F | 4A | 63431F | `_write_string` |
| 634369 | 98F | 634369 | `__output_s_l` |
| 634D19 | 1BD | 634D19 | `___crtMessageBoxA` |
| 634ED6 | 46 | 634ED6 | `__set_error_mode` |
| 634F1C | 9 | 634F1C | `__fptrap` |
| 634F25 | 13B | 634F25 | `__crtGetLocaleInfoW_stat` |
| 635060 | 3B | 635060 | `___crtGetLocaleInfoW` |
| 63509B | 13D | 63509B | `__crtGetLocaleInfoA_stat` |
| 6351D8 | 3B | 6351D8 | `___crtGetLocaleInfoA` |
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
