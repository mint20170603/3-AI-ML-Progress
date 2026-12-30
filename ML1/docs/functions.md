# ML1 的函数地址

先在这里把 ML1 的地址换成 1051 的，再到[函数表（1051）](../../docs/address-tables/functions.md)查参数、返回值和说明。这张表按 ML1 的地址排列，共 6,225 个函数；地址和大小都是十六进制。

6,200 个函数的机器码和 1051 相同（里面引用的地址除外），其中 21 个连位置也相同。[25 个的机器码不同](#机器码不同的函数)，“比较”一栏写着“不同”。1051 的另外 [6 个在这里不存在](#不存在的函数)。这里说的 ML1 是第 464 轮的成品，程序文件的 SHA-256 是 `be672ed0dcfcacf413bccc0015ce784edfe8cee4dbf5c90627e82ec8029a871e`。

地址不是某一行的起点时：

- 找它前面最近的一行，确认距离小于那一行的大小，再把同样的距离加到那一行的 1051 地址上。
- 距离不小于大小的，是函数之间的空隙、函数放在别处的片段，或异常处理的代码，这张表没有列。
- 写着“不同”的函数，里面的指令和 1051 不一样，不能这样换算。
- 有 8 个运行库函数里面还有另一个入口，后面的入口另有一行，所以这几行的大小会超过下一行的起点：`_ceil`、`__ftol2_sse`、`__CIpow`、`__CIlog10`、`_floor`、`__CIcos`、`__CIsin`、`__check_overflow_exit`。地址在后面那个入口之后时，两行算出来的结果相同。

## 机器码不同的函数

ML1 拿掉了一般版（ML4）的几项自编内容，这 25 个函数因此和 1051 不同。差别是逐个比较机器码得到的，没有发现会改变结果的差别；这是静态比较的结论，没有逐个运行来证明。

| ML1 地址 | ML1 大小 | 1051 地址 | 1051 大小 | 函数 | 差别 |
|---|---:|---|---:|---|---|
| 415D60 | 2DE | 415D40 | 33D | `Board::Update` | 少一个局部对象，所以没有异常处理的栈帧；其他指令相同 |
| 416840 | AC1 | 416880 | AD6 | `Board::DrawGameObjects` | 四处调用空函数时不传文字 |
| 41ACA0 | 13F | 41ACF0 | 161 | `Board::Draw` | 少一个局部对象，所以没有异常处理的栈帧；三个分支各自调用 DrawGameObjects，不共用一处 |
| 443B70 | 374 | 443BE0 | 379 | `DefinitionLoadImage` | 一处调用空函数时少传一个参数 |
| 448CA0 | 1047 | 448CB0 | 1047 | `GameSelector::GameSelector` | 接收同一个调用结果的两个变量在栈上对调，一处加法的两个操作数对调 |
| 4528C0 | 35C | 4528E0 | 375 | `LawnApp::LoadingThreadProc` | 少一个局部对象，所以栈帧较小、异常状态少一个；两处调用空函数时不传文字；对一个没用到的字符串多写三次 |
| 45F380 | 26C | 45F470 | 26C | `Plant::FindStarFruitTarget` | 两个平方的计算次序相反，和相同 |
| 469310 | 1A1 | 469400 | 1A1 | `PlayerInfo::LoadDetails` | 有一段 esi 和 edi 对调 |
| 469970 | 126 | 469A60 | 151 | `PoolEffect::PoolEffectInitialize` | 少一个局部对象，所以栈帧较小、异常状态少一个，寄存器不同 |
| 46C5C0 | 362 | 46C730 | 362 | `Projectile::ProjectileInitialize` | 两个分支共用的结尾放在另一个分支里 |
| 473470 | 150 | 4735E0 | 16A | `ReanimatorEnsureDefinitionLoaded` | 少一个局部对象，所以栈帧较小、异常状态少一个，寄存器不同 |
| 4735C0 | FA | 473750 | 11F | `ReanimatorLoadDefinitions` | 少一个局部对象，所以栈帧较小、异常状态少一个；两处写入提前 |
| 480290 | 1DC | 4803D0 | 1E5 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Insert` | 调用 _Buynode 时少传一个参数 |
| 4808A0 | 2FE | 4809F0 | 2E0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::erase` | _Min 的代码并在里面，寄存器不同 |
| 480C30 | 96 | 480D10 | 99 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Buynode` | 少一个参数：调用者传的都是 0，这里由函数自己写入 0 |
| 513150 | 231 | 513330 | 23B | `TodResourceManager::TodLoadNextResource` | 两处调用空函数时少传一个参数 |
| 515410 | 66B | 515640 | 697 | `TodParticleLoadADef` | 少一个局部对象，所以栈帧较小、异常状态少一个，寄存器不同 |
| 515A80 | FC | 515CE0 | 144 | `TodParticleLoadDefinitions` | 少一个局部对象，所以没有异常处理的栈帧 |
| 51B5F0 | 106 | 51B830 | 124 | `TrailLoadADef` | 少一个局部对象，所以栈帧较小、异常状态少一个，寄存器不同；对一个不再用到的字符串多写三次 |
| 51B700 | 12D | 51B960 | 149 | `TrailLoadDefinitions` | 少一个局部对象，所以栈帧较小、异常状态少一个，寄存器不同 |
| 54ED30 | 95A | 54F0E0 | 95B | `Sexy::SexyAppBase::ShowMemoryUsage` | 有一段 esi 和 edi 对调，两处写入的次序对调 |
| 561100 | 206 | 561410 | 206 | `Sexy::DDInterface::CreateSurface` | 两处从栈读取的次序对调 |
| 586E40 | 10B | 587150 | 119 | `Sexy::Graphics::DrawImage` | 栈帧没有对齐，寄存器不同 |
| 586F50 | 210 | 587270 | 217 | `Sexy::Graphics::DrawImage` | 栈帧没有对齐，寄存器和次序不同；两处 floor 改经 floorf 调用，转换相同 |
| 60EB27 | 3D | 5C4770 | 98 | `std::wstring::assign` | 链接器用了运行库里的版本，不是由源码编译的那一份 |

## 不存在的函数

1051 里有、ML1 里没有的 6 个。

| 1051 地址 | 1051 大小 | 函数 | 说明 |
|---|---:|---|---|
| 4811F0 | 13 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Min` | 并入唯一的调用者 erase |
| 639C98 | FE | `__except_handler3` | 没有载入；ML4 里也没有用到它 |
| 639D96 | 1B | `__seh_longjmp_unwind@4` | 没有载入；ML4 里也没有用到它 |
| 63B850 | 34 | `_CallDestructExceptionObject` | 没有载入；ML4 里只有 __except_handler3 调用它 |
| 63B890 | B1 | `_ValidateScopeTableHandlers` | 没有载入；ML4 里只有 __ValidateEH3RN 调用它 |
| 63B950 | 3A2 | `__ValidateEH3RN` | 没有载入；ML4 里只有 __except_handler3 调用它 |

## 机器码相同，别的地方不同的函数

下面这些函数的机器码和 1051 相同，不同的是它们用到的表旁边的内容、异常处理的资料，或合并时留下的是哪一份。

| ML1 地址 | 1051 地址 | 函数 | 说明 |
|---|---|---|---|
| 435AD0 | 435B60 | `CreditScreen::Draw` | 本体相同；异常处理的状态表有 6 项，不是 14 项，少的属于从不执行的代码 |
| 514C90 | 44F400 | `LawnApp::GotFocus` | 空函数，和其他空函数合并，留下的名字不同 |
| 5D6B90 | 5D0080 | `ImageLib::CloseJPEG2000` | 代码相同；用到的 loadFuncs 后面的数据不同 |
| 5D6C20 | 5D0110 | `GetJPEG2000Image` | 代码相同；用到的 loadFuncs 后面的数据不同 |
| 5DFA00 | 5E5AA0 | `_png_format_buffer` | 代码相同；所读的 16 个数字的表后面的数据不同 |
| 62BAB5 | 6342C8 | `_write_char` | 运行库的两个目标文件里有相同的函数，链接器留下另一份 |
| 62BAE8 | 6342FB | `_write_multi_char` | 运行库的两个目标文件里有相同的函数，链接器留下另一份 |
| 62BB0C | 62BD35 | `__output_l` | 代码相同；用到的表前面的数据不同 |
| 62D940 | 62DB70 | `_cvtdate` | 代码相同；月份天数表前面的一个值是 6975（和 1051 相同），ML4 是 16，只有月份为 0 时才会读到 |
| 634088 | 63431F | `_write_string` | 运行库的两个目标文件里有相同的函数，链接器留下另一份 |
| 63992B | 639BBB | `__CIlog10_default` | 本体相同；ML4 里后面接着 exsup3.obj，这里没有载入 |

## 全部函数

| ML1 地址 | 大小 | 1051 地址 | 函数 | 比较 |
|---|---:|---|---|---|
| 401000 | F | 401000 | `Sexy::ButtonListener::ButtonPress` |  |
| 401010 | 3 | 42FB50 | `ChallengeScreen::KeyChar` |  |
| 401020 | 3 | 483370 | `ImitaterDialog::MouseUp` |  |
| 401030 | 862 | 401010 | `AlmanacDialog::AlmanacDialog` |  |
| 4018A0 | 1E | 401880 | `` AlmanacDialog::`scalar deleting destructor' `` |  |
| 4018C0 | C1 | 4018A0 | `AlmanacDialog::~AlmanacDialog` |  |
| 401990 | 9E | 401970 | `AlmanacDialog::ClearPlantsAndZombies` |  |
| 401A30 | 18 | 401A10 | `AlmanacDialog::RemovedFromManager` |  |
| 401A50 | F0 | 401A30 | `AlmanacDialog::SetupPlant` |  |
| 401B40 | 4A | 401B20 | `Plant::Plant` |  |
| 401B90 | 6A | 401B70 | `AlmanacDialog::SetupZombie` |  |
| 401C00 | 145 | 401BE0 | `AlmanacDialog::SetPage` |  |
| 401D50 | 140 | 401D30 | `AlmanacDialog::Update` |  |
| 401E90 | 1E4 | 401E70 | `AlmanacDialog::DrawIndex` |  |
| 402080 | B93 | 402060 | `AlmanacDialog::DrawPlants` |  |
| 402C20 | C0F | 402C00 | `AlmanacDialog::DrawZombies` |  |
| 403830 | 126 | 403810 | `AlmanacDialog::Draw` |  |
| 403960 | CF | 403940 | `AlmanacDialog::SeedHitTest` |  |
| 403A30 | 116 | 403A10 | `AlmanacDialog::ZombieIsShown` |  |
| 403B50 | 77 | 403B30 | `AlmanacDialog::ZombieHasDescription` |  |
| 403BD0 | A1 | 403BB0 | `AlmanacDialog::ZombieHitTest` |  |
| 403C80 | 9E | 403C60 | `AlmanacDialog::MouseUp` |  |
| 403D20 | 11F | 403D00 | `AlmanacDialog::MouseDown` |  |
| 403E40 | DA | 403E20 | `std::string::assign` |  |
| 403F20 | 83 | 403F00 | `std::string::erase` |  |
| 403FB0 | 21 | 403F90 | `std::_Traits_helper::move_s<std::char_traits<char>>` |  |
| 403FE0 | BC | 403FC0 | `std::string::_Grow` |  |
| 4040A0 | 73 | 404080 | `std::string::_Copy` |  |
| 4041E0 | 53 | 4041C0 | `std::_Allocate<char>` |  |
| 404240 | 24 | 404220 | `` std::bad_alloc::`scalar deleting destructor' `` |  |
| 404270 | B | 404250 | `std::bad_alloc::~bad_alloc` |  |
| 404280 | 19 | 404260 | `std::bad_alloc::bad_alloc` |  |
| 4042A0 | 4A | 404280 | `std::string::_Tidy` |  |
| 4042F0 | E | 4042D0 | `std::string::c_str` |  |
| 404300 | 1F | 4042E0 | `std::string::_Eos` |  |
| 404320 | 27 | 404300 | `std::string::assign` |  |
| 404350 | C1 | 404330 | `std::string::assign` |  |
| 404420 | 12 | 404400 | `std::string::string` |  |
| 404440 | 26 | 404420 | `std::string::~string` |  |
| 404470 | 3B | 404450 | `std::string::string` |  |
| 4044B0 | 16D | 404490 | `Attachment::Update` |  |
| 404630 | 15E | 404610 | `Attachment::SetPosition` |  |
| 4047A0 | 108 | 404780 | `Attachment::OverrideColor` |  |
| 4048B0 | 1A8 | 404890 | `Attachment::PropogateColor` |  |
| 404A60 | D7 | 404A40 | `Attachment::OverrideScale` |  |
| 404B40 | 52 | 404B20 | `Attachment::CrossFade` |  |
| 404BA0 | 17D | 404B80 | `Attachment::SetMatrix` |  |
| 404D30 | 157 | 404D10 | `Attachment::Draw` |  |
| 404EA0 | 123 | 404E80 | `Attachment::Detach` |  |
| 404FE0 | 145 | 404FC0 | `Attachment::AttachmentDie` |  |
| 405140 | 86 | 405120 | `AttachmentHolder::~AttachmentHolder` |  |
| 4051D0 | 49 | 4051B0 | `AttachmentUpdateAndSetMatrix` |  |
| 405220 | 63 | 405200 | `AttachmentUpdateAndMove` |  |
| 405290 | 82 | 405270 | `AttachmentReanimTypeDie` |  |
| 405320 | 99 | 405300 | `AttachmentDetachCrossFadeParticleType` |  |
| 4053C0 | 38 | 4053A0 | `AttachmentDraw` |  |
| 405400 | 44 | 4053E0 | `AttachmentDie` |  |
| 405450 | 44 | 405430 | `AttachmentDetach` |  |
| 4054A0 | 78 | 405480 | `FindReanimAttachment` |  |
| 405520 | 38 | 405500 | `FindFirstAttachment` |  |
| 405560 | 81 | 405540 | `CreateEffectAttachment` |  |
| 4055F0 | 28 | 4055D0 | `AttachReanim` |  |
| 405620 | 2C | 405600 | `AttachParticle` |  |
| 405650 | 2E | 405630 | `DataArray<Attachment>::~DataArray<Attachment>` |  |
| 405680 | 94 | 405660 | `DataArray<Attachment>::DataArrayAlloc` |  |
| 405720 | 78 | 405700 | `DataArray<Attachment>::DataArrayFreeAll` |  |
| 4057A0 | C9D | 405780 | `AwardScreen::AwardScreen` |  |
| 406440 | 1E | 406420 | `` AwardScreen::`scalar deleting destructor' `` |  |
| 406460 | 76 | 406440 | `AwardScreen::~AwardScreen` |  |
| 4064E0 | 5 | 4064C0 | `AwardScreen::Resize` |  |
| 4064F0 | 1C1 | 4064D0 | `AwardScreen::DrawBottom` |  |
| 4066C0 | 222 | 4066A0 | `AwardScreen::DrawAwardSeed` |  |
| 4068F0 | DC5 | 4068D0 | `AwardScreen::Draw` |  |
| 4076C0 | 9C | 4076A0 | `AwardScreen::Update` |  |
| 407760 | 5 | 407740 | `AwardScreen::AddedToManager` |  |
| 407770 | 5 | 407750 | `AwardScreen::RemovedFromManager` |  |
| 407780 | 1C | 407760 | `AwardScreen::KeyChar` |  |
| 4077A0 | 26A | 407780 | `AwardScreen::StartButtonPressed` |  |
| 407A10 | 71 | 4079F0 | `AwardScreen::MouseDown` |  |
| 407A90 | 62 | 407A70 | `AwardScreen::MouseUp` |  |
| 407B00 | 27 | 407AE0 | `FloatRoundToInt` |  |
| 407B30 | 36 | 407B10 | `Distance2D` |  |
| 407B70 | B1E | 407B50 | `Board::Board` |  |
| 408690 | 1E | 408670 | `` Board::`scalar deleting destructor' `` |  |
| 4086B0 | 36D | 408690 | `Board::~Board` |  |
| 408A20 | 62 | 408A00 | `ToolTipWidget::~ToolTipWidget` |  |
| 408A90 | 81 | 408A70 | `Board::DisposeBoard` |  |
| 408B20 | 58 | 408B00 | `Board::AreEnemyZombiesOnScreen` |  |
| 408B80 | 82 | 408B60 | `Board::CountZombiesOnScreen` |  |
| 408C10 | 3D | 408BF0 | `Board::CountUntriggerLawnMowers` |  |
| 408C50 | 16C | 408C30 | `Board::TryToSaveGame` |  |
| 408DC0 | 33 | 408DA0 | `Board::NeedSaveGame` |  |
| 408E00 | 54 | 408DE0 | `Board::LoadGame` |  |
| 408E60 | 47 | 408E40 | `Board::GetGridItemAt` |  |
| 408EB0 | 3C | 408E90 | `Board::GetRake` |  |
| 408EF0 | 67 | 408ED0 | `Board::CanAddGraveStoneAt` |  |
| 408F60 | 34 | 408F40 | `Board::AddALadder` |  |
| 408FA0 | 34 | 408F80 | `Board::AddACrater` |  |
| 408FE0 | 8A | 408FC0 | `Board::AddGraveStones` |  |
| 409070 | 30 | 409050 | `Board::GetNumWavesPerFlag` |  |
| 4090A0 | 6A | 409080 | `Board::IsFlagWave` |  |
| 409110 | 74 | 4090F0 | `ZombiePickerInitForWave` |  |
| 409190 | CE | 409170 | `ZombiePickerInit` |  |
| 409260 | 4C | 409240 | `Board::PutZombieInWave` |  |
| 4092B0 | 48 | 409290 | `Board::PutInMissingZombies` |  |
| 409300 | E30 | 4092E0 | `Board::PickZombieWaves` |  |
| 40A130 | 4E | 40A110 | `Board::GetLevelRandSeed` |  |
| 40A180 | 3E6 | 40A160 | `Board::LoadBackgroundImages` |  |
| 40A570 | 548 | 40A550 | `Board::PickBackground` |  |
| 40AB30 | 98 | 40AB10 | `Board::InitZombieWavesForLevel` |  |
| 40ABD0 | F7 | 40ABB0 | `Board::InitZombieWaves` |  |
| 40ACD0 | A1 | 40ACB0 | `Board::FreezeEffectsForCutscene` |  |
| 40AD80 | 10F | 40AD60 | `Board::InitSurvivalStage` |  |
| 40AE90 | 85 | 40AE70 | `Board::GetShovelButtonRect` |  |
| 40AF20 | 8F | 40AF00 | `Board::GetZenButtonRect` |  |
| 40AFB0 | A2C | 40AF90 | `Board::InitLevel` |  |
| 40B9E0 | 2AA | 40B9C0 | `Board::PlaceRake` |  |
| 40BC90 | BE | 40BC70 | `Board::InitLawnMowers` |  |
| 40BD50 | C8 | 40BD30 | `Board::ChooseSeedsOnCurrentLevel` |  |
| 40BE20 | 10F | 40BE00 | `Board::StartLevel` |  |
| 40BF30 | 48 | 40BF10 | `Board::GetBottomLawnMower` |  |
| 40BF80 | 351 | 40BF60 | `Board::UpdateLevelEndSequence` |  |
| 40C2E0 | 11A | 40C2C0 | `Board::CompleteEndLevelSequenceForSaving` |  |
| 40C400 | 624 | 40C3E0 | `Board::FadeOutLevel` |  |
| 40CA30 | 38 | 40CA10 | `Board::DisplayAdviceAgain` |  |
| 40CA70 | 51 | 40CA50 | `Board::ClearAdviceImmediately` |  |
| 40CAD0 | 57 | 40CAB0 | `Board::ClearAdvice` |  |
| 40CB30 | 1CD | 40CB10 | `Board::AddCoin` |  |
| 40CD00 | 28 | 40CCE0 | `Board::IsPlantInCursor` |  |
| 40CD30 | 64 | 40CD10 | `Board::GetSeedTypeInCursor` |  |
| 40CDA0 | 76 | 40CD80 | `Board::RefreshSeedPacketFromCursor` |  |
| 40CE20 | 1A | 40CE00 | `Board::IsPoolSquare` |  |
| 40CE40 | 35 | 40CE20 | `Board::NewPlant` |  |
| 40CE80 | 2B6 | 40CE60 | `Board::DoPlantingEffects` |  |
| 40D140 | 80 | 40D120 | `Board::AddPlant` |  |
| 40D1C0 | 7C | 40D1A0 | `Board::GetPumpkinAt` |  |
| 40D240 | 7C | 40D220 | `Board::GetFlowerPotAt` |  |
| 40D2C0 | FF | 40D2A0 | `Board::GetPlantsOnLawn` |  |
| 40D3C0 | 42 | 40D3A0 | `Board::CountSunFlowers` |  |
| 40D410 | 35 | 40D3F0 | `Board::CountPlantByType` |  |
| 40D450 | BD | 40D430 | `Board::CountEmptyPotsOrLilies` |  |
| 40D510 | 60 | 40D4F0 | `Board::IsValidCobCannonSpotHelper` |  |
| 40D570 | 6C | 40D550 | `Board::IsValidCobCannonSpot` |  |
| 40D5E0 | 56 | 40D5C0 | `Board::HasValidCobCannonSpot` |  |
| 40D640 | 36 | 40D620 | `Board::AddProjectile` |  |
| 40D680 | 82 | 40D660 | `Board::CanZombieSpawnOnLevel` |  |
| 40D710 | 7B | 40D6F0 | `Board::GetIntroducedZombieType` |  |
| 40D790 | 12A | 40D770 | `Board::PickGraveRisingZombieType` |  |
| 40D8C0 | 278 | 40D8A0 | `Board::PickZombieType` |  |
| 40DB40 | 127 | 40DB20 | `Board::RowCanHaveZombieType` |  |
| 40DC70 | 13D | 40DC50 | `Board::PickRowForNewZombie` |  |
| 40DDB0 | 26 | 40DD90 | `Board::CanAddBobSled` |  |
| 40DDE0 | D3 | 40DDC0 | `Board::AddZombieInRow` |  |
| 40DEC0 | 56 | 40DEA0 | `Board::RemoveAllZombies` |  |
| 40DF20 | 6F | 40DF00 | `Board::RemoveZombiesForRepick` |  |
| 40DF90 | 41 | 40DF70 | `Board::RemoveCutsceneZombies` |  |
| 40DFE0 | 54 | 40DFC0 | `Board::IsIceAt` |  |
| 40E040 | 500 | 40E020 | `Board::CanPlantAt` |  |
| 40E540 | 238 | 40E520 | `Board::UpdateCursor` |  |
| 40E780 | FE | 40E780 | `Board::ZombieHitTest` |  |
| 40E880 | BA | 40E880 | `Board::IsPlantInGoldWateringCanRange` |  |
| 40E940 | 167 | 40E940 | `Board::HighlightPlantsForMouse` |  |
| 40EAB0 | 447 | 40EAB0 | `Board::UpdateMousePosition` |  |
| 40EF00 | D68 | 40EF00 | `Board::UpdateToolTip` |  |
| 40FC70 | BD | 40FC70 | `Board::MouseDownCobcannonFire` |  |
| 40FD30 | 123D | 40FD30 | `Board::MouseDownWithPlant` |  |
| 410F70 | 21 | 410F70 | `Board::ToolHitTest` |  |
| 410FA0 | 74 | 410FA0 | `Board::TutorialArrowShow` |  |
| 411020 | 3B | 411020 | `Board::TutorialArrowRemove` |  |
| 411060 | 217 | 411060 | `Board::MouseDownWithTool` |  |
| 411280 | 1E2 | 411280 | `Board::SpecialPlantHitTest` |  |
| 411470 | 2B9 | 411470 | `Board::MouseHitTestPlant` |  |
| 411730 | 4DC | 411730 | `Board::MouseHitTest` |  |
| 411C10 | 301 | 411C10 | `Board::PickUpTool` |  |
| 411F20 | 40E | 411F20 | `Board::MouseDown` |  |
| 412330 | 157 | 412330 | `Board::ClearCursor` |  |
| 412490 | AE | 412490 | `Board::CanInteractWithBoardButtons` |  |
| 412540 | 25F | 412540 | `Board::MouseUp` |  |
| 4127A0 | 18 | 40E760 | `Board::MouseMove` |  |
| 4127C0 | AF | 4127A0 | `Board::Pause` |  |
| 412870 | 36 | 412850 | `Board::GetGraveStoneCount` |  |
| 4128B0 | 5D | 412890 | `Board::PickSpecialGraveStone` |  |
| 412910 | 19E | 4128F0 | `Board::SpawnZombiesFromPool` |  |
| 412AB0 | CA | 412A90 | `Board::SetupBungeeDrop` |  |
| 412B80 | CD | 412B60 | `Board::BungeeDropZombie` |  |
| 412C50 | AE | 412C30 | `Board::SpawnZombiesFromSky` |  |
| 412D00 | 150 | 412CE0 | `Board::SpawnZombiesFromGraves` |  |
| 412E50 | AA | 412E30 | `Board::TotalZombiesHealthInWave` |  |
| 412F00 | 1EA | 412EE0 | `Board::SpawnZombieWave` |  |
| 4130F0 | 141 | 4130D0 | `Board::UpdateGameObjects` |  |
| 413240 | 3C | 413220 | `Board::StopAllZombieSounds` |  |
| 413280 | B8 | 413260 | `Board::GetSurvivalFlagsCompleted` |  |
| 413340 | 61 | 413320 | `Board::SurvivalSaveScore` |  |
| 4133B0 | 66 | 413390 | `Board::PuzzleSaveStreak` |  |
| 413420 | 4CC | 413400 | `Board::ZombiesWon` |  |
| 4138F0 | 48 | 4138D0 | `Board::IsFinalScaryPotterStage` |  |
| 413940 | B5 | 413920 | `Board::IsFinalSurvivalStage` |  |
| 413A00 | 2A | 4139E0 | `Board::IsSurvivalStageWithRepick` |  |
| 413A30 | 21 | 413A10 | `Board::IsLastStandStageWithRepick` |  |
| 413A60 | 21 | 413A40 | `Board::HasLevelAwardDropped` |  |
| 413A90 | 184 | 413A70 | `Board::UpdateSunSpawning` |  |
| 413C20 | F6 | 413C00 | `Board::NextWaveComing` |  |
| 413D20 | 3FE | 413D00 | `Board::UpdateZombieSpawning` |  |
| 414120 | 170 | 414100 | `Board::UpdateIce` |  |
| 414290 | 266 | 414270 | `Board::UpdateProgressMeter` |  |
| 414500 | 7C5 | 4144E0 | `Board::UpdateTutorial` |  |
| 414CD0 | C66 | 414CB0 | `Board::SetTutorialState` |  |
| 415940 | 41C | 415920 | `Board::UpdateGame` |  |
| 415D60 | 2DE | 415D40 | `Board::Update` | 不同 |
| 416040 | 8D | 416080 | `Board::UpdateLayers` |  |
| 4160D0 | 2B | 416110 | `Board::RowCanHaveZombies` |  |
| 416100 | 142 | 416140 | `Board::DrawIce` |  |
| 416250 | 3D4 | 416290 | `Board::DrawBackdrop` |  |
| 416650 | 2A | 416690 | `RenderItemSortFunc` |  |
| 416680 | 1B8 | 4166C0 | `Board::AddBossRenderItem` |  |
| 416840 | AC1 | 416880 | `Board::DrawGameObjects` | 不同 |
| 417370 | 8B | 4173C0 | `Board::HasProgressMeter` |  |
| 417400 | B0 | 417450 | `Board::ProgressMeterHasFlags` |  |
| 4174B0 | 771 | 417500 | `Board::DrawProgressMeter` |  |
| 417C30 | 70 | 417C80 | `Board::DrawHouseDoorBottom` |  |
| 417CA0 | A5 | 417CF0 | `Board::DrawHouseDoorTop` |  |
| 417D50 | 523 | 417DA0 | `Board::DrawLevel` |  |
| 418280 | 22D | 4182D0 | `Board::DrawZenWheelBarrowButton` |  |
| 4184B0 | 666 | 418500 | `Board::DrawZenButtons` |  |
| 418B20 | F5 | 418B70 | `Board::DrawShovel` |  |
| 418C20 | E57 | 418C70 | `Board::DrawDebugText` |  |
| 419A90 | 3C2 | 419AE0 | `Board::DrawDebugObjectRects` |  |
| 419E60 | AE | 419EB0 | `Board::DrawFadeOut` |  |
| 419F10 | 13C | 419F60 | `Board::DrawTopRightUI` |  |
| 41A050 | 1FB | 41A0A0 | `Board::DrawUIBottom` |  |
| 41A250 | 18C | 41A2A0 | `Board::DrawUICoinBank` |  |
| 41A3E0 | 19D | 41A430 | `Board::ClearFogAroundPlant` |  |
| 41A580 | 15D | 41A5D0 | `Board::UpdateFog` |  |
| 41A6E0 | 2D0 | 41A730 | `Board::DrawFog` |  |
| 41A9B0 | 3E | 41AA00 | `Board::IsScaryPotterDaveTalking` |  |
| 41A9F0 | 2A2 | 41AA40 | `Board::DrawUITop` |  |
| 41ACA0 | 13F | 41ACF0 | `Board::Draw` | 不同 |
| 41ADE0 | 9F | 41AE60 | `Board::SetMustacheMode` |  |
| 41AE80 | 5E | 41AF00 | `Board::SetFutureMode` |  |
| 41AEE0 | 6E | 41AF60 | `Board::SetPinataMode` |  |
| 41AF50 | F5 | 41AFD0 | `Board::SetDanceMode` |  |
| 41B050 | F5 | 41B0D0 | `Board::SetSuperMowerMode` |  |
| 41B150 | 64D | 41B1D0 | `Board::DoTypingCheck` |  |
| 41B7A0 | 129 | 41B820 | `Board::KeyDown` |  |
| 41B8D0 | C | 41B950 | `Board::KeyChar` |  |
| 41B8E0 | 1F | 41B960 | `Board::AddSunMoney` |  |
| 41B900 | 6F | 41B980 | `Board::CountSunBeingCollected` |  |
| 41B970 | 6F | 41B9F0 | `Board::CountCoinsBeingCollected` |  |
| 41B9E0 | 45 | 41BA60 | `Board::TakeSunMoney` |  |
| 41BA30 | 15 | 41BAB0 | `Board::CanTakeSunMoney` |  |
| 41BA50 | 37E | 41BAD0 | `Board::ProcessDeleteQueue` |  |
| 41BDD0 | 82 | 41BE50 | `Board::HasConveyorBeltSeedBank` |  |
| 41BE60 | 124 | 41BEE0 | `Board::GetNumSeedsInBank` |  |
| 41BF90 | 25 | 41C010 | `Board::StageIsNight` |  |
| 41BFC0 | 70 | 41C040 | `Board::StageHasGraveStones` |  |
| 41C030 | 16 | 41C0B0 | `Board::StageHasRoof` |  |
| 41C050 | 16 | 41C0D0 | `Board::StageHasPool` |  |
| 41C070 | 72 | 41C0F0 | `Board::StageHasZombieWalkInFromRight` |  |
| 41C0F0 | 41 | 41C170 | `Board::StageHasFog` |  |
| 41C140 | 46 | 41C1C0 | `Board::LeftFogColumn` |  |
| 41C190 | 79 | 41C210 | `Board::GetSeedPacketPositionX` |  |
| 41C210 | 35 | 41C290 | `Board::GetSeedBankExtraWidth` |  |
| 41C250 | 45 | 41C2D0 | `Board::PlantingPixelToGridX` |  |
| 41C2A0 | 191 | 41C320 | `Board::PlantingPixelToGridY` |  |
| 41C440 | 66 | 41C4C0 | `Board::PixelToGridX` |  |
| 41C4B0 | 1F | 41C530 | `Board::PixelToGridXKeepOnBoard` |  |
| 41C4D0 | F8 | 41C550 | `Board::PixelToGridY` |  |
| 41C5D0 | 2C | 41C650 | `Board::PixelToGridYKeepOnBoard` |  |
| 41C600 | 3F | 41C680 | `Board::GridToPixelX` |  |
| 41C640 | 79 | 41C6C0 | `Board::GetPosYBasedOnRow` |  |
| 41C6C0 | AF | 41C740 | `Board::GridToPixelY` |  |
| 41C770 | 2F | 41C7F0 | `Board::ZombieTryToGet` |  |
| 41C7A0 | 2F | 41C820 | `GetRectOverlap` |  |
| 41C7D0 | 93 | 41C850 | `GetCircleRectOverlap` |  |
| 41C870 | 5A | 41C8F0 | `Board::IterateZombies` |  |
| 41C8D0 | 5A | 41C950 | `Board::IteratePlants` |  |
| 41C930 | 57 | 41C9B0 | `Board::IterateProjectiles` |  |
| 41C990 | 57 | 41CA10 | `Board::IterateCoins` |  |
| 41C9F0 | 54 | 41CA70 | `Board::IterateLawnMowers` |  |
| 41CA50 | 57 | 41CAD0 | `Board::IterateGridItems` |  |
| 41CAB0 | 52 | 41CB30 | `Board::IterateParticles` |  |
| 41CB10 | 5A | 41CB90 | `Board::IterateReanimations` |  |
| 41CB70 | 65 | 41CBF0 | `Board::KillAllPlantsInRadius` |  |
| 41CBE0 | 105 | 41CC60 | `Board::SeedNotRecommendedForLevel` |  |
| 41CCF0 | 35 | 41CD70 | `Board::CountCoinByType` |  |
| 41CD30 | 509 | 41CDB0 | `Board::DropLootPiece` |  |
| 41D240 | 53 | 41D2C0 | `Board::CanDropLoot` |  |
| 41D2A0 | 69 | 41D320 | `Board::BungeeIsTargetingCell` |  |
| 41D310 | 3C | 41D390 | `Board::GetBossZombie` |  |
| 41D350 | 79 | 41D3D0 | `Board::FindUmbrellaPlant` |  |
| 41D3D0 | 1D3 | 41D450 | `Board::DoFwoosh` |  |
| 41D5B0 | 100 | 41D630 | `Board::UpdateFwoosh` |  |
| 41D6B0 | 91 | 41D730 | `Board::UpdateGridItems` |  |
| 41D750 | C5 | 41D7D0 | `Board::PlantingRequirementsMet` |  |
| 41D820 | 16C | 41D8A0 | `Board::KillAllZombiesInRadius` |  |
| 41D990 | 35 | 41DA10 | `Board::GetNumWavesPerSurvivalStage` |  |
| 41D9D0 | 40 | 41DA50 | `Board::RemoveParticleByType` |  |
| 41DA10 | 49 | 41DA90 | `Board::PlantUsesAcceleratedPricing` |  |
| 41DA60 | 58 | 41DAE0 | `Board::GetCurrentPlantCost` |  |
| 41DAC0 | FD | 41DB40 | `Board::CanUseGameObject` |  |
| 41DBC0 | 2A | 41DC40 | `Sexy::TRect<int>::Contains` |  |
| 41DBF0 | FB | 41DC70 | `std::string::append` |  |
| 41DCF0 | 2E | 41DD70 | `DataArray<Zombie>::~DataArray<Zombie>` |  |
| 41DD20 | 74 | 41DDA0 | `DataArray<Zombie>::DataArrayAlloc` |  |
| 41DDA0 | 28 | 41DE20 | `DataArray<Zombie>::DataArrayTryToGet` |  |
| 41DDD0 | 2C | 41DE50 | `DataArray<Plant>::~DataArray<Plant>` |  |
| 41DE00 | 76 | 41DE80 | `DataArray<Plant>::DataArrayAlloc` |  |
| 41DE80 | 28 | 41DF00 | `DataArray<Plant>::DataArrayTryToGet` |  |
| 41DEB0 | 2E | 41DF30 | `DataArray<Projectile>::~DataArray<Projectile>` |  |
| 41DEE0 | A2 | 41DF60 | `DataArray<Projectile>::DataArrayAlloc` |  |
| 41DF90 | 2E | 41E010 | `DataArray<Coin>::~DataArray<Coin>` |  |
| 41DFC0 | A2 | 41E040 | `DataArray<Coin>::DataArrayAlloc` |  |
| 41E070 | 2C | 41E0F0 | `DataArray<LawnMower>::~DataArray<LawnMower>` |  |
| 41E0A0 | 61 | 41E120 | `DataArray<LawnMower>::DataArrayAlloc` |  |
| 41E110 | 2C | 41E190 | `DataArray<GridItem>::~DataArray<GridItem>` |  |
| 41E140 | 74 | 41E1C0 | `DataArray<GridItem>::DataArrayAlloc` |  |
| 41E1C0 | 42 | 41E240 | `DataArray<Reanimation>::IterateNext` |  |
| 41E210 | A5 | 41E290 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |  |
| 41E2C0 | 93 | 41E340 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |  |
| 41E360 | ED | 41E3E0 | `std::string::append` |  |
| 41E450 | B7 | 41E4D0 | `DataArray<Zombie>::DataArrayFreeAll` |  |
| 41E510 | 70 | 41E590 | `DataArray<Plant>::DataArrayFreeAll` |  |
| 41E580 | AB | 41E600 | `DataArray<Projectile>::DataArrayFreeAll` |  |
| 41E630 | AB | 41E6B0 | `DataArray<Coin>::DataArrayFreeAll` |  |
| 41E6E0 | 65 | 41E760 | `DataArray<LawnMower>::DataArrayFreeAll` |  |
| 41E750 | 70 | 41E7D0 | `DataArray<GridItem>::DataArrayFreeAll` |  |
| 41E7C0 | 140 | 41E840 | `std::_Sort<RenderItem*, int, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41E900 | 2B6 | 41E980 | `std::_Unguarded_partition<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41EBC0 | 8E | 41EC40 | `std::_Insertion_sort<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41EC50 | AF | 41ECD0 | `std::_Median<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41ED00 | 65 | 41ED80 | `std::_Make_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41ED70 | 8C | 41EDF0 | `std::_Sort_heap<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41EE00 | 8E | 41EE80 | `std::_Med3<RenderItem*, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41EE90 | A9 | 41EF10 | `std::_Adjust_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41EF40 | 81 | 41EFC0 | `std::_Push_heap<RenderItem*, int, RenderItem, bool (__cdecl*)(RenderItem&,RenderItem&)>` |  |
| 41EFD0 | 109 | 41F050 | `std::_Rotate<RenderItem*, int, RenderItem>` |  |
| 41F0E0 | 25 | 41F160 | `std::string::string` |  |
| 41F110 | 1D | 41F190 | `sin` |  |
| 41F130 | 165 | 41F1B0 | `Challenge::Challenge` |  |
| 41F2A0 | 5C | 41F320 | `Challenge::LoadBeghouledBoardState` |  |
| 41F300 | 35C | 41F380 | `Challenge::InitLevel` |  |
| 41F660 | A65 | 41F6E0 | `Challenge::StartLevel` |  |
| 4200D0 | 36 | 420150 | `Challenge::BeghouledTwistValidMove` |  |
| 420110 | 8A | 420190 | `Challenge::BeghouledTwistMoveCausesMatch` |  |
| 4201A0 | 5E | 420220 | `Challenge::BeghouledTwistSquareFromMouse` |  |
| 420200 | 3E1 | 420280 | `Challenge::BeghouledTwistMouseDown` |  |
| 4205F0 | 6A | 420670 | `Challenge::BeghouledStartFalling` |  |
| 420660 | 75 | 4206E0 | `Challenge::BeghouledIsValidMove` |  |
| 4206E0 | 2EA | 420760 | `Challenge::BeghouledDragUpdate` |  |
| 4209D0 | 107 | 420A50 | `Challenge::BeghouledRemoveHorizontalMatch` |  |
| 420AE0 | F8 | 420B60 | `Challenge::BeghouledRemoveVerticalMatch` |  |
| 420BE0 | EF | 420C60 | `Challenge::BeghouledFallIntoSquare` |  |
| 420CD0 | 52 | 420D50 | `Challenge::BeghouledMakePlantsFall` |  |
| 420D30 | 5D | 420DB0 | `Challenge::BeghouledUpdateCraters` |  |
| 420D90 | DC | 420E10 | `Challenge::BeghouledClearCrater` |  |
| 420E70 | 53C | 420EF0 | `Challenge::BeghouledScore` |  |
| 4213B0 | 83 | 421430 | `Challenge::BeghouledRemoveMatches` |  |
| 421440 | 60 | 4214C0 | `Challenge::BeghouledHorizontalMatchLength` |  |
| 4214A0 | 6B | 421520 | `Challenge::BeghouledVerticalMatchLength` |  |
| 421510 | 4A | 421590 | `Challenge::BeghouledBoardHasMatch` |  |
| 421560 | DD | 4215E0 | `Challenge::BeghouledPickSeed` |  |
| 421660 | 64 | 4216E0 | `Challenge::BeghouledFillHoles` |  |
| 4216D0 | BA | 421750 | `Challenge::BeghouledCreatePlants` |  |
| 421790 | 75 | 421810 | `Challenge::BeghouledPopulateBoard` |  |
| 421810 | 81 | 421890 | `Challenge::BeghouledCheckForPossibleMoves` |  |
| 4218A0 | 8D | 421920 | `Challenge::MouseMove` |  |
| 421930 | 159 | 4219B0 | `Challenge::UpdateToolTip` |  |
| 421A90 | 2F2 | 421B10 | `Challenge::MouseDownWhackAZombie` |  |
| 421D90 | F8 | 421E10 | `Challenge::AdvanceCrazyDaveDialog` |  |
| 421E90 | 29F | 421F10 | `Challenge::MouseDown` |  |
| 422130 | 29 | 4221B0 | `Challenge::ShotMachineGetHandleRect` |  |
| 422160 | AA | 4221E0 | `Challenge::MouseUp` |  |
| 422210 | 5F | 422290 | `Challenge::ClearCursor` |  |
| 422270 | 186 | 4222F0 | `Challenge::UpdateBeghouledPlant` |  |
| 422400 | 8F | 422480 | `Challenge::BeghouledFlashPlant` |  |
| 422490 | 258 | 422510 | `Challenge::BeghouledTwistFlashMatch` |  |
| 4226F0 | 169 | 422770 | `Challenge::BeghouledFlashFromBoardState` |  |
| 422860 | 4D | 4228E0 | `Challenge::BeghouledCancelMatchFlashing` |  |
| 4228B0 | BE | 422930 | `Challenge::BeghouledFlashAMatch` |  |
| 422970 | 2DA | 4229F0 | `Challenge::UpdateBeghouled` |  |
| 422C50 | 7C1 | 422CD0 | `Challenge::UpdateConveyorBelt` |  |
| 423420 | 1C7 | 4234A0 | `Challenge::UpdateRainingSeeds` |  |
| 4235F0 | 188 | 423670 | `Challenge::UpdateStormyNight` |  |
| 423780 | CB1 | 423800 | `Challenge::UpdateSlotMachine` |  |
| 424440 | C5 | 4244C0 | `Challenge::BeghouledCheckStuckState` |  |
| 424510 | 11F | 424590 | `Challenge::ZombieAtePlant` |  |
| 424630 | 33D | 4246B0 | `Challenge::Update` |  |
| 424970 | 47 | 4249F0 | `Challenge::GetArtChallengeSeed` |  |
| 4249C0 | 245 | 424A40 | `Challenge::SpawnLevelAward` |  |
| 424C10 | 14C | 424C90 | `Challenge::CheckForCompleteArtChallenge` |  |
| 424D60 | 1C9 | 424DE0 | `Challenge::DrawArtChallenge` |  |
| 424F30 | 22E | 424FB0 | `Challenge::DrawBeghouled` |  |
| 425160 | 117 | 4251E0 | `Challenge::DrawSlotMachine` |  |
| 425280 | 15A | 425300 | `Challenge::DrawBackdrop` |  |
| 4253E0 | EC | 425460 | `Challenge::PlantAdded` |  |
| 4254D0 | 13A | 425550 | `Challenge::CanPlantAt` |  |
| 425610 | 1B0 | 425690 | `Challenge::InitZombieWavesSurvival` |  |
| 4257C0 | 553 | 425840 | `Challenge::InitZombieWaves` |  |
| 425D20 | 250 | 425DA0 | `Challenge::WhackAZombiePlaceGraves` |  |
| 425F70 | 58F | 425FF0 | `Challenge::WhackAZombieSpawning` |  |
| 426500 | 9A | 426580 | `Challenge::UpdateZombieSpawning` |  |
| 4265A0 | 96 | 426620 | `Challenge::GraveDangerSpawnGraveAt` |  |
| 426640 | 184 | 4266C0 | `Challenge::GraveDangerSpawnRandomGrave` |  |
| 4267D0 | 1C9 | 426850 | `Challenge::SpawnZombieWave` |  |
| 4269A0 | F5 | 426A20 | `Challenge::DrawStormFlash` |  |
| 426AA0 | 67 | 426B20 | `Challenge::DrawWeather` |  |
| 426B10 | 2FF | 426B90 | `Challenge::DrawRain` |  |
| 426E10 | D0 | 426E90 | `Challenge::DrawStormNight` |  |
| 426EE0 | 57 | 426F60 | `Challenge::PlayBossEnter` |  |
| 426F40 | DE | 426FC0 | `Challenge::PortalStart` |  |
| 427020 | 311 | 4270A0 | `Challenge::UpdatePortal` |  |
| 427340 | 45 | 4273C0 | `Challenge::GetOtherPortal` |  |
| 427390 | 58 | 427410 | `Challenge::GetPortalAt` |  |
| 4273F0 | 16D | 427470 | `Challenge::MoveAPortal` |  |
| 427560 | 213 | 4275E0 | `Challenge::UpdatePortalCombat` |  |
| 427780 | 6A | 427800 | `Challenge::PortalCombatRowSpawnWeight` |  |
| 4277F0 | 6A | 427870 | `Challenge::GetPortalToLeft` |  |
| 427860 | 8C | 4278E0 | `Challenge::GetPortalDistanceToMower` |  |
| 4278F0 | 6A | 427970 | `Challenge::GetPortalToRight` |  |
| 427960 | 7A | 4279E0 | `Challenge::CanTargetZombieWithPortals` |  |
| 4279E0 | 204 | 427A60 | `Challenge::BeghouledPacketClicked` |  |
| 427BF0 | 8A | 427C70 | `Challenge::BeghouledShuffle` |  |
| 427C80 | 26 | 427D00 | `Challenge::BeghouledCanClearCrater` |  |
| 427CB0 | 91 | 427D30 | `Challenge::ZombiquariumSpawnSnorkle` |  |
| 427D50 | 18B | 427DD0 | `Challenge::ZombiquariumPacketClicked` |  |
| 427EE0 | A1 | 427F60 | `Challenge::ZombiquariumDropBrain` |  |
| 427F90 | 8A | 428010 | `Challenge::ZombiquariumMouseDown` |  |
| 428020 | 46E | 4280A0 | `Challenge::ZombiquariumUpdate` |  |
| 428490 | 2B | 428510 | `Challenge::ShovelAddWallnuts` |  |
| 4284C0 | D6 | 428540 | `Challenge::ScaryPotterPlacePot` |  |
| 4285A0 | CB | 428620 | `Challenge::ScaryPotterChangePotType` |  |
| 428670 | E0B | 4286F0 | `Challenge::ScaryPotterPopulate` |  |
| 429480 | 195 | 429500 | `Challenge::ScaryPotterStart` |  |
| 429620 | 4F | 4296A0 | `Challenge::ScaryPotterIsCompleted` |  |
| 429670 | 6A | 4296F0 | `Challenge::ScaryPotterUpdate` |  |
| 4296E0 | 171 | 429760 | `Challenge::ScaryPotterMalletPot` |  |
| 429860 | 43 | 4298E0 | `Challenge::ScaryPotterCountPots` |  |
| 4298B0 | 46 | 429930 | `Challenge::PuzzleIsAwardStage` |  |
| 429900 | 13D | 429980 | `Challenge::PuzzlePhaseComplete` |  |
| 429A40 | 2E4 | 429AC0 | `Challenge::ScaryPotterOpenPot` |  |
| 429D30 | 9A | 429DB0 | `Challenge::ScaryPotterJackExplode` |  |
| 429DD0 | 1EE | 429E50 | `Challenge::PuzzleNextStageClear` |  |
| 429FC0 | A2 | 42A040 | `Challenge::IZombieSeedTypeToZombieType` |  |
| 42A070 | 11D | 42A0F0 | `Challenge::IZombiePlaceZombie` |  |
| 42A190 | 31F | 42A210 | `Challenge::IZombieMouseDownWithZombie` |  |
| 42A4B0 | 12E | 42A530 | `Challenge::IZombieSetupPlant` |  |
| 42A5E0 | 52 | 42A660 | `Challenge::IZombiePlacePlantInSquare` |  |
| 42A640 | 1CC | 42A6C0 | `Challenge::IZombiePlacePlants` |  |
| 42A810 | 9FD | 42A890 | `Challenge::IZombieInitLevel` |  |
| 42B210 | A3 | 42B290 | `Challenge::IZombieStart` |  |
| 42B2C0 | 1EE | 42B340 | `Challenge::IZombieUpdate` |  |
| 42B4B0 | 51 | 42B530 | `Challenge::IsZombieSeedType` |  |
| 42B510 | 100 | 42B590 | `Challenge::IZombieSetPlantFilterEffect` |  |
| 42B610 | 17A | 42B690 | `Challenge::IZombieDrawPlant` |  |
| 42B790 | 93 | 42B810 | `Challenge::IZombieGetBrainTarget` |  |
| 42B830 | B8 | 42B8B0 | `Challenge::IZombieScoreBrain` |  |
| 42B8F0 | 5B | 42B970 | `Challenge::IZombieEatBrain` |  |
| 42B950 | 54 | 42B9D0 | `Challenge::IZombiePlantDropRemainingSun` |  |
| 42B9B0 | 8B | 42BA30 | `Challenge::IZombieSquishBrain` |  |
| 42BA40 | 50 | 42BAC0 | `Challenge::SquirrelCountUncaught` |  |
| 42BA90 | 19F | 42BB10 | `Challenge::SquirrelStart` |  |
| 42BC30 | 15C | 42BCB0 | `Challenge::SquirrelChew` |  |
| 42BD90 | 389 | 42BE10 | `Challenge::SquirrelFound` |  |
| 42C130 | 10B | 42C1B0 | `Challenge::SquirrelUpdateOne` |  |
| 42C240 | 7D | 42C2C0 | `Challenge::SquirrelUpdate` |  |
| 42C2C0 | 27F | 42C340 | `Challenge::UpdateRain` |  |
| 42C540 | 12B | 42C5C0 | `Challenge::LastStandUpate` |  |
| 42C670 | 2B8 | 42C6F0 | `Challenge::LastStandCompletedStage` |  |
| 42C930 | 80 | 42C9B0 | `Challenge::WhackAZombieUpdate` |  |
| 42C9B0 | 4AE | 42CA30 | `Challenge::TreeOfWisdomDraw` |  |
| 42CE60 | 30B | 42CEE0 | `Challenge::TreeOfWisdomInit` |  |
| 42D170 | 166 | 42D1F0 | `Challenge::TreeOfWisdomGrow` |  |
| 42D2E0 | 116 | 42D360 | `Challenge::TreeOfWisdomFertilize` |  |
| 42D400 | A6 | 42D480 | `Challenge::TreeOfWisdomBabble` |  |
| 42D4B0 | 82 | 42D530 | `Challenge::TreeOfWisdomGiveWisdom` |  |
| 42D540 | BB | 42D5C0 | `Challenge::TreeOfWisdomSayRepeat` |  |
| 42D600 | 160 | 42D680 | `Challenge::TreeOfWisdomUpdate` |  |
| 42D760 | 48 | 42D7E0 | `Challenge::TreeOfWisdomLeave` |  |
| 42D7B0 | 8D | 42D830 | `Challenge::TreeOfWisdomNextGarden` |  |
| 42D840 | DE | 42D8C0 | `Challenge::TreeOfWisdomOpenStore` |  |
| 42D920 | 40 | 42D9A0 | `Challenge::TreeOfWisdomTool` |  |
| 42D960 | A2 | 42D9E0 | `Challenge::TreeOfWisdomHitTest` |  |
| 42DA10 | 48 | 42DA90 | `Challenge::TreeOfWisdomCanFeed` |  |
| 42DA60 | 793 | 42DAE0 | `ChallengeScreen::ChallengeScreen` |  |
| 42E200 | 1E | 42E280 | `` ChallengeScreen::`scalar deleting destructor' `` |  |
| 42E220 | 11C | 42E2A0 | `ChallengeScreen::~ChallengeScreen` |  |
| 42E340 | 71 | 42E3C0 | `ChallengeScreen::SetUnlockChallengeIndex` |  |
| 42E3C0 | 299 | 42E440 | `ChallengeScreen::MoreTrophiesNeeded` |  |
| 42E660 | 24 | 42E6E0 | `ChallengeScreen::ShowPageButtons` |  |
| 42E690 | 186 | 42E710 | `ChallengeScreen::UpdateButtons` |  |
| 42E820 | 7A | 42E8A0 | `ChallengeScreen::AccomplishmentsNeeded` |  |
| 42E8A0 | 83D | 42E920 | `ChallengeScreen::DrawButton` |  |
| 42F0E0 | 3AD | 42F160 | `ChallengeScreen::Draw` |  |
| 42F490 | 122 | 42F510 | `ChallengeScreen::Update` |  |
| 42F5C0 | 6A | 42F640 | `ChallengeScreen::AddedToManager` |  |
| 42F630 | 6A | 42F6B0 | `ChallengeScreen::RemovedFromManager` |  |
| 42F6A0 | 1A | 42F720 | `ChallengeScreen::ButtonPress` |  |
| 42F6C0 | A0 | 42F740 | `ChallengeScreen::ButtonDepress` |  |
| 42F760 | 36B | 42F7E0 | `ChallengeScreen::UpdateToolTip` |  |
| 42FAD0 | 27 | 42FB60 | `std::string::substr` |  |
| 42FB00 | 21 | 42FB90 | `std::vector<Sexy::Color>::operator[]` |  |
| 42FB30 | 5 | 4566E0 | `Sexy::EditWidget::MouseDown` |  |
| 42FB40 | 5 | 42FBC0 | `Sexy::EditListener::AllowKey` |  |
| 42FB50 | 38A | 42FBD0 | `CheatDialog::ApplyCheat` |  |
| 42FEE0 | 9E6 | 42FF60 | `Coin::CoinInitialize` |  |
| 4308F0 | 18 | 430970 | `Coin::IsMoney` |  |
| 430910 | 18 | 430990 | `Coin::IsSun` |  |
| 430930 | 18 | 4309B0 | `Coin::IsPresentWithAdvice` |  |
| 430950 | E5 | 4309D0 | `Coin::ScoreCoin` |  |
| 430A40 | 37D | 430AC0 | `Coin::UpdateFall` |  |
| 430DC0 | 6BA | 430E40 | `Coin::UpdateCollected` |  |
| 431480 | 1E4 | 431500 | `Coin::Update` |  |
| 431670 | D8 | 4316F0 | `Coin::GetColor` |  |
| 431750 | 36 | 4317D0 | `Coin::GetFinalSeedPacketType` |  |
| 431790 | 71A | 431810 | `Coin::Draw` |  |
| 431EB0 | C5 | 431F30 | `Coin::FanOutCoins` |  |
| 431F80 | 51 | 432000 | `Coin::TryAutoCollectAfterLevelAward` |  |
| 431FE0 | 939 | 432060 | `Coin::Collect` |  |
| 432920 | 2A | 4329A0 | `Coin::GetSunValue` |  |
| 432950 | 22 | 4329D0 | `Coin::GetCoinValue` |  |
| 432980 | 84 | 432A00 | `Coin::PlayLaunchSound` |  |
| 432A10 | 63 | 432A90 | `Coin::PlayGroundSound` |  |
| 432A80 | FB | 432B00 | `Coin::PlayCollectSound` |  |
| 432B80 | 1CF | 432C00 | `Coin::MouseDown` |  |
| 432D50 | 4A | 432DD0 | `Coin::Die` |  |
| 432DA0 | 15E | 432E20 | `Coin::MouseHitTest` |  |
| 432F00 | 54 | 432F80 | `Coin::IsLevelAward` |  |
| 432F60 | 61 | 432FE0 | `Coin::CoinGetsBouncyArrow` |  |
| 432FD0 | 74 | 433050 | `Coin::GetDisappearTime` |  |
| 433050 | 2FC | 4330D0 | `ContinueDialog::ContinueDialog` |  |
| 433350 | 1E | 4333D0 | `` ContinueDialog::`scalar deleting destructor' `` |  |
| 433370 | 78 | 4333F0 | `ContinueDialog::~ContinueDialog` |  |
| 4333F0 | 9B | 433480 | `ContinueDialog::Resize` |  |
| 433490 | 69 | 433520 | `ContinueDialog::AddedToManager` |  |
| 433500 | 31 | 433590 | `ContinueDialog::RemovedFromManager` |  |
| 433540 | E5 | 4335D0 | `ContinueDialog::RestartLoopingSounds` |  |
| 433630 | 3A9 | 4336C0 | `ContinueDialog::ButtonDepress` |  |
| 4339E0 | 3B0 | 433A70 | `CreditScreen::CreditScreen` |  |
| 433D90 | 1E | 433E20 | `` CreditScreen::`scalar deleting destructor' `` |  |
| 433DB0 | 9E | 433E40 | `CreditScreen::~CreditScreen` |  |
| 433E50 | 41 | 433EE0 | `CreditScreen::AddedToManager` |  |
| 433EA0 | 41 | 433F30 | `CreditScreen::RemovedFromManager` |  |
| 433EF0 | CE5 | 433F80 | `CreditScreen::PreLoadCredits` |  |
| 434BE0 | E7 | 434C70 | `CreditScreen::GetTiming` |  |
| 434CD0 | 1B1 | 434D60 | `CreditScreen::PlayReanim` |  |
| 434E90 | 2B6 | 434F20 | `DrawDisco` |  |
| 435150 | 2F8 | 4351E0 | `CreditScreen::DrawFogEffect` |  |
| 435450 | 6A | 4354E0 | `CreditScreen::DrawOverlay` |  |
| 4354C0 | 532 | 435550 | `CreditScreen::DrawFinalCredits` |  |
| 435A00 | CA | 435A90 | `DrawReanimToPreload` |  |
| 435AD0 | DDE | 435B60 | `CreditScreen::Draw` |  |
| 4368B0 | E4 | 436940 | `CreditScreen::UpdateBlink` |  |
| 4369A0 | 1A4 | 436A30 | `CreditScreen::Update` |  |
| 436B50 | 1335 | 436BE0 | `CreditScreen::UpdateMovie` |  |
| 437E90 | 94 | 437F20 | `CreditScreen::TurnOffTongues` |  |
| 437F30 | 43 | 437FC0 | `TodsHackyUnprotectedPerfTimer::SetStartTime` |  |
| 437F80 | 419 | 438010 | `CreditScreen::JumpToFrame` |  |
| 4383A0 | FB | 438430 | `CreditScreen::PauseCredits` |  |
| 4384A0 | 28 | 438530 | `CreditScreen::KeyDown` |  |
| 4384D0 | 3D | 438560 | `CreditScreen::ButtonPress` |  |
| 438510 | 9B | 4385A0 | `CreditScreen::ButtonDepress` |  |
| 4385B0 | 133 | 438640 | `CursorObject::CursorObject` |  |
| 4386F0 | 98 | 438780 | `CursorObject::Update` |  |
| 438790 | 52D | 438820 | `CursorObject::Draw` |  |
| 438CC0 | 4C | 438D50 | `CursorPreview::CursorPreview` |  |
| 438D10 | 10B | 438DA0 | `CursorPreview::Update` |  |
| 438E20 | 228 | 438EB0 | `CursorPreview::Draw` |  |
| 439050 | 52 | 4390E0 | `CutScene::CutScene` |  |
| 4390B0 | 286 | 439140 | `CutScene::PlaceAZombie` |  |
| 439340 | CF | 4393D0 | `CutScene::CanZombieGoInGridSpot` |  |
| 439410 | E9 | 4394A0 | `CutScene::FindPlaceForStreetZombies` |  |
| 439500 | A1 | 439590 | `CutScene::FindAndPlaceZombie` |  |
| 4395B0 | AF3 | 439640 | `CutScene::PreloadResources` |  |
| 43A0B0 | 54B | 43A140 | `CutScene::PlaceStreetZombies` |  |
| 43A600 | 79 | 43A690 | `CutScene::PlaceLawnItems` |  |
| 43A680 | 30 | 43A710 | `CutScene::IsSurvivalRepick` |  |
| 43A6B0 | 61 | 43A740 | `CutScene::IsNonScrollingCutscene` |  |
| 43A720 | 61 | 43A7B0 | `CutScene::IsScrolledLeftAtStart` |  |
| 43A790 | 62 | 43A820 | `CutScene::CanGetPacketUpgrade` |  |
| 43A800 | 62 | 43A890 | `CutScene::CanGetSecondPacketUpgrade` |  |
| 43A870 | A95 | 43A900 | `CutScene::StartLevelIntro` |  |
| 43B310 | 19 | 43B3A0 | `CutScene::IsBeforePreloading` |  |
| 43B330 | 2D6 | 43B3C0 | `CutScene::CancelIntro` |  |
| 43B610 | 45 | 43B6A0 | `CutScene::AddGraveStoneParticles` |  |
| 43B660 | D2 | 43B6F0 | `CutScene::AddFlowerPots` |  |
| 43B740 | 96E | 43B7D0 | `CutScene::AnimateBoard` |  |
| 43C0B0 | 9F | 43C140 | `CutScene::ShowShovel` |  |
| 43C150 | 1E | 43C1E0 | `CutScene::IsInShovelTutorial` |  |
| 43C170 | 1BE | 43C200 | `CutScene::Update` |  |
| 43C330 | 4B | 43C3C0 | `CutScene::StartZombiesWon` |  |
| 43C380 | 4F9 | 43C410 | `CutScene::UpdateZombiesWon` |  |
| 43C880 | 38 | 43C910 | `CutScene::ZombieWonClick` |  |
| 43C8C0 | 4A2 | 43C950 | `CutScene::AdvanceCrazyDaveDialog` |  |
| 43CD70 | 47A | 43CE00 | `CutScene::MouseDown` |  |
| 43D1F0 | 5AC | 43D280 | `CutScene::KeyDown` |  |
| 43D7A0 | 10D | 43D830 | `CutScene::ParseDelayTimeFromMessage` |  |
| 43D8B0 | 10D | 43D940 | `CutScene::ParseTalkTimeFromMessage` |  |
| 43D9C0 | 14E | 43DA50 | `CutScene::ClearUpsellBoard` |  |
| 43DB10 | CE8 | 43DBA0 | `CutScene::LoadIntroBoard` |  |
| 43E800 | A75 | 43E890 | `CutScene::LoadUpsellBoardPool` |  |
| 43F280 | A01 | 43F310 | `CutScene::LoadUpsellBoardFog` |  |
| 43FC90 | 6E | 43FD20 | `CutScene::LoadUpsellChallengeScreen` |  |
| 43FD00 | F82 | 43FD90 | `CutScene::LoadUpsellBoardRoof` |  |
| 440C90 | 5F9 | 440D20 | `CutScene::UpdateUpsell` |  |
| 441290 | 160 | 441320 | `CutScene::DrawUpsell` |  |
| 4413F0 | 110 | 441480 | `CutScene::UpdateIntro` |  |
| 441500 | 3D4 | 441590 | `CutScene::DrawIntro` |  |
| 4418E0 | 25 | 441970 | `std::string::find` |  |
| 441910 | B9 | 4419A0 | `std::string::find` |  |
| 4419D0 | 8E | 441A60 | `std::char_traits<char>::compare` |  |
| 441A60 | 1E | 441AF0 | `` DataReaderException::`scalar deleting destructor' `` |  |
| 441A80 | 5 | 441B10 | `DataReaderException::~DataReaderException` |  |
| 441A90 | 53 | 441B20 | `` DataReader::`scalar deleting destructor' `` |  |
| 441AF0 | 3F | 441B80 | `DataReader::~DataReader` |  |
| 441B30 | A3 | 441BE0 | `DataReader::ReadBytes` |  |
| 441BE0 | 19 | 441BC0 | `DataReaderException::DataReaderException` |  |
| 441C00 | 58 | 441C90 | `DataReader::ReadString` |  |
| 441C60 | 2E | 441CF0 | `std::string::resize` |  |
| 441C90 | A6 | 441D20 | `std::string::append` |  |
| 441D40 | 58 | 441DD0 | `std::string::_Chassign` |  |
| 441DA0 | 9D | 441E70 | `DataSync::DataSync` |  |
| 441E40 | 1E | 441E30 | `` DataSync::`scalar deleting destructor' `` |  |
| 441E60 | 8 | 441E50 | `std::map<void*, int, std::less<void*>>::~map<void*, int, std::less<void*>>` |  |
| 441E70 | 8 | 441E60 | `std::map<int, void*>::~map<int, void*>` |  |
| 441E80 | 9D | 441F10 | `DataSync::DataSync` |  |
| 441F20 | 6E | 441FB0 | `DataSync::~DataSync` |  |
| 441F90 | E1 | 442020 | `DataSync::ResetPointerTable` |  |
| 442080 | 77 | 442110 | `std::map<void*, int, std::less<void*>>::operator[]` |  |
| 442100 | 77 | 442270 | `std::map<int, void*>::operator[]` |  |
| 442180 | 1C0 | 4422F0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::insert` |  |
| 442340 | 38 | 4426A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Tidy` |  |
| 442380 | 1C0 | 4426E0 | `std::_Tree<std::_Tmap_traits<int, void*>>::insert` |  |
| 442540 | 38 | 4428E0 | `std::_Tree<std::_Tmap_traits<int, void*>>::_Tidy` |  |
| 442580 | 5D | 442920 | `std::vector<void**>::erase` |  |
| 4425E0 | DC | 442190 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::insert` |  |
| 4426C0 | C7 | 4429A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::erase` |  |
| 442790 | 1E1 | 4424B0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Insert` |  |
| 442980 | DC | 442A70 | `std::_Tree<std::_Tmap_traits<int, void*>>::insert` |  |
| 442A60 | C7 | 442B50 | `std::_Tree<std::_Tmap_traits<int, void*>>::erase` |  |
| 442B30 | 1E1 | 442C20 | `std::_Tree<std::_Tmap_traits<int, void*>>::_Insert` |  |
| 442D20 | 19 | 442980 | `std::length_error::length_error` |  |
| 442D40 | 2BA | 442E10 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::erase` |  |
| 443000 | 4C | 443390 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Lrotate` |  |
| 443050 | 37 | 481130 | `std::_Tree<std::_Tmap_traits<int, int>>::_Buynode` |  |
| 443090 | 2BA | 4430D0 | `std::_Tree<std::_Tmap_traits<int, void*>>::erase` |  |
| 443350 | 50 | 4433E0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Rrotate` |  |
| 4433A0 | 1C | 4434F0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Max` |  |
| 4433C0 | 77 | 443470 | `std::_Tree<std::_Tmap_traits<int, int>>::const_iterator::_Dec` |  |
| 443440 | 51 | 481370 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::_Node>` |  |
| 4434A0 | E | 4435A0 | `std::logic_error::what` |  |
| 4434B0 | 19 | 4435B0 | `std::out_of_range::out_of_range` |  |
| 4434D0 | 5F | 4435D0 | `std::logic_error::logic_error` |  |
| 443530 | 47 | 443550 | `` std::logic_error::`scalar deleting destructor' `` |  |
| 443580 | 65 | 443630 | `std::logic_error::logic_error` |  |
| 4435F0 | 32 | 443510 | `std::out_of_range::~out_of_range` |  |
| 443630 | 4B | 4436A0 | `` DataWriter::`scalar deleting destructor' `` |  |
| 443680 | 37 | 4436F0 | `DataWriter::~DataWriter` |  |
| 4436C0 | 37 | 443730 | `DataWriter::EnsureCapacity` |  |
| 443700 | 45 | 443770 | `DataWriter::WriteLong` |  |
| 443750 | 47 | 4437C0 | `DataWriter::WriteShort` |  |
| 4437A0 | A4 | 443810 | `DataWriter::WriteString` |  |
| 443850 | 42 | 4438C0 | `TodAllocator::Grow` |  |
| 4438A0 | 8 | 443910 | `std::map<std::string, std::string>::~map<std::string, std::string>` |  |
| 4438B0 | 70 | 443920 | `GetPakPtr` |  |
| 443920 | 60 | 443990 | `p_fopen` |  |
| 443980 | E4 | 4439F0 | `Sexy::XMLElement::XMLElement` |  |
| 443A70 | FB | 443AE0 | `Sexy::XMLElement::~XMLElement` |  |
| 443B70 | 374 | 443BE0 | `DefinitionLoadImage` | 不同 |
| 443EF0 | B4 | 443F60 | `DefinitionLoadFont` |  |
| 443FB0 | 8C | 444020 | `DefReadFromCacheArray` |  |
| 444040 | 59 | 4440B0 | `DefReadFromCacheFloatTrack` |  |
| 4440A0 | 65 | 444110 | `DefReadFromCacheString` |  |
| 444110 | 97 | 444180 | `DefReadFromCacheImage` |  |
| 4441B0 | 96 | 444220 | `DefReadFromCacheFont` |  |
| 444250 | 93 | 4442C0 | `DefMapReadFromCache` |  |
| 444310 | 47 | 444380 | `DefinitionCalcHashSymbolMap` |  |
| 444360 | B8 | 4443D0 | `DefinitionCalcHashDefMap` |  |
| 444420 | 6D | 444490 | `DefinitionCalcHash` |  |
| 444490 | 5A | 444500 | `DefinitionUncompressCompiledBuffer` |  |
| 4444F0 | 207 | 444560 | `DefinitionReadCompiledFile` |  |
| 444700 | 74 | 444770 | `DefinitionGetCompiledFilePathFromXMLFilePath` |  |
| 444780 | E4 | 4447F0 | `DefinitionCompileAndLoad` |  |
| 444870 | 101 | 4448E0 | `FloatTrackEvaluate` |  |
| 444980 | 58 | 4449F0 | `FloatTrackSetDefault` |  |
| 4449E0 | 35 | 444A50 | `DefinitionFreeArrayField` |  |
| 444A20 | 66 | 444A90 | `DefinitionFreeMap` |  |
| 444A90 | 38 | 444B20 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Tidy` |  |
| 444AD0 | 1A | 444B60 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Buynode` |  |
| 444AF0 | C7 | 444B80 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::erase` |  |
| 444BC0 | 2FE | 444C50 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::erase` |  |
| 444EC0 | 37 | 444F50 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Buynode` |  |
| 444F00 | 7D | 444F90 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Erase` |  |
| 444F80 | 4C | 445010 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Lrotate` |  |
| 444FD0 | 1C | 445060 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Max` |  |
| 444FF0 | 13 | 445080 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Min` |  |
| 445010 | 50 | 4450A0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Rrotate` |  |
| 445060 | 61 | 4450F0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::const_iterator::_Inc` |  |
| 4450D0 | 9F | 445160 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |  |
| 445170 | 5 | 445200 | `TodList<DefMap*>::~TodList<DefMap*>` |  |
| 445180 | 4B | 445290 | `std::_Allocate<std::_List_nod<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Node>` |  |
| 4451D0 | 51 | 45BFF0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Node>` |  |
| 445230 | 43 | 4452E0 | `AttacherInfo::~AttacherInfo` |  |
| 445280 | 33 | 518B50 | `TodList<ParticleEmitterID>::RemoveAll` |  |
| 4452C0 | 152 | 445330 | `EffectSystem::EffectSystemInitialize` |  |
| 445420 | 10A | 445490 | `EffectSystem::EffectSystemDispose` |  |
| 445530 | 37 | 4455A0 | `` TrailHolder::`scalar deleting destructor' `` |  |
| 445570 | 98 | 4455E0 | `EffectSystem::EffectSystemFreeAll` |  |
| 445610 | 201 | 445680 | `EffectSystem::ProcessDeleteQueue` |  |
| 445820 | 11A | 445890 | `EffectSystem::Update` |  |
| 445940 | 19C | 4459B0 | `Tod_Tod_lClip` |  |
| 445AE0 | 1A3 | 445B50 | `Tod_tClip` |  |
| 445C90 | FE | 445D00 | `Tod_leClip` |  |
| 445D90 | FE | 445E00 | `Tod_reClip` |  |
| 445E90 | 100 | 445F00 | `Tod_teClip` |  |
| 445F90 | 100 | 446000 | `Tod_beClip` |  |
| 446090 | AA | 446100 | `Tod_clipShape` |  |
| 446140 | 39 | 4461B0 | `TodTriangleGroup::TodTriangleGroup` |  |
| 446180 | 10E | 4461F0 | `TodTriangleGroup::DrawGroup` |  |
| 446290 | 5CE | 446300 | `TodTriangleGroup::AddTriangle` |  |
| 446860 | 8F | 4468D0 | `DataArray<TodParticleSystem>::DataArrayFreeAll` |  |
| 4468F0 | A8 | 446960 | `DataArray<TodParticleEmitter>::DataArrayFreeAll` |  |
| 4469A0 | 70 | 446A10 | `DataArray<TodParticle>::DataArrayFreeAll` |  |
| 446A10 | A8 | 446A80 | `DataArray<Reanimation>::DataArrayFreeAll` |  |
| 446AC0 | 4C | 446B30 | `DataArray<Reanimation>::DataArrayFree` |  |
| 446B10 | 1FF | 446B80 | `RGB_to_HSL` |  |
| 446D10 | 128 | 446D80 | `HSL_to_RGB` |  |
| 446E50 | 38 | 446EC0 | `std::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>::~map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>` |  |
| 446E90 | C4 | 446F00 | `FilterEffectDisposeForApp` |  |
| 446F60 | 1B1 | 446FD0 | `FilterEffectDoLumSat` |  |
| 447120 | 3F | 447190 | `FilterEffectDoWhite` |  |
| 447160 | 169 | 4471D0 | `FilterEffectCreateImage` |  |
| 4472D0 | 93 | 447340 | `FilterEffectGetImage` |  |
| 447370 | 2B | 4473E0 | `std::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>::map<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>` |  |
| 4473A0 | DC | 447410 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::insert` |  |
| 447480 | 6A | 4474F0 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::find` |  |
| 4474F0 | 1E1 | 447560 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::_Insert` |  |
| 4476E0 | C7 | 447750 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::erase` |  |
| 4477B0 | 2BA | 447820 | `std::_Tree<std::_Tmap_traits<Sexy::Image*, Sexy::Image*, std::less<Sexy::Image*>>>::erase` |  |
| 447A70 | 61 | 481300 | `std::_Tree<std::_Tmap_traits<int, int>>::const_iterator::_Inc` |  |
| 447AE0 | 1E | 448770 | `` NewLawnButton::`scalar deleting destructor' `` |  |
| 447B00 | 8 | 447AF0 | `Sexy::DialogButton::~DialogButton` |  |
| 447B10 | 151 | 447B00 | `DrawStoneButton` |  |
| 447C70 | 173 | 447C60 | `GameButton::GameButton` |  |
| 447DF0 | 79 | 447DE0 | `GameButton::~GameButton` |  |
| 447E70 | 54 | 447E60 | `GameButton::DrawButtonImage` |  |
| 447ED0 | 443 | 447EC0 | `GameButton::Draw` |  |
| 448320 | 1B | 448310 | `GameButton::IsMouseOver` |  |
| 448340 | 13D | 448330 | `GameButton::Update` |  |
| 448480 | 64 | 448470 | `GameButton::SetLabel` |  |
| 4484F0 | 64 | 4484E0 | `NewLawnButton::SetLabel` |  |
| 448560 | 64 | 448550 | `LawnStoneButton::SetLabel` |  |
| 4485D0 | 53 | 4485C0 | `LawnStoneButton::Draw` |  |
| 448630 | 93 | 448620 | `MakeButton` |  |
| 4486D0 | AA | 4486C0 | `NewLawnButton::NewLawnButton` |  |
| 448780 | 3D9 | 448790 | `NewLawnButton::Draw` |  |
| 448B60 | 50 | 448B70 | `NewLawnButton::IsPointVisible` |  |
| 448BB0 | BC | 448BC0 | `MakeNewButton` |  |
| 448C70 | 10 | 448C80 | `GameSelectorOverlay::Draw` |  |
| 448C80 | 1E | 448C90 | `` GameSelectorOverlay::`scalar deleting destructor' `` |  |
| 448CA0 | 1047 | 448CB0 | `GameSelector::GameSelector` | 不同 |
| 449CF0 | 1E | 449D00 | `` GameSelector::`scalar deleting destructor' `` |  |
| 449D10 | 13E | 449D20 | `GameSelector::~GameSelector` |  |
| 449E50 | 47F | 449E60 | `GameSelector::SyncButtons` |  |
| 44A2D0 | 3C | 44A2E0 | `GameSelector::AddTrophySparkle` |  |
| 44A310 | 32A | 44A320 | `GameSelector::SyncProfile` |  |
| 44A640 | 4F1 | 44A650 | `GameSelector::Draw` |  |
| 44AB40 | 576 | 44AB50 | `GameSelector::DrawOverlay` |  |
| 44B0C0 | 1C9 | 44B0D0 | `GameSelector::UpdateTooltip` |  |
| 44B290 | 87C | 44B2A0 | `GameSelector::Update` |  |
| 44BB10 | 9F | 44BB20 | `GameSelector::TrackButton` |  |
| 44BBB0 | D3 | 44BBC0 | `GameSelector::AddedToManager` |  |
| 44BC90 | D3 | 44BCA0 | `GameSelector::RemovedFromManager` |  |
| 44BD70 | DD | 44BD80 | `GameSelector::OrderInManagerChanged` |  |
| 44BE50 | 391 | 44BE60 | `GameSelector::KeyDown` |  |
| 44C1F0 | 158 | 44C200 | `GameSelector::KeyChar` |  |
| 44C350 | 152 | 44C360 | `GameSelector::MouseDown` |  |
| 44C4B0 | 7F | 44C4C0 | `GameSelector::ButtonMouseEnter` |  |
| 44C530 | 45 | 44C540 | `GameSelector::ButtonPress` |  |
| 44C580 | 2F8 | 44C590 | `GameSelector::ClickedAdventure` |  |
| 44C880 | 2D | 44C890 | `GameSelector::ShouldDoZenTuturialBeforeAdventure` |  |
| 44C8B0 | 20A | 44C8C0 | `GameSelector::ButtonDepress` |  |
| 44CAF0 | 49C | 44CB00 | `GameSelector::AddPreviewProfiles` |  |
| 44CF90 | 57 | 44CFA0 | `GridItem::GridItem` |  |
| 44CFF0 | 6B | 44D000 | `GridItem::GridItemDie` |  |
| 44D060 | C7 | 44D070 | `GridItem::DrawGridItemOverlay` |  |
| 44D130 | D7 | 44D140 | `GridItem::DrawGridItem` |  |
| 44D240 | 145 | 44D250 | `GridItem::DrawIZombieBrain` |  |
| 44D390 | 2E5 | 44D3A0 | `GridItem::DrawGraveStone` |  |
| 44D680 | 1D0 | 44D690 | `GridItem::DrawStinky` |  |
| 44D850 | 298 | 44D860 | `GridItem::DrawCrater` |  |
| 44DAF0 | 4B1 | 44DB00 | `GridItem::DrawScaryPot` |  |
| 44DFC0 | B5 | 44DFD0 | `GridItem::DrawLadder` |  |
| 44E080 | 11E | 44E090 | `GridItem::AddGraveStoneParticles` |  |
| 44E1A0 | 1A5 | 44E1B0 | `GridItem::OpenPortal` |  |
| 44E350 | 9E | 44E360 | `GridItem::ClosePortal` |  |
| 44E3F0 | 118 | 44E400 | `GridItem::UpdatePortal` |  |
| 44E510 | B9 | 44E520 | `GridItem::UpdateScaryPot` |  |
| 44E5D0 | B5 | 44E5E0 | `GridItem::Update` |  |
| 44E690 | D3 | 44E6A0 | `GridItem::RakeFindZombie` |  |
| 44E770 | 11B | 44E780 | `GridItem::UpdateRake` |  |
| 44E890 | 13 | 44E8A0 | `LawnGetCloseRequest` |  |
| 44E8B0 | 24 | 44E8C0 | `LawnHasUsedCheatKeys` |  |
| 44E8E0 | 1A1 | 44E8F0 | `_WinMain@16` |  |
| 44EA90 | 327 | 44EAA0 | `LawnApp::LawnApp` |  |
| 44EDC0 | 1E | 44EDD0 | `` LawnApp::`scalar deleting destructor' `` |  |
| 44EDE0 | 3BA | 44EDF0 | `LawnApp::~LawnApp` |  |
| 44F1A0 | 4E | 44F1B0 | `` TypingCheck::`scalar deleting destructor' `` |  |
| 44F1F0 | 173 | 44F200 | `LawnApp::Shutdown` |  |
| 44F370 | 80 | 44F380 | `LawnApp::KillBoard` |  |
| 44F3F0 | 4F | 44F410 | `LawnApp::CanPauseNow` |  |
| 44F440 | 1F | 44F460 | `LawnApp::LostFocus` |  |
| 44F460 | AC | 44F480 | `LawnApp::WriteToRegistry` |  |
| 44F510 | 5 | 44F530 | `LawnApp::ReadFromRegistry` |  |
| 44F520 | 15 | 44F540 | `LawnApp::WriteCurrentUserConfig` |  |
| 44F540 | 8F | 44F560 | `LawnApp::PreNewGame` |  |
| 44F5D0 | BF | 44F5F0 | `LawnApp::MakeNewBoard` |  |
| 44F690 | 4B | 44F6B0 | `LawnApp::StartPlaying` |  |
| 44F6E0 | 91 | 44F700 | `LawnApp::SaveFileExists` |  |
| 44F780 | E1 | 44F7A0 | `LawnApp::TryLoadGame` |  |
| 44F870 | 4A | 44F890 | `LawnApp::NewGame` |  |
| 44F8C0 | F3 | 44F8E0 | `LawnApp::ShowGameSelector` |  |
| 44F9C0 | 36 | 44F9E0 | `LawnApp::KillGameSelector` |  |
| 44FA00 | C6 | 44FA20 | `LawnApp::ShowAwardScreen` |  |
| 44FAD0 | 36 | 44FAF0 | `LawnApp::KillAwardScreen` |  |
| 44FB10 | BF | 44FB30 | `LawnApp::ShowCreditScreen` |  |
| 44FBD0 | 36 | 44FBF0 | `LawnApp::KillCreditScreen` |  |
| 44FC10 | C5 | 44FC30 | `LawnApp::ShowChallengeScreen` |  |
| 44FCE0 | 36 | 44FD00 | `LawnApp::KillChallengeScreen` |  |
| 44FD20 | 72 | 44FD40 | `LawnApp::ShowStoreScreen` |  |
| 44FDA0 | A2 | 44FDC0 | `LawnApp::ShowSeedChooserScreen` |  |
| 44FE50 | 36 | 44FE70 | `LawnApp::KillSeedChooserScreen` |  |
| 44FE90 | 42 | 44FEB0 | `LawnApp::DoBackToMain` |  |
| 44FEE0 | 1CE | 44FF00 | `LawnApp::DoConfirmBackToMain` |  |
| 4500B0 | AE | 4500D0 | `LawnApp::DoNewOptions` |  |
| 450160 | 9F | 450180 | `LawnApp::DoAlmanacDialog` |  |
| 450200 | 94 | 450220 | `LawnApp::DoContinueDialog` |  |
| 4502A0 | 1E5 | 4502C0 | `LawnApp::DoPauseDialog` |  |
| 450490 | 2B6 | 4504B0 | `LawnApp::LawnMessageBox` |  |
| 450750 | 10A | 450770 | `LawnApp::DoDialog` |  |
| 450860 | B0 | 450880 | `LawnApp::DoUserDialog` |  |
| 450910 | DB | 450930 | `LawnApp::FinishUserDialog` |  |
| 4509F0 | A3 | 450A10 | `LawnApp::DoCreateUserDialog` |  |
| 450AA0 | 352 | 450AC0 | `LawnApp::FinishCreateUserDialog` |  |
| 450E00 | 120 | 450E20 | `LawnApp::DoConfirmDeleteUserDialog` |  |
| 450F20 | 231 | 450F40 | `LawnApp::FinishConfirmDeleteUserDialog` |  |
| 451160 | DB | 451180 | `LawnApp::DoRenameUserDialog` |  |
| 451240 | 222 | 451260 | `LawnApp::FinishRenameUserDialog` |  |
| 451470 | 3F | 451490 | `LawnApp::FinishNameError` |  |
| 4514B0 | A9 | 4514D0 | `LawnApp::FinishRestartConfirmDialog` |  |
| 451560 | AE | 451580 | `LawnApp::NewDialog` |  |
| 451610 | 83 | 451630 | `LawnApp::KillNewOptionsDialog` |  |
| 4516A0 | 30 | 4516C0 | `LawnApp::KillAlmanacDialog` |  |
| 4516D0 | 81 | 4516F0 | `LawnApp::NeedPauseGame` |  |
| 451760 | 7D | 451780 | `LawnApp::ModalOpen` |  |
| 4517E0 | 65 | 451800 | `LawnApp::KillDialog` |  |
| 451850 | 5 | 451870 | `LawnApp::ShowResourceError` |  |
| 451860 | A18 | 451880 | `LawnApp::Init` |  |
| 452280 | 5 | 4522A0 | `LawnApp::ChangeDirHook` |  |
| 452290 | F | 4522B0 | `LawnApp::Start` |  |
| 4522A0 | 12 | 4522C0 | `LawnApp::DebugKeyDown` |  |
| 4522C0 | 2E | 4522E0 | `LawnApp::HandleCmdLineParam` |  |
| 4522F0 | 1D7 | 452310 | `LawnApp::UpdatePlayerProfileForFinishingLevel` |  |
| 4524D0 | 153 | 4524F0 | `LawnApp::CheckForGameEnd` |  |
| 452630 | E3 | 452650 | `LawnApp::UpdateFrames` |  |
| 452720 | 199 | 452740 | `LawnApp::LoadGroup` |  |
| 4528C0 | 35C | 4528E0 | `LawnApp::LoadingThreadProc` | 不同 |
| 452C20 | 4D | 452C60 | `LawnApp::FastLoad` |  |
| 452C70 | C2 | 452CB0 | `LawnApp::LoadingCompleted` |  |
| 452D40 | 15E | 452D80 | `LawnApp::URLOpenFailed` |  |
| 452EA0 | 1F | 452EE0 | `LawnApp::URLOpenSucceeded` |  |
| 452EC0 | 13C | 452F00 | `LawnApp::OpenURL` |  |
| 453000 | 185 | 453040 | `LawnApp::ConfirmQuit` |  |
| 453190 | 5 | 4531D0 | `LawnApp::PreDisplayHook` |  |
| 4531A0 | 3AD | 4531E0 | `LawnApp::ButtonDepress` |  |
| 4535F0 | 18 | 453630 | `LawnApp::PlayFoley` |  |
| 453610 | 1F | 453650 | `LawnApp::PlayFoleyPitch` |  |
| 453630 | 56 | 453670 | `LawnApp::GetStageString` |  |
| 453690 | 16 | 4536D0 | `LawnApp::IsSurvivalMode` |  |
| 4536B0 | 20 | 4536F0 | `LawnApp::IsPuzzleMode` |  |
| 4536D0 | 2E | 453710 | `LawnApp::IsChallengeMode` |  |
| 453700 | 63 | 453740 | `LawnApp::IsContinuousChallenge` |  |
| 453770 | 17 | 4537B0 | `LawnApp::IsSquirrelLevel` |  |
| 453790 | 47 | 4537D0 | `LawnApp::IsIZombieLevel` |  |
| 4537E0 | 17 | 453820 | `LawnApp::IsShovelLevel` |  |
| 453800 | 2F | 453840 | `LawnApp::IsWallnutBowlingLevel` |  |
| 453830 | 17 | 453870 | `LawnApp::IsSlotMachineLevel` |  |
| 453850 | 2A | 453890 | `LawnApp::IsWhackAZombieLevel` |  |
| 453880 | 2A | 4538C0 | `LawnApp::IsLittleTroubleLevel` |  |
| 4538B0 | 26 | 4538F0 | `LawnApp::IsScaryPotterLevel` |  |
| 4538E0 | 2A | 453920 | `LawnApp::IsStormyNightLevel` |  |
| 453910 | 2A | 453950 | `LawnApp::IsBungeeBlitzLevel` |  |
| 453940 | 41 | 453980 | `LawnApp::IsMiniBossLevel` |  |
| 453990 | 2A | 4539D0 | `LawnApp::IsFinalBossLevel` |  |
| 4539C0 | 43 | 453A00 | `LawnApp::IsChallengeWithoutSeedBank` |  |
| 453A10 | 1B | 453A50 | `LawnApp::UpdateApp` |  |
| 453A30 | 20 | 453A70 | `LawnApp::CloseRequestAsync` |  |
| 453A50 | 2E | 453A90 | `LawnApp::GetAwardSeedForLevel` |  |
| 453A80 | 51 | 453AC0 | `LawnApp::GetSeedsAvailable` |  |
| 453AE0 | 105 | 453B20 | `LawnApp::HasSeedType` |  |
| 453BF0 | 4D | 453C30 | `LawnApp::AddReanimation` |  |
| 453C40 | 26 | 453C80 | `LawnApp::AddTodParticle` |  |
| 453C70 | 31 | 453CB0 | `LawnApp::ReanimationTryToGet` |  |
| 453CB0 | 2E | 453CF0 | `LawnApp::RemoveReanimation` |  |
| 453CE0 | 9E | 453D20 | `LawnApp::AdvanceCrazyDaveText` |  |
| 453D80 | 2A1 | 453DC0 | `LawnApp::GetCrazyDaveText` |  |
| 454030 | 1E | 454070 | `LawnApp::CanShowAlmanac` |  |
| 454050 | 27 | 454090 | `LawnApp::CanShowStore` |  |
| 454080 | 5A | 4540C0 | `LawnApp::CanShowZenGarden` |  |
| 4540E0 | 4A | 454120 | `LawnApp::HasBeatenChallenge` |  |
| 454130 | 16 | 454170 | `LawnApp::HasFinishedAdventure` |  |
| 454150 | 1F | 454190 | `LawnApp::IsFirstTimeAdventureMode` |  |
| 454170 | 13F | 4541B0 | `LawnApp::CrazyDaveEnter` |  |
| 4542B0 | 5D | 4542F0 | `LawnApp::CrazyDaveDie` |  |
| 454310 | D4 | 454350 | `LawnApp::CrazyDaveLeave` |  |
| 4543F0 | 66 | 454430 | `LawnApp::CrazyDaveTalkIndex` |  |
| 454460 | 80 | 4544A0 | `LawnApp::CrazyDaveDoneHanding` |  |
| 4544E0 | 43 | 454520 | `LawnApp::CrazyDaveStopSound` |  |
| 454530 | 957 | 454570 | `LawnApp::CrazyDaveTalkMessage` |  |
| 454E90 | 169 | 454ED0 | `LawnApp::CrazyDaveStopTalking` |  |
| 455000 | 2A7 | 455040 | `LawnApp::UpdateCrazyDave` |  |
| 4552B0 | 377 | 4552F0 | `LawnApp::DrawCrazyDave` |  |
| 455630 | B0 | 455670 | `LawnApp::GetNumPreloadingTasks` |  |
| 4556E0 | 20C | 455720 | `LawnApp::PreloadForUser` |  |
| 4558F0 | 168 | 455930 | `LawnApp::EnforceCursor` |  |
| 455A60 | F5 | 455AA0 | `LawnApp::Pluralize` |  |
| 455B60 | 74 | 455BA0 | `LawnApp::GetNumTrophies` |  |
| 455BE0 | 29 | 455C20 | `LawnApp::TrophiesNeedForGoldSunflower` |  |
| 455C10 | 40 | 455C50 | `LawnApp::EarnedGoldTrophy` |  |
| 455C50 | 30 | 455C90 | `LawnApp::IsTrialStageLocked` |  |
| 455C80 | 141 | 455CC0 | `LawnApp::InitHook` |  |
| 455DD0 | C1 | 455E10 | `LawnApp::GetMoneyString` |  |
| 455EA0 | 171 | 455EE0 | `LawnGetCurrentLevelName` |  |
| 456020 | 1B | 456060 | `LawnApp::CanDoPinataMode` |  |
| 456040 | 1B | 456080 | `LawnApp::CanDoDanceMode` |  |
| 456060 | 18 | 4560A0 | `LawnApp::CanDoDaisyMode` |  |
| 456080 | 11 | 4560C0 | `LawnApp::PlaySample` |  |
| 4560A0 | 4C | 4560E0 | `LawnApp::SwitchScreenMode` |  |
| 4560F0 | 61 | 456130 | `std::string::clear` |  |
| 456160 | 34 | 4562A0 | `std::list<Sexy::Image*>::clear` |  |
| 4561A0 | 1D | 444B00 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::~list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>` |  |
| 4561C0 | 26 | 4561A0 | `std::list<std::string>::push_back` |  |
| 4561F0 | A8 | 4561D0 | `std::string::erase` |  |
| 4562A0 | 1A | 456280 | `std::list<Sexy::ButtonWidget*>::_Buynode` |  |
| 4562C0 | 70 | 4562E0 | `std::list<std::string>::_Buynode` |  |
| 456350 | 8E | 456370 | `std::list<std::string>::_Incsize` |  |
| 4563E0 | 27 | 456400 | `std::operator==<char,std::char_traits<char>,std::allocator<char>>` |  |
| 456410 | 4F | 456430 | `std::_Allocate<std::_List_nod<Sexy::ButtonWidget*>::_Node>` |  |
| 456460 | 52 | 456480 | `std::_Construct<std::string, std::string>` |  |
| 4564C0 | 4F | 4564E0 | `std::_Allocate<std::_List_nod<std::string>::_Node>` |  |
| 456510 | 33 | 456530 | `TodList<ReanimCacheImageVariation>::RemoveAll` |  |
| 456550 | 2D | 456570 | `std::string::compare` |  |
| 456580 | 6E | 4565A0 | `std::string::compare` |  |
| 4565F0 | 52 | 456610 | `std::_String_const_iterator<char>::_String_const_iterator<char>` |  |
| 456650 | 34 | 456670 | `std::string::begin` |  |
| 456690 | 27 | 4566B0 | `std::string::end` |  |
| 4566C0 | 3 | 4566F0 | `Sexy::EditListener::EditWidgetText` |  |
| 4566D0 | 5 | 447AE0 | `Sexy::ButtonWidget::MouseUp` |  |
| 4566E0 | 1E | 456700 | `` LawnEditWidget::`scalar deleting destructor' `` |  |
| 456700 | 31 | 456720 | `LawnEditWidget::KeyDown` |  |
| 456740 | 44 | 456760 | `LawnEditWidget::KeyChar` |  |
| 456790 | A7 | 4567B0 | `CreateEditWidget` |  |
| 456840 | 6A | 456860 | `MakeNewCheckbox` |  |
| 4568B0 | AA | 4568D0 | `GetSavedGameName` |  |
| 456960 | 75 | 456980 | `GetCurrentDaysSince2000` |  |
| 4569E0 | 3F4 | 456A80 | `LawnDialog::LawnDialog` |  |
| 456DE0 | 8A | 456EA0 | `LawnDialog::~LawnDialog` |  |
| 456E70 | 22E | 456F30 | `LawnDialog::CalcSize` |  |
| 4570A0 | 49 | 457160 | `LawnDialog::AddedToManager` |  |
| 4570F0 | 7B | 4571B0 | `LawnDialog::RemovedFromManager` |  |
| 457170 | 43 | 457230 | `LawnDialog::SetButtonDelay` |  |
| 4571C0 | 53 | 457280 | `LawnDialog::Update` |  |
| 457220 | 1A | 4572E0 | `LawnDialog::ButtonPress` |  |
| 457240 | 13 | 457300 | `LawnDialog::ButtonDepress` |  |
| 457260 | 1A | 457320 | `LawnDialog::CheckboxChecked` |  |
| 457280 | 87 | 457340 | `LawnDialog::KeyDown` |  |
| 457310 | 1CD | 4573D0 | `LawnDialog::Resize` |  |
| 4574E0 | 3F8 | 4575A0 | `LawnDialog::Draw` |  |
| 4578E0 | 42 | 4579A0 | `ReanimationWidget::ReanimationWidget` |  |
| 457930 | 1F | 4579F0 | `` ReanimationWidget::`scalar deleting destructor' `` |  |
| 457950 | 6D | 457A10 | `ReanimationWidget::~ReanimationWidget` |  |
| 4579C0 | F7 | 457A80 | `ReanimationWidget::AddReanimation` |  |
| 457AC0 | 19 | 457B80 | `ReanimationWidget::Draw` |  |
| 457AE0 | 1F | 457BA0 | `ReanimationWidget::Update` |  |
| 457B00 | 286 | 457BC0 | `GameOverDialog::GameOverDialog` |  |
| 457D90 | 1E | 456E80 | `` LawnDialog::`scalar deleting destructor' `` |  |
| 457DB0 | CA | 457E50 | `GameOverDialog::ButtonDepress` |  |
| 457E80 | 5D | 457F20 | `GameOverDialog::AddedToManager` |  |
| 457EE0 | 25 | 457F80 | `GameOverDialog::RemovedFromManager` |  |
| 457F10 | 4A | 457FB0 | `GameOverDialog::MouseDrag` |  |
| 457F60 | 1D6 | 458000 | `LawnMower::LawnMowerInitialize` |  |
| 458140 | 355 | 4581E0 | `LawnMower::UpdatePool` |  |
| 4584A0 | 19F | 458540 | `LawnMower::MowZombie` |  |
| 458640 | 398 | 4586E0 | `LawnMower::Update` |  |
| 4589E0 | 287 | 458A80 | `LawnMower::Draw` |  |
| 458C70 | 8A | 458D10 | `LawnMower::Die` |  |
| 458D00 | 103 | 458DA0 | `LawnMower::StartMower` |  |
| 458E10 | AA | 458EB0 | `LawnMower::SquishMower` |  |
| 458EC0 | 53 | 458F60 | `LawnMower::EnableSuperMower` |  |
| 458F20 | 4F | 458FC0 | `MessageWidget::ClearReanim` |  |
| 458F70 | 1C9 | 459010 | `MessageWidget::SetLabel` |  |
| 459140 | 2B3 | 4591E0 | `MessageWidget::LayoutReanimText` |  |
| 459410 | 255 | 4594B0 | `MessageWidget::Update` |  |
| 459670 | 27C | 459710 | `MessageWidget::DrawReanimatedText` |  |
| 4598F0 | 28 | 459990 | `MessageWidget::GetFont` |  |
| 459940 | 67A | 4599E0 | `MessageWidget::Draw` |  |
| 459FF0 | 29 | 45A090 | `std::string::string` |  |
| 45A020 | 70 | 45A0C0 | `GetPakPtr` |  |
| 45A090 | 60 | 45A130 | `p_fopen` |  |
| 45A0F0 | 32 | 45A190 | `p_fclose` |  |
| 45A130 | 29 | 45A1D0 | `p_fseek` |  |
| 45A160 | 26 | 45A200 | `p_ftell` |  |
| 45A190 | 2E | 45A230 | `p_fread` |  |
| 45A1C0 | 51 | 45A260 | `Music::Music` |  |
| 45A220 | 3F1 | 45A2C0 | `Music::TodLoadMusic` |  |
| 45A620 | 1DF | 45A6C0 | `Music::SetupMusicFileForTune` |  |
| 45A800 | D3 | 45A8A0 | `Music::MusicTitleScreenInit` |  |
| 45A8E0 | 135 | 45A980 | `Music::MusicInit` |  |
| 45AA20 | E2 | 45AAC0 | `Music::MusicCreditScreenInit` |  |
| 45AB10 | 65 | 45ABB0 | `Music::StopAllMusic` |  |
| 45AB80 | 47 | 45AC20 | `Music::GetBassMusicHandle` |  |
| 45ABD0 | 131 | 45AC70 | `Music::PlayFromOffset` |  |
| 45AD10 | 3C8 | 45ADB0 | `Music::PlayMusic` |  |
| 45B110 | 88 | 45B1B0 | `Music::MusicResyncChannel` |  |
| 45B1A0 | 15 | 45B240 | `Music::StartBurst` |  |
| 45B1C0 | 406 | 45B260 | `Music::UpdateMusicBurst` |  |
| 45B5D0 | D5 | 45B670 | `Music::MusicUpdate` |  |
| 45B6B0 | 1B | 45B750 | `Music::MakeSureMusicIsPlaying` |  |
| 45B6D0 | 1B3 | 45B770 | `Music::StartGameMusic` |  |
| 45B890 | 16E | 45B930 | `Music::GameMusicPause` |  |
| 45BA00 | DE | 45BAA0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::insert` |  |
| 45BAE0 | 6A | 45BB80 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::find` |  |
| 45BB50 | 94 | 45BBF0 | `std::string::rfind` |  |
| 45BBF0 | 1DC | 45BC90 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Insert` |  |
| 45BDD0 | 4C | 45BE70 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Lrotate` |  |
| 45BE20 | 50 | 45BEC0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Rrotate` |  |
| 45BE70 | 3F | 45BF10 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Buynode` |  |
| 45BEB0 | 77 | 45BF50 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::const_iterator::_Dec` |  |
| 45BF30 | 1C | 45BFD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Max` |  |
| 45BF50 | 70E | 45C050 | `NewOptionsDialog::NewOptionsDialog` |  |
| 45C660 | 1E | 45C760 | `` NewOptionsDialog::`scalar deleting destructor' `` |  |
| 45C680 | F8 | 45C780 | `NewOptionsDialog::~NewOptionsDialog` |  |
| 45C780 | B | 45C880 | `NewOptionsDialog::GetPreferredHeight` |  |
| 45C790 | 91 | 45C890 | `NewOptionsDialog::AddedToManager` |  |
| 45C830 | 91 | 45C930 | `NewOptionsDialog::RemovedFromManager` |  |
| 45C8D0 | 17D | 45C9D0 | `NewOptionsDialog::Resize` |  |
| 45CA50 | 3F4 | 45CB50 | `NewOptionsDialog::Draw` |  |
| 45CE50 | 94 | 45CF50 | `NewOptionsDialog::SliderVal` |  |
| 45CEF0 | 29F | 45CFF0 | `NewOptionsDialog::CheckboxChecked` |  |
| 45D190 | 58 | 45D290 | `NewOptionsDialog::KeyDown` |  |
| 45D1F0 | 1A | 45D2F0 | `NewOptionsDialog::ButtonPress` |  |
| 45D210 | 2E9 | 45D310 | `NewOptionsDialog::ButtonDepress` |  |
| 45D510 | 1C2 | 45D610 | `NewUserDialog::NewUserDialog` |  |
| 45D6E0 | 1E | 45D7E0 | `` NewUserDialog::`scalar deleting destructor' `` |  |
| 45D700 | 70 | 45D800 | `NewUserDialog::~NewUserDialog` |  |
| 45D770 | 10 | 433470 | `ContinueDialog::GetPreferredHeight` |  |
| 45D780 | 6B | 45D870 | `NewUserDialog::AddedToManager` |  |
| 45D7F0 | 21 | 45D8E0 | `NewUserDialog::RemovedFromManager` |  |
| 45D820 | 59 | 45D910 | `NewUserDialog::Resize` |  |
| 45D880 | 5D | 45D970 | `NewUserDialog::Draw` |  |
| 45D8E0 | 18 | 45D9D0 | `NewUserDialog::EditWidgetText` |  |
| 45D900 | 26 | 45D9F0 | `NewUserDialog::AllowChar` |  |
| 45D930 | 104 | 45DA20 | `NewUserDialog::GetName` |  |
| 45DA40 | 2C | 45DB30 | `std::string::operator[]` |  |
| 45DA70 | C53 | 45DB60 | `Plant::PlantInitialize` |  |
| 45E6D0 | 97 | 45E7C0 | `Plant::CalcRenderOrder` |  |
| 45E770 | 2A7 | 45E860 | `Plant::SetSleeping` |  |
| 45EA20 | B5 | 45EB10 | `Plant::GetDamageRangeFlags` |  |
| 45EAE0 | 21 | 45EBD0 | `Plant::IsOnHighGround` |  |
| 45EB10 | F6 | 45EC00 | `Plant::SpikeRockTakeDamage` |  |
| 45EC10 | 194 | 45ED00 | `Plant::DoRowAreaDamage` |  |
| 45EDB0 | 69 | 45EEA0 | `Plant::AddAttachedParticle` |  |
| 45EE20 | 381 | 45EF10 | `Plant::FindTargetAndFire` |  |
| 45F1B0 | 1C3 | 45F2A0 | `Plant::LaunchThreepeater` |  |
| 45F380 | 26C | 45F470 | `Plant::FindStarFruitTarget` | 不同 |
| 45F5F0 | 34 | 45F6E0 | `Plant::LaunchStarFruit` |  |
| 45F630 | 16A | 45F720 | `Plant::StarFruitFire` |  |
| 45F7B0 | E0 | 45F8A0 | `Plant::UpdateShooter` |  |
| 45F890 | 18 | 45F980 | `Plant::MakesSun` |  |
| 45F8B0 | 1C6 | 45F9A0 | `Plant::UpdateProductionPlant` |  |
| 45FA80 | FF | 45FB70 | `Plant::UpdateSunShroom` |  |
| 45FB80 | 11F | 45FC70 | `Plant::UpdateGraveBuster` |  |
| 45FCA0 | 88 | 45FD90 | `Plant::PlayBodyReanim` |  |
| 45FD30 | 239 | 45FE20 | `Plant::UpdatePotato` |  |
| 45FF70 | 2BF | 460060 | `Plant::UpdateTanglekelp` |  |
| 460230 | 47 | 460320 | `Plant::SpikeweedAttack` |  |
| 460280 | A8 | 460370 | `Plant::UpdateSpikeweed` |  |
| 460330 | 1E2 | 460420 | `Plant::UpdateScaredyShroom` |  |
| 460520 | E0 | 460610 | `Plant::UpdateTorchwood` |  |
| 460600 | E9 | 4606F0 | `Plant::DoSquashDamage` |  |
| 4606F0 | 1ED | 4607E0 | `Plant::FindSquashTarget` |  |
| 4608E0 | 3FB | 4609D0 | `Plant::UpdateSquash` |  |
| 460CE0 | 126 | 460DD0 | `Plant::UpdateDoomShroom` |  |
| 460E10 | 52 | 460F00 | `Plant::UpdateBlover` |  |
| 460E70 | 32 | 460F60 | `Plant::UpdateCoffeeBean` |  |
| 460EB0 | 79 | 460FA0 | `Plant::UpdateUmbrella` |  |
| 460F30 | 1C3 | 461020 | `Plant::UpdateCobCannon` |  |
| 461100 | 12C | 4611F0 | `Plant::UpdateCactus` |  |
| 461230 | 2AD | 461320 | `Plant::UpdateChomper` |  |
| 4614E0 | 32 | 4615D0 | `Plant::GetFreeMagnetItem` |  |
| 461520 | 6BF | 461610 | `Plant::MagnetShroomAttactItem` |  |
| 461BE0 | B5 | 461CD0 | `Plant::DrawMagnetItemsOnTop` |  |
| 461CA0 | 5FC | 461D90 | `Plant::UpdateMagnetShroom` |  |
| 4622A0 | 118 | 462390 | `Plant::FindGoldMagnetTarget` |  |
| 4623C0 | 118 | 4624B0 | `Plant::GoldMagnetFindTargets` |  |
| 4624E0 | AF | 4625D0 | `Plant::IsAGoldMagnetAboutToSuck` |  |
| 462590 | 36B | 462680 | `Plant::UpdateGoldMagnetShroom` |  |
| 462900 | 18B | 4629F0 | `Plant::RemoveEffects` |  |
| 462A90 | 153 | 462B80 | `Plant::Squish` |  |
| 462BF0 | 465 | 462CE0 | `Plant::UpdateBowling` |  |
| 463060 | 2C4 | 463150 | `Plant::UpdateAbilities` |  |
| 463330 | 43 | 463420 | `Plant::IsPartOfUpgradableTo` |  |
| 463380 | 14F | 463470 | `Plant::IsUpgradableTo` |  |
| 4634D0 | 329 | 4635C0 | `Plant::UpdateReanimColor` |  |
| 463800 | 21 | 4638F0 | `Plant::IsInPlay` |  |
| 463830 | 513 | 463920 | `Plant::UpdateReanim` |  |
| 463D50 | AA | 463E40 | `Plant::Update` |  |
| 463E00 | 38 | 463EF0 | `Plant::NotOnGround` |  |
| 463E40 | 2FF | 463F30 | `Plant::AttachBlinkAnim` |  |
| 464140 | 157 | 464230 | `Plant::DoBlink` |  |
| 4642A0 | 79 | 464390 | `Plant::EndBlink` |  |
| 464320 | 63 | 464410 | `Plant::UpdateBlink` |  |
| 464390 | 1F5 | 464480 | `Plant::AnimateNuts` |  |
| 464590 | DC | 464680 | `Plant::AnimateGarlic` |  |
| 464670 | B2 | 464760 | `Plant::AnimatePumpkin` |  |
| 464730 | 586 | 464820 | `Plant::UpdateShooting` |  |
| 464CC0 | 13F | 464DB0 | `Plant::Animate` |  |
| 464E00 | 14B | 464EF0 | `PlantFlowerPotHeightOffset` |  |
| 464F50 | 33E | 465040 | `PlantDrawHeightOffset` |  |
| 465290 | DB | 465380 | `Plant::GetPeaHeadOffset` |  |
| 465370 | 214 | 465460 | `Plant::DrawMagnetItems` |  |
| 465590 | 40B | 465680 | `Plant::DrawShadow` |  |
| 4659A0 | 618 | 465A90 | `Plant::Draw` |  |
| 465FC0 | 2D9 | 4660B0 | `Plant::DrawSeedType` |  |
| 4662A0 | 87 | 466390 | `Plant::MouseDown` |  |
| 466330 | 8A | 466420 | `Plant::IceZombies` |  |
| 4663C0 | FC | 4664B0 | `Plant::BurnRow` |  |
| 4664C0 | 9F | 4665B0 | `Plant::BlowAwayFliers` |  |
| 466560 | 4F | 466650 | `Plant::KillAllPlantsNearDoom` |  |
| 4665B0 | 4D6 | 4666A0 | `Plant::DoSpecial` |  |
| 466A90 | 118 | 466B80 | `Plant::ImitaterMorph` |  |
| 466BB0 | B0 | 466CA0 | `Plant::UpdateImitater` |  |
| 466C60 | AF | 466D50 | `Plant::CobCannonFire` |  |
| 466D10 | 756 | 466E00 | `Plant::Fire` |  |
| 4674D0 | 2F0 | 4675C0 | `Plant::FindTargetZombie` |  |
| 4677C0 | F6 | 4678B0 | `Plant::DistanceToClosestZombie` |  |
| 4678C0 | 14C | 4679B0 | `Plant::Die` |  |
| 467A10 | A9 | 467B00 | `Plant::GetCost` |  |
| 467B10 | 1AF | 467C00 | `Plant::GetNameString` |  |
| 467CC0 | 7D | 467DB0 | `Plant::GetToolTip` |  |
| 467D40 | 2E | 467E30 | `Plant::GetRefreshTime` |  |
| 467D70 | 38 | 467E60 | `Plant::IsNocturnal` |  |
| 467DB0 | 1A | 467EA0 | `Plant::IsAquatic` |  |
| 467DD0 | 2E | 467EC0 | `Plant::IsUpgrade` |  |
| 467E00 | 96 | 467EF0 | `Plant::GetPlantRect` |  |
| 467EA0 | 24A | 467F90 | `Plant::GetPlantAttackRect` |  |
| 4680F0 | 9B | 4681E0 | `Plant::PreloadPlantResources` |  |
| 468190 | 5F | 468280 | `Plant::PlayIdleAnim` |  |
| 4681F0 | 2F | 4682E0 | `Sexy::SexyVector2::Magnitude` |  |
| 468220 | 80 | 468310 | `PlayerInfo::SyncSummary` |  |
| 4682A0 | 1064 | 468390 | `PlayerInfo::SyncDetails` |  |
| 469310 | 1A1 | 469400 | `PlayerInfo::LoadDetails` | 不同 |
| 469500 | 220 | 4695F0 | `PlayerInfo::SaveDetails` |  |
| 469720 | 123 | 469810 | `PlayerInfo::DeleteUserFiles` |  |
| 469850 | C0 | 469940 | `PlayerInfo::Reset` |  |
| 469910 | 59 | 469A00 | `PottedPlant::InitializePottedPlant` |  |
| 469970 | 126 | 469A60 | `PoolEffect::PoolEffectInitialize` | 不同 |
| 469AA0 | E0 | 469BC0 | `PoolEffect::BilinearLookupFixedPoint` |  |
| 469B80 | 13E | 469CA0 | `PoolEffect::UpdateWaterEffect` |  |
| 469CC0 | 8C3 | 469DE0 | `PoolEffect::PoolEffectDraw` |  |
| 46A590 | 9C | 46A6E0 | `ProfileMgr::ProfileMgr` |  |
| 46A630 | 27 | 46A780 | `` ProfileMgr::`scalar deleting destructor' `` |  |
| 46A660 | 5 | 46A7B0 | `std::map<std::string, PlayerInfo, Sexy::StringLessNoCase>::~map<std::string, PlayerInfo, Sexy::StringLessNoCase>` |  |
| 46A670 | 30 | 46A7C0 | `ProfileMgr::GetAnyProfile` |  |
| 46A6A0 | 37 | 46A7F0 | `ProfileMgr::Clear` |  |
| 46A6E0 | 1FF | 46A830 | `ProfileMgr::SyncState` |  |
| 46A8E0 | 18A | 46AA30 | `PlayerInfo::operator=` |  |
| 46AA70 | 171 | 46ABC0 | `ProfileMgr::Load` |  |
| 46AC30 | 1E9 | 46AD80 | `ProfileMgr::Save` |  |
| 46AE20 | 71 | 46AF70 | `ProfileMgr::DeleteProfile` |  |
| 46AEA0 | 174 | 46AFF0 | `ProfileMgr::RenameProfile` |  |
| 46B020 | 43 | 46B170 | `std::pair<const std::string, PlayerInfo>::~pair<const std::string, PlayerInfo>` |  |
| 46B070 | C8 | 46B1C0 | `ProfileMgr::DeleteOldestProfile` |  |
| 46B140 | 72 | 46B290 | `ProfileMgr::GetProfile` |  |
| 46B1C0 | 1B4 | 46B310 | `ProfileMgr::AddProfile` |  |
| 46B380 | 16E | 46B4D0 | `std::map<std::string, PlayerInfo, Sexy::StringLessNoCase>::operator[]` |  |
| 46B4F0 | F5 | 46B640 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::insert` |  |
| 46B5F0 | 38F | 46B740 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::erase` |  |
| 46B980 | 61 | 46BAD0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::find` |  |
| 46B9F0 | 5F | 46BB60 | `std::pair<const std::string, PlayerInfo>::pair<const std::string, PlayerInfo>` |  |
| 46BA50 | 17E | 46BBC0 | `PlayerInfo::PlayerInfo` |  |
| 46BBD0 | 218 | 46BD40 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::insert` |  |
| 46BDF0 | 80 | 46BF60 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Erase` |  |
| 46BE70 | 1BA | 46BFE0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Insert` |  |
| 46C030 | 4F | 46C1A0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Lrotate` |  |
| 46C080 | 1F | 46C1F0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Max` |  |
| 46C0A0 | 1E | 46C210 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Min` |  |
| 46C0C0 | 53 | 46C230 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Rrotate` |  |
| 46C120 | 38 | 46C290 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Tidy` |  |
| 46C160 | C7 | 46C2D0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::erase` |  |
| 46C230 | 66 | 46C3A0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Lbound` |  |
| 46C2A0 | 81 | 46C410 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Buynode` |  |
| 46C340 | 6D | 46C4B0 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::const_iterator::_Inc` |  |
| 46C3B0 | 3D | 46C520 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Buynode` |  |
| 46C3F0 | 8D | 46C560 | `std::_Tree<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::const_iterator::_Dec` |  |
| 46C480 | 5E | 46C5F0 | `std::pair<const std::string, PlayerInfo>::pair<const std::string, PlayerInfo>` |  |
| 46C4E0 | 50 | 46C650 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, PlayerInfo, Sexy::StringLessNoCase>>::_Node>` |  |
| 46C530 | 45 | 46C6A0 | `Sexy::StringLessNoCase::operator()` |  |
| 46C580 | 3D | 46C6F0 | `FloatApproxEqual` |  |
| 46C5C0 | 362 | 46C730 | `Projectile::ProjectileInitialize` | 不同 |
| 46C930 | 18E | 46CAA0 | `Projectile::FindCollisionTargetPlant` |  |
| 46CAC0 | 105 | 46CC30 | `Projectile::PeaAboutToHitTorchwood` |  |
| 46CBD0 | 13A | 46CD40 | `Projectile::FindCollisionTarget` |  |
| 46CD10 | 20A | 46CE80 | `Projectile::CheckForCollision` |  |
| 46CF20 | 33 | 46D090 | `Projectile::CantHitHighGround` |  |
| 46CF60 | 117 | 46D0D0 | `Projectile::CheckForHighGround` |  |
| 46D080 | 3E | 46D1F0 | `Projectile::IsSplashDamage` |  |
| 46D0C0 | 76 | 46D230 | `Projectile::GetDamageFlags` |  |
| 46D140 | E0 | 46D2B0 | `Projectile::IsZombieHitBySplash` |  |
| 46D220 | F7 | 46D390 | `Projectile::DoSplashDamage` |  |
| 46D320 | 3FB | 46D490 | `Projectile::UpdateLobMotion` |  |
| 46D720 | 3D3 | 46D890 | `Projectile::UpdateNormalMotion` |  |
| 46DB00 | B6 | 46DC70 | `Projectile::UpdateMotion` |  |
| 46DBC0 | 2CA | 46DD30 | `Projectile::PlayImpactSound` |  |
| 46DE90 | 45F | 46E000 | `Projectile::DoImpact` |  |
| 46E2F0 | D6 | 46E460 | `Projectile::Update` |  |
| 46E3D0 | 372 | 46E540 | `Projectile::Draw` |  |
| 46E750 | 25C | 46E8C0 | `Projectile::DrawShadow` |  |
| 46E9B0 | 9A | 46EB20 | `Projectile::Die` |  |
| 46EA50 | E8 | 46EBC0 | `Projectile::GetProjectileRect` |  |
| 46EB40 | 146 | 46ECB0 | `Projectile::ConvertToFireball` |  |
| 46EC90 | 74 | 46EE00 | `Projectile::ConvertToPea` |  |
| 46ED10 | 7A | 46EE80 | `Sexy::SexyVector2::Normalize` |  |
| 46ED90 | 1F7 | 46EF00 | `ReanimatorCache::UpdateReanimationForVariation` |  |
| 46EF90 | 177 | 46F100 | `ReanimatorCache::DrawReanimatorFrame` |  |
| 46F110 | A7 | 46F280 | `ReanimatorCache::MakeBlankMemoryImage` |  |
| 46F1C0 | 20F | 46F330 | `ReanimatorCache::MakeCachedMowerFrame` |  |
| 46F3E0 | 344 | 46F550 | `ReanimatorCache::MakeCachedPlantFrame` |  |
| 46F730 | 51A | 46F8A0 | `ReanimatorCache::MakeCachedZombieFrame` |  |
| 46FC50 | 103 | 46FDC0 | `ReanimatorCache::ReanimatorCacheInitialize` |  |
| 46FD60 | D2 | 46FED0 | `ReanimatorCache::ReanimatorCacheDispose` |  |
| 46FE40 | 156 | 46FFB0 | `ReanimatorCache::DrawCachedPlant` |  |
| 46FFA0 | 5B | 470110 | `ReanimatorCache::DrawCachedMower` |  |
| 470000 | 4E | 470170 | `ReanimatorCache::DrawCachedZombie` |  |
| 470050 | 87 | 4701C0 | `TodList<ReanimCacheImageVariation>::AddHead` |  |
| 4700E0 | 34 | 470250 | `ReanimAtlas::ReanimAtlas` |  |
| 470120 | A7 | 470290 | `ReanimAtlasMakeBlankMemoryImage` |  |
| 4701D0 | 30 | 470340 | `sSortByNonIncreasingHeight` |  |
| 470200 | AF | 470370 | `ReanimAtlas::PickAtlasWidth` |  |
| 4702B0 | 93 | 470420 | `ReanimAtlas::ImageFits` |  |
| 470350 | BF | 4704C0 | `ReanimAtlas::ImageFindPlaceOnSide` |  |
| 470410 | F5 | 470580 | `ReanimAtlas::ArrangeImages` |  |
| 470510 | 243 | 470680 | `ReanimAtlas::ReanimAtlasCreate` |  |
| 470760 | 143 | 4708D0 | `std::_Sort<ReanimAtlasImage*, int, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 4708B0 | 43F | 470A20 | `std::_Unguarded_partition<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 470CF0 | 8E | 470E60 | `std::_Insertion_sort<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 470D80 | 1C5 | 470EF0 | `std::_Median<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 470F50 | 4F | 4710C0 | `std::iter_swap<ReanimAtlasImage*, ReanimAtlasImage*>` |  |
| 470FA0 | 71 | 471110 | `std::_Make_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 471020 | 82 | 471190 | `std::_Sort_heap<ReanimAtlasImage*, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 4710B0 | D0 | 471220 | `std::_Adjust_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 471180 | 9D | 4712F0 | `std::_Push_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 471220 | 132 | 471390 | `std::_Rotate<ReanimAtlasImage*, int, ReanimAtlasImage>` |  |
| 471360 | 6B | 4714D0 | `std::_Pop_heap<ReanimAtlasImage*, int, ReanimAtlasImage, bool (__cdecl*)(ReanimAtlasImage const&,ReanimAtlasImage const&)>` |  |
| 4713D0 | 2D | 471540 | `ReanimatorTransform::ReanimatorTransform` |  |
| 471400 | 38 | 471570 | `ReanimatorTransformConstructor` |  |
| 471440 | 1A | 4715B0 | `ReanimatorTrackConstructor` |  |
| 471460 | 1F | 4715D0 | `ReanimatorDefinitionConstructor` |  |
| 471480 | 1D5 | 4715F0 | `ReanimationLoadDefinition` |  |
| 471660 | B3 | 4717D0 | `ReanimationFreeDefinition` |  |
| 471720 | 85 | 471890 | `ReanimatorTrackInstance::ReanimatorTrackInstance` |  |
| 4717B0 | F8 | 471920 | `Reanimation::Reanimation` |  |
| 4718B0 | 35 | 471A20 | `Reanimation::~Reanimation` |  |
| 4718F0 | 2F | 471A60 | `Reanimation::ReanimationInitializeType` |  |
| 471920 | 70 | 471A90 | `ReanimationCreateAtlas` |  |
| 471990 | B5 | 471B00 | `Reanimation::ReanimationInitialize` |  |
| 471A50 | 285 | 471BC0 | `Reanimation::Update` |  |
| 471CE0 | 13E | 471E50 | `BlendTransform` |  |
| 471E20 | 8D | 471F90 | `Reanimation::GetCurrentTransform` |  |
| 471EB0 | D0 | 472020 | `Reanimation::GetTransformAtTime` |  |
| 471F80 | 9C | 4720F0 | `Reanimation::MatrixFromTransform` |  |
| 472020 | 21A | 472190 | `Reanimation::ReanimBltMatrix` |  |
| 472240 | 7B2 | 4723B0 | `Reanimation::DrawTrack` |  |
| 472A00 | 86 | 472B70 | `Reanimation::GetCurrentTrackImage` |  |
| 472A90 | 18D | 472C00 | `Reanimation::GetTrackMatrix` |  |
| 472C20 | A5 | 472D90 | `Reanimation::GetFrameTime` |  |
| 472CD0 | E1 | 472E40 | `Reanimation::DrawRenderGroup` |  |
| 472DC0 | 44 | 472F30 | `Reanimation::FindTrackIndex` |  |
| 472E10 | 50 | 472F80 | `Reanimation::AttachToAnotherReanimation` |  |
| 472E60 | 91 | 472FD0 | `Reanimation::GetTrackBasePoseMatrix` |  |
| 472F00 | 93 | 473070 | `Reanimation::AttachParticleToTrack` |  |
| 472FA0 | C0 | 473110 | `Reanimation::GetAttachmentOverlayMatrix` |  |
| 473060 | AA | 4731D0 | `Reanimation::GetFramesForLayer` |  |
| 473110 | 39 | 473280 | `Reanimation::SetFramesForLayer` |  |
| 473150 | 44 | 4732C0 | `Reanimation::TrackExists` |  |
| 4731A0 | D5 | 473310 | `Reanimation::StartBlend` |  |
| 473280 | 7E | 4733F0 | `Reanimation::ReanimationDie` |  |
| 473300 | 18 | 473470 | `Reanimation::GetImageOverride` |  |
| 473320 | 1E | 473490 | `Reanimation::SetImageOverride` |  |
| 473340 | 44 | 4734B0 | `Reanimation::SetTruncateDisappearingFrames` |  |
| 473390 | 86 | 473500 | `ReanimationHolder::~ReanimationHolder` |  |
| 473420 | 46 | 473590 | `ReanimationHolder::AllocReanimation` |  |
| 473470 | 150 | 4735E0 | `ReanimatorEnsureDefinitionLoaded` | 不同 |
| 4735C0 | FA | 473750 | `ReanimatorLoadDefinitions` | 不同 |
| 4736C0 | 59 | 473870 | `ReanimatorFreeDefinitions` |  |
| 473720 | 53 | 4738D0 | `Reanimation::GetTrackVelocity` |  |
| 473780 | 4A | 473930 | `Reanimation::IsTrackShowing` |  |
| 4737D0 | 57 | 473980 | `Reanimation::ShowOnlyTrack` |  |
| 473830 | 52 | 4739E0 | `Reanimation::AssignRenderGroupToTrack` |  |
| 473890 | 92 | 473A40 | `Reanimation::AssignRenderGroupToPrefix` |  |
| 473930 | 86 | 473AE0 | `Reanimation::PropogateColorToAttachments` |  |
| 4739C0 | 79 | 473B70 | `Reanimation::ShouldTriggerTimedEvent` |  |
| 473A40 | 6A | 473BF0 | `Reanimation::PlayReanim` |  |
| 473AB0 | 24D | 473C60 | `Reanimation::ParseAttacherTrack` |  |
| 473D00 | 1F8 | 473EB0 | `Reanimation::AttacherSynchWalkSpeed` |  |
| 473F00 | 4FA | 4740B0 | `Reanimation::UpdateAttacherTrack` |  |
| 474400 | 31 | 4745B0 | `Reanimation::IsAnimPlaying` |  |
| 474440 | 54 | 4745F0 | `Reanimation::FindSubReanim` |  |
| 4744A0 | 2E | 474650 | `DataArray<Reanimation>::~DataArray<Reanimation>` |  |
| 4744D0 | 74 | 474680 | `DataArray<Reanimation>::DataArrayAlloc` |  |
| 474550 | 26 | 46A6B0 | `_floorf` |  |
| 474580 | 34E | 474700 | `Sexy::ExtractResourcesByName` |  |
| 4748D0 | 8 | 474A50 | `std::map<std::string, int>::~map<std::string, int>` |  |
| 4748E0 | 693 | 474A60 | `Sexy::ExtractDelayLoad_AlmanacResources` |  |
| 474F90 | 99 | 475110 | `Sexy::ExtractDelayLoad_AwardScreenResources` |  |
| 475050 | 14D | 4751D0 | `Sexy::ExtractDelayLoad_Background1Resources` |  |
| 4751C0 | 14D | 475340 | `Sexy::ExtractDelayLoad_Background2Resources` |  |
| 475330 | 14D | 4754B0 | `Sexy::ExtractDelayLoad_Background3Resources` |  |
| 4754A0 | 201 | 475620 | `Sexy::ExtractDelayLoad_Background4Resources` |  |
| 4756C0 | F3 | 475840 | `Sexy::ExtractDelayLoad_Background5Resources` |  |
| 4757D0 | F3 | 475950 | `Sexy::ExtractDelayLoad_Background6Resources` |  |
| 4758E0 | 14D | 475A60 | `Sexy::ExtractDelayLoad_BackgroundUnsoddedResources` |  |
| 475A50 | 30F | 475BD0 | `Sexy::ExtractDelayLoad_ChallengeScreenResources` |  |
| 475D80 | 454 | 475F00 | `Sexy::ExtractDelayLoad_CreditsResources` |  |
| 4761F0 | 99 | 476370 | `Sexy::ExtractDelayLoad_GreenHouseGardenResources` |  |
| 4762B0 | 99 | 476430 | `Sexy::ExtractDelayLoad_GreenHouseOverlayResources` |  |
| 476370 | 99 | 4764F0 | `Sexy::ExtractDelayLoad_MushroomGardenResources` |  |
| 476430 | 8AF | 4765B0 | `Sexy::ExtractDelayLoad_StoreResources` |  |
| 476D00 | 8 | 476E80 | `Sexy::ExtractDelayLoad_TreeOfWisdomResources` |  |
| 476D10 | 99 | 476E90 | `Sexy::ExtractDelayLoad_ZombieFinalNoteResources` |  |
| 476DD0 | 99 | 476F50 | `Sexy::ExtractDelayLoad_ZombieNoteResources` |  |
| 476E90 | 99 | 477010 | `Sexy::ExtractDelayLoad_ZombieNote1Resources` |  |
| 476F50 | 99 | 4770D0 | `Sexy::ExtractDelayLoad_ZombieNote2Resources` |  |
| 477010 | 99 | 477190 | `Sexy::ExtractDelayLoad_ZombieNote3Resources` |  |
| 4770D0 | 99 | 477250 | `Sexy::ExtractDelayLoad_ZombieNote4Resources` |  |
| 477190 | 99 | 477310 | `Sexy::ExtractDelayLoad_ZombieNoteHelpResources` |  |
| 477250 | 14D | 4773D0 | `Sexy::ExtractDelayLoad_ZombiquariumResources` |  |
| 4773C0 | 14D | 477540 | `Sexy::ExtractInitResources` |  |
| 477530 | 313 | 4776B0 | `Sexy::ExtractLoaderBarResources` |  |
| 477860 | 548 | 4779E0 | `Sexy::ExtractLoadingFontsResources` |  |
| 477DD0 | 5A2B | 477F50 | `Sexy::ExtractLoadingImagesResources` |  |
| 47D820 | 21F9 | 47D9A0 | `Sexy::ExtractLoadingSoundsResources` |  |
| 47FA40 | 14F | 47FBC0 | `GetIdByVariable` |  |
| 47FB90 | 78 | 47FD10 | `std::_Tree<std::_Tmap_traits<std::string, int>>::find` |  |
| 47FC10 | 7B | 47FD90 | `std::map<int, int>::operator[]` |  |
| 47FC90 | 35 | 47FE10 | `std::_Tree<std::_Tmap_traits<int, int>>::clear` |  |
| 47FCD0 | 73 | 47FE50 | `std::_Tree<std::_Tmap_traits<int, int>>::find` |  |
| 47FD50 | 28 | 47FED0 | `std::less<std::string>::operator()` |  |
| 47FD80 | 38 | 47FF00 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Tidy` |  |
| 47FDC0 | 1C6 | 47FF40 | `std::_Tree<std::_Tmap_traits<int, int>>::insert` |  |
| 47FF90 | 37 | 480110 | `std::_Tree<std::_Tmap_traits<int, int>>::lower_bound` |  |
| 47FFD0 | 35 | 4428A0 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::_Erase` |  |
| 480010 | 46 | 480150 | `std::_Tree<std::_Tmap_traits<int, int>>::_Tidy` |  |
| 480060 | 15F | 4801A0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::insert` |  |
| 4801C0 | C7 | 480300 | `std::_Tree<std::_Tmap_traits<std::string, int>>::erase` |  |
| 480290 | 1DC | 4803D0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Insert` | 不同 |
| 480470 | 8A | 4805C0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Lbound` |  |
| 480500 | B2 | 480650 | `std::_Tree<std::_Tmap_traits<int, int>>::insert` |  |
| 4805C0 | B7 | 480710 | `std::_Tree<std::_Tmap_traits<int, int>>::erase` |  |
| 480680 | 212 | 4807D0 | `std::_Tree<std::_Tmap_traits<int, int>>::_Insert` |  |
| 4808A0 | 2FE | 4809F0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::erase` | 不同 |
| 480BA0 | 4C | 5149F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Lrotate` |  |
| 480BF0 | 37 | 480CD0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Buynode` |  |
| 480C30 | 96 | 480D10 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Buynode` | 不同 |
| 480CE0 | 2C2 | 480DC0 | `std::_Tree<std::_Tmap_traits<int, int>>::erase` |  |
| 480FB0 | 45 | 481090 | `std::_Tree<std::_Tmap_traits<int, int>>::_Lrotate` |  |
| 481000 | 49 | 4810E0 | `std::_Tree<std::_Tmap_traits<int, int>>::_Rrotate` |  |
| 481050 | 38 | 443430 | `std::_Tree<std::_Tmap_traits<int, int>>::_Buynode` |  |
| 481090 | 56 | 481170 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Erase` |  |
| 4810F0 | 77 | 481210 | `std::_Tree<std::_Tmap_traits<std::string, int>>::const_iterator::_Dec` |  |
| 481170 | 61 | 481290 | `std::_Tree<std::_Tmap_traits<std::string, int>>::const_iterator::_Inc` |  |
| 4811E0 | 4E | 514E50 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Node>` |  |
| 481230 | 9A | 4813D0 | `SaveGameContext::SyncBytes` |  |
| 4812D0 | 46 | 481470 | `SaveGameContext::SyncInt` |  |
| 481320 | 9C | 4814C0 | `SaveGameContext::SyncReanimationDef` |  |
| 4813C0 | 89 | 481560 | `SaveGameContext::SyncParticleDef` |  |
| 481450 | 91 | 4815F0 | `SaveGameContext::SyncTrailDef` |  |
| 4814F0 | 76 | 481690 | `SaveGameContext::SyncImage` |  |
| 481570 | AA | 481710 | `SyncDataIDList` |  |
| 481620 | BB | 4817C0 | `SyncParticleEmitter` |  |
| 4816E0 | 6D | 481880 | `SyncParticleSystem` |  |
| 481750 | DE | 4818F0 | `SyncReanimation` |  |
| 481830 | 30C | 4819D0 | `SyncBoard` |  |
| 481B40 | 2FC | 481CE0 | `FixBoardAfterLoad` |  |
| 481E40 | DC | 481FE0 | `LawnLoadGame` |  |
| 481F20 | 5 | 4820C0 | `SaveGameContext::~SaveGameContext` |  |
| 481F30 | B5 | 4820D0 | `LawnSaveGame` |  |
| 481FF0 | EE | 482190 | `SyncDataArray<Zombie>` |  |
| 4820E0 | EE | 482280 | `SyncDataArray<Plant>` |  |
| 4821D0 | EE | 482370 | `SyncDataArray<Projectile>` |  |
| 4822C0 | EE | 482460 | `SyncDataArray<Coin>` |  |
| 4823B0 | F1 | 482550 | `SyncDataArray<LawnMower>` |  |
| 4824B0 | EE | 482650 | `SyncDataArray<GridItem>` |  |
| 4825A0 | EB | 482740 | `SyncDataArray<TodParticleSystem>` |  |
| 482690 | EE | 482830 | `SyncDataArray<TodParticleEmitter>` |  |
| 482780 | EE | 482920 | `SyncDataArray<TodParticle>` |  |
| 482870 | EE | 482A10 | `SyncDataArray<Attachment>` |  |
| 482960 | 1D9 | 482B00 | `ImitaterDialog::ImitaterDialog` |  |
| 482B40 | 4A | 482CE0 | `` ImitaterDialog::`scalar deleting destructor' `` |  |
| 482B90 | 9B | 482D30 | `ImitaterDialog::SeedHitTest` |  |
| 482C30 | 7A | 482DD0 | `ImitaterDialog::UpdateCursor` |  |
| 482CB0 | 15 | 482E50 | `ImitaterDialog::Update` |  |
| 482CD0 | 43 | 482E70 | `ImitaterDialog::GetSeedPosition` |  |
| 482D20 | 16A | 482EC0 | `ImitaterDialog::Draw` |  |
| 482E90 | 233 | 483030 | `ImitaterDialog::ShowToolTip` |  |
| 4830D0 | FF | 483270 | `ImitaterDialog::MouseDown` |  |
| 4831D0 | BCF | 483380 | `SeedChooserScreen::SeedChooserScreen` |  |
| 483DA0 | 1E | 483F50 | `` SeedChooserScreen::`scalar deleting destructor' `` |  |
| 483DC0 | 2AB | 483F70 | `SeedChooserScreen::CrazyDavePickSeeds` |  |
| 484070 | 1D6 | 484220 | `SeedChooserScreen::Has7Rows` |  |
| 484250 | 71 | 484400 | `SeedChooserScreen::GetSeedPositionInChooser` |  |
| 4842D0 | 41 | 484480 | `SeedChooserScreen::GetSeedPositionInBank` |  |
| 484320 | 10B | 4844D0 | `SeedChooserScreen::~SeedChooserScreen` |  |
| 484430 | 34 | 4845E0 | `SeedChooserScreen::SeedNotRecommendedToPick` |  |
| 484470 | 1F | 484620 | `SeedChooserScreen::SeedNotAllowedToPick` |  |
| 484490 | 41 | 484640 | `SeedChooserScreen::SeedNotAllowedDuringTrial` |  |
| 4844E0 | 59F | 484690 | `SeedChooserScreen::Draw` |  |
| 484A80 | 396 | 484C30 | `SeedChooserScreen::UpdateViewLawn` |  |
| 484E20 | 69 | 484FD0 | `SeedChooserScreen::LandFlyingSeed` |  |
| 484E90 | 151 | 485040 | `SeedChooserScreen::UpdateCursor` |  |
| 484FF0 | 19D | 4851A0 | `SeedChooserScreen::Update` |  |
| 485190 | 29 | 485340 | `SeedChooserScreen::DisplayRepickWarningDialog` |  |
| 4851C0 | 54 | 485370 | `SeedChooserScreen::FlyersAreComing` |  |
| 485220 | 4E | 4853D0 | `SeedChooserScreen::FlyProtectionCurrentlyPlanted` |  |
| 485270 | 1D9 | 485420 | `SeedChooserScreen::CheckSeedUpgrade` |  |
| 485450 | 3A4 | 485600 | `SeedChooserScreen::OnStartButton` |  |
| 485800 | 1F8 | 4859B0 | `SeedChooserScreen::PickRandomSeeds` |  |
| 485A00 | 1D0 | 485BB0 | `SeedChooserScreen::ButtonDepress` |  |
| 485BD0 | 96 | 485D80 | `SeedChooserScreen::SeedHitTest` |  |
| 485C70 | 62 | 485E20 | `SeedChooserScreen::FindSeedInBank` |  |
| 485CE0 | 19B | 485E90 | `SeedChooserScreen::ClickedSeedInBank` |  |
| 485E80 | 11C | 486030 | `SeedChooserScreen::ClickedSeedInChooser` |  |
| 485FA0 | 4A8 | 486150 | `SeedChooserScreen::ShowToolTip` |  |
| 486450 | 26 | 486600 | `SeedChooserScreen::CancelLawnView` |  |
| 486480 | A7 | 486630 | `SeedChooserScreen::MouseUp` |  |
| 486530 | 8C | 4866E0 | `SeedChooserScreen::UpdateImitaterButton` |  |
| 4865C0 | 56A | 486770 | `SeedChooserScreen::MouseDown` |  |
| 486B30 | 33 | 486CE0 | `SeedChooserScreen::PickedPlantType` |  |
| 486B70 | 15C | 486D20 | `SeedChooserScreen::CloseSeedChooser` |  |
| 486CD0 | 14 | 486E80 | `SeedChooserScreen::KeyDown` |  |
| 486CF0 | 68 | 486EA0 | `SeedChooserScreen::KeyChar` |  |
| 486D60 | 154 | 486F10 | `SeedChooserScreen::UpdateAfterPurchase` |  |
| 486EC0 | 113 | 487070 | `SeedPacket::PickNextSlotMachineSeed` |  |
| 486FE0 | BF | 487190 | `SeedPacket::FlashIfReady` |  |
| 4870A0 | 12A | 487250 | `SeedPacket::Update` |  |
| 4871D0 | 36E | 487380 | `SeedPacketDrawSeed` |  |
| 487540 | B2C | 4876F0 | `DrawSeedPacket` |  |
| 488070 | 2DA | 488220 | `SeedPacket::Draw` |  |
| 488350 | 8F | 488500 | `SeedPacket::CanPickUp` |  |
| 4883E0 | 92B | 488590 | `SeedPacket::MouseDown` |  |
| 488D10 | C4 | 488EC0 | `SeedPacket::WasPlanted` |  |
| 488DE0 | 63 | 488F90 | `SeedPacket::MouseHitTest` |  |
| 488E50 | 622 | 489000 | `SeedBank::SeedBank` |  |
| 489480 | 33B | 489630 | `SeedBank::Draw` |  |
| 4897C0 | A1 | 489970 | `SeedBank::MouseHitTest` |  |
| 489870 | 2B | 489A20 | `SeedBank::ContainsPoint` |  |
| 4898A0 | 6E | 489A50 | `SeedBank::AddSeed` |  |
| 489910 | 55 | 489AC0 | `SeedBank::RemoveSeed` |  |
| 489970 | 22 | 489B20 | `SeedBank::GetNumSeedsOnConveyorBelt` |  |
| 4899A0 | 113 | 489B50 | `SeedPacket::SetPacketType` |  |
| 489AC0 | 53 | 489C70 | `SeedBank::UpdateConveyorBelt` |  |
| 489B20 | 78 | 489CD0 | `SeedBank::UpdateWidth` |  |
| 489BA0 | 4F | 489D50 | `SeedBank::RefreshAllPackets` |  |
| 489BF0 | 862 | 489DA0 | `StoreScreen::StoreScreen` |  |
| 48A460 | 1E | 48A610 | `` StoreScreen::`scalar deleting destructor' `` |  |
| 48A480 | 125 | 48A630 | `StoreScreen::~StoreScreen` |  |
| 48A5B0 | 168 | 48A760 | `StoreScreen::GetStoreItemType` |  |
| 48A720 | 61 | 48A8D0 | `StoreScreen::IsFullVersionOnly` |  |
| 48A790 | 86 | 48A940 | `StoreScreen::IsComingSoon` |  |
| 48A820 | FB | 48A9D0 | `StoreScreen::IsItemSoldOut` |  |
| 48A920 | 178 | 48AAD0 | `StoreScreen::IsItemUnavailable` |  |
| 48AAA0 | 520 | 48AC50 | `StoreScreen::DrawItemIcon` |  |
| 48AFC0 | 34E | 48B170 | `StoreScreen::DrawItem` |  |
| 48B310 | 56B | 48B4C0 | `StoreScreen::Draw` |  |
| 48B880 | 6E | 48BA30 | `StoreScreen::DrawOverlay` |  |
| 48B8F0 | 25 | 48BAA0 | `StoreScreen::SetBubbleText` |  |
| 48B920 | 2D5 | 48BAD0 | `StoreScreen::UpdateMouse` |  |
| 48BC80 | 121 | 48BE30 | `StoreScreen::StorePreLoad` |  |
| 48BDB0 | 3F0 | 48BF60 | `StoreScreen::Update` |  |
| 48C1A0 | 51 | 48C350 | `StoreScreen::AddedToManager` |  |
| 48C200 | 5E | 48C3B0 | `StoreScreen::RemovedFromManager` |  |
| 48C260 | 2B | 48C410 | `StoreScreen::ButtonPress` |  |
| 48C290 | 88 | 48C440 | `StoreScreen::IsPageShown` |  |
| 48C320 | 112 | 48C4D0 | `StoreScreen::ButtonDepress` |  |
| 48C440 | 21 | 48C5F0 | `StoreScreen::KeyChar` |  |
| 48C470 | A4 | 48C620 | `StoreScreen::GetItemCost` |  |
| 48C590 | 804 | 48C740 | `StoreScreen::PurchaseItem` |  |
| 48CDA0 | 1DD | 48CF50 | `StoreScreen::AdvanceCrazyDaveDialog` |  |
| 48CF80 | 1AC | 48D130 | `StoreScreen::MouseDown` |  |
| 48D130 | BB | 48D2E0 | `StoreScreen::EnableButtons` |  |
| 48D1F0 | 10A | 48D3A0 | `StoreScreen::SetupForIntro` |  |
| 48D300 | 1F4 | 48D4B0 | `TitleScreen::TitleScreen` |  |
| 48D500 | 1E | 48D6B0 | `` TitleScreen::`scalar deleting destructor' `` |  |
| 48D520 | 5E | 48D6D0 | `TitleScreen::~TitleScreen` |  |
| 48D580 | 574 | 48D730 | `TitleScreen::Draw` |  |
| 48DB00 | 8EB | 48DCB0 | `TitleScreen::Update` |  |
| 48E3F0 | 23 | 48E5A0 | `TitleScreen::AddedToManager` |  |
| 48E420 | 23 | 48E5D0 | `TitleScreen::RemovedFromManager` |  |
| 48E450 | 17 | 48E600 | `TitleScreen::ButtonPress` |  |
| 48E470 | 25 | 48E620 | `TitleScreen::ButtonDepress` |  |
| 48E4A0 | 37 | 48E650 | `TitleScreen::MouseDown` |  |
| 48E4E0 | 5D | 48E690 | `TitleScreen::KeyDown` |  |
| 48E540 | A02 | 4A59B0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |  |
| 48EF50 | 12C5 | 48E6F0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |  |
| 490220 | F53 | 48F9C0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |  |
| 491180 | 1872 | 490920 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |  |
| 492A00 | 17C1 | 4921A0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |  |
| 4941D0 | 2236 | 493970 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |  |
| 496410 | 18CE | 495BB0 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |  |
| 497CE0 | 2346 | 497480 | `TodDrawTriangle_8888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |  |
| 49A030 | E3B | 4997D0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |  |
| 49AE70 | 1674 | 49A610 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |  |
| 49C4F0 | F19 | 49BC90 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |  |
| 49D410 | 1841 | 49CBB0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |  |
| 49EC60 | 180C | 49E400 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |  |
| 4A0470 | 21DF | 49FC10 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |  |
| 4A2650 | 1915 | 4A1DF0 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |  |
| 4A3F70 | 2293 | 4A3710 | `TodDrawTriangle_8888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |  |
| 4A6210 | D09 | 4A63C0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |  |
| 4A6F20 | C96 | 4A70D0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND0_ADDITIVE` |  |
| 4A7BC0 | 16B7 | 4A7D70 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |  |
| 4A9280 | 166D | 4A9430 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD0_GLOB1_BLEND1_ADDITIVE` |  |
| 4AA8F0 | 15F1 | 4AAAA0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |  |
| 4ABEF0 | 14E8 | 4AC0A0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND0_ADDITIVE` |  |
| 4AD3E0 | 2042 | 4AD590 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |  |
| 4AF430 | 1F97 | 4AF5E0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB0_BLEND1_ADDITIVE` |  |
| 4B13D0 | 16CE | 4B1580 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |  |
| 4B2AA0 | 1671 | 4B2C50 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND0_ADDITIVE` |  |
| 4B4120 | 2118 | 4B42D0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |  |
| 4B6240 | 2100 | 4B63F0 | `TodDrawTriangle_0888_TEX1_TALPHA0_MOD1_GLOB1_BLEND1_ADDITIVE` |  |
| 4B8340 | C6F | 4B84F0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |  |
| 4B8FB0 | BCF | 4B9160 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND0_ADDITIVE` |  |
| 4B9B80 | 14C7 | 4B9D30 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |  |
| 4BB050 | 1470 | 4BB200 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB0_BLEND1_ADDITIVE` |  |
| 4BC4C0 | D05 | 4BC670 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |  |
| 4BD1D0 | CBD | 4BD380 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND0_ADDITIVE` |  |
| 4BDE90 | 16C1 | 4BE040 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |  |
| 4BF560 | 164A | 4BF710 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD0_GLOB1_BLEND1_ADDITIVE` |  |
| 4C0BB0 | 161C | 4C0D60 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |  |
| 4C21D0 | 153A | 4C2380 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND0_ADDITIVE` |  |
| 4C3710 | 2047 | 4C38C0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |  |
| 4C5760 | 1EAE | 4C5910 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB0_BLEND1_ADDITIVE` |  |
| 4C7610 | 1701 | 4C77C0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |  |
| 4C8D20 | 16A2 | 4C8ED0 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND0_ADDITIVE` |  |
| 4CA3D0 | 2178 | 4CA580 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |  |
| 4CC550 | 1FF9 | 4CC700 | `TodDrawTriangle_0888_TEX1_TALPHA1_MOD1_GLOB1_BLEND1_ADDITIVE` |  |
| 4CE550 | A66 | 4CE700 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |  |
| 4CEFC0 | 1384 | 4CF170 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |  |
| 4D0350 | E48 | 4D0500 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |  |
| 4D11A0 | D5B | 4D1350 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND0_ADDITIVE` |  |
| 4D1F00 | 17C7 | 4D20B0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |  |
| 4D36D0 | 16B4 | 4D3880 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD0_GLOB1_BLEND1_ADDITIVE` |  |
| 4D4D90 | 172B | 4D4F40 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |  |
| 4D64C0 | 15A9 | 4D6670 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND0_ADDITIVE` |  |
| 4D7A70 | 21A7 | 4D7C20 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |  |
| 4D9C20 | 2015 | 4D9DD0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB0_BLEND1_ADDITIVE` |  |
| 4DBC40 | 183B | 4DBDF0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |  |
| 4DD480 | 1704 | 4DD630 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND0_ADDITIVE` |  |
| 4DEB90 | 228E | 4DED40 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |  |
| 4E0E20 | 2175 | 4E0FD0 | `TodDrawTriangle_0565_TEX1_TALPHA0_MOD1_GLOB1_BLEND1_ADDITIVE` |  |
| 4E2FA0 | D7C | 4E3150 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |  |
| 4E3D20 | CB5 | 4E3ED0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND0_ADDITIVE` |  |
| 4E49E0 | 1608 | 4E4B90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |  |
| 4E5FF0 | 151B | 4E61A0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB0_BLEND1_ADDITIVE` |  |
| 4E7510 | E4B | 4E76C0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |  |
| 4E8360 | D95 | 4E8510 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND0_ADDITIVE` |  |
| 4E9100 | 17DC | 4E92B0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |  |
| 4EA8E0 | 16E0 | 4EAA90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD0_GLOB1_BLEND1_ADDITIVE` |  |
| 4EBFC0 | 176E | 4EC170 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |  |
| 4ED730 | 1584 | 4ED8E0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND0_ADDITIVE` |  |
| 4EECC0 | 21C4 | 4EEE70 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |  |
| 4F0E90 | 1F69 | 4F1040 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB0_BLEND1_ADDITIVE` |  |
| 4F2E00 | 1864 | 4F2FB0 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |  |
| 4F4670 | 1765 | 4F4820 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND0_ADDITIVE` |  |
| 4F5DE0 | 2285 | 4F5F90 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |  |
| 4F8070 | 205D | 4F8220 | `TodDrawTriangle_0565_TEX1_TALPHA1_MOD1_GLOB1_BLEND1_ADDITIVE` |  |
| 4FA0D0 | A66 | 4FA280 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB0_BLEND0` |  |
| 4FAB40 | 1384 | 4FACF0 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB0_BLEND1` |  |
| 4FBED0 | DC3 | 4FC080 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB1_BLEND0` |  |
| 4FCCA0 | 1702 | 4FCE50 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD0_GLOB1_BLEND1` |  |
| 4FE3B0 | 1617 | 4FE560 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB0_BLEND0` |  |
| 4FF9D0 | 20F4 | 4FFB80 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB0_BLEND1` |  |
| 501AD0 | 1706 | 501C80 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB1_BLEND0` |  |
| 5031E0 | 213E | 503390 | `TodDrawTriangle_0555_TEX1_TALPHA0_MOD1_GLOB1_BLEND1` |  |
| 505320 | D06 | 5054D0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB0_BLEND0` |  |
| 506030 | 1529 | 5061E0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB0_BLEND1` |  |
| 507560 | D9F | 507710 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB1_BLEND0` |  |
| 508300 | 171C | 5084B0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD0_GLOB1_BLEND1` |  |
| 509A20 | 165B | 509BD0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB0_BLEND0` |  |
| 50B080 | 20B9 | 50B230 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB0_BLEND1` |  |
| 50D140 | 1715 | 50D2F0 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB1_BLEND0` |  |
| 50E860 | 21A3 | 50EA10 | `TodDrawTriangle_0555_TEX1_TALPHA1_MOD1_GLOB1_BLEND1` |  |
| 510A10 | 5DB | 510BC0 | `Tod_SWTri_AddAllDrawTriFuncs` |  |
| 510FF0 | A6 | 5111A0 | `Sexy::ResourceManager::BaseRes::~BaseRes` |  |
| 5110A0 | 94 | 511250 | `Sexy::ResourceManager::ImageRes::ImageRes` |  |
| 511140 | 1E | 5112F0 | `` Sexy::ResourceManager::BaseRes::`scalar deleting destructor' `` |  |
| 511160 | 1F | 511310 | `` Sexy::ResourceManager::ImageRes::`scalar deleting destructor' `` |  |
| 511180 | 81 | 511330 | `Sexy::ResourceManager::BaseRes::BaseRes` |  |
| 511210 | 114 | 5113C0 | `Sexy::ResourceManager::ImageRes::~ImageRes` |  |
| 511330 | 2C | 5114E0 | `TodGetCurrentLevelName` |  |
| 511360 | 3 | 511510 | `TodAppHasUsedCheatKeys` |  |
| 511370 | 47 | 511520 | `TodPickArrayItemFromWeightedArray` |  |
| 5113C0 | 4A | 511570 | `TodPickFromWeightedGridArray` |  |
| 511410 | E6 | 5115C0 | `TodCalcSmoothWeight` |  |
| 511500 | 133 | 5116B0 | `TodPickFromSmoothArray` |  |
| 511640 | CB | 5117F0 | `TodUpdateSmoothArrayPick` |  |
| 511710 | 21 | 5118C0 | `TodCurveS` |  |
| 511740 | 73 | 5118F0 | `TodCurveInvQuadS` |  |
| 5117C0 | 38 | 511970 | `TodCurveBounce` |  |
| 511800 | 145 | 5119B0 | `TodCurveEvaluate` |  |
| 511980 | 64 | 511B30 | `TodCurveEvaluateClamped` |  |
| 5119F0 | 4D | 511BA0 | `TodAnimateCurveFloatTime` |  |
| 511A40 | 42 | 511BF0 | `TodAnimateCurveFloat` |  |
| 511A90 | 69 | 511C40 | `TodAnimateCurve` |  |
| 511B00 | 29 | 511CB0 | `RandRangeFloat` |  |
| 511B30 | A7 | 511CE0 | `TodDrawString` |  |
| 511BE0 | BB | 511D90 | `TodDrawImageCelScaled` |  |
| 511CA0 | 71B | 511E50 | `TodDrawStringMatrix` |  |
| 5123C0 | 51 | 512570 | `TodDrawImageCelF` |  |
| 512420 | 7F | 5125D0 | `TodScaleRotateTransformMatrix` |  |
| 5124A0 | 16C | 512650 | `TodBltMatrix` |  |
| 512610 | BC | 5127C0 | `TodDrawImageCelCenterScaledF` |  |
| 5126D0 | C9 | 512880 | `TodDrawImageCelScaledF` |  |
| 5127A0 | B2 | 512950 | `TodDrawImageScaledF` |  |
| 512860 | A8 | 512A10 | `TodDrawImageCenterScaledF` |  |
| 512910 | 19B | 512AC0 | `AverageNearByPixels` |  |
| 512AB0 | 9D | 512C60 | `FixPixelsOnAlphaEdgeForBlending` |  |
| 512B50 | 118 | 512D00 | `SexyMatrix3Inverse` |  |
| 512C70 | FC | 512E20 | `SexyMatrix3Multiply` |  |
| 512D70 | 5B | 512F20 | `GetFlashingColor` |  |
| 512DD0 | 94 | 512F80 | `ColorAdd` |  |
| 512E70 | 2E | 513020 | `ColorComponentMultiply` |  |
| 512EA0 | CF | 513050 | `ColorsMultiply` |  |
| 512F70 | 14 | 513120 | `TodLoadResources` |  |
| 512F90 | EB | 513140 | `TodResourceManager::TodLoadResources` |  |
| 513080 | C8 | 513230 | `TodResourceManager::AddImageToMap` |  |
| 513150 | 231 | 513330 | `TodResourceManager::TodLoadNextResource` | 不同 |
| 513390 | 8B | 513570 | `FindGlobalAllocator` |  |
| 513420 | 52 | 513600 | `FreeGlobalAllocators` |  |
| 513480 | BF | 513660 | `TodReplaceString` |  |
| 513540 | C8 | 513720 | `TodReplaceNumberString` |  |
| 513610 | B2 | 5137F0 | `TodIsPointInPolygon` |  |
| 5136D0 | 68 | 5138B0 | `std::_Tree<std::_Tmap_traits<char, int>>::find` |  |
| 513740 | 91 | 513920 | `std::map<char, Sexy::TRect<int>>::operator[]` |  |
| 5137E0 | 26 | 5139C0 | `std::vector<int>::~vector<int>` |  |
| 513810 | F8 | 5139F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::insert` |  |
| 513910 | 15F | 513AF0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::insert` |  |
| 513A70 | 1D | 513C50 | `std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>::operator!=` |  |
| 513A90 | 3AB | 513C70 | `std::string::replace` |  |
| 513E40 | 1C0 | 514020 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::insert` |  |
| 514000 | 1DC | 5141E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Insert` |  |
| 5141E0 | 1DC | 5143C0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Insert` |  |
| 5143C0 | 1D | 46BB40 | `std::_Tree<std::_Tmap_traits<void*, int, std::less<void*>>>::const_iterator::operator==` |  |
| 5143E0 | DC | 5145D0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::insert` |  |
| 5144C0 | 1E9 | 5146B0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Insert` |  |
| 5146B0 | 4C | 5148A0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Lrotate` |  |
| 514700 | 50 | 5148F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Rrotate` |  |
| 514750 | 8B | 514940 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Buynode` |  |
| 514800 | 50 | 514A40 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Rrotate` |  |
| 514850 | 96 | 514A90 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Buynode` |  |
| 514900 | 24 | 5145A0 | `std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>::operator++` |  |
| 514930 | 4C | 514B40 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Lrotate` |  |
| 514980 | 50 | 514B90 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Rrotate` |  |
| 5149D0 | 4D | 514BE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Buynode` |  |
| 514A20 | 77 | 514C30 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::const_iterator::_Dec` |  |
| 514AA0 | 1C | 514CB0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Max` |  |
| 514AC0 | 1C | 4811D0 | `std::_Tree<std::_Tmap_traits<std::string, int>>::_Max` |  |
| 514AE0 | 77 | 514CD0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::const_iterator::_Dec` |  |
| 514B60 | 61 | 514D50 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::const_iterator::_Inc` |  |
| 514BD0 | 1C | 514DC0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Max` |  |
| 514BF0 | 13 | 514DE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Min` |  |
| 514C10 | 4B | 514E00 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Node>` |  |
| 514C60 | 2D | 514EA0 | `TodErrorMessageBox` |  |
| 514C90 | 1 | 44F400 | `LawnApp::GotFocus` |  |
| 514CA0 | 9E | 514ED0 | `FoleyTypeData::FoleyTypeData` |  |
| 514D40 | 6D | 514F70 | `SoundSystemReleaseFinishedInstances` |  |
| 514DB0 | 3C | 514FE0 | `SoundSystemHasFoleyPlayedTooRecently` |  |
| 514DF0 | 216 | 515020 | `TodFoley::PlayFoleyPitch` |  |
| 515010 | 44 | 515240 | `TodFoley::PlayFoley` |  |
| 515060 | 40 | 515290 | `TodFoley::StopFoley` |  |
| 5150A0 | 11B | 5152D0 | `TodFoley::GamePause` |  |
| 5151C0 | 67 | 5153F0 | `TodFoley::CancelPausedFoley` |  |
| 515230 | 40 | 515460 | `TodFoley::ApplyMusicVolume` |  |
| 515270 | B3 | 5154A0 | `TodFoley::RehookupSoundWithMusicVolume` |  |
| 515330 | 36 | 515560 | `TodFoley::IsFoleyPlaying` |  |
| 515370 | 1C | 5155A0 | `ParticleFieldConstructor` |  |
| 515390 | 52 | 5155C0 | `TodEmitterDefinitionConstructor` |  |
| 5153F0 | 19 | 515620 | `TodParticleDefinitionConstructor` |  |
| 515410 | 66B | 515640 | `TodParticleLoadADef` | 不同 |
| 515A80 | FC | 515CE0 | `TodParticleLoadDefinitions` | 不同 |
| 515B80 | 5B | 515E30 | `TodParticleFreeDefinitions` |  |
| 515BE0 | DF | 515E90 | `TodParticleSystem::TodParticleInitializeFromDef` |  |
| 515CC0 | 14D | 515F70 | `TodParticleEmitter::TodEmitterInitialize` |  |
| 515E10 | 93 | 5160C0 | `TodParticleSystem::ParticleSystemDie` |  |
| 515EB0 | 686 | 516160 | `TodParticleEmitter::SpawnParticle` |  |
| 516540 | 2F | 5167F0 | `FloatTrackEvaluateFromLastTime` |  |
| 516570 | 524 | 516820 | `TodParticleEmitter::UpdateParticleField` |  |
| 516AC0 | FC | 516D70 | `TodParticleEmitter::UpdateSystemField` |  |
| 516BC0 | 8C | 516E70 | `TodParticleEmitter::CrossFadeParticleToName` |  |
| 516C50 | 260 | 516F00 | `TodParticleEmitter::UpdateParticle` |  |
| 516EB0 | 155 | 517160 | `TodParticleEmitter::UpdateSpawning` |  |
| 517010 | 37 | 5172C0 | `TodParticleEmitter::DeleteNonCrossFading` |  |
| 517050 | 6B | 517300 | `TodParticleEmitter::DeleteAll` |  |
| 5170C0 | 6D | 517370 | `TodParticleSystem::Update` |  |
| 517130 | A6 | 5173E0 | `TodParticleEmitter::CrossFadeParticle` |  |
| 5171E0 | BE | 517490 | `TodParticleEmitter::DeleteParticle` |  |
| 5172A0 | 147 | 517550 | `TodParticleEmitter::Update` |  |
| 5173F0 | 776 | 5176A0 | `TodParticleEmitter::GetRenderParams` |  |
| 517B70 | 3E5 | 517E20 | `RenderParticle` |  |
| 517F60 | 15C | 518210 | `TodParticleEmitter::DrawParticle` |  |
| 5180C0 | 2D | 518370 | `TodParticleSystem::Draw` |  |
| 5180F0 | 99 | 5183A0 | `TodParticleEmitter::Draw` |  |
| 518190 | 40 | 518440 | `TodParticleSystem::SystemMove` |  |
| 5181D0 | DA | 518480 | `TodParticleEmitter::SystemMove` |  |
| 5182B0 | 65 | 518560 | `TodParticleSystem::OverrideColor` |  |
| 518320 | 29 | 5185D0 | `TodParticleSystem::OverrideExtraAdditiveDraw` |  |
| 518350 | 29 | 518600 | `TodParticleSystem::OverrideImage` |  |
| 518380 | 31 | 518630 | `TodParticleSystem::OverrideScale` |  |
| 5183C0 | 51 | 518670 | `TodParticleSystem::FindEmitterDefByName` |  |
| 518420 | BF | 5186D0 | `TodParticleEmitter::CrossFadeEmitter` |  |
| 5184E0 | DC | 518790 | `TodParticleSystem::CrossFade` |  |
| 5185C0 | 8A | 518870 | `TodParticleHolder::~TodParticleHolder` |  |
| 518650 | 9B | 518900 | `TodParticleHolder::InitializeHolder` |  |
| 5186F0 | C4 | 5189A0 | `TodParticleHolder::DisposeHolder` |  |
| 5187C0 | 5D | 518A70 | `TodParticleHolder::AllocParticleSystem` |  |
| 518820 | 71 | 518AD0 | `TodList<ParticleID>::AddHead` |  |
| 5188A0 | 74 | 445210 | `TodList<DefMap*>::AddTail` |  |
| 518920 | 8B | 518B90 | `DataArray<TodParticleSystem>::DataArrayAlloc` |  |
| 5189B0 | 8E | 518C20 | `DataArray<TodParticleEmitter>::DataArrayAlloc` |  |
| 518A40 | 7B | 518CB0 | `DataArray<TodParticle>::DataArrayAlloc` |  |
| 518AC0 | 28 | 518D30 | `DataArray<TodParticle>::DataArrayTryToGet` |  |
| 518AF0 | 70 | 518D60 | `GetPakPtr` |  |
| 518B60 | 6B | 518DD0 | `p_fopen` |  |
| 518BD0 | 11C | 518E40 | `TodStringListReadName` |  |
| 518CF0 | 45 | 518F60 | `TodStringRemoveReturnChars` |  |
| 518D40 | C6 | 518FB0 | `TodStringListReadValue` |  |
| 518E10 | 1B9 | 519080 | `TodStringListReadItems` |  |
| 518FD0 | 141 | 519240 | `TodStringListReadFile` |  |
| 519120 | 73 | 519390 | `TodStringListLoad` |  |
| 5191A0 | 10B | 519410 | `TodStringListFind` |  |
| 5192B0 | AE | 519520 | `TodStringTranslate` |  |
| 519360 | E8 | 5195D0 | `TodStringTranslate` |  |
| 519450 | ED | 5196C0 | `TodStringListExists` |  |
| 519540 | BC | 5197B0 | `TodWriteStringSetFormat` |  |
| 519600 | 2C9 | 519870 | `TodWriteString` |  |
| 5198E0 | 4E4 | 519B50 | `TodDrawStringWrappedHelper` |  |
| 519DD0 | 102 | 51A040 | `TodDrawStringWrapped` |  |
| 519EE0 | 27 | 51A150 | `std::wstring::~wstring` |  |
| 519F10 | 78 | 51A180 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::find` |  |
| 519F90 | 1F4 | 51A200 | `std::string::replace` |  |
| 51A190 | 4F | 51A400 | `std::wstring::_Tidy` |  |
| 51A1E0 | 8A | 51A450 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Lbound` |  |
| 51A270 | 1B | 51A4E0 | `_wmemcpy_s` |  |
| 51A290 | 23 | 51A500 | `std::wstring::_Eos` |  |
| 51A2C0 | 1D4 | 51A530 | `ToolTipWidget::GetLines` |  |
| 51A4A0 | 1BB | 51A710 | `ToolTipWidget::CalculateSize` |  |
| 51A660 | 7E | 51A8D0 | `ToolTipWidget::SetLabel` |  |
| 51A6E0 | 7D | 51A950 | `ToolTipWidget::SetTitle` |  |
| 51A760 | 7E | 51A9D0 | `ToolTipWidget::SetWarningText` |  |
| 51A7E0 | 3E0 | 51AA50 | `ToolTipWidget::Draw` |  |
| 51ABC0 | 21 | 51AE30 | `std::vector<std::string>::size` |  |
| 51ABF0 | 38 | 51AE60 | `std::vector<std::string>::operator[]` |  |
| 51AC30 | A6 | 51AEA0 | `std::vector<std::string>::push_back` |  |
| 51ACE0 | B1 | 51AF50 | `std::vector<std::string>::insert` |  |
| 51ADA0 | 3C | 51B010 | `std::vector<std::string>::_Buy` |  |
| 51ADE0 | 39 | 51B050 | `std::vector<std::string>::~vector<std::string>` |  |
| 51AE20 | 26 | 51B090 | `std::vector<std::string>::_Ufill` |  |
| 51AE50 | 202 | 51B0C0 | `std::vector<std::string>::_Insert_n` |  |
| 51B160 | 70 | 51B3D0 | `std::vector<std::string>::_Xlen` |  |
| 51B1E0 | 55 | 51B450 | `std::_Allocate<std::string>` |  |
| 51B240 | 23 | 51B4B0 | `std::vector<std::string>::_Umove<std::string*>` |  |
| 51B270 | 1C | 51B4E0 | `std::fill<std::string*, std::string>` |  |
| 51B290 | 4E | 51B500 | `stdext::_Unchecked_move_backward<std::string*, std::string*>` |  |
| 51B2E0 | 6B | 51B550 | `std::_Uninit_fill_n<std::string*, unsigned int, std::string, std::allocator<std::string>>` |  |
| 51B380 | 39 | 51B5F0 | `std::_Destroy_range<std::string, std::allocator<std::string>>` |  |
| 51B3C0 | 22 | 513300 | `std::allocator<std::string>::destroy` |  |
| 51B3F0 | D4 | 51B630 | `std::_Uninit_move<std::string*, std::string*, std::allocator<std::string>>` |  |
| 51B510 | 69 | 51B750 | `std::_Move_backward_opt<std::string*, std::string*, std::forward_iterator_tag>` |  |
| 51B580 | 2D | 51B7C0 | `TrailDefinition::TrailDefinition` |  |
| 51B5B0 | 37 | 51B7F0 | `TrailDefinitionConstructor` |  |
| 51B5F0 | 106 | 51B830 | `TrailLoadADef` | 不同 |
| 51B700 | 12D | 51B960 | `TrailLoadDefinitions` | 不同 |
| 51B830 | 77 | 51BAB0 | `TrailFreeDefinitions` |  |
| 51B8B0 | CA | 51BB30 | `Trail::AddPoint` |  |
| 51B980 | 36 | 51BC00 | `Trail::Update` |  |
| 51B9C0 | 190 | 51BC40 | `Trail::GetNormalAtPoint` |  |
| 51BB50 | 6A0 | 51BDD0 | `Trail::Draw` |  |
| 51C1F0 | 55 | 51C470 | `TypingCheck::TypingCheck` |  |
| 51C250 | 3C | 51C4D0 | `TypingCheck::SetPhrase` |  |
| 51C290 | 85 | 51C510 | `TypingCheck::AddChar` |  |
| 51C320 | F9 | 51C5A0 | `TypingCheck::Check` |  |
| 51C420 | 29 | 51C6A0 | `std::string::string` |  |
| 51C450 | 8F | 51C6D0 | `std::string::assign` |  |
| 51C4E0 | 452 | 51C760 | `UserDialog::UserDialog` |  |
| 51C940 | 1E | 51CBC0 | `` UserDialog::`scalar deleting destructor' `` |  |
| 51C960 | 9E | 51CBE0 | `UserDialog::~UserDialog` |  |
| 51CA00 | 9A | 51CC80 | `UserDialog::Resize` |  |
| 51CAA0 | 12 | 51CD20 | `UserDialog::GetPreferredHeight` |  |
| 51CAC0 | 79 | 51CD40 | `UserDialog::AddedToManager` |  |
| 51CB40 | 41 | 51CDC0 | `UserDialog::RemovedFromManager` |  |
| 51CB90 | 58 | 51CE10 | `UserDialog::GetSelName` |  |
| 51CBF0 | D5 | 51CE70 | `UserDialog::FinishDeleteUser` |  |
| 51CCD0 | 5 | 51CF50 | `UserDialog::Draw` |  |
| 51CCE0 | 3E | 51CF60 | `UserDialog::ListClicked` |  |
| 51CD20 | B3 | 51CFA0 | `UserDialog::ButtonDepress` |  |
| 51CDE0 | 18 | 51D060 | `UserDialog::EditWidgetText` |  |
| 51CE00 | 16 | 51D080 | `UserDialog::AllowChar` |  |
| 51CE20 | 37 | 51D0A0 | `std::operator!=<char,std::char_traits<char>,std::allocator<char>>` |  |
| 51CE60 | 2B | 51D0E0 | `ZenGarden::DrawPottedPlantIcon` |  |
| 51CE90 | 28A | 51D110 | `ZenGarden::DrawPottedPlant` |  |
| 51D120 | 218 | 51D3A0 | `ZenGarden::PlacePottedPlant` |  |
| 51D340 | 6E | 51D5C0 | `ZenGarden::RemovePottedPlant` |  |
| 51D3B0 | 78 | 51D630 | `ZenGarden::ZenGardenInitLevel` |  |
| 51D430 | 52 | 51D6B0 | `ZenGarden::PlantCanHaveChocolate` |  |
| 51D490 | 27 | 51D710 | `ZenGarden::CanDropChocolate` |  |
| 51D4C0 | 61 | 51D740 | `ZenGarden::IsZenGardenFull` |  |
| 51D530 | 103 | 51D7B0 | `ZenGarden::FindOpenZenGardenSpot` |  |
| 51D640 | A8 | 51D8C0 | `ZenGarden::AddPottedPlant` |  |
| 51D6F0 | 8A | 51D970 | `ZenGarden::GetPlantSellPrice` |  |
| 51D780 | 539 | 51DA00 | `ZenGarden::MouseDownWithMoneySign` |  |
| 51DCC0 | 1C1 | 51DF40 | `ZenGarden::PlantFertilized` |  |
| 51DE90 | 17E | 51E110 | `ZenGarden::PlantFulfillNeed` |  |
| 51E010 | 5C | 51E290 | `ZenGarden::PlantsNeedWater` |  |
| 51E070 | 2F | 51E2F0 | `ZenGarden::PlantCanBeWatered` |  |
| 51E0A0 | 64 | 51E320 | `ZenGarden::CountPlantsNeedingFertilizer` |  |
| 51E110 | 35 | 51E390 | `ZenGarden::AllPlantsHaveBeenFertilized` |  |
| 51E150 | 18D | 51E3D0 | `ZenGarden::PlantWatered` |  |
| 51E2E0 | 1C7 | 51E560 | `ZenGarden::UpdatePlantEffectState` |  |
| 51E4B0 | A8 | 51E730 | `ZenGarden::AddHappyEffect` |  |
| 51E560 | A9 | 51E7E0 | `ZenGarden::RemoveHappyEffect` |  |
| 51E610 | 72 | 51E890 | `ZenGarden::WasPlantNeedFulfilledToday` |  |
| 51E690 | 72 | 51E910 | `ZenGarden::PlantShouldRefreshNeed` |  |
| 51E710 | 97 | 51E990 | `ZenGarden::UpdatePlantNeeds` |  |
| 51E7B0 | 13D | 51EA30 | `ZenGarden::GetPlantsNeed` |  |
| 51E8F0 | 6AA | 51EB70 | `ZenGarden::MouseDownWithFeedingTool` |  |
| 51EFA0 | 7A | 51F220 | `ZenGarden::FeedChocolateToPlant` |  |
| 51F020 | 2DD | 51F2A0 | `ZenGarden::DoFeedingTool` |  |
| 51F300 | 17B | 51F580 | `ZenGarden::MouseDownWithTool` |  |
| 51F480 | 246 | 51F700 | `ZenGarden::MovePlant` |  |
| 51F6D0 | 1EF | 51F950 | `ZenGarden::PlantPottedDrawHeightOffset` |  |
| 51F8C0 | 183 | 51FB40 | `ZenGarden::AddStinky` |  |
| 51FA50 | 44F | 51FCD0 | `ZenGarden::StinkyPickGoal` |  |
| 51FEA0 | A1 | 520120 | `ZenGarden::StinkyWakeUp` |  |
| 51FF50 | 69 | 5201D0 | `ZenGarden::StinkyStartFallingAsleep` |  |
| 51FFC0 | 192 | 520240 | `ZenGarden::StinkyFinishFallingAsleep` |  |
| 520160 | 8D | 5203E0 | `ZenGarden::UpdateStinkyMotionTrail` |  |
| 5201F0 | 81 | 520470 | `ZenGarden::StinkyAnimRateUpdate` |  |
| 520280 | 5BB | 520500 | `ZenGarden::StinkyUpdate` |  |
| 520840 | 64 | 520AC0 | `ZenGarden::ZenToolUpdate` |  |
| 5208B0 | 1B8 | 520B30 | `ZenGarden::ZenGardenUpdate` |  |
| 520A70 | 3F | 520CF0 | `ZenGarden::GetStinky` |  |
| 520AB0 | 3B8 | 520D30 | `ZenGarden::GotoNextGarden` |  |
| 520E70 | 18B | 5210F0 | `ZenGarden::MouseDownWithFullWheelBarrow` |  |
| 521000 | 89 | 521280 | `ZenGarden::MouseDownWithEmptyWheelBarrow` |  |
| 521090 | 33 | 521310 | `ZenGarden::GetPottedPlantInWheelbarrow` |  |
| 5210D0 | 76 | 521350 | `ZenGarden::PixelToGridX` |  |
| 521150 | 76 | 5213D0 | `ZenGarden::PixelToGridY` |  |
| 5211D0 | 62 | 521450 | `ZenGarden::GridToPixelX` |  |
| 521240 | 62 | 5214C0 | `ZenGarden::GridToPixelY` |  |
| 5212B0 | 12D | 521530 | `ZenGarden::DrawBackdrop` |  |
| 5213E0 | 133 | 521660 | `ZenGarden::ShowTutorialArrowOnWateringCan` |  |
| 521520 | E0 | 5217A0 | `ZenGarden::AdvanceCrazyDaveDialog` |  |
| 521600 | 239 | 521880 | `ZenGarden::MouseDownZenGarden` |  |
| 521840 | 1FC | 521AC0 | `ZenGarden::SetPlantAnimSpeed` |  |
| 521A40 | 76 | 521CC0 | `ZenGarden::PlantGetMinutesSinceHappy` |  |
| 521AC0 | 12E | 521D40 | `ZenGarden::PlantUpdateProduction` |  |
| 521BF0 | BC | 521E70 | `ZenGarden::PottedPlantUpdate` |  |
| 521CB0 | 9A | 521F30 | `ZenGarden::DrawPlantOverlay` |  |
| 521D60 | A9 | 521FE0 | `ZenGarden::WakeStinky` |  |
| 521E10 | 27 | 522090 | `ZenGarden::IsStinkyHighOnChocolate` |  |
| 521E40 | 43 | 5220C0 | `ZenGarden::ShouldStinkyBeAwake` |  |
| 521E90 | 1B9 | 522110 | `ZenGarden::OpenStore` |  |
| 522050 | DD | 5222D0 | `ZenGarden::SetupForZenTutorial` |  |
| 522130 | 37 | 5223B0 | `ZenGarden::PickRandomSeedType` |  |
| 522170 | 11E | 5223F0 | `ZenGarden::LeaveGarden` |  |
| 522290 | 62 | 522510 | `Zombie::Zombie` |  |
| 522300 | 1ABE | 522580 | `Zombie::ZombieInitialize` |  |
| 523DC0 | 69 | 524040 | `Zombie::SetupDoorArms` |  |
| 523E30 | 160 | 5240B0 | `Zombie::SetupReanimLayers` |  |
| 523F90 | 64 | 524210 | `Zombie::ShowDoorArms` |  |
| 524000 | 88 | 524280 | `Zombie::ReanimIgnoreClipRect` |  |
| 524090 | 58 | 524310 | `Zombie::ReanimReenableClipping` |  |
| 5240F0 | FF | 524370 | `Zombie::LoadPlainZombieReanim` |  |
| 5241F0 | 11A | 524470 | `Zombie::LoadReanim` |  |
| 524310 | 107 | 524590 | `Zombie::CountBungeesTargetingSunFlowers` |  |
| 524420 | 2C7 | 5246A0 | `Zombie::PickBungeeZombieTarget` |  |
| 5246F0 | F2 | 524970 | `Zombie::BungeeDropZombie` |  |
| 5247F0 | 1F1 | 524A70 | `Zombie::PickRandomSpeed` |  |
| 5249F0 | F4 | 524C70 | `Zombie::BungeeStealTarget` |  |
| 524AF0 | 173 | 524D70 | `Zombie::BungeeLiftTarget` |  |
| 524C70 | 281 | 524EF0 | `Zombie::BungeeLanding` |  |
| 524F00 | 1CD | 525180 | `Zombie::UpdateZombieBungee` |  |
| 5250D0 | 102 | 525350 | `Zombie::PogoBreak` |  |
| 5251E0 | 13 | 525460 | `Zombie::IsBouncingPogo` |  |
| 525200 | 2A8 | 525480 | `Zombie::UpdateZombiePogo` |  |
| 5254B0 | 152 | 525730 | `Zombie::ZombieCatapultFire` |  |
| 525610 | 13B | 525890 | `Zombie::FindCatapultTarget` |  |
| 525750 | 187 | 5259D0 | `Zombie::UpdateZombieCatapult` |  |
| 5258E0 | 7B | 525B60 | `Zombie::LandFlyer` |  |
| 525960 | F6 | 525BE0 | `Zombie::UpdateZombieFlyer` |  |
| 525A60 | DF | 525CE0 | `Zombie::UpdateZombieNewspaper` |  |
| 525B40 | 3CA | 525DC0 | `Zombie::UpdateZombiePolevaulter` |  |
| 525F10 | 42 | 526190 | `Zombie::IsTanglekelpTarget` |  |
| 525F60 | 536 | 5261E0 | `Zombie::UpdateZombieDolphinRider` |  |
| 5264A0 | 3B8 | 526720 | `Zombie::UpdateZombieSnorkel` |  |
| 526860 | 22B | 526AE0 | `Zombie::UpdateZombieJackInTheBox` |  |
| 526A90 | 5CE | 526D10 | `Zombie::UpdateZombieGargantuar` |  |
| 527060 | F0 | 5272E0 | `Zombie::UpdateZombieImp` |  |
| 527150 | 1ED | 5273D0 | `Zombie::UpdateZombiePeaHead` |  |
| 527340 | 18B | 5275C0 | `Zombie::UpdateZombieJalapenoHead` |  |
| 5274D0 | 350 | 527750 | `Zombie::UpdateZombieGatlingHead` |  |
| 527820 | 476 | 527AA0 | `Zombie::UpdateZombieSquashHead` |  |
| 527CA0 | 124 | 527F20 | `Zombie::BobsledCrash` |  |
| 527DD0 | 1E4 | 528050 | `Zombie::UpdateZombieBobsled` |  |
| 527FC0 | C2 | 528240 | `Zombie::DiggerLoseAxe` |  |
| 528090 | 44E | 528310 | `Zombie::UpdateZombieDigger` |  |
| 5284E0 | 20C | 528760 | `Zombie::SummonBackupDancer` |  |
| 5286F0 | CE | 528970 | `Zombie::SummonBackupDancers` |  |
| 5287D0 | AC | 528A50 | `Zombie::NeedsMoreBackupDancers` |  |
| 528880 | 78 | 528B00 | `Zombie::PlayZombieReanim` |  |
| 528900 | 119 | 528B80 | `Zombie::UpdateZombieBackupDancer` |  |
| 528A20 | 21F | 528CA0 | `Zombie::UpdateZombieDancer` |  |
| 528C40 | AF | 528EC0 | `Zombie::UpdateZombieRiseFromGrave` |  |
| 528CF0 | 26E | 528F70 | `Zombie::ZombiquariumFindClosestBrain` |  |
| 528F60 | 40A | 5291E0 | `Zombie::UpdateZombiquarium` |  |
| 529370 | F0 | 5295F0 | `Zombie::UpdateZombiePool` |  |
| 529460 | 8E | 5296E0 | `Zombie::UpdateZombieHighGround` |  |
| 5294F0 | 77 | 529770 | `Zombie::UpdateZombieFalling` |  |
| 529570 | 14 | 5297F0 | `Zombie::OverrideParticleScale` |  |
| 529590 | 5D | 529810 | `Zombie::OverrideParticleColor` |  |
| 5295F0 | FC | 529870 | `Zombie::DropFlag` |  |
| 5296F0 | B9 | 529970 | `Zombie::DropPole` |  |
| 5297B0 | 4B5 | 529A30 | `Zombie::DropHead` |  |
| 529C70 | 577 | 529EF0 | `Zombie::DropArm` |  |
| 52A1F0 | 10A | 52A470 | `Zombie::UpdateDamageStates` |  |
| 52A300 | 88 | 52A580 | `Zombie::ZombieTargetLeadX` |  |
| 52A390 | 198 | 52A610 | `Zombie::ZombieNotWalking` |  |
| 52A530 | 128 | 52A7B0 | `Zombie::UpdateZamboni` |  |
| 52A660 | 49 | 52A8E0 | `Zombie::UpdateYeti` |  |
| 52A6B0 | 10B | 52A930 | `Zombie::UpdateLadder` |  |
| 52A7C0 | 2EA | 52AA40 | `Zombie::UpdateZombieWalking` |  |
| 52AAB0 | 10C | 52AD30 | `Zombie::UpdateZombiePosition` |  |
| 52ABC0 | 13 | 52AE40 | `Zombie::IsOnBoard` |  |
| 52ABE0 | 1A1 | 52AE60 | `Zombie::Update` |  |
| 52AD90 | F3 | 52B010 | `Zombie::UpdateClimbingLadder` |  |
| 52AE90 | 16C | 52B110 | `Zombie::UpdateActions` |  |
| 52B000 | BF | 52B280 | `Zombie::CheckForBoardEdge` |  |
| 52B0C0 | 216 | 52B340 | `Zombie::UpdatePlaying` |  |
| 52B2E0 | 46 | 52B560 | `Zombie::HasYuckyFaceImage` |  |
| 52B330 | EC | 52B5B0 | `Zombie::ShowYuckyFace` |  |
| 52B420 | 293 | 52B6A0 | `Zombie::UpdateYuckyFace` |  |
| 52B6C0 | 1FB | 52B940 | `Zombie::AnimateChewSound` |  |
| 52B8C0 | 160 | 52BB40 | `Zombie::AnimateChewEffect` |  |
| 52BA20 | 1D3 | 52BCA0 | `Zombie::Animate` |  |
| 52BC00 | 34 | 52BE80 | `Zombie::DrawZombie` |  |
| 52BC60 | 7D | 52BEE0 | `Zombie::IsWalkingBackwards` |  |
| 52BCE0 | 3A1 | 52BF60 | `Zombie::DrawZombiePart` |  |
| 52C090 | 3B6 | 52C310 | `Zombie::UpdateReanim` |  |
| 52C450 | 3B2 | 52C6D0 | `Zombie::DrawBobsledReanim` |  |
| 52C810 | 204 | 52CA90 | `Zombie::DrawBungeeReanim` |  |
| 52CA20 | 143 | 52CCA0 | `Zombie::DrawBungeeTarget` |  |
| 52CB70 | 20F | 52CDF0 | `Zombie::DrawDancerReanim` |  |
| 52CDA0 | 6A6 | 52D020 | `Zombie::DrawReanim` |  |
| 52D450 | 3F | 52D6D0 | `Zombie::GetHelmDamageIndex` |  |
| 52D490 | 6F | 52D710 | `Zombie::GetBodyDamageIndex` |  |
| 52D500 | 3F | 52D780 | `Zombie::GetShieldDamageIndex` |  |
| 52D540 | 218 | 52D7C0 | `Zombie::DrawBungeeCord` |  |
| 52D760 | 5B0 | 52D9E0 | `Zombie::GetDrawPos` |  |
| 52DD10 | 49 | 52DF90 | `Zombie::GetDancerFrame` |  |
| 52DD60 | 3F | 52DFE0 | `Zombie::GetDancerPhase` |  |
| 52DDA0 | 12A | 52E020 | `Zombie::DrawIceTrap` |  |
| 52DED0 | 18F | 52E150 | `Zombie::DrawButter` |  |
| 52E060 | 1D9 | 52E2E0 | `Zombie::Draw` |  |
| 52E240 | 2BC | 52E4C0 | `Zombie::CanTargetPlant` |  |
| 52E500 | BB | 52E780 | `Zombie::FindPlantTarget` |  |
| 52E5C0 | D7 | 52E840 | `Zombie::FindZombieTarget` |  |
| 52E6A0 | 78 | 52E920 | `Zombie::SquishAllInSquare` |  |
| 52E720 | 255 | 52E9A0 | `Zombie::ZamboniDeath` |  |
| 52E980 | 1A1 | 52EC00 | `Zombie::CatapultDeath` |  |
| 52EB30 | 13F | 52EDB0 | `Zombie::CheckSquish` |  |
| 52EC70 | 18 | 52EEF0 | `Zombie::IsImmobilizied` |  |
| 52EC90 | C0 | 52EF10 | `Zombie::IsMovingAtChilledSpeed` |  |
| 52ED50 | 16 | 52EFD0 | `Zombie::SetAnimRate` |  |
| 52ED70 | 54 | 52EFF0 | `Zombie::ApplyAnimRate` |  |
| 52EDD0 | 1F3 | 52F050 | `Zombie::UpdateAnimSpeed` |  |
| 52EFD0 | 81 | 52F250 | `Zombie::StartEating` |  |
| 52F060 | 156 | 52F2E0 | `Zombie::StartWalkAnim` |  |
| 52F1C0 | 7F | 52F440 | `Zombie::StopEating` |  |
| 52F240 | 201 | 52F4C0 | `Zombie::CheckIfPreyCaught` |  |
| 52F450 | 19F | 52F6D0 | `Zombie::PoolSplash` |  |
| 52F5F0 | 141 | 52F870 | `Zombie::CheckForPool` |  |
| 52F740 | 59 | 52F9C0 | `Zombie::IsOnHighGround` |  |
| 52F7A0 | 3F | 52FA20 | `Zombie::CheckForHighGround` |  |
| 52F7E0 | DA | 52FA60 | `Zombie::StartMindControlled` |  |
| 52F8C0 | 2C3 | 52FB40 | `Zombie::EatPlant` |  |
| 52FB90 | 34 | 52FE10 | `Zombie::EatZombie` |  |
| 52FBD0 | 31C | 52FE50 | `Zombie::TrySpawnLevelAward` |  |
| 52FEF0 | 174 | 530170 | `Zombie::DropLoot` |  |
| 530070 | 1B | 5302F0 | `Zombie::DieWithLoot` |  |
| 530090 | 90 | 530310 | `Zombie::BobsledDie` |  |
| 530120 | 6B | 5303A0 | `Zombie::BobsledBurn` |  |
| 530190 | 67 | 530410 | `Zombie::BungeeDropPlant` |  |
| 530200 | 81 | 530480 | `Zombie::BungeeDie` |  |
| 530290 | 128 | 530510 | `Zombie::DieNoLoot` |  |
| 5303C0 | 129 | 530640 | `Zombie::PlayZombieAppearSound` |  |
| 5304F0 | D2 | 530770 | `Zombie::StartZombieSound` |  |
| 5305D0 | FA | 530850 | `Zombie::StopZombieSound` |  |
| 5306D0 | A1 | 530950 | `Zombie::ApplyChill` |  |
| 530780 | 1BB | 530A00 | `Zombie::DropShield` |  |
| 530940 | 263 | 530BC0 | `Zombie::TakeShieldDamage` |  |
| 530BB0 | 1A7 | 530E30 | `Zombie::DropHelm` |  |
| 530D60 | 2E6 | 530FE0 | `Zombie::TakeHelmDamage` |  |
| 531050 | 4E3 | 5312D0 | `Zombie::TakeBodyDamage` |  |
| 531540 | BE | 5317C0 | `Zombie::TakeDamage` |  |
| 531600 | A2 | 531880 | `Zombie::GetPosYBasedOnRow` |  |
| 5316B0 | 52 | 531930 | `Zombie::~Zombie` |  |
| 531710 | 73 | 531990 | `Zombie::CanBeChilled` |  |
| 531790 | 6F | 531A10 | `Zombie::CanBeFrozen` |  |
| 531800 | 203 | 531A80 | `Zombie::EffectedByDamage` |  |
| 531A10 | 3C9 | 531C90 | `Zombie::RiseFromGrave` |  |
| 531DE0 | 41 | 532060 | `ZombieTypeCanGoInPool` |  |
| 531E30 | 83 | 5320B0 | `Zombie::GetZombieRect` |  |
| 531EC0 | B0 | 532140 | `Zombie::GetZombieAttackRect` |  |
| 531F70 | CA | 5321F0 | `Zombie::AddAttachedParticle` |  |
| 532040 | 82 | 5322C0 | `Zombie::AddAttachedReanim` |  |
| 5320D0 | 6A | 532350 | `Zombie::RemoveIceTrap` |  |
| 532140 | E7 | 5323C0 | `Zombie::HitIceTrap` |  |
| 532230 | 56 | 5324B0 | `Zombie::IsTangleKelpTarget` |  |
| 532290 | 5B | 532510 | `Zombie::BalloonPropellerHatSpin` |  |
| 5322F0 | 15C | 532570 | `Zombie::RemoveButter` |  |
| 532450 | 10B | 5326D0 | `Zombie::ApplyButter` |  |
| 532560 | 35E | 5327E0 | `Zombie::MowDown` |  |
| 5328C0 | 2B | 532B40 | `Zombie::RemoveColdEffects` |  |
| 5328F0 | 481 | 532B70 | `Zombie::ApplyBurn` |  |
| 532D80 | D6 | 533000 | `Zombie::AttachShield` |  |
| 532E60 | DB | 5330E0 | `Zombie::DetachShield` |  |
| 532F40 | 40 | 5331C0 | `Zombie::ReanimShowPrefix` |  |
| 532F80 | 3E | 533200 | `Zombie::ReanimShowTrack` |  |
| 532FC0 | 354 | 533240 | `Zombie::PlayDeathAnim` |  |
| 533320 | 10F | 5335A0 | `Zombie::DoDaisies` |  |
| 533430 | 858 | 5336B0 | `Zombie::UpdateDeath` |  |
| 533C90 | 5F | 533F10 | `Zombie::UpdateMowered` |  |
| 533CF0 | C9 | 533F70 | `Zombie::HasShadow` |  |
| 533DC0 | 77 | 534040 | `Zombie::SetupDrawZombieWon` |  |
| 533E40 | 528 | 5340C0 | `Zombie::DrawShadow` |  |
| 534370 | 84 | 5345F0 | `Zombie::GetTrackPosition` |  |
| 534400 | 13 | 534680 | `Zombie::IsFlying` |  |
| 534420 | 56 | 5346A0 | `Zombie::GetBobsledPosition` |  |
| 534480 | 21 | 534700 | `Zombie::IsDeadOrDying` |  |
| 5344B0 | 48 | 534730 | `Zombie::UpdateZombieChimney` |  |
| 534500 | 194 | 534780 | `Zombie::WalkIntoHouse` |  |
| 5346A0 | 34 | 534920 | `Zombie::BossPlayIdle` |  |
| 5346E0 | 75 | 534960 | `Zombie::DrawBossFireBall` |  |
| 534760 | D5 | 5349E0 | `Zombie::DrawBossBackArm` |  |
| 534840 | C4 | 534AC0 | `Zombie::BossRVAttack` |  |
| 534910 | D3 | 534B90 | `Zombie::BossRVLanding` |  |
| 5349F0 | 12E | 534C70 | `Zombie::BossSpawnAttack` |  |
| 534B40 | 67 | 534DC0 | `Zombie::BossSpawnContact` |  |
| 534BB0 | 11F | 534E30 | `Zombie::BossStompAttack` |  |
| 534CE0 | 8D | 534F60 | `Zombie::BossCanStompRow` |  |
| 534D70 | CD | 534FF0 | `Zombie::BossStompContact` |  |
| 534E40 | 123 | 5350C0 | `Zombie::BossBungeeAttack` |  |
| 534F70 | B5 | 5351F0 | `Zombie::BossBungeeSpawn` |  |
| 535030 | 8A | 5352B0 | `Zombie::BossBungeeLeave` |  |
| 5350C0 | 57 | 535340 | `Zombie::BossAreBungeesDone` |  |
| 535120 | 93 | 5353A0 | `Zombie::BossHeadAttack` |  |
| 5351C0 | 1D7 | 535440 | `Zombie::BossHeadSpit` |  |
| 5353B0 | 9B | 535630 | `Zombie::BossDestroyIceballInRow` |  |
| 535450 | 193 | 5356D0 | `Zombie::BossDestroyFireball` |  |
| 5355F0 | 1F1 | 535870 | `Zombie::BossHeadSpitEffect` |  |
| 5357F0 | 1EC | 535A70 | `Zombie::BossHeadSpitContact` |  |
| 5359E0 | 34C | 535C60 | `Zombie::UpdateBossFireball` |  |
| 535D30 | C2 | 535FB0 | `Zombie::BossStartDeath` |  |
| 535E00 | 645 | 536080 | `Zombie::UpdateBoss` |  |
| 536450 | 111 | 5366D0 | `Zombie::BossDie` |  |
| 536570 | 142 | 5367F0 | `Zombie::BossSetupReanim` |  |
| 5366C0 | 8B | 536940 | `Zombie::DrawBossPart` |  |
| 536760 | 11B | 5369E0 | `Zombie::PreloadZombieResources` |  |
| 536880 | 188 | 536B00 | `Zombie::ApplyBossSmokeParticles` |  |
| 536A10 | F6 | 536C90 | `Zombie::EnableMustache` |  |
| 536B10 | F2 | 536D90 | `Zombie::EnableFuture` |  |
| 536C20 | 41 | 536EA0 | `Zombie::SetupWaterTrack` |  |
| 536C70 | 10 | 536EF0 | `Sexy::AutoModalFlags::~AutoModalFlags` |  |
| 536C80 | 5B | 536F00 | `Sexy::WidgetContainer::WidgetContainer` |  |
| 536CE0 | 1E | 536F60 | `` Sexy::WidgetContainer::`scalar deleting destructor' `` |  |
| 536D00 | 24 | 536F80 | `Sexy::WidgetContainer::~WidgetContainer` |  |
| 536D30 | 5F | 536FB0 | `Sexy::WidgetContainer::RemoveAllWidgets` |  |
| 536D90 | 1E | 537010 | `Sexy::WidgetContainer::GetRect` |  |
| 536DB0 | 6F | 537030 | `Sexy::WidgetContainer::Intersects` |  |
| 536E20 | BB | 5370A0 | `Sexy::WidgetContainer::AddWidget` |  |
| 536EE0 | 5A | 537160 | `Sexy::WidgetContainer::HasWidget` |  |
| 536F40 | CE | 5371C0 | `Sexy::WidgetContainer::RemoveWidget` |  |
| 537010 | 1D2 | 537290 | `Sexy::WidgetContainer::GetWidgetAtHelper` |  |
| 5371F0 | 7F | 537470 | `Sexy::WidgetContainer::IsBelowHelper` |  |
| 537270 | 1E | 5374F0 | `Sexy::WidgetContainer::IsBelow` |  |
| 537290 | 6A | 537510 | `Sexy::WidgetContainer::MarkAllDirty` |  |
| 537300 | 12B | 537580 | `Sexy::WidgetContainer::InsertWidgetHelper` |  |
| 537430 | CB | 5376B0 | `Sexy::WidgetContainer::BringToFront` |  |
| 537500 | CD | 537780 | `Sexy::WidgetContainer::BringToBack` |  |
| 5375D0 | 101 | 537850 | `Sexy::WidgetContainer::PutBehind` |  |
| 5376E0 | 12F | 537960 | `Sexy::WidgetContainer::PutInfront` |  |
| 537810 | 51 | 537A90 | `Sexy::WidgetContainer::GetAbsPos` |  |
| 537870 | 63 | 537AF0 | `Sexy::WidgetContainer::AddedToManager` |  |
| 5378E0 | 7C | 537B60 | `Sexy::WidgetContainer::RemovedFromManager` |  |
| 537960 | 17 | 537BE0 | `Sexy::WidgetContainer::MarkDirty` |  |
| 537980 | 17 | 537C00 | `Sexy::WidgetContainer::MarkDirtyFull` |  |
| 5379A0 | 26A | 537C20 | `Sexy::WidgetContainer::MarkDirtyFull` |  |
| 537C10 | B2 | 537E90 | `Sexy::WidgetContainer::MarkDirty` |  |
| 537CD0 | 5 | 537F50 | `Sexy::WidgetContainer::Update` |  |
| 537CE0 | 18C | 537F60 | `Sexy::WidgetContainer::UpdateAll` |  |
| 537E70 | 145 | 5380F0 | `Sexy::WidgetContainer::UpdateFAll` |  |
| 537FC0 | 1EA | 538240 | `Sexy::WidgetContainer::DrawAll` |  |
| 5381B0 | 61 | 538430 | `Sexy::WidgetContainer::SysColorChangedAll` |  |
| 538220 | 14A | 5384A0 | `Sexy::WidgetManager::WidgetManager` |  |
| 538370 | 1E | 5385F0 | `` Sexy::WidgetManager::`scalar deleting destructor' `` |  |
| 538390 | 4A | 538610 | `Sexy::WidgetManager::~WidgetManager` |  |
| 5383E0 | 78 | 538660 | `Sexy::WidgetManager::DisableWidget` |  |
| 538460 | 20 | 5386E0 | `Sexy::WidgetManager::GetWidgetFlags` |  |
| 538480 | 23 | 538700 | `Sexy::WidgetManager::GetAnyWidgetAt` |  |
| 5384B0 | 20 | 538730 | `Sexy::WidgetManager::GetWidgetAt` |  |
| 5384D0 | 33 | 538750 | `Sexy::WidgetManager::DoMouseUps` |  |
| 538510 | 1FE | 538790 | `Sexy::WidgetManager::FlushDeferredOverlayWidgets` |  |
| 538710 | 69 | 538990 | `Sexy::WidgetManager::DoMouseUps` |  |
| 538780 | 57 | 538A00 | `Sexy::WidgetManager::RemapMouse` |  |
| 5387E0 | 25 | 538A60 | `Sexy::WidgetManager::MouseEnter` |  |
| 538810 | 25 | 538A90 | `Sexy::WidgetManager::MouseLeave` |  |
| 538840 | DA | 538AC0 | `Sexy::WidgetManager::SetBaseModal` |  |
| 538920 | 7B | 538BA0 | `Sexy::WidgetManager::AddBaseModal` |  |
| 5389A0 | 10 | 538C20 | `Sexy::WidgetManager::AddBaseModal` |  |
| 5389B0 | E1 | 538C30 | `Sexy::WidgetManager::RemoveBaseModal` |  |
| 538AA0 | 62 | 538D20 | `Sexy::WidgetManager::Resize` |  |
| 538B10 | 58 | 538D90 | `Sexy::WidgetManager::SetFocus` |  |
| 538B70 | 25 | 538DF0 | `Sexy::WidgetManager::GotFocus` |  |
| 538BA0 | 51 | 538E20 | `Sexy::WidgetManager::LostFocus` |  |
| 538C00 | 2C | 538E80 | `Sexy::WidgetManager::InitModalFlags` |  |
| 538C30 | 286 | 538EB0 | `Sexy::WidgetManager::DrawScreen` |  |
| 538EC0 | 2D | 539140 | `Sexy::WidgetManager::UpdateFrame` |  |
| 538EF0 | 2D | 539170 | `Sexy::WidgetManager::UpdateFrameF` |  |
| 538F20 | 17 | 5391A0 | `Sexy::WidgetManager::RemovePopupCommandWidget` |  |
| 538F40 | A6 | 5391C0 | `Sexy::WidgetManager::MousePosition` |  |
| 538FF0 | 6F | 539270 | `Sexy::WidgetManager::RehupMouse` |  |
| 539060 | A9 | 5392E0 | `Sexy::WidgetManager::MouseUp` |  |
| 539110 | 107 | 539390 | `Sexy::WidgetManager::MouseDown` |  |
| 539220 | 37 | 5394A0 | `Sexy::WidgetManager::MouseMove` |  |
| 539260 | DF | 5394E0 | `Sexy::WidgetManager::MouseDrag` |  |
| 539340 | 2E | 5395C0 | `Sexy::WidgetManager::MouseExit` |  |
| 539370 | 20 | 5395F0 | `Sexy::WidgetManager::MouseWheel` |  |
| 539390 | 49 | 539610 | `Sexy::WidgetManager::KeyChar` |  |
| 5393E0 | 33 | 539660 | `Sexy::WidgetManager::KeyDown` |  |
| 539420 | 41 | 5396A0 | `Sexy::WidgetManager::KeyUp` |  |
| 539470 | 85 | 5396F0 | `Sexy::Widget::Widget` |  |
| 539500 | 40 | 5397A0 | `Sexy::Widget::~Widget` |  |
| 539540 | DF | 5397E0 | `Sexy::Widget::WidgetRemovedHelper` |  |
| 539620 | 5 | 5398C0 | `Sexy::Widget::IsPointVisible` |  |
| 539630 | 2F | 5398D0 | `Sexy::Widget::SetVisible` |  |
| 539660 | 12 | 539900 | `Sexy::Widget::DrawOverlay` |  |
| 539680 | 95 | 539920 | `Sexy::Widget::SetColors` |  |
| 539720 | 99 | 5399C0 | `Sexy::Widget::SetColors` |  |
| 5397C0 | 74 | 539A60 | `Sexy::Widget::SetColor` |  |
| 539840 | 68 | 539AE0 | `Sexy::Widget::GetColor` |  |
| 5398B0 | 7C | 539B50 | `Sexy::Widget::GetColor` |  |
| 539930 | 5F | 539BD0 | `Sexy::Widget::Resize` |  |
| 539990 | 22 | 539C30 | `Sexy::Widget::Resize` |  |
| 5399C0 | 1F | 539C60 | `Sexy::Widget::Move` |  |
| 5399E0 | 4 | 539C80 | `Sexy::Widget::WantsFocus` |  |
| 5399F0 | 74 | 539C90 | `Sexy::Widget::SetDisabled` |  |
| 539A70 | 5 | 539D10 | `Sexy::Widget::GotFocus` |  |
| 539A80 | 5 | 539D20 | `Sexy::Widget::LostFocus` |  |
| 539A90 | 5 | 539D30 | `Sexy::Widget::Update` |  |
| 539AA0 | 46 | 539D40 | `Sexy::Widget::KeyDown` |  |
| 539AF0 | 28 | 539DA0 | `Sexy::Widget::ShowFinger` |  |
| 539B20 | 56 | 539DD0 | `Sexy::Widget::MouseDown` |  |
| 539B80 | 68 | 539E50 | `Sexy::Widget::MouseUp` |  |
| 539BF0 | 73 | 539EC0 | `Sexy::Widget::WriteCenteredLine` |  |
| 539C70 | 110 | 539F40 | `Sexy::Widget::WriteCenteredLine` |  |
| 539D80 | 46 | 53A050 | `Sexy::Widget::WriteString` |  |
| 539DD0 | 37 | 53A0A0 | `Sexy::Widget::WriteWordWrapped` |  |
| 539E10 | 1D | 53A0E0 | `Sexy::Widget::GetWordWrappedHeight` |  |
| 539E30 | 1F | 53A100 | `Sexy::Widget::GetNumDigits` |  |
| 539E50 | 104 | 53A120 | `Sexy::Widget::WriteNumberFromStrip` |  |
| 539F60 | 37 | 53A230 | `Sexy::Widget::Contains` |  |
| 539FA0 | 36 | 53A270 | `Sexy::Widget::GetInsetRect` |  |
| 539FE0 | 203 | 53A2B0 | `Sexy::Widget::Layout` |  |
| 53A240 | 64 | 53A510 | `Sexy::Slider::Slider` |  |
| 53A2B0 | 1E | 539780 | `` Sexy::Widget::`scalar deleting destructor' `` |  |
| 53A2D0 | 46 | 53A580 | `Sexy::Slider::SetValue` |  |
| 53A320 | 367 | 53A5D0 | `Sexy::Slider::Draw` |  |
| 53A690 | 10E | 53A940 | `Sexy::Slider::MouseDown` |  |
| 53A7A0 | CB | 53AA50 | `Sexy::Slider::MouseMove` |  |
| 53A870 | EC | 53AB20 | `Sexy::Slider::MouseDrag` |  |
| 53A960 | 3A | 53AC10 | `Sexy::Slider::MouseUp` |  |
| 53A9A0 | 17 | 53AC50 | `Sexy::Slider::MouseLeave` |  |
| 53A9C0 | 11F | 53AC70 | `Sexy::ListWidget::ListWidget` |  |
| 53AAE0 | 1E | 53AD90 | `` Sexy::ListWidget::`scalar deleting destructor' `` |  |
| 53AB00 | 85 | 53ADB0 | `Sexy::ListWidget::~ListWidget` |  |
| 53AB90 | 32 | 53AE40 | `Sexy::ListWidget::RemovedFromManager` |  |
| 53ABD0 | 239 | 53AE80 | `Sexy::ListWidget::GetSortKey` |  |
| 53AE10 | 4A1 | 53B0C0 | `Sexy::ListWidget::Sort` |  |
| 53B2C0 | 7B | 53B570 | `Sexy::ListWidget::GetStringAt` |  |
| 53B340 | 9D | 53B5F0 | `Sexy::ListWidget::Resize` |  |
| 53B3E0 | 460 | 53B690 | `Sexy::ListWidget::AddLine` |  |
| 53B840 | 64 | 53BAF0 | `Sexy::ListWidget::SetLine` |  |
| 53B8B0 | 27 | 53BB60 | `Sexy::ListWidget::GetLineCount` |  |
| 53B8E0 | D7 | 53BB90 | `Sexy::ListWidget::GetLineIdx` |  |
| 53B9C0 | 2A | 53BC70 | `Sexy::ListWidget::SetColor` |  |
| 53B9F0 | 5 | 53BCA0 | `Sexy::ListWidget::SetColor` |  |
| 53BA00 | B7 | 53BCB0 | `Sexy::ListWidget::SetLineColor` |  |
| 53BAC0 | 1C4 | 53BD70 | `Sexy::ListWidget::RemoveLine` |  |
| 53BC90 | 1BE | 53BF40 | `Sexy::ListWidget::RemoveAll` |  |
| 53BE50 | E2 | 53C100 | `Sexy::ListWidget::GetOptimalWidth` |  |
| 53BF40 | 55 | 53C1F0 | `Sexy::ListWidget::GetOptimalHeight` |  |
| 53BFA0 | 43 | 53C250 | `Sexy::ListWidget::OrderInManagerChanged` |  |
| 53BFF0 | 48F | 53C2A0 | `Sexy::ListWidget::Draw` |  |
| 53C480 | 41 | 53C730 | `Sexy::ListWidget::ScrollPosition` |  |
| 53C4D0 | 2F | 53C780 | `Sexy::ListWidget::SetHilite` |  |
| 53C500 | EA | 53C7B0 | `Sexy::ListWidget::MouseMove` |  |
| 53C5F0 | 36 | 53C8A0 | `Sexy::ListWidget::MouseDown` |  |
| 53C630 | 4C | 53C8E0 | `Sexy::ListWidget::MouseLeave` |  |
| 53C680 | 3E | 53C930 | `Sexy::ListWidget::SetSelect` |  |
| 53C6C0 | 5D | 53C970 | `Sexy::ListWidget::MouseWheel` |  |
| 53C720 | E | 53C9D0 | `Sexy::Insets::Insets` |  |
| 53C730 | 51 | 53C9E0 | `Sexy::HyperlinkWidget::HyperlinkWidget` |  |
| 53C790 | 1A0 | 53CA60 | `Sexy::HyperlinkWidget::Draw` |  |
| 53C930 | 12 | 53CC00 | `Sexy::HyperlinkWidget::MouseEnter` |  |
| 53C950 | 12 | 53CC20 | `Sexy::HyperlinkWidget::MouseLeave` |  |
| 53C970 | 12B | 53CC40 | `Sexy::EditWidget::EditWidget` |  |
| 53CAA0 | 1E | 53CD70 | `` Sexy::EditWidget::`scalar deleting destructor' `` |  |
| 53CAC0 | 116 | 53CD90 | `Sexy::EditWidget::~EditWidget` |  |
| 53CBE0 | 89 | 53CEB0 | `Sexy::EditWidget::ClearWidthCheckFonts` |  |
| 53CC70 | 78 | 53CF40 | `Sexy::EditWidget::AddWidthCheckFont` |  |
| 53CCF0 | 66 | 53CFC0 | `Sexy::EditWidget::SetText` |  |
| 53CD60 | C1 | 53D030 | `Sexy::EditWidget::GetDisplayString` |  |
| 53CE30 | 3 | 543290 | `std::codecvt_base::do_always_noconv` |  |
| 53CE40 | 30 | 53D100 | `Sexy::EditWidget::Resize` |  |
| 53CE70 | 4B | 53D130 | `Sexy::EditWidget::SetFont` |  |
| 53CEC0 | 526 | 53D180 | `Sexy::EditWidget::Draw` |  |
| 53D3F0 | 78 | 53D6B0 | `Sexy::EditWidget::UpdateCaretPos` |  |
| 53D470 | 5F | 53D730 | `Sexy::EditWidget::GotFocus` |  |
| 53D4D0 | 3F | 53D790 | `Sexy::EditWidget::LostFocus` |  |
| 53D510 | 5E | 53D7D0 | `Sexy::EditWidget::Update` |  |
| 53D570 | 1D4 | 53D830 | `Sexy::EditWidget::EnforceMaxPixels` |  |
| 53D750 | 35 | 53DA10 | `Sexy::EditWidget::IsPartOfWord` |  |
| 53D790 | EA8 | 53DA50 | `Sexy::EditWidget::ProcessKey` |  |
| 53E640 | 47 | 53E900 | `Sexy::EditWidget::KeyDown` |  |
| 53E690 | 14 | 53E950 | `Sexy::EditWidget::KeyChar` |  |
| 53E6B0 | 146 | 53E970 | `Sexy::EditWidget::GetCharAt` |  |
| 53E800 | 1F1 | 53EAC0 | `Sexy::EditWidget::FocusCursor` |  |
| 53EA00 | 61 | 53ECC0 | `Sexy::EditWidget::MouseDown` |  |
| 53EA70 | 65 | 53ED30 | `Sexy::EditWidget::MouseUp` |  |
| 53EAE0 | E6 | 53EDA0 | `Sexy::EditWidget::HiliteWord` |  |
| 53EBD0 | 4F | 53EE90 | `Sexy::EditWidget::MouseDrag` |  |
| 53EC20 | 10 | 53EEE0 | `Sexy::EditWidget::MouseEnter` |  |
| 53EC30 | D | 53EEF0 | `Sexy::EditWidget::MouseLeave` |  |
| 53EC40 | 39 | 53EF00 | `Sexy::EditWidget::MarkDirty` |  |
| 53EC80 | 5 | 53EF40 | `Sexy::Checkbox::MouseDown` |  |
| 53EC90 | D5 | 53EF50 | `Sexy::Checkbox::Checkbox` |  |
| 53ED70 | 39 | 53F030 | `Sexy::Checkbox::SetChecked` |  |
| 53EDB0 | 7 | 53F070 | `Sexy::Checkbox::IsChecked` |  |
| 53EDC0 | 13C | 53F080 | `Sexy::Checkbox::Draw` |  |
| 53EF00 | 38 | 53F1C0 | `Sexy::Checkbox::MouseDown` |  |
| 53EF40 | 138 | 53F200 | `Sexy::ButtonWidget::ButtonWidget` |  |
| 53F080 | 95 | 53F340 | `Sexy::ButtonWidget::~ButtonWidget` |  |
| 53F120 | 2A | 53F3E0 | `Sexy::ButtonWidget::SetFont` |  |
| 53F150 | 1B | 53F410 | `Sexy::ButtonWidget::IsButtonDown` |  |
| 53F170 | 1A | 53F430 | `Sexy::ButtonWidget::HaveButtonImage` |  |
| 53F190 | 50 | 53F450 | `Sexy::ButtonWidget::DrawButtonImage` |  |
| 53F1E0 | 658 | 53F4A0 | `Sexy::ButtonWidget::Draw` |  |
| 53F840 | 30 | 53FB00 | `Sexy::ButtonWidget::SetDisabled` |  |
| 53F870 | AA | 53FB30 | `Sexy::ButtonWidget::MouseEnter` |  |
| 53F920 | D2 | 53FBE0 | `Sexy::ButtonWidget::MouseLeave` |  |
| 53FA00 | 25 | 53FCC0 | `Sexy::ButtonWidget::MouseMove` |  |
| 53FA30 | 28 | 53FCF0 | `Sexy::ButtonWidget::MouseDown` |  |
| 53FA60 | 36 | 53FD20 | `Sexy::ButtonWidget::MouseUp` |  |
| 53FAA0 | D8 | 53FD60 | `Sexy::ButtonWidget::Update` |  |
| 53FB80 | 515 | 53FE40 | `Sexy::Dialog::Dialog` |  |
| 5400A0 | 1E | 540360 | `` Sexy::Dialog::`scalar deleting destructor' `` |  |
| 5400C0 | 12E | 540380 | `Sexy::Dialog::~Dialog` |  |
| 5401F0 | 86 | 5404B0 | `Sexy::Dialog::SetColor` |  |
| 540280 | 41 | 540540 | `Sexy::Dialog::SetButtonFont` |  |
| 5402D0 | 2A | 540590 | `Sexy::Dialog::SetHeaderFont` |  |
| 540300 | 2A | 5405C0 | `Sexy::Dialog::SetLinesFont` |  |
| 540330 | 157 | 5405F0 | `Sexy::Dialog::EnsureFonts` |  |
| 540490 | 191 | 540750 | `Sexy::Dialog::GetPreferredHeight` |  |
| 540630 | 30C | 5408F0 | `Sexy::Dialog::Draw` |  |
| 540940 | 3B | 540C00 | `Sexy::Dialog::AddedToManager` |  |
| 540980 | 3B | 540C40 | `Sexy::Dialog::RemovedFromManager` |  |
| 5409C0 | 31 | 540C80 | `Sexy::Dialog::OrderInManagerChanged` |  |
| 540A00 | 146 | 540CC0 | `Sexy::Dialog::Resize` |  |
| 540B50 | 39 | 540E10 | `Sexy::Dialog::MouseDown` |  |
| 540B90 | 10B | 540E50 | `Sexy::Dialog::MouseDrag` |  |
| 540CA0 | 24 | 540F60 | `Sexy::Dialog::MouseUp` |  |
| 540CD0 | 5 | 540F90 | `Sexy::Dialog::Update` |  |
| 540CE0 | 7 | 540FA0 | `Sexy::Dialog::IsModal` |  |
| 540CF0 | 60 | 540FB0 | `Sexy::Dialog::WaitForResult` |  |
| 540D50 | 2C | 541010 | `Sexy::Dialog::ButtonPress` |  |
| 540D80 | 33 | 541040 | `Sexy::Dialog::ButtonDepress` |  |
| 540DC0 | 3 | 539D90 | `Sexy::Widget::KeyUp` |  |
| 540DD0 | 86 | 541080 | `Sexy::DialogButton::DialogButton` |  |
| 540E60 | 1E | 53CA40 | `` Sexy::ButtonWidget::`scalar deleting destructor' `` |  |
| 540E80 | 3D6 | 541110 | `Sexy::DialogButton::Draw` |  |
| 541260 | 4A | 541540 | `std::list<Sexy::Widget*>::insert` |  |
| 5412B0 | 76 | 456A00 | `Sexy::TRect<int>::Intersection` |  |
| 541330 | 59 | 5415C0 | `std::vector<int>::push_back` |  |
| 541390 | 5D | 541620 | `std::vector<int>::erase` |  |
| 5413F0 | 125 | 541680 | `std::vector<Sexy::Color>::operator=` |  |
| 541520 | 3D | 5417B0 | `std::vector<Sexy::Color>::resize` |  |
| 541560 | 75 | 5417F0 | `std::vector<Sexy::Color>::push_back` |  |
| 5415E0 | 8E | 541870 | `std::vector<Sexy::Color>::insert` |  |
| 541670 | 3B | 541900 | `std::vector<Sexy::Color>::clear` |  |
| 5416B0 | E8 | 541980 | `std::vector<std::string>::vector<std::string>` |  |
| 5417B0 | 194 | 541A80 | `std::vector<std::string>::operator=` |  |
| 541950 | 50 | 541C20 | `std::vector<std::string>::erase` |  |
| 5419A0 | 68 | 541C70 | `std::vector<std::string>::erase` |  |
| 541A10 | 3D | 541CE0 | `std::vector<std::string>::clear` |  |
| 541A50 | 1A | 541DA0 | `std::list<Sexy::Widget*>::_Buynode` |  |
| 541A70 | 5B | 541DC0 | `std::vector<std::pair<Sexy::Widget*, int>>::resize` |  |
| 541AD0 | 1A | 541E20 | `std::list<Sexy::PreModalInfo>::_Buynode` |  |
| 541AF0 | 8A | 541E40 | `std::vector<int>::insert` |  |
| 541B80 | 23 | 59C600 | `std::vector<Sexy::DataElement*>::_Ufill` |  |
| 541BB0 | AF | 541ED0 | `std::vector<Sexy::Color>::resize` |  |
| 541C60 | 44 | 541F80 | `std::vector<Sexy::Color>::erase` |  |
| 541CB0 | 49 | 541FD0 | `std::vector<Sexy::Color>::_Buy` |  |
| 541D00 | 1A5 | 542020 | `std::vector<Sexy::Color>::_Insert_n` |  |
| 541F50 | 21 | 542270 | `std::vector<Sexy::Color>::_Ufill` |  |
| 541F80 | 1A | 5422A0 | `std::list<Sexy::EditWidget::WidthCheck>::_Buynode` |  |
| 541FA0 | 33 | 55AC30 | `std::list<Sexy::Dialog*>::_Buynode` |  |
| 541FE0 | 9A | 542300 | `std::list<Sexy::Widget*>::_Incsize` |  |
| 542080 | 6C | 5423A0 | `std::vector<std::pair<Sexy::Widget*, int>>::erase` |  |
| 5420F0 | 47 | 542410 | `std::list<Sexy::PreModalInfo>::_Buynode` |  |
| 542140 | 9A | 542460 | `std::list<Sexy::PreModalInfo>::_Incsize` |  |
| 5421E0 | 228 | 542500 | `std::vector<int>::_Insert_n` |  |
| 542410 | 75 | 542730 | `std::vector<int>::_Xlen` |  |
| 542490 | 7B | 5427B0 | `std::vector<Sexy::Color>::_Xlen` |  |
| 542510 | 35 | 55B040 | `std::list<Sexy::WidgetSafeDeleteInfo>::_Buynode` |  |
| 542550 | 9A | 542830 | `std::list<Sexy::EditWidget::WidthCheck>::_Incsize` |  |
| 5425F0 | 36 | 5428D0 | `stdext::unchecked_copy<Sexy::Color*, Sexy::Color*>` |  |
| 542630 | 2E | 542940 | `std::vector<std::string>::_Ucopy<std::_Vector_const_iterator<std::string>>` |  |
| 542660 | 24 | 542970 | `stdext::unchecked_copy<std::string*, std::string*>` |  |
| 542690 | 23 | 5429A0 | `std::vector<std::string>::_Ucopy<std::string*>` |  |
| 5426C0 | 21 | 542910 | `std::vector<Sexy::Color>::_Ucopy<Sexy::Color*>` |  |
| 5426F0 | 24 | 5429D0 | `std::fill<Sexy::Color*, Sexy::Color>` |  |
| 542720 | 3B | 542A00 | `stdext::_Unchecked_move_backward<Sexy::Color*, Sexy::Color*>` |  |
| 542760 | 4F | 542A40 | `std::_Allocate<std::_List_nod<Sexy::Widget*>::_Node>` |  |
| 5427B0 | 4F | 542AC0 | `std::_Allocate<int>` |  |
| 542800 | 4A | 542B90 | `std::_Copy_opt<std::string*, std::string*>` |  |
| 542850 | 2B | 542BE0 | `std::_Uninit_fill_n<Sexy::Color*, unsigned int, Sexy::Color, std::allocator<Sexy::Color>>` |  |
| 542880 | 2B | 542C10 | `std::_Uninit_copy<Sexy::Color*, Sexy::Color*, std::allocator<Sexy::Color>>` |  |
| 5428B0 | 71 | 542C40 | `std::_Uninit_copy<const std::string*, std::string*, std::allocator<std::string>>` |  |
| 542960 | 71 | 542CF0 | `std::_Uninit_copy<std::string*, std::string*, std::allocator<std::string>>` |  |
| 542A10 | 1B | 542DA0 | `_wmemmove_s` |  |
| 542A30 | 27 | 542DC0 | `std::char_traits<wchar_t>::_Move_s` |  |
| 542A60 | 6B | 542DF0 | `std::runtime_error::runtime_error` |  |
| 542AD0 | E | 542E60 | `std::runtime_error::what` |  |
| 542AE0 | 47 | 542E70 | `` std::runtime_error::`scalar deleting destructor' `` |  |
| 542B30 | CA | 542EC0 | `std::_Locinfo::_Locinfo` |  |
| 542C00 | D3 | 542F90 | `std::_Locinfo::~_Locinfo` |  |
| 542CE0 | 2E | 543070 | `std::_Locinfo::_Getctype` |  |
| 542D10 | 71 | 5430A0 | `std::runtime_error::runtime_error` |  |
| 542D90 | 36 | 543120 | `std::locale::id::operator unsigned int` |  |
| 542DD0 | 29 | 543160 | `std::locale::facet::_Incref` |  |
| 542E00 | 3C | 543190 | `std::locale::facet::_Decref` |  |
| 542E40 | 4C | 5431D0 | `std::locale::~locale` |  |
| 542E90 | 3A | 543220 | `std::locale::_Getfacet` |  |
| 542ED0 | 6 | 5432A0 | `std::codecvt_base::do_encoding` |  |
| 542EE0 | 7 | 543280 | `std::codecvt_base::~codecvt_base` |  |
| 542EF0 | FB | 5432B0 | `std::ctype<char>::ctype<char>` |  |
| 542FF0 | 72 | 5433B0 | `std::ctype<char>::_Getcat` |  |
| 543070 | 31 | 543430 | `std::ctype<char>::_Init` |  |
| 5430B0 | 15 | 543470 | `std::ctype<char>::do_tolower` |  |
| 5430D0 | 30 | 543490 | `std::ctype<char>::do_tolower` |  |
| 543100 | 15 | 5434C0 | `std::ctype<char>::do_toupper` |  |
| 543120 | 30 | 5434E0 | `std::ctype<char>::do_toupper` |  |
| 543150 | 7 | 543510 | `std::ctype<char>::do_widen` |  |
| 543160 | 22 | 543520 | `std::ctype<char>::do_widen` |  |
| 543190 | 36 | 543550 | `std::ctype<char>::_Do_widen_s` |  |
| 5431D0 | 7 | 543590 | `std::ctype<char>::do_narrow` |  |
| 5431E0 | 27 | 5435A0 | `std::ctype<char>::do_narrow` |  |
| 543210 | 36 | 5435D0 | `std::ctype<char>::_Do_narrow_s` |  |
| 543250 | 45 | 543610 | `` std::ctype<char>::`scalar deleting destructor' `` |  |
| 5432A0 | 32 | 543660 | `std::ios_base::failure::~failure` |  |
| 5432E0 | 12B | 5436A0 | `std::ios_base::clear` |  |
| 543410 | 36 | 5437D0 | `std::ios_base::getloc` |  |
| 543450 | 81 | 543810 | `std::ios_base::_Init` |  |
| 5434E0 | 19 | 5438A0 | `std::ios_base::failure::failure` |  |
| 543500 | 3 | 539E40 | `Sexy::Widget::MouseUp` |  |
| 543510 | 9 | 5438C0 | `Sexy::MTAutoDisallowRand::~MTAutoDisallowRand` |  |
| 543520 | 18 | 5438D0 | `std::_Fputc<char>` |  |
| 543540 | A | 5438F0 | `Sexy::AutoCrit::~AutoCrit` |  |
| 543550 | 9A | 543900 | `GetPakPtr` |  |
| 5435F0 | 60 | 5439A0 | `p_fopen` |  |
| 543650 | 32 | 543A00 | `p_fclose` |  |
| 543690 | 29 | 543A40 | `p_fseek` |  |
| 5436C0 | 26 | 543A70 | `p_ftell` |  |
| 5436F0 | 2E | 543AA0 | `p_fread` |  |
| 543720 | 3C | 543AD0 | `GetSHGetFolderPath` |  |
| 543760 | E2C | 543B10 | `Sexy::SexyAppBase::SexyAppBase` |  |
| 544590 | 1E | 544940 | `` Sexy::SexyAppBase::`scalar deleting destructor' `` |  |
| 5445B0 | 8 | 544960 | `std::map<int, Sexy::Dialog*>::~map<int, Sexy::Dialog*>` |  |
| 5445C0 | 8 | 544970 | `std::set<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>::~set<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>` |  |
| 5445D0 | 8 | 544980 | `std::map<std::pair<std::string, std::string>, Sexy::SharedImage>::~map<std::pair<std::string, std::string>, Sexy::SharedImage>` |  |
| 5445E0 | 8 | 544990 | `std::map<std::string, std::wstring>::~map<std::string, std::wstring>` |  |
| 5445F0 | 8 | 5449A0 | `std::map<std::string, bool>::~map<std::string, bool>` |  |
| 544600 | 8 | 5449B0 | `std::map<std::string, double>::~map<std::string, double>` |  |
| 544610 | 8 | 5449C0 | `std::map<std::string, std::vector<std::string>>::~map<std::string, std::vector<std::string>>` |  |
| 544620 | B2F | 5449D0 | `Sexy::SexyAppBase::~SexyAppBase` |  |
| 545150 | 199 | 545500 | `ChangeDisplayWindowEnumProc` |  |
| 5452F0 | 15 | 5456A0 | `Sexy::SexyAppBase::ClearUpdateBacklog` |  |
| 545310 | 7 | 5456C0 | `Sexy::SexyAppBase::IsScreenSaver` |  |
| 545320 | C | 5456D0 | `Sexy::SexyAppBase::AppCanRestore` |  |
| 545330 | 517 | 5456E0 | `Sexy::SexyAppBase::ReadDemoBuffer` |  |
| 545850 | 3 | 545C00 | `` `public: bool __thiscall Sexy::SexyAppBase::ReadDemoBuffer(std::string &)'::`5'::AutoFile::AutoFile `` |  |
| 545860 | A | 545C10 | `` `public: bool __thiscall Sexy::SexyAppBase::ReadDemoBuffer(std::string &)'::`5'::AutoFile::~AutoFile `` |  |
| 545870 | 21D | 545C20 | `Sexy::SexyAppBase::WriteDemoBuffer` |  |
| 545A90 | B0 | 545E40 | `Sexy::SexyAppBase::DemoSyncBuffer` |  |
| 545B40 | 9E | 545EF0 | `Sexy::SexyAppBase::DemoSyncString` |  |
| 545BE0 | 74 | 545F90 | `Sexy::SexyAppBase::DemoSyncBool` |  |
| 545C60 | 88 | 546010 | `Sexy::SexyAppBase::NewDialog` |  |
| 545CF0 | 4F | 5460A0 | `Sexy::SexyAppBase::DoDialog` |  |
| 545D40 | 64 | 5460F0 | `Sexy::SexyAppBase::GetDialog` |  |
| 545DB0 | 163 | 546160 | `Sexy::SexyAppBase::KillDialog` |  |
| 545F20 | 16 | 5462D0 | `Sexy::SexyAppBase::KillDialog` |  |
| 545F40 | 18 | 5462F0 | `Sexy::SexyAppBase::KillDialog` |  |
| 545F60 | 7 | 546310 | `Sexy::SexyAppBase::GetDialogCount` |  |
| 545F70 | 109 | 546320 | `Sexy::SexyAppBase::AddDialog` |  |
| 546080 | 19 | 546430 | `Sexy::SexyAppBase::AddDialog` |  |
| 5460A0 | 43 | 546450 | `Sexy::SexyAppBase::DialogButtonPress` |  |
| 5460F0 | 43 | 5464A0 | `Sexy::SexyAppBase::DialogButtonDepress` |  |
| 546140 | A | 5464F0 | `Sexy::SexyAppBase::URLOpenFailed` |  |
| 546150 | 1D | 546500 | `Sexy::SexyAppBase::URLOpenSucceeded` |  |
| 546170 | B0 | 546520 | `Sexy::SexyAppBase::OpenURL` |  |
| 546220 | 175 | 5465D0 | `Sexy::SexyAppBase::GetProductVersion` |  |
| 5463A0 | 28 | 546750 | `Sexy::SexyAppBase::WaitForLoadingThread` |  |
| 5463D0 | 4C0 | 546780 | `Sexy::SexyAppBase::TakeScreenshot` |  |
| 546890 | 27DD | 546C40 | `Sexy::SexyAppBase::DumpProgramInfo` |  |
| 549090 | 1E | 549440 | `` std::basic_fstream<char>::`vbase destructor' `` |  |
| 5490B0 | 38 | 549460 | `std::multimap<int, Sexy::MemoryImage*, std::greater<int>>::~multimap<int, Sexy::MemoryImage*, std::greater<int>>` |  |
| 5490F0 | 4C | 5494A0 | `Sexy::SexyAppBase::GetLoadingThreadProgress` |  |
| 549140 | 3C2 | 5494F0 | `Sexy::SexyAppBase::RegistryWrite` |  |
| 549510 | 31 | 5498C0 | `Sexy::SexyAppBase::RegistryWriteString` |  |
| 549550 | 12 | 549900 | `Sexy::SexyAppBase::RegistryWriteInteger` |  |
| 549570 | 1F | 549920 | `Sexy::SexyAppBase::RegistryWriteBoolean` |  |
| 549590 | 34E | 549940 | `Sexy::SexyAppBase::WriteToRegistry` |  |
| 5498E0 | 2BF | 549C90 | `Sexy::SexyAppBase::RegistryEraseValue` |  |
| 549BA0 | 1A | 549F50 | `Sexy::SexyAppBase::RegistryRead` |  |
| 549BC0 | 3E7 | 549F70 | `Sexy::SexyAppBase::RegistryReadKey` |  |
| 549FB0 | 8F | 54A360 | `Sexy::SexyAppBase::RegistryReadString` |  |
| 54A040 | 47 | 54A3F0 | `Sexy::SexyAppBase::RegistryReadInteger` |  |
| 54A090 | 2E | 54A440 | `Sexy::SexyAppBase::RegistryReadBoolean` |  |
| 54A0C0 | 55D | 54A470 | `Sexy::SexyAppBase::ReadFromRegistry` |  |
| 54A620 | 283 | 54A9D0 | `Sexy::SexyAppBase::WriteBytesToFile` |  |
| 54A8B0 | 1E | 54AC60 | `Sexy::SexyAppBase::WriteBufferToFile` |  |
| 54A8D0 | 535 | 54AC80 | `Sexy::SexyAppBase::ReadBufferFromFile` |  |
| 54AE10 | 9C | 54B1C0 | `Sexy::SexyAppBase::FileExists` |  |
| 54AEB0 | 34 | 54B260 | `Sexy::SexyAppBase::EraseFile` |  |
| 54AEF0 | 35 | 54B2A0 | `Sexy::SexyAppBase::SEHOccured` |  |
| 54AF30 | 526 | 54B2E0 | `Sexy::SexyAppBase::GetGameSEHInfo` |  |
| 54B460 | 117 | 54B810 | `Sexy::SexyAppBase::Shutdown` |  |
| 54B580 | 35 | 54B930 | `Sexy::SexyAppBase::RestoreScreenResolution` |  |
| 54B5C0 | F | 54B970 | `Sexy::SexyAppBase::DoExit` |  |
| 54B5D0 | 40 | 54B980 | `Sexy::SexyAppBase::UpdateFrames` |  |
| 54B610 | 2A | 54B9C0 | `Sexy::SexyAppBase::DoUpdateFramesF` |  |
| 54B640 | E3 | 54B9F0 | `Sexy::SexyAppBase::DoUpdateFrames` |  |
| 54B730 | 196 | 54BAE0 | `Sexy::SexyAppBase::Redraw` |  |
| 54B8D0 | 411 | 54BC80 | `CalculateFPS` |  |
| 54BCF0 | 27D | 54C0A0 | `FPSDrawCoords` |  |
| 54BF70 | 321 | 54C320 | `CalculateDemoTimeLeft` |  |
| 54C2A0 | 2FC | 54C650 | `Sexy::SexyAppBase::DrawDirtyStuff` |  |
| 54C5A0 | 17A | 54C950 | `Sexy::SexyAppBase::LogScreenSaverError` |  |
| 54C720 | 30 | 54CAD0 | `Sexy::SexyAppBase::BeginPopup` |  |
| 54C750 | 40 | 54CB00 | `Sexy::SexyAppBase::EndPopup` |  |
| 54C790 | 7B | 54CB40 | `Sexy::SexyAppBase::MsgBox` |  |
| 54C810 | E7 | 54CBC0 | `Sexy::SexyAppBase::MsgBox` |  |
| 54C900 | 1BD | 54CCB0 | `Sexy::SexyAppBase::Popup` |  |
| 54CAC0 | 20B | 54CE70 | `Sexy::SexyAppBase::Popup` |  |
| 54CCD0 | 51 | 54D080 | `Sexy::SexyAppBase::SafeDeleteWidget` |  |
| 54CD30 | 35E | 54D0E0 | `MarkerListDialogProc` |  |
| 54D090 | 7 | 54D440 | `lpdwAlign` |  |
| 54D0A0 | 127 | 54D450 | `ListDemoMarkers` |  |
| 54D1D0 | 2FB | 54D580 | `JumpToTimeDialogProc` |  |
| 54D4D0 | 1E0 | 54D880 | `DemoJumpToTime` |  |
| 54D6B0 | 97 | 54DA60 | `ToggleDemoSoundVolume` |  |
| 54D750 | 358 | 54DB00 | `ScreenSaverWindowProc` |  |
| 54DBB0 | 9B8 | 54DF60 | `Sexy::SexyAppBase::WindowProc` |  |
| 54E730 | 95 | 54EAE0 | `Sexy::SexyAppBase::HandleNotifyGameMessage` |  |
| 54E7D0 | 9A | 54EB80 | `Sexy::SexyAppBase::RehupFocus` |  |
| 54E870 | 35 | 54EC20 | `Sexy::SexyAppBase::ClearKeysDown` |  |
| 54E8B0 | 89 | 54EC60 | `Sexy::SexyAppBase::WriteDemoTimingBlock` |  |
| 54E940 | 78 | 54ECF0 | `Sexy::SexyAppBase::PrepareDemoCommand` |  |
| 54E9C0 | 31A | 54ED70 | `Sexy::SexyAppBase::ProcessDemo` |  |
| 54ED30 | 95A | 54F0E0 | `Sexy::SexyAppBase::ShowMemoryUsage` | 不同 |
| 54F690 | 38 | 54FA40 | `std::map<Sexy::PixelFormat, std::pair<int, int>>::~map<Sexy::PixelFormat, std::pair<int, int>>` |  |
| 54F6D0 | 21 | 54FA80 | `Sexy::SexyAppBase::IsAltKeyUsed` |  |
| 54F700 | 2AA | 54FAB0 | `Sexy::SexyAppBase::DebugKeyDown` |  |
| 54F9B0 | 5 | 54FD60 | `Sexy::SexyAppBase::DebugKeyDownAsync` |  |
| 54F9C0 | B2A | 54FD70 | `Sexy::SexyAppBase::ProcessDeferredMessages` |  |
| 5505F0 | 2D | 5509B0 | `Sexy::SexyAppBase::NotifyCrashHook` |  |
| 550620 | 79E | 5509E0 | `Sexy::SexyAppBase::MakeWindow` |  |
| 550DC0 | 71 | 551180 | `Sexy::SexyAppBase::DeleteNativeImageData` |  |
| 550E40 | C6 | 551200 | `Sexy::SexyAppBase::DeleteExtraImageData` |  |
| 550F10 | 71 | 5512D0 | `Sexy::SexyAppBase::ReInitImages` |  |
| 550F90 | 6C | 551350 | `Sexy::SexyAppBase::LoadingThreadProcStub` |  |
| 551000 | 37 | 5513C0 | `Sexy::SexyAppBase::StartLoadingThread` |  |
| 551040 | 11A | 551400 | `Sexy::SexyAppBase::CursorThreadProc` |  |
| 551160 | 14 | 551520 | `Sexy::SexyAppBase::CursorThreadProcStub` |  |
| 551180 | 30 | 551540 | `Sexy::SexyAppBase::StartCursorThread` |  |
| 5511B0 | B9 | 551570 | `Sexy::SexyAppBase::SwitchScreenMode` |  |
| 551270 | 22 | 551630 | `Sexy::SexyAppBase::SwitchScreenMode` |  |
| 5512A0 | 23 | 551660 | `Sexy::SexyAppBase::SwitchScreenMode` |  |
| 5512D0 | 46 | 551690 | `Sexy::SexyAppBase::SetAlphaDisabled` |  |
| 551320 | 20F | 5516E0 | `Sexy::SexyAppBase::EnforceCursor` |  |
| 551530 | F9 | 5518F0 | `Sexy::SexyAppBase::ProcessSafeDeleteList` |  |
| 551630 | 6C | 5519F0 | `Sexy::SexyAppBase::UpdateFTimeAcc` |  |
| 5516A0 | 57D | 551A60 | `Sexy::SexyAppBase::Process` |  |
| 551C20 | 37 | 551FE0 | `Sexy::SexyAppBase::DoMainLoop` |  |
| 551C60 | 174 | 552020 | `Sexy::SexyAppBase::UpdateAppStep` |  |
| 551DE0 | 46 | 5521A0 | `Sexy::SexyAppBase::UpdateApp` |  |
| 551E30 | CE | 5521F0 | `Sexy::SexyAppBase::InitDDInterface` |  |
| 551F00 | 1EF | 5522C0 | `Sexy::SexyAppBase::Start` |  |
| 5520F0 | 2ED | 5524C0 | `Sexy::SexyAppBase::LoadProperties` |  |
| 5523E0 | 81 | 5527B0 | `Sexy::SexyAppBase::ShowResourceError` |  |
| 552470 | 62 | 552840 | `Sexy::SexyAppBase::GetBoolean` |  |
| 5524E0 | 62 | 5528B0 | `Sexy::SexyAppBase::GetInteger` |  |
| 552550 | 9B | 552920 | `Sexy::SexyAppBase::GetString` |  |
| 5525F0 | E8 | 5529C0 | `Sexy::SexyAppBase::SetString` |  |
| 5526E0 | 44 | 552AB0 | `std::pair<const std::string, std::wstring>::~pair<const std::string, std::wstring>` |  |
| 552730 | BF | 552B00 | `Sexy::SexyAppBase::SetBoolean` |  |
| 5527F0 | BE | 552BC0 | `Sexy::SexyAppBase::SetInteger` |  |
| 5528B0 | C0 | 552C80 | `Sexy::SexyAppBase::SetDouble` |  |
| 552970 | 22 | 552D40 | `std::pair<std::string, int>::~pair<std::string, int>` |  |
| 5529A0 | AF | 552D70 | `Sexy::SexyAppBase::DoParseCmdLine` |  |
| 552A50 | 1A3 | 552E20 | `Sexy::SexyAppBase::ParseCmdLine` |  |
| 552C00 | 2D5 | 552FD0 | `GetMaxDemoFileNum` |  |
| 552EE0 | 38 | 5532B0 | `std::set<int>::~set<int>` |  |
| 552F20 | 677 | 5532F0 | `Sexy::SexyAppBase::HandleCmdLineParam` |  |
| 5535A0 | E7 | 553980 | `Sexy::SexyAppBase::CreateMusicInterface` |  |
| 553690 | C44 | 553A70 | `Sexy::SexyAppBase::Init` |  |
| 5542E0 | 2F | 5546C0 | `Sexy::SexyAppBase::HandleGameAlreadyRunning` |  |
| 554310 | 104 | 5546F0 | `Sexy::SexyAppBase::CopyToClipboard` |  |
| 554420 | B3 | 554800 | `Sexy::SexyAppBase::GetClipboard` |  |
| 5544E0 | D | 5548C0 | `Sexy::SexyAppBase::SetCursor` |  |
| 5544F0 | D | 5548D0 | `Sexy::SexyAppBase::EnableCustomCursors` |  |
| 554500 | 22A | 5548E0 | `Sexy::SexyAppBase::GetImage` |  |
| 554730 | CE | 554B10 | `Sexy::SexyAppBase::CopyImage` |  |
| 554800 | 39 | 554BE0 | `Sexy::SexyAppBase::CopyImage` |  |
| 554840 | 2F | 554C20 | `Sexy::SexyAppBase::PlaySample` |  |
| 554870 | 41 | 554C50 | `Sexy::SexyAppBase::PlaySample` |  |
| 5548C0 | C | 554CA0 | `Sexy::SexyAppBase::IsMuted` |  |
| 5548D0 | 4D | 554CB0 | `Sexy::SexyAppBase::Mute` |  |
| 554920 | 56 | 554D00 | `Sexy::SexyAppBase::Unmute` |  |
| 554980 | 7 | 554D60 | `Sexy::SexyAppBase::GetMusicVolume` |  |
| 554990 | 38 | 554D70 | `Sexy::SexyAppBase::SetMusicVolume` |  |
| 5549D0 | 7 | 554DB0 | `Sexy::SexyAppBase::GetSfxVolume` |  |
| 5549E0 | 38 | 554DC0 | `Sexy::SexyAppBase::SetSfxVolume` |  |
| 554A20 | D | 554E00 | `Sexy::SexyAppBase::GetMasterVolume` |  |
| 554A30 | 20 | 554E10 | `Sexy::SexyAppBase::SetMasterVolume` |  |
| 554A50 | 75 | 554E30 | `Sexy::SexyAppBase::AddMemoryImage` |  |
| 554AD0 | B4 | 554EB0 | `Sexy::SexyAppBase::RemoveMemoryImage` |  |
| 554B90 | 16 | 554F70 | `Sexy::SexyAppBase::Remove3DData` |  |
| 554BB0 | A | 554F90 | `Sexy::SexyAppBase::Is3DAccelerated` |  |
| 554BC0 | 1E | 554FA0 | `Sexy::SexyAppBase::Is3DAccelerationSupported` |  |
| 554BE0 | 2B | 554FC0 | `Sexy::SexyAppBase::Is3DAccelerationRecommended` |  |
| 554C10 | 5E | 554FF0 | `Sexy::SexyAppBase::DemoSyncRefreshRate` |  |
| 554C70 | 215 | 555050 | `Sexy::SexyAppBase::Set3DAcclerated` |  |
| 554E90 | 2A6 | 555270 | `Sexy::SexyAppBase::SetSharedImage` |  |
| 555140 | 43 | 5414F0 | `std::pair<std::string, std::string>::~pair<std::string, std::string>` |  |
| 555190 | 326 | 555520 | `Sexy::SexyAppBase::GetSharedImage` |  |
| 5554C0 | 121 | 555850 | `Sexy::SexyAppBase::CleanSharedImages` |  |
| 5555F0 | 5 | 555980 | `Sexy::SexyAppBase::OverrideWindowProc` |  |
| 555600 | CB | 555990 | `std::basic_ostream<char>::operator<<` |  |
| 555750 | 9D | 555AE0 | `std::basic_ostream<char>::put` |  |
| 555870 | 52 | 555C00 | `std::basic_ostream<char>::flush` |  |
| 5558D0 | E | 555C60 | `std::basic_ios<char>::~basic_ios<char>` |  |
| 5558E0 | F | 555C70 | `std::basic_istream<char>::~basic_istream<char>` |  |
| 5558F0 | 2B | 555C80 | `std::basic_streambuf<char>::~basic_streambuf<char>` |  |
| 555920 | 6 | 555CB0 | `std::basic_streambuf<char>::overflow` |  |
| 555930 | 4 | 555CC0 | `std::basic_streambuf<char>::underflow` |  |
| 555940 | 28 | 555CD0 | `std::basic_streambuf<char>::uflow` |  |
| 555970 | 16 | 555D00 | `std::basic_streambuf<char>::xsgetn` |  |
| 555990 | 94 | 555D20 | `std::basic_streambuf<char>::_Xsgetn_s` |  |
| 555A30 | 92 | 555DC0 | `std::basic_streambuf<char>::xsputn` |  |
| 555AD0 | 1A | 555E60 | `std::basic_streambuf<char>::seekoff` |  |
| 555AF0 | 1A | 555E80 | `std::basic_streambuf<char>::seekpos` |  |
| 555B10 | 5 | 555EA0 | `std::basic_streambuf<char>::setbuf` |  |
| 555B20 | 3 | 5F7710 | `_jpeg_mem_init` |  |
| 555B30 | 40 | 555EB0 | `std::wstring::wstring` |  |
| 555B70 | 97 | 555EF0 | `std::wstring::erase` |  |
| 555C10 | DC | 555F90 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::insert` |  |
| 555CF0 | 2BF | 556070 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::erase` |  |
| 555FB0 | 6A | 556330 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::find` |  |
| 556020 | 1D | 5563C0 | `std::list<tagMSG>::~list<tagMSG>` |  |
| 556040 | E0 | 5563E0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::insert` |  |
| 556120 | 2BF | 5564C0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |  |
| 5563E0 | 6A | 556780 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::find` |  |
| 556450 | D8 | 5567F0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::insert` |  |
| 556530 | 322 | 5568D0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::erase` |  |
| 556860 | 1A | 5BE6B0 | `std::list<std::string>::_Tidy` |  |
| 556880 | 26 | 556C00 | `std::list<std::pair<std::string, int>>::push_back` |  |
| 5568B0 | 15F | 556C30 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::insert` |  |
| 556A10 | 15F | 556D90 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::insert` |  |
| 556B70 | 15F | 556F70 | `std::_Tree<std::_Tmap_traits<std::string, double>>::insert` |  |
| 556CD0 | 7B | 541D20 | `std::pair<std::string, std::string>::pair<std::string, std::string>` |  |
| 556D50 | 85 | 5570D0 | `std::map<HWND__*, tagRECT, std::less<HWND__*>>::operator[]` |  |
| 556DE0 | 73 | 557160 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::find` |  |
| 556E60 | DF | 5571E0 | `std::basic_fstream<char>::basic_fstream<char>` |  |
| 556F40 | 8F | 5572C0 | `std::basic_fstream<char>::~basic_fstream<char>` |  |
| 556FD0 | 37 | 557350 | `std::basic_iostream<char>::~basic_iostream<char>` |  |
| 557010 | 81 | 557390 | `std::basic_filebuf<char>::~basic_filebuf<char>` |  |
| 5570A0 | 32B | 557420 | `std::basic_filebuf<char>::overflow` |  |
| 5573D0 | 6E | 557750 | `std::basic_filebuf<char>::pbackfail` |  |
| 557440 | 45 | 5577C0 | `std::basic_filebuf<char>::underflow` |  |
| 557490 | 355 | 557810 | `std::basic_filebuf<char>::uflow` |  |
| 5577F0 | DB | 557B70 | `std::basic_filebuf<char>::seekoff` |  |
| 5578D0 | EB | 557C50 | `std::basic_filebuf<char>::seekpos` |  |
| 5579C0 | 7F | 557D40 | `std::basic_filebuf<char>::setbuf` |  |
| 557A40 | 30 | 557DC0 | `std::basic_filebuf<char>::sync` |  |
| 557A70 | 3B | 557DF0 | `std::basic_filebuf<char>::imbue` |  |
| 557AB0 | 7F | 557E30 | `std::map<Sexy::PixelFormat, std::pair<int, int>>::operator[]` |  |
| 557B30 | 7C | 557EB0 | `std::pair<const std::string, std::wstring>::pair<const std::string, std::wstring>` |  |
| 557BB0 | DE | 557F30 | `std::_Tree<std::_Tset_traits<int>>::insert` |  |
| 557C90 | 39 | 558010 | `` std::basic_ostream<char>::`vector deleting destructor' `` |  |
| 557CD0 | 28 | 558050 | `` std::basic_ios<char>::`scalar deleting destructor' `` |  |
| 557D00 | 39 | 558080 | `` std::basic_istream<char>::`scalar deleting destructor' `` |  |
| 557D40 | 40 | 5580C0 | `` std::basic_streambuf<char>::`scalar deleting destructor' `` |  |
| 557D80 | 76 | 542B10 | `std::pair<std::string, std::string>::pair<std::string, std::string>` |  |
| 557E00 | 35 | 558100 | `` std::basic_fstream<char>::`vector deleting destructor' `` |  |
| 557E40 | 61 | 558140 | `` std::basic_iostream<char>::`scalar deleting destructor' `` |  |
| 557EB0 | 1E | 5581B0 | `` std::basic_filebuf<char>::`vector deleting destructor' `` |  |
| 557ED0 | 11 | 5581D0 | `std::basic_streambuf<char>::_Gnavail` |  |
| 557EF0 | 11 | 5581F0 | `std::basic_streambuf<char>::_Pnavail` |  |
| 557F10 | 26 | 558210 | `std::wstring::wstring` |  |
| 557F40 | 1ED | 558240 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Insert` |  |
| 558130 | 1C | 5BF2A0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Max` |  |
| 558150 | 38 | 558430 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Tidy` |  |
| 558190 | 1E8 | 558490 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Insert` |  |
| 558380 | 4C | 55C640 | `std::_Tree<std::_Tset_traits<int>>::_Lrotate` |  |
| 5583D0 | 38 | 5586F0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Tidy` |  |
| 558410 | 1E6 | 558730 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Insert` |  |
| 558600 | 4C | 558920 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Lrotate` |  |
| 558650 | 1C | 558970 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Max` |  |
| 558670 | 50 | 558990 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Rrotate` |  |
| 5586C0 | 38 | 5589E0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Tidy` |  |
| 558700 | 1A | 558A20 | `std::list<std::pair<std::string, int>>::_Buynode` |  |
| 558720 | 1E8 | 558A40 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Insert` |  |
| 558910 | 38 | 558C30 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Tidy` |  |
| 558950 | 1E8 | 558C70 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Insert` |  |
| 558B40 | 38 | 558E60 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Tidy` |  |
| 558B80 | 1E8 | 558EA0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Insert` |  |
| 558D70 | 38 | 559090 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Tidy` |  |
| 558DB0 | 38 | 5590D0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Tidy` |  |
| 558DF0 | 1C6 | 559110 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::insert` |  |
| 558FC0 | 37 | 5592E0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::lower_bound` |  |
| 559000 | 46 | 559320 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Tidy` |  |
| 559050 | 6A | 559370 | `std::basic_iostream<char>::basic_iostream<char>` |  |
| 5590C0 | 104 | 5593E0 | `std::basic_filebuf<char>::open` |  |
| 5591D0 | 4B | 5594F0 | `std::basic_filebuf<char>::close` |  |
| 559220 | 312 | 559540 | `std::basic_filebuf<char>::_Endwrite` |  |
| 559540 | 64 | 559860 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::insert` |  |
| 5595B0 | 1C0 | 5598D0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::insert` |  |
| 559770 | 1E8 | 559A90 | `std::_Tree<std::_Tset_traits<int>>::_Insert` |  |
| 559960 | 85 | 559C80 | `std::basic_ostream<char>::sentry::sentry` |  |
| 5599F0 | 70 | 559D10 | `std::basic_ostream<char>::sentry::~sentry` |  |
| 559A60 | 24D | 559D80 | `std::num_put<char>::do_put` |  |
| 559CB0 | 92 | 559FD0 | `std::num_put<char>::do_put` |  |
| 559D50 | 92 | 55A070 | `std::num_put<char>::do_put` |  |
| 559DF0 | 92 | 55A110 | `std::num_put<char>::do_put` |  |
| 559E90 | 92 | 55A1B0 | `std::num_put<char>::do_put` |  |
| 559F30 | 1CE | 55A250 | `std::num_put<char>::do_put` |  |
| 55A100 | 1D4 | 55A420 | `std::num_put<char>::do_put` |  |
| 55A2E0 | 79 | 55A600 | `std::num_put<char>::do_put` |  |
| 55A360 | 1C | 55A680 | `std::codecvt<char, char, int>::do_out` |  |
| 55A380 | 12 | 55A6A0 | `std::codecvt<char, char, int>::do_unshift` |  |
| 55A3A0 | 15 | 55A6C0 | `std::codecvt<char, char, int>::do_length` |  |
| 55A3C0 | 1F | 543260 | `` std::locale::facet::`scalar deleting destructor' `` |  |
| 55A3E0 | 53 | 55A6E0 | `std::basic_ostream<char>::_Osfx` |  |
| 55A440 | 8F | 55A740 | `std::basic_istream<char>::basic_istream<char>` |  |
| 55A4D0 | A3 | 55A7D0 | `std::basic_streambuf<char>::basic_streambuf<char>` |  |
| 55A580 | 30 | 55A880 | `std::basic_streambuf<char>::getloc` |  |
| 55A5B0 | 58 | 55A8B0 | `std::basic_streambuf<char>::_Init` |  |
| 55A610 | EF | 55A910 | `std::wstring::assign` |  |
| 55A700 | DA | 55AA00 | `std::wstring::assign` |  |
| 55A7E0 | 37 | 55AAE0 | `std::_String_const_iterator<char>::operator*` |  |
| 55A820 | C7 | 55AB20 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::erase` |  |
| 55A8F0 | 9A | 55AC70 | `std::list<Sexy::Dialog*>::_Incsize` |  |
| 55A990 | 3A | 55AD10 | `std::list<tagMSG>::_Buynode` |  |
| 55A9D0 | 9A | 55AD50 | `std::list<tagMSG>::_Incsize` |  |
| 55AA70 | C7 | 55ADF0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |  |
| 55AB40 | C7 | 55AEC0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::erase` |  |
| 55AC10 | 95 | 55AF90 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Buynode` |  |
| 55ACC0 | 9A | 55B080 | `std::list<Sexy::WidgetSafeDeleteInfo>::_Incsize` |  |
| 55AD60 | 58 | 5BC690 | `std::list<std::string>::clear` |  |
| 55ADC0 | 77 | 55B120 | `std::list<std::pair<std::string, int>>::_Buynode` |  |
| 55AE50 | 9A | 55B1B0 | `std::list<std::pair<std::string, int>>::_Incsize` |  |
| 55AEF0 | C7 | 55B250 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::erase` |  |
| 55AFC0 | 4C | 55B320 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Lrotate` |  |
| 55B010 | 50 | 55B370 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Rrotate` |  |
| 55B060 | 86 | 55B3C0 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Buynode` |  |
| 55B100 | C7 | 55B460 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::erase` |  |
| 55B1D0 | 8A | 55B530 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Lbound` |  |
| 55B260 | 4C | 55B5C0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Lrotate` |  |
| 55B2B0 | A1 | 55B660 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Buynode` |  |
| 55B370 | C7 | 55B720 | `std::_Tree<std::_Tmap_traits<std::string, double>>::erase` |  |
| 55B440 | 4C | 55B7F0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Lrotate` |  |
| 55B490 | A1 | 55B890 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Buynode` |  |
| 55B550 | C7 | 55B950 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::erase` |  |
| 55B620 | 61 | 55BA90 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::const_iterator::_Inc` |  |
| 55B690 | B2 | 55BB00 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::insert` |  |
| 55B750 | B7 | 55BBC0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::erase` |  |
| 55B810 | 220 | 55BC80 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Insert` |  |
| 55BA30 | C7 | 55BEA0 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::erase` |  |
| 55BB00 | 1ED | 55BF70 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::_Insert` |  |
| 55BCF0 | DC | 55C1D0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::insert` |  |
| 55BDD0 | C7 | 55C2B0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::erase` |  |
| 55BEA0 | 1ED | 55C380 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Insert` |  |
| 55C090 | C7 | 55C570 | `std::_Tree<std::_Tset_traits<int>>::erase` |  |
| 55C160 | 50 | 5586A0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Rrotate` |  |
| 55C1B0 | 77 | 55EB60 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::const_iterator::_Dec` |  |
| 55C230 | 6D4 | 55C6D0 | `std::num_put<char>::_Fput` |  |
| 55C910 | 91 | 55CDB0 | `std::num_put<char>::_Ifmt` |  |
| 55C9B0 | 31C | 55CE50 | `std::num_put<char>::_Iput` |  |
| 55CCD0 | 7A | 55D170 | `std::num_put<char>::_Put` |  |
| 55CD50 | 71 | 55D1F0 | `std::num_put<char>::_Rep` |  |
| 55CDD0 | 1D | 55D270 | `std::numpunct<char>::falsename` |  |
| 55CDF0 | 1D | 55D290 | `std::numpunct<char>::truename` |  |
| 55CE10 | 4 | 55D2B0 | `std::numpunct<char>::do_decimal_point` |  |
| 55CE20 | 4 | 55D2C0 | `std::numpunct<char>::do_thousands_sep` |  |
| 55CE30 | 4C | 55D2D0 | `std::numpunct<char>::do_grouping` |  |
| 55CE80 | 4C | 55D320 | `std::numpunct<char>::do_falsename` |  |
| 55CED0 | 4C | 55D370 | `std::numpunct<char>::do_truename` |  |
| 55CF20 | 43 | 55D3C0 | `` std::numpunct<char>::`scalar deleting destructor' `` |  |
| 55CF70 | FD | 55D410 | `std::string::insert` |  |
| 55D070 | C7 | 55D510 | `std::wstring::_Grow` |  |
| 55D140 | 37 | 55D5E0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Buynode` |  |
| 55D180 | 37 | 55D620 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Buynode` |  |
| 55D1C0 | 31A | 55D660 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::erase` |  |
| 55D4E0 | 37 | 55D980 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Buynode` |  |
| 55D520 | 30F | 55D9C0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::erase` |  |
| 55D830 | 37 | 5C30E0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Buynode` |  |
| 55D870 | 30F | 55DCD0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::erase` |  |
| 55DB80 | 37 | 55DFE0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Buynode` |  |
| 55DBC0 | 323 | 55E020 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::erase` |  |
| 55DEF0 | 37 | 55E350 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Buynode` |  |
| 55DF30 | 77 | 55E390 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::const_iterator::_Dec` |  |
| 55DFB0 | 2C6 | 55E410 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::erase` |  |
| 55E280 | 35 | 55E6E0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::clear` |  |
| 55E2C0 | 45 | 55E720 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Lrotate` |  |
| 55E310 | 49 | 55E770 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Rrotate` |  |
| 55E360 | 37 | 55E7C0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Buynode` |  |
| 55E3A0 | 4A | 55E800 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Buynode` |  |
| 55E3F0 | 2BF | 55E850 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::erase` |  |
| 55E6B0 | 4C | 59DE70 | `std::_Tree<std::_Tmap_traits<char, int>>::_Lrotate` |  |
| 55E700 | 38 | 55ABF0 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::_Buynode` |  |
| 55E740 | 61 | 55BA20 | `std::_Tree<std::_Tmap_traits<int, Sexy::Dialog*>>::const_iterator::_Inc` |  |
| 55E7B0 | 2BF | 55EBE0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::erase` |  |
| 55EA70 | 4C | 55EEA0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Lrotate` |  |
| 55EAC0 | 50 | 55EEF0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Rrotate` |  |
| 55EB10 | 37 | 55EF40 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Buynode` |  |
| 55EB50 | 3E | 55EF80 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Buynode` |  |
| 55EB90 | 77 | 55EFC0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::const_iterator::_Dec` |  |
| 55EC10 | 2BF | 55F040 | `std::_Tree<std::_Tset_traits<int>>::erase` |  |
| 55EED0 | CB | 55F300 | `std::num_put<char>::_Putgrouped` |  |
| 55EFA0 | 50 | 55F3D0 | `std::ostreambuf_iterator<char, std::char_traits<char>>::operator=` |  |
| 55EFF0 | 1D | 55F420 | `std::numpunct<char>::grouping` |  |
| 55F010 | 23 | 55F440 | `std::numpunct<char>::_Tidy` |  |
| 55F040 | 77 | 55F470 | `std::pair<const std::string, std::wstring>::pair<const std::string, std::wstring>` |  |
| 55F0C0 | 71 | 55F4F0 | `std::basic_ios<char>::widen` |  |
| 55F140 | 80 | 55F570 | `std::wstring::_Copy` |  |
| 55F290 | 35 | 5A0180 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Erase` |  |
| 55F2D0 | 7D | 55F6C0 | `std::_Tree<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Erase` |  |
| 55F350 | 76 | 55F740 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Erase` |  |
| 55F3D0 | 1C | 55F7C0 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::_Max` |  |
| 55F3F0 | 1C | 59C820 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Max` |  |
| 55F410 | 56 | 55F7E0 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Erase` |  |
| 55F470 | 86 | 55F840 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Erase` |  |
| 55F500 | 1C | 55F8D0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Max` |  |
| 55F520 | 50 | 55B840 | `std::_Tree<std::_Tmap_traits<std::string, double>>::_Rrotate` |  |
| 55F570 | 1C | 55F930 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Max` |  |
| 55F590 | 77 | 55F950 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::const_iterator::_Dec` |  |
| 55F610 | 61 | 55F9D0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::const_iterator::_Inc` |  |
| 55F680 | 35 | 55FA40 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Erase` |  |
| 55F6C0 | 1C | 55FA80 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Max` |  |
| 55F6E0 | 77 | 55FAA0 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::const_iterator::_Dec` |  |
| 55F760 | 61 | 55FB20 | `std::_Tree<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::const_iterator::_Inc` |  |
| 55F7D0 | 61 | 5A0260 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::const_iterator::_Inc` |  |
| 55F840 | 61 | 55FC00 | `std::_Tree<std::_Tmap_traits<std::string, std::wstring>>::const_iterator::_Inc` |  |
| 55F8B0 | 61 | 55FB90 | `std::_Tree<std::_Tmap_traits<std::string, double>>::const_iterator::_Inc` |  |
| 55F920 | 61 | 55C160 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::const_iterator::_Inc` |  |
| 55F990 | 12B | 55FC70 | `std::use_facet<std::ctype<char>>` |  |
| 55FAC0 | 1D4 | 55FDA0 | `std::operator<<<std::char_traits<char>>` |  |
| 55FCD0 | 20C | 55FFB0 | `std::operator<<<char,std::char_traits<char>,std::allocator<char>>` |  |
| 55FF20 | 12B | 560200 | `std::use_facet<std::num_put<char>>` |  |
| 560050 | 12B | 560330 | `std::use_facet<std::codecvt<char, char, int>>` |  |
| 560180 | 7B | 560460 | `std::operator<<std::string,std::string>` |  |
| 560200 | 12B | 5604E0 | `std::use_facet<std::numpunct<char>>` |  |
| 560330 | 51 | 560660 | `std::_Allocate<std::_List_nod<std::pair<std::string, int>>::_Node>` |  |
| 560390 | 4E | 5606C0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::pair<std::string, std::string>, Sexy::SharedImage>>::_Node>` |  |
| 5603E0 | 63 | 560710 | `std::_Construct<std::pair<std::string, int>, std::pair<std::string, int>>` |  |
| 560450 | 4E | 5A0840 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Node>` |  |
| 5604A0 | 4B | 5A08F0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, Sexy::CharData>>::_Node>` |  |
| 5604F0 | 53 | 5607D0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Node>` |  |
| 560550 | 55 | 560830 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<Sexy::PixelFormat, std::pair<int, int>>>::_Node>` |  |
| 5605B0 | 56 | 560890 | `std::_Allocate<wchar_t>` |  |
| 560610 | 51 | 5608F0 | `std::pair<const std::string, std::vector<std::string>>::~pair<const std::string, std::vector<std::string>>` |  |
| 560670 | 6E | 560950 | `std::num_put<char>::_Getcat` |  |
| 5606E0 | 6E | 5609C0 | `std::codecvt<char, char, int>::_Getcat` |  |
| 560750 | 6E | 560A30 | `std::numpunct<char>::_Getcat` |  |
| 5607C0 | A4 | 560AA0 | `std::num_put<char>::num_put<char>` |  |
| 560870 | 99 | 560B50 | `std::codecvt<char, char, int>::codecvt<char, char, int>` |  |
| 560910 | C4 | 560BF0 | `std::numpunct<char>::numpunct<char>` |  |
| 5609E0 | BF | 560CC0 | `std::numpunct<char>::_Init` |  |
| 560AC0 | 44 | 560DA0 | `std::_Maklocstr<char>` |  |
| 560B10 | 29 | 560DF0 | `Sexy::Ratio::operator!=` |  |
| 560B40 | 34 | 560E20 | `Sexy::Ratio::operator>` |  |
| 560B80 | 6A | 560E60 | `Sexy::D3DTester::TestException::TestException` |  |
| 560BF0 | 41 | 560ED0 | `` Sexy::D3DTester::TestException::`scalar deleting destructor' `` |  |
| 560C40 | 1F5 | 560F50 | `Sexy::DDInterface::DDInterface` |  |
| 560E40 | 1E | 561150 | `` Sexy::DDInterface::`scalar deleting destructor' `` |  |
| 560E60 | 5 | 561170 | `std::set<Sexy::DDImage*, std::less<Sexy::DDImage*>>::~set<Sexy::DDImage*, std::less<Sexy::DDImage*>>` |  |
| 560E70 | E3 | 561180 | `Sexy::DDInterface::~DDInterface` |  |
| 560F60 | A1 | 561270 | `Sexy::DDInterface::ResultToString` |  |
| 561020 | CF | 561330 | `Sexy::DDInterface::GotDXError` |  |
| 5610F0 | 7 | 561400 | `Sexy::DDInterface::GetScreenImage` |  |
| 561100 | 206 | 561410 | `Sexy::DDInterface::CreateSurface` | 不同 |
| 561310 | 8B | 561620 | `Sexy::DDInterface::ClearSurface` |  |
| 5613A0 | C3 | 5616B0 | `Sexy::DDInterface::Do3DTest` |  |
| 561470 | 1224 | 561780 | `Sexy::DDInterface::Init` |  |
| 5626A0 | 17D | 5629B0 | `Sexy::DDInterface::WindowResize` |  |
| 562820 | 16D | 562B30 | `Sexy::DDInterface::SetVideoOnlyDraw` |  |
| 562990 | 6F | 562CA0 | `Sexy::DDInterface::AddDDImage` |  |
| 562A00 | A1 | 562D10 | `Sexy::DDInterface::RemoveDDImage` |  |
| 562AB0 | D | 562DC0 | `Sexy::DDInterface::Remove3DData` |  |
| 562AC0 | 184 | 562DD0 | `Sexy::DDInterface::Cleanup` |  |
| 562C50 | 770 | 562F60 | `Sexy::DDInterface::Redraw` |  |
| 5633C0 | 11C | 5636D0 | `Sexy::DDInterface::RestoreOldCursorAreaFrom` |  |
| 5634E0 | 432 | 5637F0 | `Sexy::DDInterface::DrawCursorTo` |  |
| 563920 | 670 | 563C30 | `Sexy::DDInterface::MoveCursorTo` |  |
| 563F90 | 2E | 5642A0 | `Sexy::DDInterface::SetCursorImage` |  |
| 563FC0 | 93 | 5642D0 | `Sexy::DDInterface::SetCursorPos` |  |
| 564060 | 14 | 564370 | `Sexy::Color::Color` |  |
| 564080 | 34 | 564390 | `Sexy::Color::Color` |  |
| 5640C0 | 16 | 5643D0 | `Sexy::Color::Color` |  |
| 5640E0 | 16 | 5643F0 | `Sexy::Color::Color` |  |
| 564100 | 18 | 564410 | `Sexy::Color::Color` |  |
| 564120 | 3 | 564430 | `Sexy::Color::GetRed` |  |
| 564130 | 4 | 564440 | `Sexy::Color::GetGreen` |  |
| 564140 | 15 | 564450 | `Sexy::Color::ToInt` |  |
| 564160 | 34 | 564470 | `Sexy::operator==` |  |
| 5641A0 | 27 | 5644B0 | `Sexy::operator!=` |  |
| 5641D0 | 165 | 5644E0 | `Sexy::D3DInterface::CheckDXError` |  |
| 564340 | BD | 564650 | `Sexy::D3DInterface::D3DInterface` |  |
| 564400 | 1E | 564710 | `` Sexy::D3DInterface::`scalar deleting destructor' `` |  |
| 564420 | 7A | 564730 | `Sexy::D3DInterface::~D3DInterface` |  |
| 5644A0 | BD | 5647B0 | `Sexy::D3DInterface::MakeDDPixelFormat` |  |
| 564580 | AA | 564890 | `Sexy::D3DInterface::GetDDPixelFormat` |  |
| 564630 | 17 | 564940 | `Sexy::D3DInterface::PixelFormatsCallback` |  |
| 564650 | 8A | 564960 | `Sexy::D3DInterface::UpdateViewport` |  |
| 5646E0 | 2A | 5649F0 | `EnumZBufferCallback` |  |
| 564710 | 20A | 564A20 | `Sexy::D3DInterface::InitD3D` |  |
| 564920 | 6E | 564C30 | `Sexy::D3DInterface::InitFromDDInterface` |  |
| 564990 | 159 | 564CA0 | `Sexy::D3DInterface::PreDraw` |  |
| 564AF0 | 11D | 564E00 | `CreateTextureSurface` |  |
| 564C10 | EF | 564F20 | `CopyImageToTexture8888` |  |
| 564D00 | 68 | 565010 | `CopyTexture8888ToImage` |  |
| 564D70 | 17B | 565080 | `CopyImageToTexture4444` |  |
| 564EF0 | AB | 565200 | `CopyTexture4444ToImage` |  |
| 564FA0 | 15E | 5652B0 | `CopyImageToTexture565` |  |
| 565100 | B2 | 565410 | `CopyTexture565ToImage` |  |
| 5651C0 | 63 | 5654D0 | `CopyImageToTexturePalette8` |  |
| 565230 | DD | 565540 | `CopyTexturePalette8ToImage` |  |
| 565310 | 193 | 565620 | `CopyImageToTexture` |  |
| 5654D0 | 17 | 5657E0 | `GetClosestPowerOf2Above` |  |
| 5654F0 | 1C | 565800 | `IsPowerOf2` |  |
| 565510 | 14C | 565820 | `GetBestTextureDimensions` |  |
| 565660 | 32 | 565970 | `Sexy::TextureData::TextureData` |  |
| 5656A0 | 60 | 5659B0 | `Sexy::TextureData::~TextureData` |  |
| 565700 | 82 | 565A10 | `Sexy::TextureData::ReleaseTextures` |  |
| 565790 | 2B2 | 565AA0 | `Sexy::TextureData::CreateTextureDimensions` |  |
| 565A50 | 31A | 565D60 | `Sexy::TextureData::CreateTextures` |  |
| 565D70 | 3B | 566080 | `Sexy::TextureData::CheckCreateTextures` |  |
| 565DB0 | E5 | 5660C0 | `Sexy::TextureData::GetTexture` |  |
| 565EA0 | 7A | 5661B0 | `SetLinearFilter` |  |
| 565F20 | 285 | 566230 | `Sexy::TextureData::Blt` |  |
| 5661B0 | 12 | 5664C0 | `VertexList::~VertexList` |  |
| 5661D0 | 5C | 5664E0 | `VertexList::reserve` |  |
| 566230 | 3F | 566540 | `VertexList::push_back` |  |
| 566270 | 36 | 566580 | `VertexList::operator=` |  |
| 5662B0 | 22 | 5665C0 | `GetCoord` |  |
| 5662F0 | 1CE | 566600 | `Interpolate` |  |
| 5664C0 | 2C8 | 5667D0 | `BuildClippedPrimitive` |  |
| 566790 | C6 | 566AA0 | `DrawPolyClipped` |  |
| 566860 | DA | 566B70 | `DoPolyTextureClip` |  |
| 566940 | 59B | 566C50 | `Sexy::TextureData::BltTransformed` |  |
| 566EE0 | AF1 | 5671F0 | `Sexy::TextureData::BltTriangles` |  |
| 5679E0 | EA | 567CF0 | `Sexy::D3DInterface::CreateImageTexture` |  |
| 567AD0 | 1E0 | 567DE0 | `Sexy::D3DInterface::RecoverBits` |  |
| 567CD0 | 96 | 567FE0 | `Sexy::D3DInterface::RemoveMemoryImage` |  |
| 567D70 | 11C | 568080 | `Sexy::D3DInterface::Cleanup` |  |
| 567E90 | 46 | 5681A0 | `Sexy::D3DInterface::SetupDrawMode` |  |
| 567EE0 | 92 | 5681F0 | `Sexy::D3DInterface::Blt` |  |
| 567F80 | 92 | 568290 | `Sexy::D3DInterface::BltMirror` |  |
| 568020 | 62 | 568330 | `Sexy::D3DInterface::BltClipF` |  |
| 568090 | CB | 5683A0 | `Sexy::D3DInterface::StretchBlt` |  |
| 568160 | AA | 568470 | `Sexy::D3DInterface::BltRotated` |  |
| 568210 | 201 | 568520 | `Sexy::D3DInterface::BltTransformed` |  |
| 568420 | 22D | 568730 | `Sexy::D3DInterface::DrawLine` |  |
| 568650 | 276 | 568960 | `Sexy::D3DInterface::FillRect` |  |
| 5688D0 | 248 | 568BE0 | `Sexy::D3DInterface::FillPoly` |  |
| 568B20 | 8D | 568E30 | `Sexy::D3DInterface::DrawTrianglesTex` |  |
| 568BB0 | 24 | 568EC0 | `Sexy::D3DInterface::Flush` |  |
| 568BE0 | 12 | 568EF0 | `Sexy::D3DTestImage::D3DTestImage` |  |
| 568C00 | 1E | 568F10 | `` Sexy::D3DTestImage::`scalar deleting destructor' `` |  |
| 568C20 | 22 | 568F30 | `Sexy::D3DTestImage::D3DTestImage` |  |
| 568C50 | 10 | 568F60 | `Sexy::D3DTestImage::~D3DTestImage` |  |
| 568C60 | 41 | 568F70 | `Sexy::D3DTestImage::Create` |  |
| 568CB0 | 15 | 568FC0 | `Sexy::D3DTestImage::FreeImage` |  |
| 568CD0 | 32 | 568FE0 | `Sexy::D3DTestImage::FillRect` |  |
| 568D10 | 3A | 569020 | `Sexy::D3DTestImage::MakeVerticalBands` |  |
| 568D50 | 111 | 569060 | `Sexy::D3DTestImage::CopyToTexture8888` |  |
| 568E70 | 166 | 569180 | `Sexy::D3DTestImage::CopyToTexture4444` |  |
| 568FE0 | 19C | 5692F0 | `Sexy::D3DTestImage::DrawPieceToDevice` |  |
| 569180 | 9A | 569490 | `Sexy::D3DTestImage::DrawToDevice` |  |
| 569220 | 47 | 569530 | `Sexy::D3DTestImage::ColorDistance` |  |
| 569270 | 76 | 569580 | `Sexy::D3DTestImage::IsUniformColor` |  |
| 5692F0 | 65 | 569600 | `Sexy::D3DTestImage::CheckUniformBands` |  |
| 569360 | 1C | 569670 | `D3DTestHighBit` |  |
| 569380 | 91 | 569690 | `Sexy::D3DTester::D3DTester` |  |
| 569420 | 1E | 569730 | `` Sexy::D3DTester::`scalar deleting destructor' `` |  |
| 569440 | E6 | 569750 | `Sexy::D3DTester::~D3DTester` |  |
| 569530 | 264 | 569840 | `Sexy::D3DTester::CheckRegistry` |  |
| 5697A0 | E6 | 569AB0 | `Sexy::D3DTester::WriteToRegistry` |  |
| 569890 | 16A | 569BA0 | `Sexy::D3DTester::FileContains` |  |
| 569A00 | B9 | 569D10 | `Sexy::D3DTester::IsSupportedCard` |  |
| 569AC0 | 956 | 569DD0 | `Sexy::D3DTester::Init` |  |
| 56A460 | 17 | 56A770 | `Sexy::D3DTester::PixelFormatsCallback` |  |
| 56A480 | 82 | 56A790 | `Sexy::D3DTester::Cleanup` |  |
| 56A510 | 10 | 56A820 | `Sexy::D3DTester::Fail` |  |
| 56A520 | 13 | 56A830 | `Sexy::D3DTester::Warn` |  |
| 56A540 | FD | 56A850 | `Sexy::D3DTester::CheckDXError` |  |
| 56A640 | 71 | 56A950 | `Sexy::D3DTester::TestException::TestException` |  |
| 56A6C0 | 154 | 56A9D0 | `Sexy::D3DTester::CopyPrimaryToTestImage` |  |
| 56A820 | 249 | 56AB30 | `Sexy::D3DTester::TestAlphaBlend` |  |
| 56AAB0 | 249 | 56ADC0 | `Sexy::D3DTester::TestAdditiveBlend` |  |
| 56AD40 | 249 | 56B050 | `Sexy::D3DTester::TestAlphaAddBlend` |  |
| 56AFD0 | 26C | 56B2E0 | `Sexy::D3DTester::TestAlphaModulate` |  |
| 56B280 | 1A9 | 56B590 | `Sexy::D3DTester::TestClipProblem` |  |
| 56B470 | 3A | 56B780 | `Sexy::D3DTester::DoTest` |  |
| 56B4B0 | D | 56B7C0 | `Sexy::D3DTester::SetVidMemoryConstraints` |  |
| 56B4C0 | B1 | 56B7D0 | `Sexy::D3DTester::TestD3D` |  |
| 56B580 | 5B | 56B890 | `Sexy::DDImage::DDImage` |  |
| 56B5E0 | 1E | 56B8F0 | `` Sexy::DDImage::`scalar deleting destructor' `` |  |
| 56B600 | 68 | 56B910 | `Sexy::DDImage::DDImage` |  |
| 56B670 | 70 | 56B980 | `Sexy::DDImage::~DDImage` |  |
| 56B6E0 | 26 | 56B9F0 | `Sexy::DDImage::Init` |  |
| 56B710 | 25 | 56BA20 | `Sexy::DDImage::Check3D` |  |
| 56B740 | 1A | 56BA50 | `Sexy::DDImage::Check3D` |  |
| 56B760 | 53 | 56BA70 | `Sexy::DDImage::LockSurface` |  |
| 56B7C0 | 27 | 56BAD0 | `Sexy::DDImage::UnlockSurface` |  |
| 56B7F0 | 63 | 56BB00 | `Sexy::DDImage::SetSurface` |  |
| 56B860 | 901 | 56BB70 | `Sexy::DDImage::GenerateDDSurface` |  |
| 56C170 | 34 | 56C480 | `Sexy::DDImage::DeleteDDSurface` |  |
| 56C1B0 | 15 | 56C4C0 | `Sexy::DDImage::ReInit` |  |
| 56C1D0 | 7F | 56C4E0 | `Sexy::DDImage::PurgeBits` |  |
| 56C250 | 50 | 56C560 | `Sexy::DDImage::DeleteAllNonSurfaceData` |  |
| 56C2A0 | 15 | 56C5B0 | `Sexy::DDImage::DeleteNativeData` |  |
| 56C2C0 | 15 | 56C5D0 | `Sexy::DDImage::DeleteExtraBuffers` |  |
| 56C2E0 | 1F | 56C5F0 | `Sexy::DDImage::SetVideoMemory` |  |
| 56C300 | 10A | 56C610 | `Sexy::DDImage::RehupFirstPixelTrans` |  |
| 56C410 | 13 | 56C720 | `Sexy::DDImage::GetSurface` |  |
| 56C430 | 43 | 56C740 | `Sexy::DDImage::PolyFill3D` |  |
| 56C480 | B8 | 56C790 | `Sexy::DDImage::FillRect` |  |
| 56C540 | 11E8 | 56C850 | `Sexy::DDImage::NormalDrawLine` |  |
| 56D730 | C5B | 56DA40 | `Sexy::DDImage::AdditiveDrawLine` |  |
| 56E390 | 21E | 56E6A0 | `Sexy::DDImage::DrawLine` |  |
| 56E5B0 | 2745 | 56E8C0 | `Sexy::DDImage::NormalDrawLineAA` |  |
| 570D00 | 3 | 588F10 | `Sexy::Image::BltMatrix` |  |
| 570D10 | 21E | 571010 | `Sexy::DDImage::DrawLineAA` |  |
| 570F30 | C | 571230 | `Sexy::DDImage::CommitBits` |  |
| 570F40 | 31 | 571240 | `Sexy::DDImage::Create` |  |
| 570F80 | 20 | 571280 | `Sexy::DDImage::BitsChanged` |  |
| 570FA0 | 248 | 5712A0 | `Sexy::DDImage::GetBits` |  |
| 5711F0 | 47C | 5714F0 | `Sexy::DDImage::NormalFillRect` |  |
| 571670 | 413 | 571970 | `Sexy::DDImage::AdditiveFillRect` |  |
| 571A90 | 3A99 | 571D90 | `Sexy::DDImage::NormalBlt` |  |
| 575530 | 23B3 | 575830 | `Sexy::DDImage::NormalBltMirror` |  |
| 5778F0 | 125E | 577BF0 | `Sexy::DDImage::AdditiveBlt` |  |
| 578B50 | 130A | 578E50 | `Sexy::DDImage::AdditiveBltMirror` |  |
| 579E60 | 267 | 57A160 | `Sexy::DDImage::Blt` |  |
| 57A0D0 | B2 | 57A3D0 | `Sexy::DDImage::BltMirror` |  |
| 57A190 | 171 | 57A490 | `Sexy::DDImage::BltF` |  |
| 57A310 | 7318 | 57A610 | `Sexy::DDImage::BltRotated` |  |
| 581630 | 21B5 | 581930 | `Sexy::DDImage::StretchBlt` |  |
| 5837F0 | 1DC6 | 583AF0 | `Sexy::DDImage::StretchBltMirror` |  |
| 5855C0 | 12C | 5858C0 | `Sexy::DDImage::BltMatrix` |  |
| 5856F0 | 128 | 5859F0 | `Sexy::DDImage::BltTrianglesTex` |  |
| 585820 | 19 | 585B20 | `Sexy::DDImage::Palletize` |  |
| 585840 | 505 | 585B40 | `Sexy::DDImage::FillScanLinesWithCoverage` |  |
| 585D50 | 1D6 | 586050 | `Sexy::DDImage::ReadFromCache` |  |
| 585F30 | 541 | 586230 | `Sexy::DDImage::WriteToCache` |  |
| 586480 | 15 | 586780 | `Sexy::Font::Font` |  |
| 5864A0 | 1E | 5867A0 | `` Sexy::Font::`scalar deleting destructor' `` |  |
| 5864C0 | 1F | 5867C0 | `Sexy::Font::Font` |  |
| 5864E0 | 7 | 5867E0 | `Sexy::Font::~Font` |  |
| 5864F0 | 4 | 5867F0 | `Sexy::Font::GetAscent` |  |
| 586500 | 4 | 586800 | `Sexy::Font::GetAscentPadding` |  |
| 586510 | 7 | 586810 | `Sexy::Font::GetDescent` |  |
| 586520 | 4 | 586820 | `Sexy::Font::GetHeight` |  |
| 586530 | 4 | 586830 | `Sexy::Font::GetLineSpacingOffset` |  |
| 586540 | 7 | 586840 | `Sexy::Font::GetLineSpacing` |  |
| 586550 | 5 | 586850 | `Sexy::Font::StringWidth` |  |
| 586560 | 93 | 586860 | `Sexy::Font::CharWidth` |  |
| 586600 | F | 586900 | `Sexy::Font::CharWidthKern` |  |
| 586610 | 87 | 586920 | `Sexy::GraphicsState::CopyStateFrom` |  |
| 5866A0 | 58 | 5869B0 | `Sexy::Graphics::Graphics` |  |
| 586700 | 1E | 586A10 | `` Sexy::Graphics::`scalar deleting destructor' `` |  |
| 586720 | D2 | 586A30 | `Sexy::Graphics::Graphics` |  |
| 586800 | 24 | 586B10 | `Sexy::Graphics::~Graphics` |  |
| 586830 | 84 | 586B40 | `Sexy::Graphics::PushState` |  |
| 5868C0 | 53 | 586BD0 | `Sexy::Graphics::PopState` |  |
| 586920 | 70 | 586C30 | `Sexy::Graphics::Create` |  |
| 586990 | 4 | 586CA0 | `Sexy::Graphics::GetFont` |  |
| 5869A0 | 4 | 586CB0 | `Sexy::Graphics::SetFont` |  |
| 5869B0 | 18 | 586CC0 | `Sexy::Graphics::SetColor` |  |
| 5869D0 | 4 | 586CE0 | `Sexy::Graphics::GetColor` |  |
| 5869E0 | 4 | 586CF0 | `Sexy::Graphics::SetDrawMode` |  |
| 5869F0 | 4 | 586D00 | `Sexy::Graphics::GetDrawMode` |  |
| 586A00 | 4 | 586D10 | `Sexy::Graphics::SetColorizeImages` |  |
| 586A10 | 4 | 586D20 | `Sexy::Graphics::GetColorizeImages` |  |
| 586A20 | 4 | 586D30 | `Sexy::Graphics::SetFastStretch` |  |
| 586A30 | 4 | 586D40 | `Sexy::Graphics::SetLinearBlend` |  |
| 586A40 | 6C | 586D50 | `Sexy::Graphics::FillRect` |  |
| 586AB0 | 1B | 586DC0 | `Sexy::Graphics::FillRect` |  |
| 586AD0 | 105 | 586DE0 | `Sexy::Graphics::DrawRect` |  |
| 586BE0 | 1B | 586EF0 | `Sexy::Graphics::DrawRect` |  |
| 586C00 | 170 | 586F10 | `Sexy::Graphics::DrawLineClipHelper` |  |
| 586D70 | 93 | 587080 | `Sexy::Graphics::DrawLine` |  |
| 586E10 | 2D | 587120 | `Sexy::Graphics::DrawString` |  |
| 586E40 | 10B | 587150 | `Sexy::Graphics::DrawImage` | 不同 |
| 586F50 | 210 | 587270 | `Sexy::Graphics::DrawImage` | 不同 |
| 587160 | 85 | 587490 | `Sexy::Graphics::DrawImageMirror` |  |
| 5871F0 | 87 | 587520 | `Sexy::Graphics::DrawImage` |  |
| 587280 | 73 | 5875B0 | `Sexy::Graphics::DrawImage` |  |
| 587300 | 75 | 587630 | `Sexy::Graphics::DrawImageF` |  |
| 587380 | 5A | 5876B0 | `Sexy::Graphics::DrawImageF` |  |
| 5873E0 | 4E | 587710 | `Sexy::Graphics::DrawTrianglesTex` |  |
| 587430 | 2A | 587760 | `Sexy::Graphics::ClearClipRect` |  |
| 587460 | 86 | 587790 | `Sexy::Graphics::SetClipRect` |  |
| 5874F0 | 17 | 587820 | `Sexy::Graphics::SetClipRect` |  |
| 587510 | 61 | 587840 | `Sexy::Graphics::ClipRect` |  |
| 587580 | 17 | 5878B0 | `Sexy::Graphics::Translate` |  |
| 5875A0 | 25 | 5878D0 | `Sexy::Graphics::SetScale` |  |
| 5875D0 | 30 | 587900 | `Sexy::Graphics::DrawImageBox` |  |
| 587600 | 51B | 587930 | `Sexy::Graphics::DrawImageBox` |  |
| 587B20 | 24 | 587E50 | `Sexy::Graphics::DrawImageCel` |  |
| 587B50 | 69 | 587E80 | `Sexy::Graphics::DrawImageCel` |  |
| 587BC0 | 3C7 | 587EF0 | `Sexy::Graphics::WriteString` |  |
| 587F90 | 42 | 5882C0 | `WriteWordWrappedHelper` |  |
| 587FE0 | 39A | 588310 | `Sexy::Graphics::WriteWordWrapped` |  |
| 588380 | 4F | 5886B0 | `Sexy::Graphics::DrawStringWordWrapped` |  |
| 5883D0 | 9E | 588700 | `Sexy::Graphics::GetWordWrappedHeight` |  |
| 588470 | 27 | 5887A0 | `Sexy::NativeDisplay::NativeDisplay` |  |
| 5884A0 | 1E | 5887D0 | `` Sexy::NativeDisplay::`scalar deleting destructor' `` |  |
| 5884C0 | 7 | 5887F0 | `Sexy::NativeDisplay::~NativeDisplay` |  |
| 5884D0 | 2D | 588800 | `Sexy::Image::Image` |  |
| 588500 | 1E | 588830 | `` Sexy::Image::`scalar deleting destructor' `` |  |
| 588520 | A8 | 588850 | `Sexy::Image::Image` |  |
| 5885D0 | 79 | 588900 | `Sexy::AnimInfo::AnimInfo` |  |
| 588650 | 3D | 588980 | `Sexy::Image::~Image` |  |
| 588690 | 42 | 5889C0 | `` Sexy::AnimInfo::`scalar deleting destructor' `` |  |
| 5886E0 | 4 | 588A10 | `Sexy::Image::GetWidth` |  |
| 5886F0 | 4 | 588A20 | `Sexy::Image::GetHeight` |  |
| 588700 | 8 | 588A30 | `Sexy::Image::GetCelHeight` |  |
| 588710 | 8 | 588A40 | `Sexy::Image::GetCelWidth` |  |
| 588720 | 57 | 588A50 | `Sexy::AnimInfo::AnimInfo` |  |
| 588780 | 4F | 588AB0 | `Sexy::AnimInfo::SetPerFrameDelay` |  |
| 5887D0 | 1B8 | 588B00 | `Sexy::AnimInfo::Compute` |  |
| 588990 | 97 | 588CC0 | `Sexy::Image::CopyAttributes` |  |
| 588A30 | 3 | 5CB350 | `Sexy::MusicInterface::PlayMusic` |  |
| 588A40 | F1 | 588D60 | `Sexy::Image::DrawRect` |  |
| 588B40 | 3 | 588E60 | `Sexy::Image::DrawLine` |  |
| 588B50 | 63 | 588E70 | `Sexy::Image::FillScanLines` |  |
| 588BC0 | 5 | 588EE0 | `Sexy::Image::PolyFill3D` |  |
| 588BD0 | 3 | 586910 | `Sexy::Font::DrawString` |  |
| 588BE0 | 3 | 588F00 | `Sexy::Image::StretchBlt` |  |
| 588BF0 | 3 | 588EF0 | `Sexy::Image::BltRotated` |  |
| 588C00 | 3E | 588F20 | `Sexy::CharData::CharData` |  |
| 588C40 | 181 | 588F60 | `Sexy::FontLayer::FontLayer` |  |
| 588DD0 | 8 | 5890F0 | `std::map<char, Sexy::CharData>::~map<char, Sexy::CharData>` |  |
| 588DE0 | 19C | 589100 | `Sexy::FontLayer::FontLayer` |  |
| 588F80 | 157 | 5892A0 | `Sexy::FontLayer::GetCharData` |  |
| 5890E0 | B | 589400 | `Sexy::CharData::~CharData` |  |
| 5890F0 | B | 589410 | `std::pair<const char, Sexy::CharData>::~pair<const char, Sexy::CharData>` |  |
| 589100 | FC | 589420 | `Sexy::FontData::FontData` |  |
| 589200 | 1E | 589520 | `` Sexy::FontData::`scalar deleting destructor' `` |  |
| 589220 | 8 | 589540 | `std::map<char, char>::~map<char, char>` |  |
| 589230 | 8 | 589550 | `std::map<std::string, Sexy::FontLayer*>::~map<std::string, Sexy::FontLayer*>` |  |
| 589240 | 1D6 | 589560 | `Sexy::FontData::~FontData` |  |
| 589420 | 5 | 589740 | `Sexy::FontData::Ref` |  |
| 589430 | F | 589750 | `Sexy::FontData::DeRef` |  |
| 589440 | 1D0 | 589760 | `Sexy::FontData::Error` |  |
| 589610 | 14E | 589930 | `Sexy::FontData::DataToLayer` |  |
| 589760 | 1DE | 589A80 | `Sexy::FontData::GetColorFromDataElement` |  |
| 589940 | 2BF9 | 589C60 | `Sexy::FontData::HandleCommand` |  |
| 58C540 | 112 | 58C860 | `Sexy::FontLayer::~FontLayer` |  |
| 58C660 | 12A | 58C980 | `Sexy::FontData::Load` |  |
| 58C790 | 3E2 | 58CAB0 | `Sexy::FontData::LoadLegacy` |  |
| 58CB80 | 31 | 58CEA0 | `Sexy::ActiveFontLayer::ActiveFontLayer` |  |
| 58CBC0 | 1E | 58CEE0 | `` Sexy::ActiveFontLayer::`scalar deleting destructor' `` |  |
| 58CBE0 | 8 | 58CF00 | `std::map<char, Sexy::TRect<int>>::~map<char, Sexy::TRect<int>>` |  |
| 58CBF0 | 85 | 58CF10 | `Sexy::ActiveFontLayer::ActiveFontLayer` |  |
| 58CC80 | 6E | 58CFA0 | `Sexy::ActiveFontLayer::~ActiveFontLayer` |  |
| 58CCF0 | A5 | 58D010 | `Sexy::ImageFont::ImageFont` |  |
| 58CDA0 | 1E | 58D0C0 | `` Sexy::ImageFont::`scalar deleting destructor' `` |  |
| 58CDC0 | D8 | 58D0E0 | `Sexy::ImageFont::ImageFont` |  |
| 58CEA0 | B9 | 58D1C0 | `Sexy::ImageFont::ImageFont` |  |
| 58CF60 | D2 | 58D280 | `Sexy::ImageFont::ImageFont` |  |
| 58D040 | A1 | 58D360 | `Sexy::ImageFont::~ImageFont` |  |
| 58D0F0 | AEB | 58D410 | `Sexy::ImageFont::GenerateActiveFontLayers` |  |
| 58DBE0 | 6D | 58DF00 | `Sexy::ImageFont::GetMappedChar` |  |
| 58DC50 | 7C | 58DF70 | `Sexy::ImageFont::StringWidth` |  |
| 58DCD0 | 277 | 58DFF0 | `Sexy::ImageFont::CharWidthKern` |  |
| 58DF50 | 11 | 58E270 | `Sexy::ImageFont::CharWidth` |  |
| 58DF70 | 81A | 58E290 | `Sexy::ImageFont::DrawStringEx` |  |
| 58E790 | 2C | 58EAB0 | `Sexy::ImageFont::DrawString` |  |
| 58E7C0 | 6A | 58EAE0 | `Sexy::ImageFont::Duplicate` |  |
| 58E830 | E | 58EB50 | `Sexy::ImageFont::SetPointSize` |  |
| 58E840 | E | 58EB60 | `Sexy::ImageFont::SetScale` |  |
| 58E850 | 4 | 58EB70 | `Sexy::ImageFont::GetPointSize` |  |
| 58E860 | 7 | 58EB80 | `Sexy::ImageFont::GetDefaultPointSize` |  |
| 58E870 | 9D | 58EB90 | `Sexy::ImageFont::AddTag` |  |
| 58E910 | 104 | 58EC30 | `Sexy::ImageFont::RemoveTag` |  |
| 58EA20 | 6D | 58ED40 | `Sexy::ImageFont::HasTag` |  |
| 58EA90 | 5D | 58EDB0 | `Sexy::ImageFont::GetDefine` |  |
| 58EAF0 | 16 | 58EE10 | `Sexy::ImageFont::Prepare` |  |
| 58EB10 | 8F8 | 58EE30 | `Sexy::ImageFont::ReadFromCache` |  |
| 58F410 | 9BC | 58F730 | `Sexy::ImageFont::WriteToCache` |  |
| 58FDD0 | 5F | 5900F0 | `Sexy::MemoryImage::MemoryImage` |  |
| 58FE30 | 1E | 590150 | `` Sexy::MemoryImage::`scalar deleting destructor' `` |  |
| 58FE50 | 5D | 590170 | `Sexy::MemoryImage::MemoryImage` |  |
| 58FEB0 | 259 | 5901D0 | `Sexy::MemoryImage::MemoryImage` |  |
| 590110 | 91 | 590430 | `Sexy::MemoryImage::~MemoryImage` |  |
| 5901B0 | 3E | 5904D0 | `Sexy::MemoryImage::Init` |  |
| 5901F0 | 43 | 590510 | `Sexy::MemoryImage::BitsChanged` |  |
| 590240 | 8A3 | 590560 | `Sexy::MemoryImage::NormalDrawLine` |  |
| 590AF0 | 512 | 590E10 | `Sexy::MemoryImage::AdditiveDrawLine` |  |
| 591010 | 19E | 591330 | `Sexy::MemoryImage::DrawLine` |  |
| 5911B0 | E8A | 5914D0 | `Sexy::MemoryImage::NormalDrawLineAA` |  |
| 592040 | 16A | 592360 | `Sexy::MemoryImage::DrawLineAA` |  |
| 5921B0 | D9 | 5924D0 | `Sexy::MemoryImage::CommitBits` |  |
| 592290 | 15 | 5925B0 | `Sexy::MemoryImage::SetImageMode` |  |
| 5922B0 | A | 5925D0 | `Sexy::MemoryImage::SetVolatile` |  |
| 5922C0 | 225 | 5925E0 | `Sexy::MemoryImage::GetNativeAlphaData` |  |
| 5924F0 | 254 | 592810 | `Sexy::MemoryImage::GetRLAlphaData` |  |
| 592750 | 230 | 592A70 | `Sexy::MemoryImage::GetRLAdditiveData` |  |
| 592980 | 7B | 592CA0 | `Sexy::MemoryImage::PurgeBits` |  |
| 592A00 | 4B | 592D20 | `Sexy::MemoryImage::DeleteSWBuffers` |  |
| 592A50 | A | 592D70 | `Sexy::MemoryImage::Delete3DBuffers` |  |
| 592A60 | 14 | 592D80 | `Sexy::MemoryImage::DeleteExtraBuffers` |  |
| 592A80 | 25 | 592DA0 | `Sexy::MemoryImage::ReInit` |  |
| 592AB0 | 3B | 592DD0 | `Sexy::MemoryImage::DeleteNativeData` |  |
| 592AF0 | C7 | 592E10 | `Sexy::MemoryImage::SetBits` |  |
| 592BC0 | 39 | 592EE0 | `Sexy::MemoryImage::Create` |  |
| 592C00 | 1DD | 592F20 | `Sexy::MemoryImage::GetBits` |  |
| 592DE0 | 1D5 | 593100 | `Sexy::MemoryImage::FillRect` |  |
| 592FC0 | 63 | 5932E0 | `Sexy::MemoryImage::ClearRect` |  |
| 593030 | 43 | 593350 | `Sexy::MemoryImage::Clear` |  |
| 593080 | ACB | 5933A0 | `Sexy::MemoryImage::AdditiveBlt` |  |
| 593B50 | E71 | 593E70 | `Sexy::MemoryImage::NormalBlt` |  |
| 5949D0 | 62 | 594CF0 | `Sexy::MemoryImage::Blt` |  |
| 594A40 | 4D | 594D60 | `Sexy::MemoryImage::BltF` |  |
| 594A90 | 3A4 | 594DB0 | `Sexy::MemoryImage::BltRotatedClipHelper` |  |
| 594E40 | F6 | 595160 | `Sexy::MemoryImage::StretchBltClipHelper` |  |
| 594F40 | FD | 595260 | `Sexy::MemoryImage::StretchBltMirrorClipHelper` |  |
| 595040 | 2B37 | 595360 | `Sexy::MemoryImage::BltRotated` |  |
| 597B80 | 1469 | 597EA0 | `Sexy::MemoryImage::SlowStretchBlt` |  |
| 598FF0 | 210 | 599310 | `Sexy::MemoryImage::FastStretchBlt` |  |
| 599200 | 97 | 599520 | `Sexy::MemoryImage::StretchBlt` |  |
| 5992A0 | 213 | 5995C0 | `Sexy::MemoryImage::BltMatrixHelper` |  |
| 5994C0 | 7A | 5997E0 | `Sexy::MemoryImage::BltMatrix` |  |
| 599540 | 10B | 599860 | `Sexy::MemoryImage::BltTrianglesTexHelper` |  |
| 599650 | 18B | 599970 | `Sexy::MemoryImage::FillScanLinesWithCoverage` |  |
| 5997E0 | 7A | 599B00 | `Sexy::MemoryImage::BltTrianglesTex` |  |
| 599860 | A3 | 599B80 | `Sexy::MemoryImage::Palletize` |  |
| 599910 | 36 | 599C30 | `Sexy::SysFont::SysFont` |  |
| 599950 | 1E | 599C70 | `` Sexy::SysFont::`scalar deleting destructor' `` |  |
| 599970 | 30 | 599C90 | `Sexy::SysFont::SysFont` |  |
| 5999A0 | E0 | 599CC0 | `Sexy::SysFont::Init` |  |
| 599A80 | 63 | 599DA0 | `Sexy::SysFont::SysFont` |  |
| 599AF0 | 1B | 599E10 | `Sexy::SysFont::~SysFont` |  |
| 599B10 | 88 | 599E30 | `Sexy::SysFont::StringWidth` |  |
| 599BA0 | 814 | 599EC0 | `Sexy::SysFont::DrawString` |  |
| 59A3C0 | 20 | 59A6E0 | `Sexy::SysFont::Duplicate` |  |
| 59A3E0 | 17A | 59A700 | `Sexy::Quantize8Bit` |  |
| 59A560 | E | 59A880 | `Sexy::SharedImage::SharedImage` |  |
| 59A570 | 17 | 59A890 | `Sexy::SharedImageRef::SharedImageRef` |  |
| 59A590 | B | 59A8B0 | `Sexy::SharedImageRef::SharedImageRef` |  |
| 59A5A0 | 5 | 59A8C0 | `Sexy::SharedImageRef::~SharedImageRef` |  |
| 59A5B0 | 42 | 59A8D0 | `Sexy::SharedImageRef::Release` |  |
| 59A600 | 1E | 59A920 | `Sexy::SharedImageRef::operator=` |  |
| 59A620 | 12 | 59A940 | `Sexy::SharedImageRef::operator=` |  |
| 59A640 | 15 | 59A960 | `Sexy::SharedImageRef::operator=` |  |
| 59A660 | 5 | 59A980 | `Sexy::SharedImageRef::operator Sexy::Image *` |  |
| 59A670 | F | 59A990 | `Sexy::SharedImageRef::operator Sexy::MemoryImage *` |  |
| 59A680 | C | 59A9A0 | `Sexy::SharedImageRef::operator Sexy::DDImage *` |  |
| 59A690 | F1 | 59A9B0 | `GetD3D8AdapterInfo2` |  |
| 59A790 | 51 | 59AAB0 | `Sexy::GetD3D8AdapterInfo` |  |
| 59A7F0 | 31 | 59AB10 | `std::wstring::operator=` |  |
| 59A830 | E0 | 59AB50 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::insert` |  |
| 59A910 | 2BF | 59AC30 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::erase` |  |
| 59ABD0 | A5 | 59AEF0 | `std::vector<int>::vector<int>` |  |
| 59AC80 | 1E | 59AFA0 | `std::vector<Sexy::TextureDataPiece>::size` |  |
| 59ACA0 | 3B | 59AFC0 | `std::vector<Sexy::TextureDataPiece>::clear` |  |
| 59ACE0 | 69 | 59B000 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::erase` |  |
| 59AD50 | B6 | 59B070 | `Sexy::TRect<double>::Intersection` |  |
| 59AE10 | 13 | 541940 | `std::vector<Sexy::DataElement*>::size` |  |
| 59AE30 | 1F | 541960 | `std::vector<Sexy::DataElement*>::operator[]` |  |
| 59AE50 | 5F | 59B130 | `std::vector<Sexy::DataElement*>::push_back` |  |
| 59AEB0 | 15F | 59B190 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::insert` |  |
| 59B010 | 30F | 59B2F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::erase` |  |
| 59B320 | DC | 59B600 | `std::_Tree<std::_Tmap_traits<char, int>>::insert` |  |
| 59B400 | 77 | 59B6E0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Tree<std::_Tmap_traits<std::string, std::string>>` |  |
| 59B490 | 167 | 59B770 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::insert` |  |
| 59B600 | 77 | 59B8E0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Tree<std::_Tmap_traits<char, Sexy::CharData>>` |  |
| 59B690 | DE | 59B970 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::insert` |  |
| 59B770 | 68 | 59BA50 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::find` |  |
| 59B7E0 | DE | 59BAC0 | `std::_Tree<std::_Tmap_traits<char, char>>::insert` |  |
| 59B8C0 | 68 | 59BBA0 | `std::_Tree<std::_Tmap_traits<char, char>>::find` |  |
| 59B930 | 1D | 59BC10 | `std::list<Sexy::FontLayer>::~list<Sexy::FontLayer>` |  |
| 59B950 | 26 | 59BC50 | `std::list<Sexy::FontLayer>::push_back` |  |
| 59B980 | 15F | 59BC80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::insert` |  |
| 59BAE0 | 78 | 556EF0 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::find` |  |
| 59BB60 | 77 | 59BDE0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>` |  |
| 59BBF0 | 1D | 59BE70 | `std::list<Sexy::ActiveFontLayer>::~list<Sexy::ActiveFontLayer>` |  |
| 59BC10 | 41 | 59BE90 | `std::list<Sexy::ActiveFontLayer>::operator=` |  |
| 59BC60 | 3E | 59BEE0 | `std::list<Sexy::ActiveFontLayer>::clear` |  |
| 59BCA0 | 1D | 59BF20 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::operator!=` |  |
| 59BCC0 | 2C | 59BF60 | `std::pair<const std::string, Sexy::DataElement*>::pair<const std::string, Sexy::DataElement*>` |  |
| 59BCF0 | 26 | 541590 | `std::vector<std::pair<Sexy::Widget*, int>>::~vector<std::pair<Sexy::Widget*, int>>` |  |
| 59BD20 | 7B | 59BF90 | `std::pair<const std::string, std::string>::pair<const std::string, std::string>` |  |
| 59BDA0 | 7E | 59C010 | `std::string::find_first_of` |  |
| 59BE20 | 1E8 | 59C090 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Insert` |  |
| 59C010 | 1C | 558680 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::_Max` |  |
| 59C030 | 38 | 59C280 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::_Tidy` |  |
| 59C070 | D3 | 59C2C0 | `std::vector<int>::resize` |  |
| 59C150 | D6 | 59C3A0 | `std::vector<Sexy::TextureDataPiece>::resize` |  |
| 59C230 | 44 | 59C480 | `std::vector<Sexy::TextureDataPiece>::erase` |  |
| 59C280 | 56 | 59C4D0 | `std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::equal_range` |  |
| 59C2E0 | 1A | 59C530 | `std::list<Sexy::SexyMatrix3>::_Buynode` |  |
| 59C300 | 5A | 5C4B70 | `std::list<Sexy::ResourceManager::BaseRes*>::erase` |  |
| 59C360 | 1A | 59C550 | `std::list<Sexy::GraphicsState>::_Buynode` |  |
| 59C380 | 86 | 59C570 | `std::vector<Sexy::DataElement*>::insert` |  |
| 59C410 | 1E8 | 59C630 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Insert` |  |
| 59C600 | 50 | 55B610 | `std::_Tree<std::_Tmap_traits<std::string, bool>>::_Rrotate` |  |
| 59C650 | 77 | 59C840 | `std::_Tree<std::_Tmap_traits<char, int>>::_Tree<std::_Tmap_traits<char, int>>` |  |
| 59C6E0 | 1EF | 59C8D0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Insert` |  |
| 59C8D0 | 38 | 59CAC0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Tidy` |  |
| 59C910 | 6C | 59CB00 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Copy` |  |
| 59C980 | 1EA | 59CB70 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Insert` |  |
| 59CB70 | 6F | 59CD60 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Copy` |  |
| 59CBE0 | 1EA | 59CDD0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Insert` |  |
| 59CDD0 | 38 | 59CFC0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Tidy` |  |
| 59CE10 | 1E8 | 59D000 | `std::_Tree<std::_Tmap_traits<char, char>>::_Insert` |  |
| 59D000 | 38 | 59D1F0 | `std::_Tree<std::_Tmap_traits<char, char>>::_Tidy` |  |
| 59D040 | 1A | 59D230 | `std::list<Sexy::FontLayer>::_Buynode` |  |
| 59D060 | 1E8 | 59D250 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Insert` |  |
| 59D250 | 38 | 59D440 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Tidy` |  |
| 59D290 | 6C | 59D480 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Copy` |  |
| 59D300 | 38 | 59D4F0 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Tidy` |  |
| 59D340 | 1A | 558470 | `std::list<tagMSG>::_Buynode` |  |
| 59D360 | 22 | 59D530 | `std::list<Sexy::ActiveFontLayer>::_Iterator<1>::operator--` |  |
| 59D390 | C7 | 59D560 | `std::_Tree<std::_Tset_traits<Sexy::DDImage*, std::less<Sexy::DDImage*>>>::erase` |  |
| 59D460 | 36 | 55C690 | `std::_Tree<std::_Tset_traits<int>>::_Buynode` |  |
| 59D4A0 | 1DA | 59D630 | `std::vector<Sexy::TextureDataPiece>::_Insert_n` |  |
| 59D760 | 7B | 59D8F0 | `std::vector<Sexy::TextureDataPiece>::_Xlen` |  |
| 59D7E0 | 34 | 5422C0 | `std::list<Sexy::Widget*>::clear` |  |
| 59D820 | 3A | 59D970 | `std::list<Sexy::GraphicsState>::_Buynode` |  |
| 59D860 | 9A | 59D9B0 | `std::list<Sexy::GraphicsState>::_Incsize` |  |
| 59D900 | 218 | 59DA50 | `std::vector<Sexy::DataElement*>::_Insert_n` |  |
| 59DB20 | A1 | 59DC70 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Buynode` |  |
| 59DBE0 | C7 | 59DD30 | `std::_Tree<std::_Tmap_traits<char, int>>::erase` |  |
| 59DCB0 | 6C | 59DE00 | `std::_Tree<std::_Tmap_traits<char, int>>::_Copy` |  |
| 59DD20 | 50 | 55EB10 | `std::_Tree<std::_Tmap_traits<int, Sexy::MemoryImage*, std::greater<int>>>::_Rrotate` |  |
| 59DD70 | 3B | 59DEC0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Buynode` |  |
| 59DDB0 | 9B | 59DF00 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Copy` |  |
| 59DE70 | 8C | 59DFC0 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Buynode` |  |
| 59DF20 | C7 | 59E070 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::erase` |  |
| 59DFF0 | 9B | 59E140 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Copy` |  |
| 59E0B0 | 4C | 59E200 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Lrotate` |  |
| 59E100 | 1C | 59E250 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Max` |  |
| 59E120 | 13 | 59E270 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Min` |  |
| 59E140 | 50 | 59E290 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Rrotate` |  |
| 59E190 | 37 | 59E2E0 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Buynode` |  |
| 59E1D0 | 7B | 59E320 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Buynode` |  |
| 59E270 | C7 | 59E3C0 | `std::_Tree<std::_Tmap_traits<char, char>>::erase` |  |
| 59E340 | 4C | 59E490 | `std::_Tree<std::_Tmap_traits<char, char>>::_Lrotate` |  |
| 59E390 | 50 | 59E4E0 | `std::_Tree<std::_Tmap_traits<char, char>>::_Rrotate` |  |
| 59E3E0 | 38 | 59E530 | `std::_Tree<std::_Tmap_traits<char, char>>::_Buynode` |  |
| 59E420 | 3F | 59E570 | `std::list<Sexy::FontLayer>::clear` |  |
| 59E460 | 7B | 59E5B0 | `std::list<Sexy::FontLayer>::_Buynode` |  |
| 59E500 | 9A | 59E650 | `std::list<Sexy::FontLayer>::_Incsize` |  |
| 59E5A0 | C7 | 59E6F0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::erase` |  |
| 59E670 | A1 | 59E7C0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::_Buynode` |  |
| 59E730 | C7 | 59E880 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::erase` |  |
| 59E800 | 9A | 59E950 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Copy` |  |
| 59E8B0 | 37 | 59EA00 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::_Buynode` |  |
| 59E8F0 | 7B | 59EA40 | `std::list<Sexy::ActiveFontLayer>::_Buynode` |  |
| 59E990 | 9A | 59EAE0 | `std::list<Sexy::ActiveFontLayer>::_Incsize` |  |
| 59EA30 | 61 | 59EB80 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::_Inc` |  |
| 59EAA0 | 75 | 59EBF0 | `std::vector<double>::_Xlen` |  |
| 59EB20 | 61 | 59EC70 | `std::_Tree<std::_Tmap_traits<char, char>>::const_iterator::_Inc` |  |
| 59EB90 | 41 | 59ECE0 | `std::list<Sexy::TRect<int>>::_Buynode` |  |
| 59EBE0 | 9A | 59ED30 | `std::list<Sexy::TRect<int>>::_Incsize` |  |
| 59EC80 | 20 | 59EDD0 | `std::vector<Sexy::TextureDataPiece>::_Ufill` |  |
| 59ECA0 | 7B | 59EDF0 | `std::vector<Sexy::DataElement*>::_Xlen` |  |
| 59ED20 | 2B8 | 59EE70 | `std::_Tree<std::_Tmap_traits<char, int>>::erase` |  |
| 59EFE0 | 9A | 59F130 | `std::_Tree<std::_Tmap_traits<char, int>>::_Copy` |  |
| 59F090 | 13 | 59F1E0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Min` |  |
| 59F0B0 | 37 | 59F200 | `std::_Tree<std::_Tmap_traits<char, int>>::_Buynode` |  |
| 59F0F0 | 2D0 | 59F240 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::erase` |  |
| 59F3C0 | 3F | 59F510 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::_Erase` |  |
| 59F400 | 2BF | 59F550 | `std::_Tree<std::_Tmap_traits<char, char>>::erase` |  |
| 59F6C0 | 37 | 59F810 | `std::_Tree<std::_Tmap_traits<char, char>>::_Buynode` |  |
| 59F700 | 30F | 59F850 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::FontLayer*>>::erase` |  |
| 59FA10 | 2B8 | 59FB60 | `std::_Tree<std::_Tmap_traits<char, Sexy::TRect<int>>>::erase` |  |
| 59FCD0 | 35 | 55F8F0 | `std::_Tree<std::_Tmap_traits<HWND__*, tagRECT, std::less<HWND__*>>>::_Erase` |  |
| 59FD10 | 77 | 59FE20 | `std::_Tree<std::_Tmap_traits<char, Sexy::CharData>>::const_iterator::_Dec` |  |
| 59FD90 | 77 | 59FEA0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::const_iterator::_Dec` |  |
| 59FE10 | 77 | 59FF20 | `std::_Tree<std::_Tmap_traits<char, char>>::const_iterator::_Dec` |  |
| 59FE90 | 77 | 59FFA0 | `std::_Tree<std::_Tmap_traits<char, int>>::const_iterator::_Dec` |  |
| 59FF10 | 77 | 5A0020 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::const_iterator::_Dec` |  |
| 59FF90 | 60 | 5A00A0 | `std::_Tree_nod<std::_Tmap_traits<char, Sexy::CharData>>::_Node::_Node` |  |
| 59FFF0 | 76 | 5A0100 | `std::pair<const std::string, std::string>::pair<const std::string, std::string>` |  |
| 5A0070 | 35 | 5A0200 | `std::_Tree<std::_Tmap_traits<char, char>>::_Erase` |  |
| 5A00B0 | 1C | 5A0240 | `std::_Tree<std::_Tmap_traits<char, char>>::_Max` |  |
| 5A00D0 | 56 | 5BEBC0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Erase` |  |
| 5A0130 | 8A | 5A02D0 | `PointClipper<std::less<float>>::ClipPoints` |  |
| 5A01C0 | 8A | 5A0360 | `PointClipper<std::greater_equal<float>>::ClipPoints` |  |
| 5A0250 | 12F | 5A03F0 | `D3DTestPixelConvert<unsigned long>` |  |
| 5A0380 | 133 | 5A0520 | `D3DTestPixelConvert<unsigned short>` |  |
| 5A04C0 | 41 | 5A0660 | `stdext::unchecked_copy<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*>` |  |
| 5A0510 | 21 | 5A06B0 | `std::vector<Sexy::TextureDataPiece>::_Umove<Sexy::TextureDataPiece*>` |  |
| 5A0540 | 1E | 5A06E0 | `std::fill<Sexy::TextureDataPiece*, Sexy::TextureDataPiece>` |  |
| 5A0560 | 4B | 5A0700 | `std::_Allocate<std::_List_nod<Sexy::SexyMatrix3>::_Node>` |  |
| 5A05B0 | 4B | 5A0750 | `std::_Allocate<std::_List_nod<Sexy::GraphicsState>::_Node>` |  |
| 5A0600 | 22 | 542A90 | `std::vector<int>::_Umove<int*>` |  |
| 5A0630 | 50 | 5A07A0 | `std::_Allocate<std::_List_nod<Sexy::FontLayer>::_Node>` |  |
| 5A0680 | 4F | 560610 | `std::_Allocate<std::_List_nod<tagMSG>::_Node>` |  |
| 5A06D0 | 4F | 5A07F0 | `std::_Allocate<double>` |  |
| 5A0720 | 4F | 560780 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<int>>::_Node>` |  |
| 5A0770 | 4B | 5A0940 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, char>>::_Node>` |  |
| 5A07C0 | 51 | 5A0990 | `std::_Construct<Sexy::FontLayer, Sexy::FontLayer>` |  |
| 5A0820 | 52 | 5A09F0 | `std::_Construct<Sexy::ActiveFontLayer, Sexy::ActiveFontLayer>` |  |
| 5A0880 | 51 | 5A0890 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<char, int>>::_Node>` |  |
| 5A08E0 | 87 | 5A0A50 | `Sexy::GraphicsState::GraphicsState` |  |
| 5A0970 | 1E0 | 5A0AE0 | `PointClipper<std::less<float>>::ClipPoint` |  |
| 5A0B90 | 1E0 | 5A0D00 | `PointClipper<std::greater_equal<float>>::ClipPoint` |  |
| 5A0DB0 | 36 | 5A0F20 | `std::_Find<std::string*, std::string>` |  |
| 5A0DF0 | 39 | 5A0F60 | `std::_Distance2<std::_Tree<std::_Tset_traits<Sexy::MemoryImage*, std::less<Sexy::MemoryImage*>>>::iterator, unsigned int>` |  |
| 5A0E30 | 25 | 5A0FA0 | `std::_Uninit_fill_n<Sexy::TextureDataPiece*, unsigned int, Sexy::TextureDataPiece, std::allocator<Sexy::TextureDataPiece>>` |  |
| 5A0E60 | 4D | 5A0FD0 | `std::_Copy_backward_opt<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*>` |  |
| 5A0EB0 | A1 | 5A1020 | `std::list<Sexy::ActiveFontLayer>::_Insert<std::list<Sexy::ActiveFontLayer>::_Const_iterator<1>>` |  |
| 5A0FC0 | 62 | 5A1130 | `std::list<Sexy::ActiveFontLayer>::erase` |  |
| 5A1030 | 25 | 5A11A0 | `std::_Uninit_copy<Sexy::TextureDataPiece*, Sexy::TextureDataPiece*, std::allocator<Sexy::TextureDataPiece>>` |  |
| 5A1060 | 32 | 5A11D0 | `_wmemset` |  |
| 5A10A0 | C8 | 5A1210 | `std::_Locinfo::_Locinfo` |  |
| 5A1170 | 2E | 5A12E0 | `std::_Locinfo::_Getname` |  |
| 5A11A0 | 77 | 5A1310 | `std::locale::_Locimp::~_Locimp` |  |
| 5A1220 | 7C | 5A1390 | `std::locale::_Locimp::_Locimp` |  |
| 5A12A0 | 167 | 5A1410 | `std::locale::locale` |  |
| 5A1430 | 7F | 5A15A0 | `std::locale::operator=` |  |
| 5A14B0 | 1E | 5A1620 | `` std::locale::_Locimp::`vector deleting destructor' `` |  |
| 5A14D0 | 18 | 5BBB90 | `std::basic_istream<char>::_Sentry_base::~_Sentry_base` |  |
| 5A14F0 | 9A | 5A1640 | `GetPakPtr` |  |
| 5A1590 | 60 | 5A16E0 | `p_fopen` |  |
| 5A15F0 | 32 | 5A1740 | `p_fclose` |  |
| 5A1630 | 29 | 5A1780 | `p_fseek` |  |
| 5A1660 | 26 | 5A17B0 | `p_ftell` |  |
| 5A1690 | 2E | 5A17E0 | `p_fread` |  |
| 5A16C0 | 26 | 5A1810 | `p_fgetc` |  |
| 5A16F0 | 28 | 5A1840 | `p_ungetc` |  |
| 5A1720 | 26 | 5A1870 | `p_feof` |  |
| 5A1750 | 39 | 5A18A0 | `Sexy::XMLParser::XMLParser` |  |
| 5A1790 | 1E | 5A18E0 | `` Sexy::XMLParser::`scalar deleting destructor' `` |  |
| 5A17B0 | 72 | 5A1900 | `Sexy::XMLParser::~XMLParser` |  |
| 5A1830 | 12 | 5A1980 | `Sexy::XMLParser::Fail` |  |
| 5A1850 | 2A | 5A19A0 | `Sexy::XMLParser::Init` |  |
| 5A1880 | 14E | 5A19D0 | `Sexy::XMLParser::AddAttribute` |  |
| 5A19D0 | 151 | 5A1B20 | `Sexy::XMLParser::AddAttributeEncoded` |  |
| 5A1B30 | D5 | 5A1C80 | `Sexy::XMLParser::OpenFile` |  |
| 5A1C10 | 17F7 | 5A1D60 | `Sexy::XMLParser::NextElement` |  |
| 5A3410 | 4 | 5A3560 | `Sexy::XMLParser::HasFailed` |  |
| 5A3420 | 26 | 5A3570 | `Sexy::XMLParser::GetErrorText` |  |
| 5A3450 | 4 | 5A35A0 | `Sexy::XMLParser::GetCurrentLineNum` |  |
| 5A3460 | 26 | 5A35B0 | `Sexy::XMLParser::GetFileName` |  |
| 5A3490 | 18 | 5A35E0 | `Sexy::XMLParser::SetStringSource` |  |
| 5A34B0 | 1F | 5A3600 | `Sexy::SexyMatrix3::LoadIdentity` |  |
| 5A34D0 | 64 | 5A3620 | `Sexy::SexyMatrix3::operator*` |  |
| 5A3540 | 25 | 5A3690 | `Sexy::SexyMatrix3::operator*` |  |
| 5A3570 | 47 | 5A36C0 | `Sexy::SexyMatrix3::operator*` |  |
| 5A35C0 | 5 | 5A3710 | `Sexy::SexyTransform2D::SexyTransform2D` |  |
| 5A35D0 | 10 | 5A3720 | `Sexy::SexyTransform2D::operator=` |  |
| 5A35E0 | 3E | 5A3730 | `Sexy::SexyTransform2D::Translate` |  |
| 5A3620 | 71 | 5A3770 | `Sexy::SexyTransform2D::RotateRad` |  |
| 5A36A0 | 37 | 5A37F0 | `Sexy::SexyTransform2D::Scale` |  |
| 5A36E0 | 16 | 5A3830 | `Sexy::SEHCatcher::SEHCatcher` |  |
| 5A3700 | D | 5A3850 | `Sexy::SEHCatcher::~SEHCatcher` |  |
| 5A3710 | 37 | 5A3860 | `Sexy::SEHCatcher::UnhandledExceptionFilter` |  |
| 5A3750 | 1B1 | 5A38A0 | `Sexy::SEHCatcher::LoadImageHelp` |  |
| 5A3910 | 11 | 5A3A60 | `Sexy::SEHCatcher::UnloadImageHelp` |  |
| 5A3930 | 80 | 5A3A80 | `StrToLongHex` |  |
| 5A39B0 | BDE | 5A3B00 | `Sexy::SEHCatcher::GetSymbolsFromMapFile` |  |
| 5A4590 | 38 | 5A46E0 | `std::map<std::pair<unsigned long, unsigned long>, std::string>::~map<std::pair<unsigned long, unsigned long>, std::string>` |  |
| 5A45D0 | 38 | 5A4720 | `std::map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>::~map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>` |  |
| 5A4610 | 815 | 5A4760 | `Sexy::SEHCatcher::DoHandleDebugEvent` |  |
| 5A4E30 | 1DC | 5A4F80 | `Sexy::SEHCatcher::IntelWalk` |  |
| 5A5010 | 417 | 5A5160 | `Sexy::SEHCatcher::ImageHelpWalk` |  |
| 5A5430 | A7 | 5A5580 | `Sexy::SEHCatcher::GetLogicalAddress` |  |
| 5A54E0 | 8F | 5A5630 | `Sexy::SEHCatcher::GetFilename` |  |
| 5A5570 | 1D9 | 5A56C0 | `SEHProgressWindowProc` |  |
| 5A5750 | 17E | 5A58A0 | `CreateProgressWindow` |  |
| 5A58D0 | A4 | 5A5A20 | `Sexy::SEHCatcher::SEHWindowProc` |  |
| 5A5980 | FD | 5A5AD0 | `Sexy::SEHCatcher::SubmitInfoWindowProc` |  |
| 5A5A80 | B9 | 5A5BD0 | `Sexy::SEHCatcher::WriteToFile` |  |
| 5A5B40 | 11F9 | 5A5C90 | `Sexy::SEHCatcher::SubmitReportThread` |  |
| 5A6D40 | 2D2 | 5A6E90 | `Sexy::SEHCatcher::ShowSubmitInfoDialog` |  |
| 5A7020 | 401 | 5A7170 | `Sexy::SEHCatcher::ShowErrorDialog` |  |
| 5A7430 | 48E | 5A7580 | `Sexy::SEHCatcher::GetSysInfo` |  |
| 5A78C0 | 1F | 5A7A10 | `Sexy::PropertiesParser::PropertiesParser` |  |
| 5A78E0 | 1E | 5A7A30 | `` Sexy::PropertiesParser::`scalar deleting destructor' `` |  |
| 5A7900 | 15E | 5A7A50 | `Sexy::PropertiesParser::Fail` |  |
| 5A7A60 | 2C | 5A7BB0 | `Sexy::PropertiesParser::~PropertiesParser` |  |
| 5A7A90 | 1D4 | 5A7BE0 | `Sexy::PropertiesParser::ParseSingleElement` |  |
| 5A7C70 | 371 | 5A7DC0 | `Sexy::PropertiesParser::ParseStringArray` |  |
| 5A7FF0 | C52 | 5A8140 | `Sexy::PropertiesParser::ParseProperties` |  |
| 5A8C50 | 2B8 | 5A8DA0 | `Sexy::PropertiesParser::DoParseProperties` |  |
| 5A8F10 | BE | 5A9060 | `Sexy::PropertiesParser::ParsePropertiesBuffer` |  |
| 5A8FD0 | 26 | 5A9120 | `Sexy::PropertiesParser::GetErrorText` |  |
| 5A9000 | D1 | 5A9150 | `CalcCPUSpeed` |  |
| 5A90E0 | 10 | 5A9230 | `Sexy::PerfTimer::PerfTimer` |  |
| 5A90F0 | 49 | 5A9240 | `Sexy::PerfTimer::CalcDuration` |  |
| 5A9140 | C | 5A9290 | `Sexy::PerfTimer::Start` |  |
| 5A9150 | 1D | 5A92A0 | `Sexy::PerfTimer::Stop` |  |
| 5A9170 | 13 | 5A92C0 | `Sexy::PerfTimer::GetDuration` |  |
| 5A9190 | 4B | 5A92E0 | `Sexy::PerfTimer::GetCPUSpeed` |  |
| 5A91E0 | 147 | 5A9330 | `InsertPerfRecord` |  |
| 5A9330 | B1 | 5A9480 | `CollatePerfRecords` |  |
| 5A93F0 | 6 | 5A9540 | `Sexy::SexyPerf::IsPerfOn` |  |
| 5A9400 | 5D | 5A9550 | `Sexy::SexyPerf::BeginPerf` |  |
| 5A9460 | F6 | 5A95B0 | `Sexy::SexyPerf::EndPerf` |  |
| 5A9560 | 1DE | 5A96B0 | `Sexy::SexyPerf::GetResults` |  |
| 5A9740 | 5 | 5A9890 | `Sexy::MTRand::MTRand` |  |
| 5A9750 | 10 | 5A98A0 | `Sexy::MTRand::MTRand` |  |
| 5A9760 | 20 | 5A98B0 | `Sexy::MTRand::SetRandAllowed` |  |
| 5A9780 | 51 | 5A98D0 | `Sexy::MTRand::SRand` |  |
| 5A97E0 | A | 5A9930 | `Sexy::MTRand::Next` |  |
| 5A97F0 | FD | 5A9940 | `Sexy::MTRand::NextNoAssert` |  |
| 5A98F0 | 10 | 5A9A40 | `Sexy::MTRand::NextNoAssert` |  |
| 5A9900 | 7 | 5A9A50 | `Sexy::MTRand::Next` |  |
| 5A9910 | 31 | 5A9A60 | `Sexy::MTRand::NextNoAssert` |  |
| 5A9950 | 10 | 5A9AA0 | `Sexy::MTRand::Next` |  |
| 5A9960 | 111 | 5A9AB0 | `Sexy::GetKeyCodeFromName` |  |
| 5A9A80 | DF | 5A9BD0 | `Sexy::InternetManager::InternetManager` |  |
| 5A9B60 | 1E | 5A9CB0 | `` Sexy::InternetManager::`scalar deleting destructor' `` |  |
| 5A9B80 | F5 | 5A9CD0 | `Sexy::InternetManager::~InternetManager` |  |
| 5A9C80 | 8 | 5A9DD0 | `Sexy::InternetManager::Init` |  |
| 5A9C90 | 91 | 5A9DE0 | `Sexy::InternetManager::FindAdInstanceInList` |  |
| 5A9D30 | 27B | 5A9E80 | `Sexy::InternetManager::ConfirmParsed` |  |
| 5A9FB0 | 665 | 5AA100 | `Sexy::InternetManager::ParseAdLine` |  |
| 5AA620 | 5F | 5AA770 | `Sexy::AdInstance::~AdInstance` |  |
| 5AA680 | 589 | 5AA7D0 | `Sexy::InternetManager::EnsureSufficientMoreGamesAds` |  |
| 5AAC10 | 8 | 5AAD60 | `std::set<std::string, Sexy::StringLessNoCase>::~set<std::string, Sexy::StringLessNoCase>` |  |
| 5AAC20 | 131 | 5AAD70 | `Sexy::InternetManager::LoadAdList` |  |
| 5AAD60 | 1C9 | 5AAEB0 | `Sexy::InternetManager::GenAdLine` |  |
| 5AAF30 | 172 | 5AB080 | `Sexy::InternetManager::SaveAdList` |  |
| 5AB0B0 | 399 | 5AB200 | `Sexy::InternetManager::Update` |  |
| 5AB450 | 54 | 5AB5A0 | `Sexy::InternetManager::GetUpdateURL` |  |
| 5AB4B0 | 5B | 5AB600 | `Sexy::InternetManager::CheckAdResources` |  |
| 5AB510 | 47 | 5AB660 | `Sexy::InternetManager::CheckAdResources` |  |
| 5AB560 | 5E | 5AB6B0 | `Sexy::InternetManager::HasNewAds` |  |
| 5AB5C0 | 328 | 5AB710 | `Sexy::InternetManager::TryShowAd` |  |
| 5AB8F0 | AE | 5ABA40 | `Sexy::HTTPTransfer::HTTPTransfer` |  |
| 5AB9A0 | 1E | 5ABAF0 | `` Sexy::HTTPTransfer::`scalar deleting destructor' `` |  |
| 5AB9C0 | 14A | 5ABB10 | `Sexy::HTTPTransfer::~HTTPTransfer` |  |
| 5ABB10 | 299 | 5ABC60 | `Sexy::HTTPTransfer::GetAbsURL` |  |
| 5ABDB0 | E | 5ABF00 | `Sexy::HTTPTransfer::Fail` |  |
| 5ABDC0 | 109 | 5ABF10 | `Sexy::HTTPTransfer::SocketWait` |  |
| 5ABED0 | 861 | 5AC020 | `Sexy::HTTPTransfer::GetThreadProc` |  |
| 5AC740 | 9 | 5AC890 | `Sexy::HTTPTransfer::GetThreadProcStub` |  |
| 5AC750 | 280 | 5AC8A0 | `Sexy::HTTPTransfer::PrepareTransfer` |  |
| 5AC9D0 | 32 | 5ACB20 | `Sexy::HTTPTransfer::StartTransfer` |  |
| 5ACA10 | 1A2 | 5ACB60 | `Sexy::HTTPTransfer::GetHelper` |  |
| 5ACBC0 | 83 | 5ACD10 | `Sexy::HTTPTransfer::Get` |  |
| 5ACC50 | 4C | 5ACDA0 | `Sexy::HTTPTransfer::SendRequestString` |  |
| 5ACCA0 | F | 5ACDF0 | `Sexy::HTTPTransfer::Abort` |  |
| 5ACCB0 | 7C | 5ACE00 | `Sexy::HTTPTransfer::Reset` |  |
| 5ACD30 | 1EF | 5ACE80 | `Sexy::HTTPTransfer::UpdateStatus` |  |
| 5ACF20 | 25 | 5AD070 | `Sexy::HTTPTransfer::WaitFor` |  |
| 5ACF50 | F | 5AD0A0 | `Sexy::HTTPTransfer::GetResultCode` |  |
| 5ACF60 | 5F | 5AD0B0 | `Sexy::HTTPTransfer::GetContent` |  |
| 5ACFC0 | FC | 5AD110 | `Sexy::WinInetHTTPTransfer::WinInetHTTPTransfer` |  |
| 5AD0C0 | 1E | 5AD210 | `` Sexy::WinInetHTTPTransfer::`scalar deleting destructor' `` |  |
| 5AD0E0 | 21E | 5AD230 | `Sexy::WinInetHTTPTransfer::~WinInetHTTPTransfer` |  |
| 5AD300 | 28 | 5AD450 | `Sexy::WinInetHTTPTransfer::Get` |  |
| 5AD330 | B1 | 5AD480 | `Sexy::WinInetHTTPTransfer::Reset` |  |
| 5AD3F0 | F | 5AD540 | `Sexy::WinInetHTTPTransfer::Abort` |  |
| 5AD400 | 1F | 5AD550 | `Sexy::WinInetHTTPTransfer::WaitFor` |  |
| 5AD420 | 195 | 5AD570 | `Sexy::WinInetHTTPTransfer::GetContent` |  |
| 5AD5C0 | 1A | 5AD710 | `Sexy::WinInetHTTPTransfer::TransferThreadProcStub` |  |
| 5AD5E0 | 58 | 5AD730 | `Sexy::WinInetHTTPTransfer::GetHelper` |  |
| 5AD640 | 4D4 | 5AD790 | `Sexy::WinInetHTTPTransfer::PrepareTransfer` |  |
| 5ADB20 | 53 | 5ADC70 | `Sexy::WinInetHTTPTransfer::StartTransfer` |  |
| 5ADB80 | 497 | 5ADCD0 | `Sexy::WinInetHTTPTransfer::TransferThreadProc` |  |
| 5AE020 | E | 5AE170 | `Sexy::WinInetHTTPTransfer::Fail` |  |
| 5AE030 | 8DB | 5AE180 | `Sexy::GetDirectXErrorString` |  |
| 5AEFA0 | 4B | 5AF0F0 | `SexyAllocMap::SexyAllocMap` |  |
| 5AEFF0 | 225 | 5AF140 | `SexyDumpUnfreed` |  |
| 5AF220 | 5D | 5AF370 | `OutputDebug` |  |
| 5AF280 | A | 5AF3D0 | `Sexy::CritSect::CritSect` |  |
| 5AF290 | 8 | 5AF3E0 | `Sexy::CritSect::~CritSect` |  |
| 5AF2A0 | 5 | 5AF3F0 | `Sexy::Rand` |  |
| 5AF2B0 | A | 5AF400 | `Sexy::Rand` |  |
| 5AF2C0 | E | 5AF410 | `Sexy::Rand` |  |
| 5AF2D0 | A | 5AF420 | `Sexy::SRand` |  |
| 5AF2E0 | A4 | 5AF430 | `Sexy::CheckFor98Mill` |  |
| 5AF390 | A4 | 5AF4E0 | `Sexy::CheckForVista` |  |
| 5AF440 | 27 | 5AF590 | `Sexy::GetAppDataFolder` |  |
| 5AF470 | F8 | 5AF5C0 | `Sexy::SetAppDataFolder` |  |
| 5AF570 | 274 | 5AF6C0 | `Sexy::URLEncode` |  |
| 5AF830 | A7 | 5AF980 | `Sexy::StringToUpper` |  |
| 5AF8E0 | A7 | 5AFA30 | `Sexy::StringToLower` |  |
| 5AF990 | CE | 5AFAE0 | `Sexy::StringToWString` |  |
| 5AFA60 | 94 | 5AFBB0 | `Sexy::WStringToString` |  |
| 5AFB00 | 27 | 5AFC50 | `Sexy::SexyStringToString` |  |
| 5AFB30 | 1A | 5AFC80 | `Sexy::WStringToSexyString` |  |
| 5AFB50 | 16 | 5AFCA0 | `Sexy::SexyStringToWString` |  |
| 5AFB70 | 1A | 5AFCC0 | `Sexy::ToSexyString` |  |
| 5AFB90 | 94 | 5AFCE0 | `Sexy::Trim` |  |
| 5AFC30 | 152 | 5AFD80 | `Sexy::StringToInt` |  |
| 5AFD90 | 162 | 5AFEE0 | `Sexy::StringToInt` |  |
| 5AFF00 | 160 | 5B0050 | `Sexy::StringToDouble` |  |
| 5B0060 | 9A | 5B01B0 | `Sexy::SetNumberLocale` |  |
| 5B0130 | 1A5 | 5B0280 | `Sexy::CommaSeperate` |  |
| 5B02E0 | 72 | 5B0430 | `Sexy::GetCurDir` |  |
| 5B0360 | 6F | 5B04B0 | `Sexy::GetFullPath` |  |
| 5B03D0 | 17 | 5B0520 | `Sexy::GetPathFrom` |  |
| 5B03F0 | 2DA | 5B0540 | `Sexy::Deltree` |  |
| 5B06D0 | 6E | 5B0820 | `Sexy::FileExists` |  |
| 5B0740 | 112 | 5B0890 | `Sexy::MkDir` |  |
| 5B0860 | 13 | 5B09B0 | `Sexy::GetFileName` |  |
| 5B0880 | 13 | 5B09D0 | `Sexy::GetFileDir` |  |
| 5B08A0 | 86 | 5B09F0 | `Sexy::RemoveTrailingSlash` |  |
| 5B0930 | 89 | 5B0A80 | `Sexy::AddTrailingSlash` |  |
| 5B09C0 | 183 | 5B0B10 | `Sexy::vformat` |  |
| 5B0B50 | 1E | 5B0CA0 | `Sexy::StrFormat` |  |
| 5B0B70 | 4DF | 5B0CC0 | `Sexy::Evaluate` |  |
| 5B1050 | 2BE | 5B11A0 | `Sexy::XMLDecodeString` |  |
| 5B1310 | 2AF | 5B1460 | `Sexy::XMLDecodeString` |  |
| 5B15C0 | E4 | 5B1710 | `Sexy::Upper` |  |
| 5B16B0 | A9 | 5B1800 | `Sexy::StrFindNoCase` |  |
| 5B1760 | 198 | 5B18B0 | `Sexy::BetaSupport::BetaSupport` |  |
| 5B1900 | 1E | 5B1A50 | `` Sexy::BetaSupport::`scalar deleting destructor' `` |  |
| 5B1920 | 144 | 5B1A70 | `Sexy::BetaSupport::~BetaSupport` |  |
| 5B1A70 | 79 | 5B1BC0 | `Sexy::BetaSupport::PositionDialog` |  |
| 5B1AF0 | 63 | 5B1C40 | `Sexy::BetaSupport::WaitForDialogClose` |  |
| 5B1B60 | 16E | 5B1CB0 | `Sexy::BetaSupport::ValidateWindowProc` |  |
| 5B1CD0 | 21F | 5B1E20 | `Sexy::BetaSupport::LoginWindowProc` |  |
| 5B1EF0 | 130 | 5B2040 | `Sexy::BetaSupport::ReadFromRegistry` |  |
| 5B2020 | BA | 5B2170 | `Sexy::BetaSupport::WriteToRegistry` |  |
| 5B20E0 | 44 | 5B2230 | `Sexy::BetaSupport::GetBetaSiteDomainName` |  |
| 5B2130 | 359 | 5B2280 | `Sexy::BetaSupport::GetLoginInfo` |  |
| 5B2490 | 121C | 5B25E0 | `Sexy::BetaSupport::ValidateWithServer` |  |
| 5B36B0 | 6B | 5B3800 | `Sexy::BetaSupport::Validate` |  |
| 5B3720 | 1E | 5B3870 | `` Sexy::ResourceManager::SoundRes::`scalar deleting destructor' `` |  |
| 5B3740 | 1E | 5B3890 | `` Sexy::ResourceManager::FontRes::`scalar deleting destructor' `` |  |
| 5B3760 | 61 | 5B38B0 | `Sexy::ResourceManager::FontRes::~FontRes` |  |
| 5B37D0 | 6A | 5B3920 | `Sexy::ResourceManagerException::ResourceManagerException` |  |
| 5B3840 | 2C | 560F20 | `Sexy::D3DTester::TestException::~TestException` |  |
| 5B3870 | B | 5B3990 | `Sexy::ResourceManager::ImageRes::DeleteResource` |  |
| 5B3880 | 27 | 5B39A0 | `Sexy::ResourceManager::SoundRes::DeleteResource` |  |
| 5B38B0 | 31 | 5B39D0 | `Sexy::ResourceManager::FontRes::DeleteResource` |  |
| 5B38F0 | 169 | 5B3A10 | `Sexy::ResourceManager::ResourceManager` |  |
| 5B3A60 | 1E | 5B3B80 | `` Sexy::ResourceManager::`scalar deleting destructor' `` |  |
| 5B3A80 | 5 | 5B3BA0 | `std::map<std::string, Sexy::ResourceManager::BaseRes*>::~map<std::string, Sexy::ResourceManager::BaseRes*>` |  |
| 5B3A90 | 5 | 5B3BB0 | `std::map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>::~map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>` |  |
| 5B3AA0 | 143 | 5B3BC0 | `Sexy::ResourceManager::~ResourceManager` |  |
| 5B3BF0 | 38 | 5B3D10 | `Sexy::ResourceManager::IsGroupLoaded` |  |
| 5B3C30 | B0 | 5B3D50 | `Sexy::ResourceManager::DeleteMap` |  |
| 5B3CE0 | C7 | 5B3E00 | `Sexy::ResourceManager::DeleteResources` |  |
| 5B3DB0 | 41 | 5B3ED0 | `Sexy::ResourceManager::DeleteResources` |  |
| 5B3E00 | 26 | 5B3F20 | `Sexy::ResourceManager::GetErrorText` |  |
| 5B3E30 | 4 | 5B3F50 | `Sexy::ResourceManager::HadError` |  |
| 5B3E40 | 251 | 5B3F60 | `Sexy::ResourceManager::Fail` |  |
| 5B40A0 | 517 | 5B41C0 | `Sexy::ResourceManager::ParseCommonResource` |  |
| 5B45C0 | 2F | 5B46E0 | `std::map<std::string, std::string>::operator=` |  |
| 5B45F0 | 2AC | 5B4710 | `Sexy::ResourceManager::ParseSoundResource` |  |
| 5B48A0 | C8 | 5B49C0 | `ReadIntVector` |  |
| 5B4970 | F61 | 5B4A90 | `Sexy::ResourceManager::ParseImageResource` |  |
| 5B58E0 | 5FF | 5B5A00 | `Sexy::ResourceManager::ParseFontResource` |  |
| 5B5EE0 | 275 | 5B6000 | `Sexy::ResourceManager::ParseSetDefaults` |  |
| 5B6160 | 47C | 5B6280 | `Sexy::ResourceManager::ParseResources` |  |
| 5B65E0 | 320 | 5B6700 | `Sexy::ResourceManager::DoParseResources` |  |
| 5B6900 | 231 | 5B6A20 | `Sexy::ResourceManager::ParseResourcesFile` |  |
| 5B6B40 | 239 | 5B6C60 | `Sexy::ResourceManager::LoadAlphaGridImage` |  |
| 5B6D80 | 18E | 5B6EA0 | `Sexy::ResourceManager::LoadAlphaImage` |  |
| 5B6F10 | 45C | 5B7030 | `Sexy::ResourceManager::DoLoadImage` |  |
| 5B7370 | 5 | 5B7490 | `Sexy::ResourceManager::DeleteImage` |  |
| 5B7380 | A1 | 5B74A0 | `Sexy::ResourceManager::LoadImageA` |  |
| 5B7430 | 15A | 5B7550 | `Sexy::ResourceManager::DoLoadSound` |  |
| 5B7590 | 546 | 5B76B0 | `Sexy::ResourceManager::DoLoadFont` |  |
| 5B7AE0 | 80 | 5B7C00 | `Sexy::ResourceManager::LoadFont` |  |
| 5B7B60 | 11A | 5B7C80 | `Sexy::ResourceManager::LoadNextResource` |  |
| 5B7C80 | 58 | 5B7DA0 | `Sexy::ResourceManager::StartLoadResources` |  |
| 5B7CE0 | 64 | 5B7E00 | `Sexy::ResourceManager::LoadResources` |  |
| 5B7D50 | BE | 5B7E70 | `Sexy::ResourceManager::GetNumResources` |  |
| 5B7E10 | D | 5B7F30 | `Sexy::ResourceManager::GetNumImages` |  |
| 5B7E20 | D | 5B7F40 | `Sexy::ResourceManager::GetNumSounds` |  |
| 5B7E30 | D | 5B7F50 | `Sexy::ResourceManager::GetNumFonts` |  |
| 5B7E40 | 24 | 5B7F60 | `Sexy::ResourceManager::GetNumResources` |  |
| 5B7E70 | 62 | 5B7F90 | `Sexy::ResourceManager::GetFont` |  |
| 5B7EE0 | 16E | 5B8000 | `Sexy::ResourceManager::GetImageThrow` |  |
| 5B8050 | 71 | 5B8170 | `Sexy::ResourceManagerException::ResourceManagerException` |  |
| 5B80D0 | 136 | 5B81F0 | `Sexy::ResourceManager::GetSoundThrow` |  |
| 5B8210 | 135 | 5B8330 | `Sexy::ResourceManager::GetFontThrow` |  |
| 5B8350 | 95 | 5B8470 | `Sexy::ResourceManager::ReplaceImage` |  |
| 5B83F0 | B | 5B8510 | `Sexy::DataElement::DataElement` |  |
| 5B8400 | 1E | 5B8520 | `` Sexy::DataElement::`scalar deleting destructor' `` |  |
| 5B8420 | 7 | 5B8540 | `Sexy::DataElement::~DataElement` |  |
| 5B8430 | 21 | 5B8550 | `Sexy::SingleDataElement::SingleDataElement` |  |
| 5B8460 | 1E | 5B8580 | `` Sexy::SingleDataElement::`scalar deleting destructor' `` |  |
| 5B8480 | 72 | 5B85A0 | `Sexy::SingleDataElement::SingleDataElement` |  |
| 5B8500 | 81 | 5B8620 | `Sexy::SingleDataElement::~SingleDataElement` |  |
| 5B8590 | 7A | 5B86B0 | `Sexy::SingleDataElement::Duplicate` |  |
| 5B8610 | 74 | 5B8730 | `Sexy::SingleDataElement::SingleDataElement` |  |
| 5B8690 | 50 | 5B87B0 | `Sexy::ListDataElement::ListDataElement` |  |
| 5B86E0 | 1E | 5B8800 | `` Sexy::ListDataElement::`scalar deleting destructor' `` |  |
| 5B8700 | BC | 5B8820 | `Sexy::ListDataElement::~ListDataElement` |  |
| 5B87C0 | B6 | 5B88E0 | `Sexy::ListDataElement::ListDataElement` |  |
| 5B8880 | 14A | 5B89A0 | `Sexy::ListDataElement::operator=` |  |
| 5B89D0 | 68 | 5B8AF0 | `Sexy::ListDataElement::Duplicate` |  |
| 5B8A40 | 96 | 5B8B60 | `Sexy::DescParser::DescParser` |  |
| 5B8AE0 | 1E | 5B8C00 | `` Sexy::DescParser::`scalar deleting destructor' `` |  |
| 5B8B00 | A1 | 5B8C20 | `Sexy::DescParser::~DescParser` |  |
| 5B8BB0 | 1C | 5B8CD0 | `Sexy::DescParser::Error` |  |
| 5B8BD0 | DE | 5B8CF0 | `Sexy::DescParser::Dereference` |  |
| 5B8CB0 | 6B | 5B8DD0 | `Sexy::DescParser::IsImmediate` |  |
| 5B8D20 | 1EA | 5B8E40 | `Sexy::DescParser::Unquote` |  |
| 5B8F10 | 423 | 5B9030 | `Sexy::DescParser::GetValues` |  |
| 5B9340 | 25E | 5B9460 | `Sexy::DescParser::DataElementToString` |  |
| 5B95A0 | 139 | 5B96C0 | `Sexy::DescParser::DataToString` |  |
| 5B96E0 | EE | 5B9800 | `Sexy::DescParser::DataToInt` |  |
| 5B97D0 | 30D | 5B98F0 | `Sexy::DescParser::DataToStringVector` |  |
| 5B9AE0 | 34 | 5B9C00 | `Sexy::DescParser::DataToList` |  |
| 5B9B20 | 166 | 5B9C40 | `Sexy::DescParser::DataToIntVector` |  |
| 5B9C90 | 164 | 5B9DB0 | `Sexy::DescParser::DataToDoubleVector` |  |
| 5B9E00 | 377 | 5B9F20 | `Sexy::DescParser::ParseToList` |  |
| 5BA180 | 11C | 5BA2A0 | `Sexy::DescParser::ParseDescriptorLine` |  |
| 5BA2A0 | 3DD | 5BA3C0 | `Sexy::DescParser::LoadDescriptor` |  |
| 5BA680 | E | 5BA7A0 | `Sexy::Ratio::Ratio` |  |
| 5BA690 | 38 | 5BA7B0 | `Sexy::Ratio::Set` |  |
| 5BA6D0 | 55 | 5BA7F0 | `Sexy::SexyCache::~SexyCache` |  |
| 5BA730 | CC | 5BA850 | `Sexy::SexyCache::SexyCache` |  |
| 5BA800 | C | 5BA920 | `Sexy::SexyCache::Connected` |  |
| 5BA810 | B | 5BA930 | `Sexy::SexyCache::Disconnect` |  |
| 5BA820 | 208 | 5BA940 | `Sexy::SexyCache::GetData` |  |
| 5BAA30 | DD | 5BAB50 | `Sexy::SexyCache::FreeGetData` |  |
| 5BAB10 | 6C | 5BAC30 | `Sexy::SexyCache::SetFileDeps` |  |
| 5BAB80 | 15E | 5BACA0 | `Sexy::SexyCache::AllocSetData` |  |
| 5BACE0 | E2 | 5BAE00 | `Sexy::SexyCache::FreeSetData` |  |
| 5BADD0 | 91 | 5BAEF0 | `Sexy::SexyCache::SetData` |  |
| 5BAE70 | 10 | 5BAF90 | `Sexy::SMemW` |  |
| 5BAE80 | 40 | 5BAFA0 | `Sexy::SMemWStr` |  |
| 5BAEC0 | 10 | 5BAFE0 | `Sexy::SMemR` |  |
| 5BAED0 | 56 | 5BAFF0 | `Sexy::SMemRStr` |  |
| 5BAF30 | 25 | 5BB050 | `Sexy::EncodingParser::EncodingParser` |  |
| 5BAF60 | 1E | 5BB080 | `` Sexy::EncodingParser::`scalar deleting destructor' `` |  |
| 5BAF80 | 6E | 5BB0A0 | `Sexy::EncodingParser::~EncodingParser` |  |
| 5BAFF0 | 56 | 5BB110 | `Sexy::EncodingParser::SetEncodingType` |  |
| 5BB060 | 42 | 5BB180 | `Sexy::EncodingParser::GetAsciiChar` |  |
| 5BB0B0 | 1DF | 5BB1D0 | `Sexy::EncodingParser::GetUTF8Char` |  |
| 5BB2B0 | 11F | 5BB3D0 | `Sexy::EncodingParser::GetUTF16Char` |  |
| 5BB3D0 | 9E | 5BB4F0 | `Sexy::EncodingParser::GetUTF16LEChar` |  |
| 5BB470 | B1 | 5BB590 | `Sexy::EncodingParser::GetUTF16BEChar` |  |
| 5BB530 | 12D | 5BB650 | `Sexy::EncodingParser::OpenFile` |  |
| 5BB660 | 21 | 5BB780 | `Sexy::EncodingParser::CloseFile` |  |
| 5BB690 | 31 | 5BB7B0 | `Sexy::EncodingParser::EndOfFile` |  |
| 5BB6D0 | 87 | 5BB7F0 | `Sexy::EncodingParser::SetStringSource` |  |
| 5BB760 | 96 | 5BB880 | `Sexy::EncodingParser::GetChar` |  |
| 5BB800 | 15 | 5BB920 | `Sexy::EncodingParser::PutChar` |  |
| 5BB820 | D5 | 5BB940 | `Sexy::EncodingParser::PutString` |  |
| 5BB900 | A1 | 5BBA20 | `std::string::insert` |  |
| 5BB9B0 | 49 | 5BBAD0 | `std::string::push_back` |  |
| 5BBA00 | 6A | 5BBB20 | `std::basic_istream<char>::sentry::sentry` |  |
| 5BBA70 | 1D | 5BBBB0 | `std::basic_streambuf<char>::sgetc` |  |
| 5BBA90 | 78 | 5BBBD0 | `std::basic_streambuf<char>::snextc` |  |
| 5BBB10 | 13 | 5BBC50 | `std::wstring::wstring` |  |
| 5BBB30 | 34 | 5BBC70 | `std::wstring::begin` |  |
| 5BBB70 | 28 | 5BBCB0 | `std::wstring::end` |  |
| 5BBBA0 | 2C | 5BBCE0 | `std::wstring::operator[]` |  |
| 5BBBD0 | 28 | 5BBD10 | `std::wstring::substr` |  |
| 5BBC00 | 34 | 5BBD40 | `std::_String_iterator<char>::operator+` |  |
| 5BBC40 | 43 | 5BBD80 | `std::vector<wchar_t>::back` |  |
| 5BBC90 | 5F | 5BBDD0 | `std::vector<wchar_t>::push_back` |  |
| 5BBCF0 | 13E | 5BBE30 | `std::map<std::string, std::string>::operator[]` |  |
| 5BBE30 | 78 | 5BBF70 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::find` |  |
| 5BBEB0 | 20 | 59BF40 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator::operator->` |  |
| 5BBED0 | 15F | 5BBFF0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::insert` |  |
| 5BC030 | 134 | 5BC150 | `std::map<std::pair<unsigned long, unsigned long>, std::string>::operator[]` |  |
| 5BC170 | 143 | 5BC290 | `std::map<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>::operator[]` |  |
| 5BC2C0 | 72 | 5BC3E0 | `std::pair<const std::string, std::vector<std::string>>::pair<const std::string, std::vector<std::string>>` |  |
| 5BC340 | CE | 5BC460 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::insert` |  |
| 5BC410 | 35 | 5BC530 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::clear` |  |
| 5BC450 | 6E | 5BC570 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::find` |  |
| 5BC4C0 | 20 | 5BC5E0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::iterator::operator->` |  |
| 5BC4E0 | 84 | 5BC600 | `std::list<std::string>::erase` |  |
| 5BC570 | 1A | 5BC6F0 | `std::list<Sexy::AdInstance>::~list<Sexy::AdInstance>` |  |
| 5BC590 | 3E | 5BC710 | `std::list<Sexy::AdInstance>::operator=` |  |
| 5BC5D0 | 62 | 5BC750 | `std::list<Sexy::AdInstance>::erase` |  |
| 5BC640 | 8D | 5BC7C0 | `std::list<Sexy::AdInstance>::clear` |  |
| 5BC6D0 | 72 | 5BC850 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |  |
| 5BC750 | 61 | 5BC8D0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::find` |  |
| 5BC7C0 | 34D | 5BC940 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::erase` |  |
| 5BCB10 | FA | 5BCC90 | `std::map<std::string, Sexy::ResourceManager::BaseRes*>::operator[]` |  |
| 5BCC10 | 142 | 5BCD90 | `std::map<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>::operator[]` |  |
| 5BCD60 | F | 5BCEE0 | `std::auto_ptr<ImageLib::Image>::~auto_ptr<ImageLib::Image>` |  |
| 5BCD70 | 59 | 5BCEF0 | `std::vector<double>::push_back` |  |
| 5BCDD0 | DC | 5BCF50 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::insert` |  |
| 5BCEB0 | 2BF | 5BD030 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::erase` |  |
| 5BD170 | 6A | 5BD2F0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::find` |  |
| 5BD1E0 | 22 | 5BD360 | `std::pair<const std::pair<unsigned long, unsigned long>, std::string>::~pair<const std::pair<unsigned long, unsigned long>, std::string>` |  |
| 5BD210 | 42 | 5BD390 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::~pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |  |
| 5BD260 | 1E | 5BD3E0 | `` Sexy::Buffer::`scalar deleting destructor' `` |  |
| 5BD280 | 148 | 5BD400 | `std::string::insert` |  |
| 5BD3D0 | 6D | 5BD550 | `std::string::find_first_not_of` |  |
| 5BD440 | 8A | 5BD5C0 | `std::basic_istream<char>::_Ipfx` |  |
| 5BD4D0 | 119 | 5BD650 | `std::basic_istream<char>::getline` |  |
| 5BD680 | 2A | 5BD800 | `std::basic_streambuf<char>::sbumpc` |  |
| 5BD6B0 | AF | 5BD830 | `std::wstring::append` |  |
| 5BD760 | CE | 5BD8E0 | `std::wstring::find` |  |
| 5BD830 | C0 | 5BD9B0 | `std::vector<wchar_t>::resize` |  |
| 5BD8F0 | 89 | 5BDA70 | `std::vector<wchar_t>::insert` |  |
| 5BD980 | 25 | 5BDB00 | `std::vector<wchar_t>::_Ufill` |  |
| 5BD9B0 | 208 | 5BDB30 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::insert` |  |
| 5BDBC0 | 1E8 | 5BDD40 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Insert` |  |
| 5BDDB0 | 21F | 5BDF30 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::insert` |  |
| 5BDFD0 | 32 | 5BE150 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Lbound` |  |
| 5BE010 | 1B | 5BE190 | `std::less<std::pair<unsigned long, unsigned long>>::operator()` |  |
| 5BE030 | 21F | 5BE1B0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::insert` |  |
| 5BE250 | 32 | 5BE3D0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Lbound` |  |
| 5BE290 | 225 | 5BE410 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Insert` |  |
| 5BE4C0 | 46 | 5BE640 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Tidy` |  |
| 5BE510 | 1A | 5BE690 | `std::list<std::string>::_Buynode` |  |
| 5BE530 | 1A | 5BE6D0 | `std::list<Sexy::AdInstance>::_Buynode` |  |
| 5BE550 | 24 | 5BE6F0 | `std::list<Sexy::AdInstance>::_Const_iterator<1>::operator++` |  |
| 5BE580 | C7 | 5BE720 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |  |
| 5BE650 | 38 | 5BE7F0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Tidy` |  |
| 5BE690 | 48 | 5BE830 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Lrotate` |  |
| 5BE6E0 | 1F | 5BE880 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Max` |  |
| 5BE700 | 1E | 5BE8A0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Min` |  |
| 5BE720 | 4C | 5BE8C0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Rrotate` |  |
| 5BE770 | 46 | 5BE910 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Tidy` |  |
| 5BE7C0 | 38 | 5BE960 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Tidy` |  |
| 5BE800 | 212 | 5BE9A0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::insert` |  |
| 5BEA20 | 38 | 5BEC20 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Tidy` |  |
| 5BEA60 | 212 | 5BEC60 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::insert` |  |
| 5BEC80 | 38 | 5BEE80 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Tidy` |  |
| 5BECC0 | 1D | 5563A0 | `std::list<Sexy::ResourceManager::BaseRes*>::_Tidy` |  |
| 5BECE0 | 38 | 5BEEC0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::_Tidy` |  |
| 5BED20 | 1D | 5BEF00 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::const_iterator::operator==` |  |
| 5BED40 | 72 | 5BEF20 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |  |
| 5BEDC0 | 85 | 5BEFA0 | `std::vector<double>::insert` |  |
| 5BEE50 | 5D | 5BF030 | `std::vector<double>::erase` |  |
| 5BEEB0 | 1A | 5BF090 | `std::vector<double>::_Ufill` |  |
| 5BEED0 | 1ED | 5BF0B0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Insert` |  |
| 5BF0C0 | 38 | 5BF2C0 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::_Tidy` |  |
| 5BF100 | 166 | 5BF300 | `std::string::insert` |  |
| 5BF270 | 6D | 5BF470 | `std::wstring::_Chassign` |  |
| 5BF2E0 | 59 | 5BF4E0 | `std::_String_const_iterator<char>::operator+=` |  |
| 5BF340 | 53 | 5BF540 | `std::_String_const_iterator<wchar_t>::_String_const_iterator<wchar_t>` |  |
| 5BF3A0 | 58 | 5BF5A0 | `std::vector<wchar_t>::erase` |  |
| 5BF400 | 1FA | 5BF600 | `std::vector<wchar_t>::_Insert_n` |  |
| 5BF600 | 7B | 5BF800 | `std::vector<wchar_t>::_Xlen` |  |
| 5BF680 | 8A | 5BF880 | `std::_Tree<std::_Tmap_traits<std::string, std::string>>::_Lbound` |  |
| 5BF710 | 35 | 5BF910 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Buynode` |  |
| 5BF750 | 9A | 5BF950 | `std::list<std::_Tree<std::_Tmap_traits<std::string, std::string>>::iterator>::_Incsize` |  |
| 5BF7F0 | 53 | 5BF9F0 | `std::vector<unsigned char>::erase` |  |
| 5BF850 | 7B | 5BFA50 | `std::vector<unsigned char>::_Xlen` |  |
| 5BF8D0 | 86 | 5BFAD0 | `std::_Tree<std::_Tmap_traits<std::string, std::vector<std::string>>>::_Buynode` |  |
| 5BF970 | D5 | 5BFB70 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::insert` |  |
| 5BFA50 | C7 | 5BFC50 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::erase` |  |
| 5BFB20 | 1E6 | 5BFD20 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Insert` |  |
| 5BFD10 | D5 | 5BFF10 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::insert` |  |
| 5BFDF0 | C7 | 5BFFF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::erase` |  |
| 5BFEC0 | 1E8 | 5C00C0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Insert` |  |
| 5C00B0 | 77 | 5C02B0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::const_iterator::_Dec` |  |
| 5C0130 | 77 | 5C0330 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::const_iterator::_Dec` |  |
| 5C01B0 | B7 | 5C03B0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::erase` |  |
| 5C0270 | 39 | 5C0470 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Lbound` |  |
| 5C02B0 | 45 | 5C04B0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Lrotate` |  |
| 5C0300 | 49 | 5C0500 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Rrotate` |  |
| 5C0350 | 7B | 5C0590 | `std::list<Sexy::AdInstance>::_Buynode` |  |
| 5C03F0 | 9A | 5C0630 | `std::list<Sexy::AdInstance>::_Incsize` |  |
| 5C0490 | 30F | 5C06D0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::erase` |  |
| 5C07A0 | 62 | 5C09E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Lbound` |  |
| 5C0810 | B7 | 5C0A50 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::erase` |  |
| 5C08D0 | C7 | 5C0B10 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::erase` |  |
| 5C09A0 | 4C | 5C0BE0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Lrotate` |  |
| 5C09F0 | 50 | 5C0C30 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Rrotate` |  |
| 5C0A40 | 61 | 5C0C80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::const_iterator::_Inc` |  |
| 5C0AB0 | C7 | 5C0CF0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::erase` |  |
| 5C0B80 | F1 | 5C0DC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::insert` |  |
| 5C0C80 | C7 | 5C0EC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::erase` |  |
| 5C0D50 | 1E8 | 5C0F90 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Insert` |  |
| 5C0F40 | 62 | 5C1180 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Lbound` |  |
| 5C0FB0 | 73 | 5C11F0 | `std::list<Sexy::ResourceManager::BaseRes*>::list<Sexy::ResourceManager::BaseRes*>` |  |
| 5C1040 | 9A | 5C1280 | `std::list<Sexy::ResourceManager::BaseRes*>::_Incsize` |  |
| 5C10E0 | C7 | 5C1320 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::DataElement*>>::erase` |  |
| 5C11B0 | 207 | 5C13F0 | `std::vector<double>::_Insert_n` |  |
| 5C13C0 | C7 | 5C1600 | `std::_Tree<std::_Tmap_traits<void*, void*, std::less<void*>>>::erase` |  |
| 5C1490 | 10B | 5C16D0 | `std::wstring::append` |  |
| 5C15A0 | 30F | 5C17E0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::erase` |  |
| 5C18B0 | 4C | 5C1AF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Lrotate` |  |
| 5C1900 | 1C | 5C1B40 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Max` |  |
| 5C1920 | 50 | 5C1B60 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Rrotate` |  |
| 5C1970 | 37 | 5C1BB0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Buynode` |  |
| 5C19B0 | A3 | 5C1BF0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Buynode` |  |
| 5C1A70 | 30F | 5C1CB0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::erase` |  |
| 5C1D80 | 77 | 5C2070 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Buynode` |  |
| 5C1E10 | 2C6 | 5C2100 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::erase` |  |
| 5C20E0 | 37 | 5C23D0 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Buynode` |  |
| 5C2120 | 56 | 5C2410 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Erase` |  |
| 5C2180 | 62 | 5C2470 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Ubound` |  |
| 5C21F0 | 37 | 5C24E0 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::_Buynode` |  |
| 5C2230 | 35 | 5C2520 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::clear` |  |
| 5C2270 | 3D | 5C2560 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Buynode` |  |
| 5C22B0 | 6D | 5C25A0 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::const_iterator::_Inc` |  |
| 5C2320 | 317 | 5C2610 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::erase` |  |
| 5C2640 | 37 | 5C2930 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Buynode` |  |
| 5C2680 | 30F | 5C2970 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::erase` |  |
| 5C2990 | 37 | 5C2C80 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::ResourceManager::BaseRes*>>::_Buynode` |  |
| 5C29D0 | 327 | 5C2CC0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::erase` |  |
| 5C2D00 | 4C | 5C2FF0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Lrotate` |  |
| 5C2D50 | 50 | 5C1FE0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Rrotate` |  |
| 5C2DA0 | 37 | 5C2030 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Buynode` |  |
| 5C2DE0 | 86 | 5C3040 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Buynode` |  |
| 5C2E80 | 6D | 5C3120 | `std::pair<const std::string, std::vector<std::string>>::pair<const std::string, std::vector<std::string>>` |  |
| 5C2EF0 | 56 | 5C3190 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Erase` |  |
| 5C2F50 | 56 | 5C31F0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Erase` |  |
| 5C2FB0 | 61 | 5C3250 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::const_iterator::_Inc` |  |
| 5C3020 | 61 | 5C32C0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::const_iterator::_Inc` |  |
| 5C3090 | 3B | 5C3330 | `std::_Tree<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Erase` |  |
| 5C30D0 | 5E | 5C3370 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Erase` |  |
| 5C3130 | 1C | 5C33D0 | `std::_Tree<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Max` |  |
| 5C3150 | 98 | 5C33F0 | `std::_Tree<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Erase` |  |
| 5C31F0 | 1C | 5C1FC0 | `std::_Tree<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Max` |  |
| 5C3210 | 35 | 5A01C0 | `std::_Tree<std::_Tmap_traits<char, int>>::_Erase` |  |
| 5C3250 | 4E | 5C3490 | `std::_Tree_nod<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::pair<std::string, int>>>::_Node::_Node` |  |
| 5C32A0 | 6D | 5C34E0 | `std::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>::pair<const std::string, std::list<Sexy::ResourceManager::BaseRes*>>` |  |
| 5C3310 | 61 | 5C3550 | `std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::const_iterator::_Inc` |  |
| 5C3380 | 29 | 5C35C0 | `std::operator==<wchar_t,std::char_traits<wchar_t>,std::allocator<wchar_t>>` |  |
| 5C33B0 | 3F | 5C35F0 | `std::find<std::list<std::string>::_Iterator<1>, std::string>` |  |
| 5C33F0 | A06 | 5C3630 | `GetPathFrom_<std::string, CharToCharFunc>` |  |
| 5C3E00 | AB | 5C4040 | `GetFileName_<std::string, CharToCharFunc>` |  |
| 5C3EB0 | 92 | 5C40F0 | `GetFileDir_<std::string, CharToCharFunc>` |  |
| 5C3F50 | 9E | 5C4190 | `std::operator+<char,std::char_traits<char>,std::allocator<char>>` |  |
| 5C3FF0 | B6 | 5C4230 | `std::operator+<wchar_t,std::char_traits<wchar_t>,std::allocator<wchar_t>>` |  |
| 5C40B0 | 1D | 5C42F0 | `std::vector<wchar_t>::_Umove<wchar_t*>` |  |
| 5C40D0 | 48 | 5C4310 | `std::_Allocate<unsigned char>` |  |
| 5C4120 | 4B | 5D9CF0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, PakRecord>>::_Node>` |  |
| 5C4170 | 22 | 5C4360 | `std::vector<double>::_Umove<double*>` |  |
| 5C41A0 | 51 | 5C4390 | `std::_Allocate<std::_Tree_nod<std::_Tset_traits<Sexy::PerfInfo>>::_Node>` |  |
| 5C4200 | 51 | 5C43F0 | `std::_Construct<Sexy::AdInstance, Sexy::AdInstance>` |  |
| 5C4260 | 4B | 5C4450 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, Sexy::Buffer>>::_Node>` |  |
| 5C42B0 | 4B | 5C44A0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::pair<unsigned long, unsigned long>, std::string>>::_Node>` |  |
| 5C4300 | 50 | 5C4550 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<void*, SEXY_ALLOC_INFO, std::less<void*>>>::_Node>` |  |
| 5C4350 | 57 | 5C44F0 | `std::_Allocate<std::_Tree_nod<std::_Tmap_traits<std::string, std::list<Sexy::ResourceManager::BaseRes*>, Sexy::StringLessNoCase>>::_Node>` |  |
| 5C43B0 | B5 | 5C45A0 | `Sexy::AdInstance::AdInstance` |  |
| 5C4470 | 40 | 5C4660 | `std::string::operator=` |  |
| 5C44B0 | 73 | 5C46E0 | `std::list<std::string>::list<std::string>` |  |
| 5C4540 | 6D | 5C4810 | `std::wstring::compare` |  |
| 5C45B0 | 5F | 5C48E0 | `std::_Transform<char*, std::_String_iterator<char>, int (__cdecl*)(int)>` |  |
| 5C4610 | 4D | 5C4940 | `std::_Find<std::list<std::string>::_Iterator<0>, std::string>` |  |
| 5C4660 | 7A | 5C4990 | `std::_Copy_opt<std::reverse_iterator<const wchar_t*>, std::_Vector_iterator<wchar_t>>` |  |
| 5C46E0 | 39 | 5C4A10 | `std::_Distance2<std::_Tree<std::_Tset_traits<std::string, Sexy::StringLessNoCase>>::iterator, unsigned int>` |  |
| 5C4720 | A1 | 5C4A50 | `std::list<Sexy::ResourceManager::BaseRes*>::_Insert<std::list<Sexy::ResourceManager::BaseRes*>::_Const_iterator<1>>` |  |
| 5C4840 | 34 | 5C46A0 | `std::_String_iterator<wchar_t>::operator+` |  |
| 5C4880 | 5E | 5C4880 | `std::_String_const_iterator<wchar_t>::operator+=` |  |
| 5C48E0 | A1 | 5C4BD0 | `std::list<std::string>::_Insert<std::list<std::string>::_Const_iterator<1>>` |  |
| 5C4A00 | B2 | 5C4CF0 | `std::string::_Replace<char*>` |  |
| 5C4AC0 | C3 | 5C4DB0 | `std::string::_Replace<std::_String_iterator<char>>` |  |
| 5C4B90 | A1 | 5C4E80 | `std::list<Sexy::AdInstance>::_Insert<std::list<Sexy::AdInstance>::_Const_iterator<1>>` |  |
| 5C4CB0 | 89 | 5C4FA0 | `std::string::replace` |  |
| 5C4D40 | 87 | 5C5030 | `std::string::_Construct<char*>` |  |
| 5C4E10 | 109 | 5C5100 | `std::string::_Construct<std::_String_iterator<char>>` |  |
| 5C4F60 | 41 | 5C5250 | `std::string::reserve` |  |
| 5C4FB0 | 3A | 5C52A0 | `std::_String_const_iterator<char>::operator++` |  |
| 5C4FF0 | 2E | 5C52E0 | `std::_String_const_iterator<char>::operator==` |  |
| 5C5020 | 7 | 5C5310 | `Sexy::SoundManager::~SoundManager` |  |
| 5C5030 | 1F | 5C5320 | `` Sexy::SoundManager::`scalar deleting destructor' `` |  |
| 5C5050 | 7 | 5C5340 | `Sexy::SoundInstance::~SoundInstance` |  |
| 5C5060 | 1F | 5C5350 | `` Sexy::SoundInstance::`scalar deleting destructor' `` |  |
| 5C5080 | 9A | 5C5370 | `GetPakPtr` |  |
| 5C5120 | 60 | 5C5410 | `p_fopen` |  |
| 5C5180 | 3C | 5C5470 | `p_fclose` |  |
| 5C51C0 | 28 | 5C54B0 | `p_fseek` |  |
| 5C51F0 | 2D | 5C54E0 | `p_ftell` |  |
| 5C5220 | 3C | 5C5510 | `p_fread` |  |
| 5C5260 | 26 | 5C5550 | `p_feof` |  |
| 5C5290 | 2BE | 5C5580 | `Sexy::DSoundManager::DSoundManager` |  |
| 5C5550 | 1E | 5C5840 | `` Sexy::DSoundManager::`scalar deleting destructor' `` |  |
| 5C5570 | C0 | 5C5860 | `Sexy::DSoundManager::~DSoundManager` |  |
| 5C5630 | 75 | 5C5920 | `Sexy::DSoundManager::FindFreeChannel` |  |
| 5C56B0 | C | 5C59A0 | `Sexy::DSoundManager::Initialized` |  |
| 5C56C0 | 35 | 5C59B0 | `Sexy::DSoundManager::VolumeToDB` |  |
| 5C5700 | 3B | 5C59F0 | `Sexy::DSoundManager::SetVolume` |  |
| 5C5740 | 44C | 5C5A30 | `Sexy::DSoundManager::LoadWAVSound` |  |
| 5C5B90 | 21D | 5C5E80 | `Sexy::DSoundManager::LoadFModSound` |  |
| 5C5DB0 | 21 | 5C60A0 | `p_fseek64_wrap` |  |
| 5C5DE0 | 3C | 5C60D0 | `ov_pak_open` |  |
| 5C5E20 | 1BA | 5C6110 | `Sexy::DSoundManager::LoadOGGSound` |  |
| 5C5FE0 | 440 | 5C62D0 | `Sexy::DSoundManager::LoadAUSound` |  |
| 5C6420 | 475 | 5C6710 | `Sexy::DSoundManager::LoadSound` |  |
| 5C68A0 | 8B | 5C6B90 | `Sexy::DSoundManager::LoadSound` |  |
| 5C6930 | 41 | 5C6C20 | `Sexy::DSoundManager::ReleaseSound` |  |
| 5C6980 | 1B | 5C6C70 | `Sexy::DSoundManager::GetFreeSoundId` |  |
| 5C69A0 | 34 | 5C6C90 | `Sexy::DSoundManager::GetNumSounds` |  |
| 5C69E0 | 20 | 5C6CD0 | `Sexy::DSoundManager::SetBaseVolume` |  |
| 5C6A00 | 20 | 5C6CF0 | `Sexy::DSoundManager::SetBasePan` |  |
| 5C6A20 | 4E | 5C6D10 | `Sexy::DSoundManager::GetTheFileTime` |  |
| 5C6A70 | 360 | 5C6D60 | `Sexy::DSoundManager::WriteWAV` |  |
| 5C6DD0 | 2E8 | 5C70C0 | `Sexy::DSoundManager::WriteToSexyCache` |  |
| 5C70C0 | 29F | 5C73B0 | `Sexy::DSoundManager::ReadFromSexyCache` |  |
| 5C7360 | 15D | 5C7650 | `Sexy::DSoundManager::GetSoundInstance` |  |
| 5C74C0 | 2F | 5C77B0 | `Sexy::DSoundManager::ReleaseSounds` |  |
| 5C74F0 | 2F | 5C77E0 | `Sexy::DSoundManager::ReleaseChannels` |  |
| 5C7520 | 40 | 5C7810 | `Sexy::DSoundManager::ReleaseFreeChannels` |  |
| 5C7560 | 32 | 5C7850 | `Sexy::DSoundManager::StopAllSounds` |  |
| 5C75A0 | 115 | 5C7890 | `Sexy::DSoundManager::GetMasterVolume` |  |
| 5C76C0 | 131 | 5C79B0 | `Sexy::DSoundManager::SetMasterVolume` |  |
| 5C7800 | 21 | 5C7AF0 | `Sexy::DSoundManager::SetCooperativeWindow` |  |
| 5C7830 | 140 | 5C7B20 | `Sexy::DSoundInstance::DSoundInstance` |  |
| 5C7970 | 1E | 5C7C60 | `` Sexy::DSoundInstance::`scalar deleting destructor' `` |  |
| 5C7990 | 5C | 5C7C80 | `Sexy::DSoundInstance::~DSoundInstance` |  |
| 5C79F0 | 83 | 5C7CE0 | `Sexy::DSoundInstance::RehupVolume` |  |
| 5C7A80 | 1B | 5C7D70 | `Sexy::DSoundInstance::RehupPan` |  |
| 5C7AA0 | 10 | 5C7D90 | `Sexy::DSoundInstance::Release` |  |
| 5C7AB0 | 11 | 5C7DA0 | `Sexy::DSoundInstance::SetVolume` |  |
| 5C7AD0 | 11 | 5C7DC0 | `Sexy::DSoundInstance::SetPan` |  |
| 5C7AF0 | 11 | 5C7DE0 | `Sexy::DSoundInstance::SetBaseVolume` |  |
| 5C7B10 | 11 | 5C7E00 | `Sexy::DSoundInstance::SetBasePan` |  |
| 5C7B30 | 59 | 5C7E20 | `Sexy::DSoundInstance::Play` |  |
| 5C7B90 | 25 | 5C7E80 | `Sexy::DSoundInstance::Stop` |  |
| 5C7BC0 | 8D | 5C7EB0 | `Sexy::DSoundInstance::AdjustPitch` |  |
| 5C7C50 | 2C | 5C7F40 | `Sexy::DSoundInstance::IsPlaying` |  |
| 5C7C80 | 2E | 5C7F70 | `Sexy::DSoundInstance::IsReleased` |  |
| 5C7CB0 | 4 | 5C7FA0 | `Sexy::DSoundInstance::GetVolume` |  |
| 5C7CC0 | 68 | 5C7FB0 | `CheckBassFunction` |  |
| 5C7D30 | 59A | 5C8020 | `Sexy::BASS_INSTANCE::BASS_INSTANCE` |  |
| 5C82D0 | 1E | 5C85C0 | `` Sexy::BASS_INSTANCE::`scalar deleting destructor' `` |  |
| 5C82F0 | 15 | 5C85E0 | `Sexy::BASS_INSTANCE::~BASS_INSTANCE` |  |
| 5C8310 | 18 | 5C8600 | `Sexy::BASS_INSTANCE::BASS_MusicSetAmplify` |  |
| 5C8330 | E | 5C8620 | `Sexy::BASS_INSTANCE::BASS_MusicPlay` |  |
| 5C8340 | 37 | 5C8630 | `Sexy::BASS_INSTANCE::BASS_MusicPlayEx` |  |
| 5C8380 | E | 5C8670 | `Sexy::BASS_INSTANCE::BASS_ChannelResume` |  |
| 5C8390 | 1D | 5C8680 | `Sexy::BASS_INSTANCE::BASS_StreamPlay` |  |
| 5C83B0 | 59 | 5C86A0 | `Sexy::LoadBassDLL` |  |
| 5C8410 | 35 | 5C8700 | `Sexy::FreeBassDLL` |  |
| 5C8450 | 1C | 5C8740 | `Sexy::BassMusicInfo::BassMusicInfo` |  |
| 5C8470 | 1F8 | 5C8760 | `Sexy::BassMusicInterface::BassMusicInterface` |  |
| 5C8670 | 1E | 5C8960 | `` Sexy::BassMusicInterface::`scalar deleting destructor' `` |  |
| 5C8690 | 5 | 5C8980 | `std::map<int, Sexy::BassMusicInfo>::~map<int, Sexy::BassMusicInfo>` |  |
| 5C86A0 | 75 | 5C8990 | `Sexy::BassMusicInterface::~BassMusicInterface` |  |
| 5C8720 | 30E | 5C8A10 | `Sexy::BassMusicInterface::LoadMusic` |  |
| 5C8A30 | 12E | 5C8D20 | `Sexy::BassMusicInterface::PlayMusic` |  |
| 5C8B60 | 6D | 5C8E50 | `Sexy::BassMusicInterface::StopMusic` |  |
| 5C8BD0 | 7D | 5C8EC0 | `Sexy::BassMusicInterface::StopAllMusic` |  |
| 5C8C50 | A2 | 5C8F40 | `Sexy::BassMusicInterface::UnloadMusic` |  |
| 5C8D00 | EE | 5C8FF0 | `Sexy::BassMusicInterface::UnloadAllMusic` |  |
| 5C8DF0 | 68 | 5C90E0 | `Sexy::BassMusicInterface::PauseMusic` |  |
| 5C8E60 | 92 | 5C9150 | `Sexy::BassMusicInterface::PauseAllMusic` |  |
| 5C8F00 | 8E | 5C91F0 | `Sexy::BassMusicInterface::ResumeAllMusic` |  |
| 5C8F90 | 64 | 5C9280 | `Sexy::BassMusicInterface::ResumeMusic` |  |
| 5C9000 | 13F | 5C92F0 | `Sexy::BassMusicInterface::FadeIn` |  |
| 5C9140 | 6D | 5C9430 | `Sexy::BassMusicInterface::FadeOut` |  |
| 5C91B0 | 75 | 5C9520 | `Sexy::BassMusicInterface::SetVolume` |  |
| 5C9230 | 82 | 5C95A0 | `Sexy::BassMusicInterface::SetSongVolume` |  |
| 5C92C0 | 94 | 5C9630 | `Sexy::BassMusicInterface::SetSongMaxVolume` |  |
| 5C9360 | 7D | 5C96D0 | `Sexy::BassMusicInterface::IsPlaying` |  |
| 5C93E0 | 8F | 5C9750 | `Sexy::BassMusicInterface::SetMusicAmplify` |  |
| 5C9470 | 115 | 5C97E0 | `Sexy::BassMusicInterface::Update` |  |
| 5C9590 | 74 | 5C9900 | `Sexy::BassMusicInterface::GetMusicOrder` |  |
| 5C9610 | 68 | 5C9980 | `CheckFModFunction` |  |
| 5C9680 | 36C | 5C99F0 | `Sexy::FMOD_INSTANCE::FMOD_INSTANCE` |  |
| 5C99F0 | 1E | 5C9D60 | `` Sexy::FMOD_INSTANCE::`scalar deleting destructor' `` |  |
| 5C9A10 | 15 | 5C9D80 | `Sexy::FMOD_INSTANCE::~FMOD_INSTANCE` |  |
| 5C9A30 | 59 | 5C9DA0 | `Sexy::LoadFModDLL` |  |
| 5C9A90 | 35 | 5C9E00 | `Sexy::FreeFModDLL` |  |
| 5C9AD0 | 1F | 5C9E40 | `Sexy::FModMusicInfo::FModMusicInfo` |  |
| 5C9AF0 | 91 | 5C9E60 | `Sexy::FModMusicInterface::FModMusicInterface` |  |
| 5C9B90 | 1E | 5C9F00 | `` Sexy::FModMusicInterface::`scalar deleting destructor' `` |  |
| 5C9BB0 | 5 | 5C9F20 | `std::map<int, Sexy::FModMusicInfo>::~map<int, Sexy::FModMusicInfo>` |  |
| 5C9BC0 | 60 | 5C9F30 | `Sexy::FModMusicInterface::~FModMusicInterface` |  |
| 5C9C20 | 512 | 5C9F90 | `Sexy::FModMusicInterface::LoadFMODSample` |  |
| 5CA140 | 11F | 5CA4B0 | `Sexy::FModMusicInterface::LoadSample` |  |
| 5CA260 | 3F9 | 5CA5D0 | `Sexy::FModMusicInterface::LoadSample` |  |
| 5CA660 | 79 | 5CA9D0 | `Sexy::FModMusicInterface::LoadMusic` |  |
| 5CA6E0 | 13A | 5CAA50 | `Sexy::FModMusicInterface::PlayMusic` |  |
| 5CA820 | 7E | 5CAB90 | `Sexy::FModMusicInterface::PauseMusic` |  |
| 5CA8A0 | 7E | 5CAC10 | `Sexy::FModMusicInterface::ResumeMusic` |  |
| 5CA920 | 7C | 5CAC90 | `Sexy::FModMusicInterface::StopMusic` |  |
| 5CA9A0 | 92 | 5CAD10 | `Sexy::FModMusicInterface::StopAllMusic` |  |
| 5CAA40 | 15B | 5CADB0 | `Sexy::FModMusicInterface::FadeIn` |  |
| 5CABA0 | 61 | 5CAF10 | `Sexy::FModMusicInterface::FadeOut` |  |
| 5CAC10 | 77 | 5C94A0 | `Sexy::BassMusicInterface::FadeOutAll` |  |
| 5CAC90 | C5 | 5CAF80 | `Sexy::FModMusicInterface::SetVolume` |  |
| 5CAD60 | BB | 5CB050 | `Sexy::FModMusicInterface::SetSongVolume` |  |
| 5CAE20 | 73 | 5CB110 | `Sexy::FModMusicInterface::IsPlaying` |  |
| 5CAEA0 | 166 | 5CB190 | `Sexy::FModMusicInterface::Update` |  |
| 5CB010 | 7 | 5CB300 | `Sexy::MusicInterface::MusicInterface` |  |
| 5CB020 | 1E | 5CB310 | `` Sexy::MusicInterface::`scalar deleting destructor' `` |  |
| 5CB040 | 7 | 5CB330 | `Sexy::MusicInterface::~MusicInterface` |  |
| 5CB050 | 5 | 5524B0 | `Sexy::SexyAppBase::CheckSignature` |  |
| 5CB060 | 3 | 5CB340 | `Sexy::MusicInterface::FadeIn` |  |
| 5CB070 | 3 | 539E30 | `Sexy::Widget::MouseDown` |  |
| 5CB080 | 5 | 553970 | `Sexy::SexyAppBase::ChangeDirHook` |  |
| 5CB090 | 2BF | 5CB360 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::erase` |  |
| 5CB350 | DE | 5CB620 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::insert` |  |
| 5CB430 | 6A | 5CB700 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::find` |  |
| 5CB4A0 | 35 | 5CB770 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Erase` |  |
| 5CB4E0 | 38 | 5CB7B0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Tidy` |  |
| 5CB520 | 1E8 | 5CB7F0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Insert` |  |
| 5CB710 | 38 | 5CB9E0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Tidy` |  |
| 5CB750 | C7 | 5CBA20 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::erase` |  |
| 5CB820 | C7 | 5CBAF0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::erase` |  |
| 5CB8F0 | 4C | 5CBBC0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Lrotate` |  |
| 5CB940 | 50 | 5CBC10 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Rrotate` |  |
| 5CB990 | 3F | 5C0550 | `std::_Tree<std::_Tset_traits<Sexy::PerfInfo>>::_Buynode` |  |
| 5CB9D0 | 61 | 5CBC60 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::const_iterator::_Inc` |  |
| 5CBA40 | 37 | 5CBCD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::BassMusicInfo>>::_Buynode` |  |
| 5CBA80 | 2BF | 5CBD10 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::erase` |  |
| 5CBD40 | 77 | 5CBFD0 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::const_iterator::_Dec` |  |
| 5CBDC0 | 1C | 5CC050 | `std::_Tree<std::_Tmap_traits<int, Sexy::FModMusicInfo>>::_Max` |  |
| 5CBDE0 | 123 | 5D0D40 | `_crc32` |  |
| 5CBF10 | 7C | 5D0E70 | `_uncompress` |  |
| 5CBF90 | 271 | 5D0EF0 | `Sexy::SexyApp::SexyApp` |  |
| 5CC210 | 1E | 5D1170 | `` Sexy::SexyApp::`scalar deleting destructor' `` |  |
| 5CC230 | 205 | 5D1190 | `Sexy::SexyApp::~SexyApp` |  |
| 5CC440 | 3EC | 5D13A0 | `Sexy::SexyApp::Validate` |  |
| 5CC830 | 3B | 5D1790 | `Sexy::SexyApp::WriteRegistrationInfo` |  |
| 5CC870 | 5B4 | 5D17D0 | `Sexy::SexyApp::ReadRegistrationInfo` |  |
| 5CCE30 | BA9 | 5D1D90 | `Sexy::SexyApp::ReadFromRegistry` |  |
| 5CD9E0 | 127 | 5D2940 | `Sexy::SexyApp::WriteToRegistry` |  |
| 5CDB10 | 548 | 5D2A70 | `Sexy::SexyApp::OpenHTMLTemplate` |  |
| 5CE060 | D96 | 5D2FC0 | `Sexy::SexyApp::OpenRegisterPage` |  |
| 5CEE00 | 63 | 5D3D60 | `Sexy::SexyApp::ShouldCheckForUpdate` |  |
| 5CEE70 | 22 | 5D3DD0 | `Sexy::SexyApp::UpdateCheckQueried` |  |
| 5CEEA0 | 21 | 5D3E00 | `Sexy::SexyApp::URLOpenSucceeded` |  |
| 5CEED0 | 99 | 5D3E30 | `Sexy::SexyApp::OpenRegisterPage` |  |
| 5CEF70 | 3AD | 5D3ED0 | `Sexy::SexyApp::CheckSignature` |  |
| 5CF320 | 4E | 5D4280 | `Sexy::SexyApp::PreTerminate` |  |
| 5CF370 | 9C | 5D42D0 | `Sexy::SexyApp::OpenUpdateURL` |  |
| 5CF410 | 401 | 5D4370 | `Sexy::SexyApp::HandleCmdLineParam` |  |
| 5CF820 | 489 | 5D4780 | `Sexy::SexyApp::GetGameSEHInfo` |  |
| 5CFCB0 | 3BB | 5D4C10 | `Sexy::SexyApp::GetSEHWebParams` |  |
| 5D0070 | 32 | 5D4FD0 | `Sexy::SexyApp::PreDisplayHook` |  |
| 5D00B0 | 4CF | 5D5010 | `Sexy::SexyApp::InitPropertiesHook` |  |
| 5D0580 | 4BD | 5D54E0 | `Sexy::SexyApp::Init` |  |
| 5D0A40 | 14 | 5D59A0 | `Sexy::SexyApp::UpdateFrames` |  |
| 5D0A60 | CD | 5D59C0 | `Sexy::SexyApp::OverrideWindowProc` |  |
| 5D0B30 | 2A | 5D5A90 | `std::wstring::wstring` |  |
| 5D0B60 | 9C | 5D5AC0 | `PopDRMComm::PopDRMComm` |  |
| 5D0C00 | 57 | 5D5B60 | `PopDRMComm::~PopDRMComm` |  |
| 5D0C60 | 48 | 5D5BC0 | `PopDRMComm::Start` |  |
| 5D0CB0 | 6C | 5D5C10 | `PopDRMComm::CreateSharedMemory` |  |
| 5D0D20 | 26 | 5D5C80 | `PopDRMComm::EnableLocking` |  |
| 5D0D50 | 2E | 5D5CB0 | `PopDRMComm::QueryData` |  |
| 5D0D80 | 77 | 5D5CE0 | `PopDRMComm::BuyGame` |  |
| 5D0E00 | 51 | 5D5D60 | `PopDRMComm::DoIPC` |  |
| 5D0E60 | FC | 5D5DC0 | `PopDRMComm::EventThreadProc` |  |
| 5D0F60 | 5A | 5D5EC0 | `PopDRMComm::EventWndProc` |  |
| 5D0FC0 | 15F | 5D5F20 | `GetUTF8Char` |  |
| 5D1140 | 1B | 5D60A0 | `Sexy::Buffer::Buffer` |  |
| 5D1160 | 30 | 5D60C0 | `Sexy::Buffer::~Buffer` |  |
| 5D1190 | E9 | 5D60F0 | `Sexy::Buffer::UTF8ToWideString` |  |
| 5D1280 | 8 | 5D61E0 | `Sexy::Buffer::SeekFront` |  |
| 5D1290 | 43 | 5D61F0 | `Sexy::Buffer::Clear` |  |
| 5D12E0 | 9A | 5D6240 | `Sexy::Buffer::WriteByte` |  |
| 5D1380 | F7 | 5D62E0 | `Sexy::Buffer::WriteNumBits` |  |
| 5D1480 | 12 | 5D63E0 | `Sexy::Buffer::WriteBoolean` |  |
| 5D14A0 | 16 | 5D6400 | `Sexy::Buffer::WriteShort` |  |
| 5D14C0 | 2E | 5D6420 | `Sexy::Buffer::WriteLong` |  |
| 5D14F0 | 49 | 5D6450 | `Sexy::Buffer::WriteString` |  |
| 5D1540 | 8E | 5D64A0 | `Sexy::Buffer::WriteLine` |  |
| 5D15D0 | 27 | 5D6530 | `Sexy::Buffer::WriteBytes` |  |
| 5D1600 | 9A | 5D6560 | `Sexy::Buffer::SetData` |  |
| 5D16A0 | D9 | 5D6600 | `Sexy::Buffer::ReadByte` |  |
| 5D1780 | D1 | 5D66E0 | `Sexy::Buffer::ReadNumBits` |  |
| 5D1860 | C | 5D67C0 | `Sexy::Buffer::ReadBoolean` |  |
| 5D1870 | 21 | 5D67D0 | `Sexy::Buffer::ReadShort` |  |
| 5D18A0 | 34 | 5D6800 | `Sexy::Buffer::ReadLong` |  |
| 5D18E0 | 90 | 5D6840 | `Sexy::Buffer::ReadString` |  |
| 5D1970 | 8E | 5D68D0 | `Sexy::Buffer::ReadLine` |  |
| 5D1A00 | 25 | 5D6960 | `Sexy::Buffer::ReadBytes` |  |
| 5D1A30 | 28 | 5D6990 | `Sexy::Buffer::GetDataPtr` |  |
| 5D1A60 | 10 | 5D69C0 | `Sexy::Buffer::GetDataLen` |  |
| 5D1A70 | E | 5D69D0 | `Sexy::Buffer::AtEnd` |  |
| 5D1A80 | 53 | 5D69E0 | `std::vector<unsigned char>::push_back` |  |
| 5D1AE0 | 7F | 5D6A40 | `std::vector<unsigned char>::insert` |  |
| 5D1B60 | 25 | 5D6AC0 | `std::vector<unsigned char>::_Ufill` |  |
| 5D1B90 | 1E4 | 5D6AF0 | `std::vector<unsigned char>::_Insert_n` |  |
| 5D1D80 | 241 | 5D6CE0 | `std::vector<unsigned char>::_Insert<unsigned char*>` |  |
| 5D1FD0 | 128 | 5D6F30 | `lClip` |  |
| 5D2100 | 12F | 5D7060 | `bClip` |  |
| 5D2230 | FE | 5D7190 | `leClip` |  |
| 5D2330 | FE | 5D7290 | `reClip` |  |
| 5D2430 | 100 | 5D7390 | `teClip` |  |
| 5D2530 | 100 | 5D7490 | `beClip` |  |
| 5D2630 | AC | 5D7590 | `clipShape` |  |
| 5D26E0 | 3A5 | 5D7640 | `Sexy::SWHelper::SWDrawShape` |  |
| 5D2A90 | 67 | 5D79F0 | `Sexy::SWTri_AddDrawTriFunc` |  |
| 5D2B00 | 87 | 5D7A60 | `Sexy::SWHelper::SWDrawTriangle` |  |
| 5D2B90 | 9A | 5CC070 | `GetPakPtr` |  |
| 5D2C30 | 60 | 5CC110 | `p_fopen` |  |
| 5D2C90 | 32 | 5CC170 | `p_fclose` |  |
| 5D2CD0 | 29 | 5CC1B0 | `p_fseek` |  |
| 5D2D00 | 26 | 5CC1E0 | `p_ftell` |  |
| 5D2D30 | 33 | 5CC210 | `p_fread` |  |
| 5D2D70 | 12 | 5CC250 | `ImageLib::Image::Image` |  |
| 5D2D90 | 1E | 5CC270 | `` ImageLib::Image::`scalar deleting destructor' `` |  |
| 5D2DB0 | 11 | 5CC290 | `ImageLib::Image::~Image` |  |
| 5D2DD0 | 4 | 5CC2B0 | `ImageLib::Image::GetHeight` |  |
| 5D2DE0 | 36 | 5CC2D0 | `png_pak_read_data` |  |
| 5D2E20 | 199 | 5CC310 | `GetPNGImage` |  |
| 5D2FC0 | 159 | 5CC4B0 | `GetTGAImage` |  |
| 5D3120 | 38 | 5CC610 | `ReadBlobBlock` |  |
| 5D3160 | 864 | 5CC650 | `GetGIFImage` |  |
| 5D39D0 | 1F | 5CCEC0 | `my_error_exit` |  |
| 5D39F0 | 209 | 5CCEE0 | `SetJpegTable` |  |
| 5D3C00 | 2933 | 5CD0F0 | `ImageLib::WriteJPEGImage` |  |
| 5D6540 | 1B1 | 5CFA30 | `ImageLib::WritePNGImage` |  |
| 5D6700 | C | 5CFBF0 | `init_source` |  |
| 5D6710 | 81 | 5CFC00 | `fill_input_buffer` |  |
| 5D67A0 | 31 | 5CFC90 | `skip_input_data` |  |
| 5D67E0 | 69 | 5CFCD0 | `jpeg_pak_src` |  |
| 5D6850 | 26A | 5CFD40 | `GetJPEGImage` |  |
| 5D6AC0 | C3 | 5CFFB0 | `ImageLib::InitJPEG2000` |  |
| 5D6B90 | 22 | 5D0080 | `ImageLib::CloseJPEG2000` |  |
| 5D6BC0 | 10 | 5D00B0 | `ImageLib::SetJ2KCodecKey` |  |
| 5D6BD0 | 14 | 5D00C0 | `Pak_seek` |  |
| 5D6BF0 | 23 | 5D00E0 | `Pak_read` |  |
| 5D6C20 | 3B6 | 5D0110 | `GetJPEG2000Image` |  |
| 5D6FE0 | 862 | 5D04D0 | `ImageLib::GetImage` |  |
| 5D7850 | 5 | 5D7AF0 | `PakInterfaceBase::FOpen` |  |
| 5D7860 | 7 | 5D7B00 | `PakInterfaceBase::FGetS` |  |
| 5D7870 | 9A | 5D7B10 | `GetPakPtr` |  |
| 5D7910 | A7 | 5D7BB0 | `StringToUpper` |  |
| 5D79C0 | A7 | 5D7C60 | `PakInterface::PakInterface` |  |
| 5D7A70 | 79 | 5D7D10 | `PakInterface::~PakInterface` |  |
| 5D7AF0 | 6B2 | 5D7D90 | `PakInterface::AddPakFile` |  |
| 5D81B0 | 22 | 5D8450 | `PakRecord::~PakRecord` |  |
| 5D81E0 | 43 | 5D8480 | `std::pair<const std::string, PakRecord>::~pair<const std::string, PakRecord>` |  |
| 5D8230 | EE | 5D84D0 | `FixFileName` |  |
| 5D8320 | 1B9 | 5D85C0 | `PakInterface::FOpen` |  |
| 5D84E0 | 25 | 5D8780 | `PakInterface::FClose` |  |
| 5D8510 | 7F | 5D87B0 | `PakInterface::FSeek` |  |
| 5D8590 | 1E | 5D8830 | `PakInterface::FTell` |  |
| 5D85B0 | 7F | 5D8850 | `PakInterface::FRead` |  |
| 5D8630 | 55 | 5D88D0 | `PakInterface::FGetC` |  |
| 5D8690 | 39 | 5D8930 | `PakInterface::UnGetC` |  |
| 5D86D0 | 85 | 5D8970 | `PakInterface::FGetS` |  |
| 5D8760 | 29 | 5D8A00 | `PakInterface::FEof` |  |
| 5D8790 | 2DF | 5D8A30 | `PakInterface::PFindNext` |  |
| 5D8A70 | E2 | 5D8D10 | `PakInterface::FindFirstFileA` |  |
| 5D8B60 | 4E | 5D8E00 | `` PFindData::`scalar deleting destructor' `` |  |
| 5D8BB0 | 5A | 5D8E50 | `PakInterface::FindNextFileA` |  |
| 5D8C10 | 21 | 5D8EB0 | `PakInterface::FindClose` |  |
| 5D8C40 | 1F | 59BC30 | `std::list<Sexy::FontLayer>::back` |  |
| 5D8C60 | 27 | 5D8EE0 | `std::list<PakCollection>::push_back` |  |
| 5D8C90 | 15F | 5D8F10 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::insert` |  |
| 5D8DF0 | 78 | 5D9070 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::find` |  |
| 5D8E70 | 97 | 5D90F0 | `std::pair<const std::string, PakRecord>::pair<const std::string, PakRecord>` |  |
| 5D8F10 | 1A | 5D9190 | `std::list<PakCollection>::_Buynode` |  |
| 5D8F30 | 1E8 | 5D91B0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Insert` |  |
| 5D9120 | 38 | 5D93A0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Tidy` |  |
| 5D9160 | 3B | 5D93E0 | `std::list<PakCollection>::_Buynode` |  |
| 5D91A0 | 9A | 5D9420 | `std::list<PakCollection>::_Incsize` |  |
| 5D9240 | C7 | 5D94C0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::erase` |  |
| 5D9310 | 8A | 5D9590 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Lbound` |  |
| 5D93A0 | 4C | 5D9620 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Lrotate` |  |
| 5D93F0 | 50 | 5D9670 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Rrotate` |  |
| 5D9440 | 86 | 5D96C0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Buynode` |  |
| 5D94E0 | 61 | 5D9760 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::const_iterator::_Inc` |  |
| 5D9550 | 31A | 5D97D0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::erase` |  |
| 5D9870 | 37 | 5D9AF0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Buynode` |  |
| 5D98B0 | 77 | 5D9B30 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::const_iterator::_Dec` |  |
| 5D9930 | 94 | 5D9BB0 | `std::pair<const std::string, PakRecord>::pair<const std::string, PakRecord>` |  |
| 5D99D0 | 7D | 5D9C50 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Erase` |  |
| 5D9A50 | 1C | 5D9CD0 | `std::_Tree<std::_Tmap_traits<std::string, PakRecord>>::_Max` |  |
| 5D9A70 | 15 | 5D9D40 | `BigInt::BigInt` |  |
| 5D9A90 | 1E | 5D9D60 | `` BigInt::`scalar deleting destructor' `` |  |
| 5D9AB0 | 4A | 5D9D80 | `BigInt::BigInt` |  |
| 5D9B00 | 1D | 5D9DD0 | `BigInt::BigInt` |  |
| 5D9B20 | EC | 5D9DF0 | `BigInt::BigInt` |  |
| 5D9C10 | 11 | 5D9EE0 | `BigInt::~BigInt` |  |
| 5D9C30 | 47 | 5D9F00 | `BigInt::Resize` |  |
| 5D9C80 | 1F | 5D9F50 | `BigInt::DoubleSize` |  |
| 5D9CA0 | 27 | 5D9F70 | `BigInt::Trim` |  |
| 5D9CD0 | 9 | 5D9FA0 | `BigInt::SetZero` |  |
| 5D9CE0 | 13 | 5D9FB0 | `BigInt::IsOdd` |  |
| 5D9D00 | 4 | 5D9FD0 | `BigInt::IsNegative` |  |
| 5D9D10 | 33 | 5D9FE0 | `BigInt::NumBits` |  |
| 5D9D50 | 14 | 5DA020 | `BigInt::HighWord` |  |
| 5D9D70 | 11 | 5DA040 | `BigInt::GetWord` |  |
| 5D9D90 | 69 | 5DA060 | `BigInt::SetWord` |  |
| 5D9E00 | 23A | 5DA0D0 | `BigInt::Divide` |  |
| 5DA040 | 4 | 5CC2C0 | `ImageLib::Image::GetBits` |  |
| 5DA050 | E8 | 5DA310 | `BigInt::ShiftLeft` |  |
| 5DA140 | AB | 5DA400 | `BigInt::ShiftRight` |  |
| 5DA1F0 | 3D | 5DA4B0 | `BigInt::operator==` |  |
| 5DA230 | A1 | 5DA4F0 | `BigInt::operator<` |  |
| 5DA2E0 | 23 | 5DA5A0 | `BigInt::operator>` |  |
| 5DA310 | D | 5DA5D0 | `BigInt::operator>=` |  |
| 5DA320 | 1D | 5DA5E0 | `BigInt::operator-` |  |
| 5DA340 | 54 | 5DA600 | `BigInt::operator=` |  |
| 5DA3A0 | 65 | 5DA660 | `BigInt::operator*=` |  |
| 5DA410 | 66 | 5DA6D0 | `BigInt::operator+=` |  |
| 5DA480 | 66 | 5DA740 | `BigInt::operator<<=` |  |
| 5DA4F0 | 5F | 5DA7B0 | `BigInt::operator>>=` |  |
| 5DA550 | 65 | 5DA810 | `BigInt::operator\|=` |  |
| 5DA5C0 | 147 | 5DA880 | `BigInt::operator+` |  |
| 5DA710 | 19B | 5DA9D0 | `BigInt::operator-` |  |
| 5DA8B0 | 14E | 5DAB70 | `BigInt::operator*` |  |
| 5DAA00 | 7F | 5DACC0 | `BigInt::operator%` |  |
| 5DAA80 | 6D | 5DAD40 | `BigInt::operator<<` |  |
| 5DAAF0 | 6B | 5DADB0 | `BigInt::operator>>` |  |
| 5DAB60 | B8 | 5DAE20 | `BigInt::operator\|` |  |
| 5DAC20 | 1A9 | 5DAEE0 | `BigInt::ModPow` |  |
| 5DADD0 | 10C | 5DB090 | `HashData` |  |
| 5DAEE0 | 41 | 5DB1A0 | `HashString` |  |
| 5DAF30 | 2D5 | 5DB1F0 | `KeyToInt` |  |
| 5DB210 | 24 | 5DB4D0 | `MD5Init` |  |
| 5DB240 | BF | 5DB500 | `MD5Update` |  |
| 5DB300 | 88 | 5DB5C0 | `MD5Final` |  |
| 5DB390 | 676 | 5DB650 | `MD5Transform` |  |
| 5DBA10 | 5E | 5DBCD0 | `__get_data` |  |
| 5DBA70 | 35 | 5DBD30 | `__seek_helper` |  |
| 5DBAB0 | AA | 5DBD70 | `__get_next_page` |  |
| 5DBB60 | 118 | 5DBE20 | `__get_prev_page` |  |
| 5DBC80 | 250 | 5DBF40 | `__bisect_forward_serialno` |  |
| 5DBED0 | 1BB | 5DC190 | `__fetch_headers` |  |
| 5DC090 | 368 | 5DC350 | `__prefetch_all_headers` |  |
| 5DC400 | 4E | 5DC6C0 | `__make_decode_ready` |  |
| 5DC450 | 10C | 5DC710 | `__open_seekable2` |  |
| 5DC560 | 1F | 5DC820 | `__decode_clear` |  |
| 5DC580 | 28C | 5DC840 | `__fetch_and_process_packet` |  |
| 5DC810 | D7 | 5DCAD0 | `__ov_open1` |  |
| 5DC8F0 | 3A | 5DCBB0 | `__ov_open2` |  |
| 5DC930 | F5 | 5DCBF0 | `_ov_clear` |  |
| 5DCA30 | 3A | 5DCCF0 | `_ov_open_callbacks` |  |
| 5DCA70 | 74 | 5DCD30 | `_ov_pcm_total` |  |
| 5DCAF0 | 308 | 5DCDB0 | `_ov_raw_seek` |  |
| 5DCE00 | 1A | 5DD0C0 | `_ov_info` |  |
| 5DCE20 | 161 | 5DD0E0 | `_ov_read` |  |
| 5DCF90 | 1A5 | 5E7D90 | `_deflateInit2_` |  |
| 5DD140 | 69 | 5E7F40 | `_deflateReset` |  |
| 5DD1B0 | 27 | 5E7FB0 | `_putShortMSB` |  |
| 5DD1E0 | 4F | 5E7FE0 | `_flush_pending` |  |
| 5DD230 | 219 | 5E8030 | `_deflate` |  |
| 5DD450 | B6 | 5E8250 | `_deflateEnd` |  |
| 5DD510 | 4F | 5E8310 | `_read_buf` |  |
| 5DD560 | 80 | 5E8360 | `_lm_init` |  |
| 5DD5E0 | 17C | 5E83E0 | `_longest_match` |  |
| 5DD760 | FB | 5E8560 | `_fill_window` |  |
| 5DD860 | 134 | 5E8660 | `_deflate_stored` |  |
| 5DD9A0 | 2E2 | 5E87A0 | `_deflate_fast` |  |
| 5DDC90 | 3B7 | 5E8A90 | `_deflate_slow` |  |
| 5DE050 | 3F | 5E8E50 | `_inflateReset` |  |
| 5DE090 | 3F | 5E8E90 | `_inflateEnd` |  |
| 5DE0D0 | A3 | 5E8ED0 | `_inflateInit2_` |  |
| 5DE180 | 5 | 5E8F80 | `_inflateInit_` |  |
| 5DE190 | 3A9 | 5E8F90 | `_inflate` |  |
| 5DE580 | 93 | 5E5650 | `_png_get_IHDR` |  |
| 5DE620 | 2BE | 5DE090 | `_png_write_info` |  |
| 5DE8E0 | C0 | 5DE350 | `_png_write_end` |  |
| 5DE9A0 | BC | 5DE410 | `_png_create_write_struct` |  |
| 5DEA60 | E | 5DE4D0 | `_png_write_rows` |  |
| 5DEA70 | 1BD | 5DE4E0 | `_png_write_row` |  |
| 5DEC50 | CC | 5DE6C0 | `_png_write_flush` |  |
| 5DED20 | BC | 5DE790 | `_png_destroy_write_struct` |  |
| 5DEDE0 | ED | 5DE850 | `_png_write_destroy` |  |
| 5DEED0 | CE | 5DE940 | `_png_set_filter_heuristics` |  |
| 5DEFA0 | 23 | 5DD250 | `_png_set_bKGD` |  |
| 5DEFD0 | 60 | 5DD280 | `_png_set_cHRM` |  |
| 5DF030 | 17 | 5DD2E0 | `_png_set_gAMA` |  |
| 5DF050 | 13 | 5DD300 | `_png_set_hIST` |  |
| 5DF070 | 92 | 5DD320 | `_png_set_IHDR` |  |
| 5DF110 | 20 | 5DD3C0 | `_png_set_oFFs` |  |
| 5DF130 | 11E | 5DD3E0 | `_png_set_pCAL` |  |
| 5DF250 | 20 | 5DD500 | `_png_set_pHYs` |  |
| 5DF270 | 1C | 5DD520 | `_png_set_PLTE` |  |
| 5DF290 | 1B | 5DD540 | `_png_set_sBIT` |  |
| 5DF2B0 | 1A | 5DD560 | `_png_set_sRGB` |  |
| 5DF2D0 | 7A | 5DD580 | `_png_set_sRGB_gAMA_and_cHRM` |  |
| 5DF350 | D8 | 5DD600 | `_png_set_text` |  |
| 5DF430 | 24 | 5DD6E0 | `_png_set_tIME` |  |
| 5DF460 | 41 | 5DD710 | `_png_set_tRNS` |  |
| 5DF4B0 | 99 | 5DEB50 | `_jpeg_CreateDecompress` |  |
| 5DF550 | 1C5 | 5DEC00 | `_default_decompress_parms` |  |
| 5DF720 | 68 | 5DEDD0 | `_jpeg_read_header` |  |
| 5DF790 | 9F | 5DEE40 | `_jpeg_consume_input` |  |
| 5DF850 | C7 | 5DEF00 | `_jpeg_finish_decompress` |  |
| 5DF920 | 1F | 5E33B0 | `_png_read_data` |  |
| 5DF940 | 2F | 5E33D0 | `_png_default_read_data` |  |
| 5DF970 | 43 | 5E3400 | `_png_set_read_fn` |  |
| 5DF9C0 | 16 | 5E5A60 | `_png_error` |  |
| 5DF9E0 | 14 | 5E5A80 | `_png_warning` |  |
| 5DFA00 | 99 | 5E5AA0 | `_png_format_buffer` |  |
| 5DFAA0 | 24 | 5E5B40 | `_png_chunk_error` |  |
| 5DFAD0 | 31 | 5E5B70 | `_png_chunk_warning` |  |
| 5DFB10 | 23 | 5E5BB0 | `_png_default_error` |  |
| 5DFB40 | 18 | 5E5BE0 | `_png_default_warning` |  |
| 5DFB60 | E | 5E5C00 | `_png_set_error_fn` |  |
| 5DFB70 | 1D | 5E5CB0 | `_error_exit` |  |
| 5DFB90 | 59 | 5E5CD0 | `_output_message` |  |
| 5DFBF0 | 3A | 5E5D30 | `_emit_message` |  |
| 5DFC30 | A7 | 5E5D70 | `_format_message` |  |
| 5DFCE0 | 11 | 5E5E20 | `_reset_error_mgr` |  |
| 5DFD00 | 48 | 5E5E40 | `_jpeg_std_error` |  |
| 5DFD50 | 12E | 5E3450 | `_png_create_read_struct` |  |
| 5DFEA0 | B9D | 5E35A0 | `_png_read_info` |  |
| 5E0A40 | 47E | 5E4140 | `_png_read_row` |  |
| 5E0EE0 | 16 | 5E45E0 | `_png_read_rows` |  |
| 5E0F00 | B1D | 5E4600 | `_png_read_end` |  |
| 5E1A20 | 54 | 5E5120 | `_png_destroy_read_struct` |  |
| 5E1A80 | 21B | 5E5180 | `_png_read_destroy` |  |
| 5E1CA0 | 32 | 5E5C10 | `_jpeg_abort` |  |
| 5E1CE0 | 1B | 5E5C50 | `_jpeg_destroy` |  |
| 5E1D00 | 1A | 5E5C70 | `_jpeg_alloc_quant_table` |  |
| 5E1D20 | 1A | 5E5C90 | `_jpeg_alloc_huff_table` |  |
| 5E1D40 | 8 | 5DEFD0 | `_png_set_expand` |  |
| 5E1D50 | 8 | 5DEFE0 | `_png_set_gray_to_rgb` |  |
| 5E1D60 | B70 | 5DEFF0 | `_png_init_read_transformations` |  |
| 5E2900 | 43C | 5DFB90 | `_png_do_read_transformations` |  |
| 5E2D40 | 12D | 5DFFD0 | `_png_do_unpack` |  |
| 5E2E70 | 1AB | 5E0100 | `_png_do_unshift` |  |
| 5E3040 | 42 | 5E02D0 | `_png_do_chop` |  |
| 5E3090 | 180 | 5E0320 | `_png_do_read_swap_alpha` |  |
| 5E3210 | 15B | 5E04A0 | `_png_do_read_invert_alpha` |  |
| 5E3370 | 31A | 5E0600 | `_png_do_read_filler` |  |
| 5E3690 | 19F | 5E0920 | `_png_do_gray_to_rgb` |  |
| 5E3830 | 6C3 | 5E0AC0 | `_png_do_rgb_to_gray` |  |
| 5E3F00 | FB3 | 5E1190 | `_png_do_background` |  |
| 5E4F00 | 397 | 5E2190 | `_png_do_gamma` |  |
| 5E52C0 | 247 | 5E2550 | `_png_do_expand_palette` |  |
| 5E5510 | 3C8 | 5E27A0 | `_png_do_expand` |  |
| 5E58E0 | 13D | 5E2B70 | `_png_do_dither` |  |
| 5E5A20 | 6F7 | 5E2CB0 | `_png_build_gamma_table` |  |
| 5E6120 | 6A | 5DEA10 | `_jpeg_start_compress` |  |
| 5E6190 | C1 | 5DEA80 | `_jpeg_write_scanlines` |  |
| 5E6260 | 16E | 5DD960 | `_jpeg_add_quant_table` |  |
| 5E63D0 | 22 | 5DDAD0 | `_jpeg_set_linear_quality` |  |
| 5E6400 | 6 | 5DDB00 | `_jpeg_quality_scaling` |  |
| 5E6410 | 13 | 5DDB10 | `_jpeg_set_quality` |  |
| 5E6430 | A3 | 5DDB30 | `_add_huff_table` |  |
| 5E64E0 | 52 | 5DDBE0 | `_std_huff_tables` |  |
| 5E6540 | E5 | 5DDC40 | `_jpeg_set_defaults` |  |
| 5E6630 | 50 | 5DDD30 | `_jpeg_default_colorspace` |  |
| 5E66A0 | 2CB | 5DDDA0 | `_jpeg_set_colorspace` |  |
| 5E6990 | 5 | 5E5E90 | `_png_set_bgr` |  |
| 5E69A0 | 3E | 5E5EA0 | `_png_set_filler` |  |
| 5E69E0 | 22 | 5E5EE0 | `_png_do_invert` |  |
| 5E6A10 | 28 | 5E5F10 | `_png_do_swap` |  |
| 5E6A40 | 45 | 5E5F40 | `_png_do_packswap` |  |
| 5E6A90 | 27B | 5E5F90 | `_png_do_strip_filler` |  |
| 5E6D10 | D4 | 5E6210 | `_png_do_bgr` |  |
| 5E6DF0 | 74 | 5DD760 | `_jpeg_CreateCompress` |  |
| 5E6E70 | 5 | 5DEBF0 | `_jpeg_destroy_decompress` |  |
| 5E6E80 | 63 | 5DD7E0 | `_jpeg_suppress_tables` |  |
| 5E6EF0 | 110 | 5DD850 | `_jpeg_finish_compress` |  |
| 5E7000 | AA | 5E62F0 | `_get_soi` |  |
| 5E70B0 | 328 | 5E63A0 | `_get_sof` |  |
| 5E73E0 | 315 | 5E66D0 | `_get_sos` |  |
| 5E7700 | 328 | 5E69F0 | `_get_dht` |  |
| 5E7A30 | 266 | 5E6D20 | `_get_dqt` |  |
| 5E7CA0 | FF | 5E6F90 | `_get_dri` |  |
| 5E7DA0 | 252 | 5E7090 | `_examine_app0` |  |
| 5E8000 | AD | 5E72F0 | `_examine_app14` |  |
| 5E80B0 | 194 | 5E73A0 | `_get_interesting_appn` |  |
| 5E8250 | AD | 5E7540 | `_skip_variable` |  |
| 5E8300 | 12D | 5E75F0 | `_next_marker` |  |
| 5E8430 | A7 | 5E7720 | `_first_marker` |  |
| 5E84E0 | 23F | 5E77D0 | `_read_markers` |  |
| 5E8860 | 8D | 5E7B50 | `_read_restart_marker` |  |
| 5E88F0 | 100 | 5E7BE0 | `_jpeg_resync_to_restart` |  |
| 5E89F0 | 2B | 5E7CE0 | `_reset_marker_reader` |  |
| 5E8A20 | 78 | 5E7D10 | `_jinit_marker_reader` |  |
| 5E8AA0 | CE | 5E56F0 | `_jpeg_start_decompress` |  |
| 5E8B70 | C8 | 5E57C0 | `_output_pass_setup` |  |
| 5E8C40 | 91 | 5E5890 | `_jpeg_read_scanlines` |  |
| 5E8CE0 | C7 | 5E53A0 | `_png_sig_cmp` |  |
| 5E8DB0 | 5B | 5E5470 | `_png_zalloc` |  |
| 5E8E10 | 10 | 5E54D0 | `_png_zfree` |  |
| 5E8E20 | 16 | 5E54E0 | `_png_reset_crc` |  |
| 5E8E40 | 38 | 5E5500 | `_png_calculate_crc` |  |
| 5E8E80 | 24 | 5E5540 | `_png_create_info_struct` |  |
| 5E8EB0 | 11 | 5E5570 | `_png_info_init` |  |
| 5E8ED0 | A8 | 5E5590 | `_png_info_destroy` |  |
| 5E8F80 | 4 | 5E5640 | `_png_init_io` |  |
| 5E8F90 | 28 | 5E5930 | `_init_destination` |  |
| 5E8FC0 | 4B | 5E5960 | `_empty_output_buffer` |  |
| 5E9010 | 6E | 5E59B0 | `_term_destination` |  |
| 5E9080 | 38 | 5E5A20 | `_jpeg_stdio_dest` |  |
| 5E90C0 | 2A | 5E9380 | `__v_readstring` |  |
| 5E90F0 | E | 5E93B0 | `_vorbis_comment_init` |  |
| 5E9100 | 6C | 5E93C0 | `_vorbis_comment_clear` |  |
| 5E9170 | 2C | 5E9430 | `_vorbis_info_init` |  |
| 5E91A0 | 156 | 5E9460 | `_vorbis_info_clear` |  |
| 5E9300 | DB | 5E95C0 | `__vorbis_unpack_info` |  |
| 5E93E0 | D4 | 5E96A0 | `__vorbis_unpack_comment` |  |
| 5E94C0 | 2AF | 5E9780 | `__vorbis_unpack_books` |  |
| 5E9770 | 1AB | 5E9A30 | `_vorbis_synthesis_headerin` |  |
| 5E9920 | 18 | 5E9BE0 | `_ilog` |  |
| 5E9940 | 25 | 5E9C00 | `_vorbis_block_init` |  |
| 5E9970 | 5C | 5E9C30 | `__vorbis_block_alloc` |  |
| 5E99D0 | 60 | 5E9C90 | `__vorbis_block_ripcord` |  |
| 5E9A30 | 29 | 5E9CF0 | `_vorbis_block_clear` |  |
| 5E9A60 | 197 | 5E9D20 | `__vds_init` |  |
| 5E9C00 | 45 | 5E9EC0 | `_vorbis_synthesis_restart` |  |
| 5E9C50 | 17 | 5E9F10 | `_vorbis_synthesis_init` |  |
| 5E9C70 | EC | 5E9F30 | `_vorbis_dsp_clear` |  |
| 5E9D60 | 42E | 5EA020 | `_vorbis_synthesis_blockin` |  |
| 5EA190 | 4B | 5EA450 | `_vorbis_synthesis_pcmout` |  |
| 5EA1E0 | 1A | 5EA4A0 | `_vorbis_synthesis_read` |  |
| 5EA200 | D | 5EA4C0 | `_ogg_buffer_create` |  |
| 5EA210 | 7D | 5EA4D0 | `__ogg_buffer_destroy` |  |
| 5EA290 | F | 5EA550 | `_ogg_buffer_destroy` |  |
| 5EA2A0 | 68 | 5EA560 | `__fetch_buffer` |  |
| 5EA310 | 33 | 5EA5D0 | `__fetch_ref` |  |
| 5EA350 | 17 | 5EA610 | `_ogg_buffer_alloc` |  |
| 5EA370 | 1B | 5EA630 | `_ogg_buffer_realloc` |  |
| 5EA390 | 7 | 5EA650 | `__ogg_buffer_mark_one` |  |
| 5EA3A0 | 13 | 5EA660 | `_ogg_buffer_mark` |  |
| 5EA3C0 | 4B | 5EA680 | `_ogg_buffer_dup` |  |
| 5EA410 | BD | 5EA6D0 | `_ogg_buffer_split` |  |
| 5EA4D0 | 2D | 5EA790 | `_ogg_buffer_release_one` |  |
| 5EA500 | 15 | 5EA7C0 | `_ogg_buffer_release` |  |
| 5EA520 | 2D | 5EA7E0 | `_ogg_buffer_pretruncate` |  |
| 5EA550 | 1A | 5EA810 | `_ogg_buffer_walk` |  |
| 5EA570 | 22 | 5EA830 | `_ogg_buffer_cat` |  |
| 5EA5A0 | 22 | 5EA860 | `__positionB` |  |
| 5EA5D0 | 3C | 5EA890 | `__positionF` |  |
| 5EA610 | 33 | 5EA8D0 | `_oggbyte_init` |  |
| 5EA650 | 32 | 5EA910 | `_oggbyte_set4` |  |
| 5EA690 | 18 | 5EA950 | `_oggbyte_read1` |  |
| 5EA6B0 | 60 | 5EA970 | `_oggbyte_read4` |  |
| 5EA710 | DB | 5EA9D0 | `_oggbyte_read8` |  |
| 5EA7F0 | 21 | 5EAAB0 | `_ogg_page_version` |  |
| 5EA820 | 21 | 5EAAE0 | `_ogg_page_continued` |  |
| 5EA850 | 21 | 5EAB10 | `_ogg_page_bos` |  |
| 5EA880 | 21 | 5EAB40 | `_ogg_page_eos` |  |
| 5EA8B0 | 1A | 5EAB70 | `_ogg_page_granulepos` |  |
| 5EA8D0 | 1E | 5EAB90 | `_ogg_page_serialno` |  |
| 5EA8F0 | 1E | 5EABB0 | `_ogg_page_pageno` |  |
| 5EA910 | 2E | 5EABD0 | `_ogg_sync_create` |  |
| 5EA940 | 36 | 5EAC00 | `_ogg_sync_destroy` |  |
| 5EA980 | 72 | 5EAC40 | `_ogg_sync_bufferin` |  |
| 5EAA00 | 27 | 5EACC0 | `_ogg_sync_wrote` |  |
| 5EAA30 | 58 | 5EACF0 | `__checksum` |  |
| 5EAA90 | 216 | 5EAD50 | `_ogg_sync_pageseek` |  |
| 5EACB0 | 1D | 5EAF70 | `_ogg_sync_reset` |  |
| 5EACD0 | 1B | 5EAF90 | `_ogg_stream_create` |  |
| 5EACF0 | 24 | 5EAFB0 | `_ogg_stream_destroy` |  |
| 5EAD20 | 4D | 5EAFE0 | `__next_lace` |  |
| 5EAD70 | 179 | 5EB030 | `__span_queued_page` |  |
| 5EAEF0 | 9C | 5EB1B0 | `_ogg_stream_pagein` |  |
| 5EAF90 | 4C | 5EB250 | `_ogg_stream_reset` |  |
| 5EAFE0 | 13 | 5EB2A0 | `_ogg_stream_reset_serialno` |  |
| 5EB000 | 13D | 5EB2C0 | `__packetout` |  |
| 5EB140 | 8 | 5EB400 | `_ogg_stream_packetout` |  |
| 5EB150 | 27 | 5EB410 | `_ogg_packet_release` |  |
| 5EB180 | 23 | 5EB440 | `_ogg_page_release` |  |
| 5EB1B0 | 21 | 5EB470 | `_ogg_page_dup` |  |
| 5EB1E0 | 144 | 5EB4A0 | `_vorbis_synthesis` |  |
| 5EB330 | 72 | 5EB5F0 | `_vorbis_packet_blocksize` |  |
| 5EB3B0 | 60 | 5F3620 | `__tr_init` |  |
| 5EB410 | 6E | 5F3680 | `_init_block` |  |
| 5EB480 | C6 | 5F36F0 | `_pqdownheap` |  |
| 5EB550 | 217 | 5F37C0 | `_gen_bitlen` |  |
| 5EB770 | 7D | 5F39E0 | `_gen_codes` |  |
| 5EB7F0 | 1F7 | 5F3A60 | `_build_tree` |  |
| 5EB9F0 | E2 | 5F3C60 | `_scan_tree` |  |
| 5EBAE0 | 50B | 5F3D50 | `_send_tree` |  |
| 5EBFF0 | C9 | 5F4260 | `_build_bl_tree` |  |
| 5EC0C0 | 25E | 5F4330 | `_send_all_trees` |  |
| 5EC320 | 8E | 5F4590 | `__tr_stored_block` |  |
| 5EC3B0 | 1E7 | 5F4620 | `__tr_flush_block` |  |
| 5EC5A0 | 40B | 5F4810 | `_compress_block` |  |
| 5EC9B0 | 84 | 5F4C20 | `_set_data_type` |  |
| 5ECA40 | 19 | 5F4CB0 | `_bi_reverse` |  |
| 5ECA60 | 73 | 5F4CD0 | `_bi_windup` |  |
| 5ECAE0 | 7B | 5F4D50 | `_copy_block` |  |
| 5ECB60 | 137 | 5F4DD0 | `_adler32` |  |
| 5ECCA0 | 13 | 5F4F10 | `_zcalloc` |  |
| 5ECCC0 | C | 5F4F30 | `_zcfree` |  |
| 5ECCD0 | 6A | 5F4F40 | `_inflate_blocks_reset` |  |
| 5ECD40 | 99 | 5F4FB0 | `_inflate_blocks_new` |  |
| 5ECDE0 | A58 | 5F5050 | `_inflate_blocks` |  |
| 5ED870 | 39 | 5F5AE0 | `_inflate_blocks_free` |  |
| 5ED8B0 | 1B | 5ECBA0 | `_png_save_uint_32` |  |
| 5ED8D0 | 1B | 5ECBC0 | `_png_save_int_32` |  |
| 5ED8F0 | B | 5ECBE0 | `_png_save_uint_16` |  |
| 5ED900 | 22 | 5ECBF0 | `_png_write_chunk` |  |
| 5ED930 | 40 | 5ECC20 | `_png_write_chunk_start` |  |
| 5ED970 | 24 | 5ECC60 | `_png_write_chunk_data` |  |
| 5ED9A0 | 20 | 5ECC90 | `_png_write_chunk_end` |  |
| 5ED9C0 | 19 | 5ECCB0 | `_png_write_sig` |  |
| 5ED9E0 | 2C3 | 5ECCD0 | `_png_write_IHDR` |  |
| 5EDCF0 | B0 | 5ECFE0 | `_png_write_PLTE` |  |
| 5EDDA0 | 19 | 5ED090 | `_png_write_IDAT` |  |
| 5EDDC0 | 18 | 5ED0B0 | `_png_write_IEND` |  |
| 5EDDE0 | 54 | 5ED0D0 | `_png_write_gAMA` |  |
| 5EDE40 | 30 | 5ED130 | `_png_write_sRGB` |  |
| 5EDE70 | A8 | 5ED160 | `_png_write_sBIT` |  |
| 5EDF20 | 3B2 | 5ED210 | `_png_write_cHRM` |  |
| 5EE2E0 | F2 | 5ED5D0 | `_png_write_tRNS` |  |
| 5EE3E0 | C7 | 5ED6D0 | `_png_write_bKGD` |  |
| 5EE4B0 | 79 | 5ED7A0 | `_png_write_hIST` |  |
| 5EE530 | 1B6 | 5ED820 | `_png_check_keyword` |  |
| 5EE6F0 | 8C | 5ED9E0 | `_png_write_tEXt` |  |
| 5EE780 | 3D0 | 5EDA70 | `_png_write_zTXt` |  |
| 5EEB50 | 63 | 5EDE40 | `_png_write_oFFs` |  |
| 5EEBC0 | 1B0 | 5EDEB0 | `_png_write_pCAL` |  |
| 5EED70 | 63 | 5EE060 | `_png_write_pHYs` |  |
| 5EEDE0 | A6 | 5EE0D0 | `_png_write_tIME` |  |
| 5EEE90 | 181 | 5EE180 | `_png_write_start_row` |  |
| 5EF020 | 198 | 5EE310 | `_png_write_finish_row` |  |
| 5EF1C0 | 246 | 5EE4B0 | `_png_do_write_interlace` |  |
| 5EF410 | BCE | 5EE700 | `_png_write_find_filter` |  |
| 5EFFE0 | C5 | 5EF2D0 | `_png_write_filtered_row` |  |
| 5F00B0 | 3C | 5EB670 | `_png_create_struct` |  |
| 5F00F0 | C | 5EB6B0 | `_png_destroy_struct` |  |
| 5F0100 | 27 | 5EB6C0 | `_png_malloc` |  |
| 5F0130 | 15 | 5EB6F0 | `_png_free` |  |
| 5F0150 | C | 5EB710 | `_png_memcpy_check` |  |
| 5F0160 | 1F | 5EFB30 | `_png_write_data` |  |
| 5F0180 | 2F | 5EFB50 | `_png_default_write_data` |  |
| 5F01B0 | F | 5EFB80 | `_png_flush` |  |
| 5F01C0 | 15 | 5EFB90 | `_png_default_flush` |  |
| 5F01E0 | 37 | 5EFBB0 | `_png_set_write_fn` |  |
| 5F0220 | 13B | 5EF3A0 | `_png_do_write_transformations` |  |
| 5F0360 | 10B | 5EF4E0 | `_png_do_pack` |  |
| 5F0470 | 28F | 5EF5F0 | `_png_do_shift` |  |
| 5F0700 | 155 | 5EF880 | `_png_do_write_swap_alpha` |  |
| 5F0860 | 149 | 5EF9E0 | `_png_do_write_invert_alpha` |  |
| 5F09B0 | 1F5 | 5EFCA0 | `_initial_setup` |  |
| 5F0BB0 | 1A2 | 5EFEA0 | `_per_scan_setup` |  |
| 5F0D60 | A1 | 5F0050 | `_latch_quant_tables` |  |
| 5F0E10 | 3F | 5F0100 | `_start_input_pass` |  |
| 5F0E50 | 11 | 5F0140 | `_finish_input_pass` |  |
| 5F0E70 | B7 | 5F0160 | `_consume_markers` |  |
| 5F0F30 | 3F | 5F0220 | `_reset_input_controller` |  |
| 5F0F70 | 3D | 5F0260 | `_jinit_input_controller` |  |
| 5F0FB0 | 1C | 5EBFF0 | `_out_of_memory` |  |
| 5F0FD0 | 115 | 5EC010 | `_alloc_small` |  |
| 5F10F0 | 96 | 5EC130 | `_alloc_large` |  |
| 5F1190 | AB | 5EC1D0 | `_alloc_sarray` |  |
| 5F1240 | AB | 5EC280 | `_alloc_barray` |  |
| 5F12F0 | 6A | 5EC330 | `_request_virt_sarray` |  |
| 5F1360 | 6A | 5EC3A0 | `_request_virt_barray` |  |
| 5F13D0 | 175 | 5EC410 | `_realize_virt_arrays` |  |
| 5F1550 | 99 | 5EC590 | `_do_sarray_io` |  |
| 5F15F0 | 99 | 5EC630 | `_do_barray_io` |  |
| 5F1690 | 139 | 5EC6D0 | `_access_virt_sarray` |  |
| 5F17D0 | 149 | 5EC810 | `_access_virt_barray` |  |
| 5F1920 | DF | 5EC960 | `_free_pool` |  |
| 5F1A00 | 31 | 5ECA40 | `_self_destruct` |  |
| 5F1A40 | 119 | 5ECA80 | `_jinit_memory_mgr` |  |
| 5F1B60 | 1F | 5F02A0 | `_png_get_int_32` |  |
| 5F1B80 | 11 | 5F02C0 | `_png_get_uint_16` |  |
| 5F1BA0 | 19 | 5F02E0 | `_png_crc_read` |  |
| 5F1BC0 | A2 | 5F0300 | `_png_crc_finish` |  |
| 5F1C70 | 5C | 5F03B0 | `_png_crc_error` |  |
| 5F1CD0 | 1F9 | 5F0410 | `_png_handle_IHDR` |  |
| 5F1EF0 | 159 | 5F0630 | `_png_handle_PLTE` |  |
| 5F2050 | 3F | 5F0790 | `_png_handle_IEND` |  |
| 5F2090 | 147 | 5F07D0 | `_png_handle_gAMA` |  |
| 5F21E0 | 155 | 5F0920 | `_png_handle_sBIT` |  |
| 5F2340 | 648 | 5F0A80 | `_png_handle_cHRM` |  |
| 5F2990 | 200 | 5F10D0 | `_png_handle_sRGB` |  |
| 5F2B90 | 1BA | 5F12D0 | `_png_handle_tRNS` |  |
| 5F2D50 | 20C | 5F1490 | `_png_handle_bKGD` |  |
| 5F2F60 | 127 | 5F16A0 | `_png_handle_hIST` |  |
| 5F3090 | CF | 5F17D0 | `_png_handle_pHYs` |  |
| 5F3160 | D2 | 5F18A0 | `_png_handle_oFFs` |  |
| 5F3240 | 1FA | 5F1980 | `_png_handle_pCAL` |  |
| 5F3440 | EE | 5F1B80 | `_png_handle_tIME` |  |
| 5F3530 | AC | 5F1C70 | `_png_handle_tEXt` |  |
| 5F35E0 | 338 | 5F1D20 | `_png_handle_zTXt` |  |
| 5F3920 | 38 | 5F2060 | `_png_handle_unknown` |  |
| 5F3960 | 5A | 5F20A0 | `_png_check_chunk_name` |  |
| 5F39C0 | 2D9 | 5F2100 | `_png_combine_row` |  |
| 5F3CA0 | 419 | 5F23E0 | `_png_do_read_interlace` |  |
| 5F40C0 | 1A8 | 5F2800 | `_png_read_filter_row` |  |
| 5F4280 | 2C2 | 5F29C0 | `_png_read_finish_row` |  |
| 5F4550 | 23D | 5F2C90 | `_png_read_start_row` |  |
| 5F4790 | A4 | 5EFBF0 | `_jinit_compress_master` |  |
| 5F4840 | 35 | 5EB720 | `_emit_byte` |  |
| 5F4880 | 1C | 5EB760 | `_emit_marker` |  |
| 5F48A0 | 21 | 5EB780 | `_emit_2bytes` |  |
| 5F48D0 | F9 | 5EB7B0 | `_emit_dqt` |  |
| 5F49D0 | E1 | 5EB8B0 | `_emit_dht` |  |
| 5F4AC0 | 28 | 5EB9A0 | `_emit_dri` |  |
| 5F4AF0 | AA | 5EB9D0 | `_emit_sof` |  |
| 5F4BA0 | CB | 5EBA80 | `_emit_sos` |  |
| 5F4C70 | 92 | 5EBB50 | `_emit_jfif_app0` |  |
| 5F4D10 | 8E | 5EBBF0 | `_emit_adobe_app14` |  |
| 5F4DA0 | 40 | 5EBC80 | `_write_marker_header` |  |
| 5F4DE0 | 14 | 5EBCC0 | `_write_marker_byte` |  |
| 5F4E00 | 46 | 5EBCE0 | `_write_file_header` |  |
| 5F4E50 | F1 | 5EBD30 | `_write_frame_header` |  |
| 5F4F50 | C4 | 5EBE30 | `_write_scan_header` |  |
| 5F5020 | 10 | 5EBF00 | `_write_file_trailer` |  |
| 5F5030 | 8A | 5EBF10 | `_write_tables_only` |  |
| 5F50C0 | 4D | 5EBFA0 | `_jinit_marker_writer` |  |
| 5F5110 | 8 | 5F3590 | `_jdiv_round_up` |  |
| 5F5120 | E | 5F35A0 | `_jround_up` |  |
| 5F5130 | 41 | 5F35B0 | `_jcopy_sample_rows` |  |
| 5F5180 | 10 | 5F3600 | `_jcopy_block_row` |  |
| 5F5190 | D | 5F3610 | `_jzero_far` |  |
| 5F51A0 | 75 | 5F2ED0 | `_use_merged_upsample` |  |
| 5F5220 | 202 | 5F2F50 | `_jpeg_calc_output_dimensions` |  |
| 5F5440 | 95 | 5F3170 | `_prepare_range_limit_table` |  |
| 5F54E0 | 1BE | 5F3210 | `_master_selection` |  |
| 5F56A0 | 158 | 5F33D0 | `_prepare_for_output_pass` |  |
| 5F5800 | 26 | 5F3530 | `_finish_output_pass` |  |
| 5F5830 | 2D | 5F3560 | `_jinit_master_decompress` |  |
| 5F5860 | 1E | 5F5B20 | `__adv_halt` |  |
| 5F5880 | 51 | 5F5B40 | `__span` |  |
| 5F58E0 | 2A | 5F5BA0 | `_oggpack_readinit` |  |
| 5F5910 | 1E9 | 5F5BD0 | `_oggpack_look` |  |
| 5F5B00 | 26 | 5F5DC0 | `_oggpack_adv` |  |
| 5F5B30 | 41 | 5F5DF0 | `__span_one` |  |
| 5F5B80 | 12 | 5F5E40 | `__halt_one` |  |
| 5F5BA0 | 214 | 5F5E60 | `_oggpack_read` |  |
| 5F5DC0 | 94 | 5F6080 | `_VFLOAT_ADD` |  |
| 5F5E60 | 4D | 5F6120 | `__float32_unpack` |  |
| 5F5EB0 | 172 | 5F6170 | `__make_words` |  |
| 5F6030 | 62 | 5F62F0 | `__book_maptype1_quantvals` |  |
| 5F60A0 | 39E | 5F6360 | `__book_unquantize` |  |
| 5F6440 | 3D | 5F6700 | `_vorbis_staticbook_clear` |  |
| 5F6480 | 13 | 5F6740 | `_vorbis_staticbook_destroy` |  |
| 5F64A0 | 5E | 5F6760 | `_vorbis_book_clear` |  |
| 5F6500 | 5D | 5F6DE0 | `_bitreverse` |  |
| 5F6560 | 1F | 5F67C0 | `_sort32a` |  |
| 5F6580 | 3A7 | 5F67E0 | `_vorbis_book_init_decode` |  |
| 5F6930 | 24D | 5F6B90 | `_vorbis_staticbook_unpack` |  |
| 5F6B80 | FE | 5F6E40 | `_decode_packed_entry_number` |  |
| 5F6C80 | 15 | 5F6F40 | `_vorbis_book_decode` |  |
| 5F6CA0 | 1BB | 5F6F60 | `_vorbis_book_decodevs_add` |  |
| 5F6E60 | E8 | 5F7120 | `_vorbis_book_decodev_add` |  |
| 5F6F50 | DA | 5F7210 | `_vorbis_book_decodev_set` |  |
| 5F7030 | 133 | 5F72F0 | `_vorbis_book_decodevv_add` |  |
| 5F7170 | 69 | 5F7430 | `__vorbis_window` |  |
| 5F72E0 | 127 | 5F75A0 | `__vorbis_apply_window` |  |
| 5F7410 | 4A3 | 6032E0 | `_huft_build` |  |
| 5F78C0 | 95 | 603790 | `_inflate_trees_bits` |  |
| 5F7960 | 17F | 603830 | `_inflate_trees_dynamic` |  |
| 5F7AE0 | 1F | 6039B0 | `_inflate_trees_fixed` |  |
| 5F7B00 | E4 | 6039D0 | `_inflate_flush` |  |
| 5F7BF0 | 37 | 603AC0 | `_inflate_codes_new` |  |
| 5F7C30 | 668 | 603B00 | `_inflate_codes` |  |
| 5F82C0 | E | 604190 | `_inflate_codes_free` |  |
| 5F82D0 | 8 | 5F76E0 | `_jpeg_free_large` |  |
| 5F82E0 | A | 5F76D0 | `_jpeg_get_small` |  |
| 5F82F0 | 1 | 5509A0 | `Sexy::SexyAppBase::Done3dTesting` |  |
| 5F8300 | 12 | 5F76F0 | `_jpeg_open_backing_store` |  |
| 5F8320 | D1 | 5F7720 | `_rgb_ycc_start` |  |
| 5F8400 | 112 | 5F7800 | `_rgb_ycc_convert` |  |
| 5F8520 | A7 | 5F7920 | `_rgb_gray_convert` |  |
| 5F85D0 | 148 | 5F79D0 | `_cmyk_ycck_convert` |  |
| 5F8720 | 5C | 5F7B20 | `_grayscale_convert` |  |
| 5F8780 | 80 | 5F7B80 | `_null_convert` |  |
| 5F8800 | 1F3 | 5F7C00 | `_jinit_color_converter` |  |
| 5F8A20 | 4C | 5F7E20 | `_start_pass_main` |  |
| 5F8A70 | A2 | 5F7E70 | `_process_data_simple_main` |  |
| 5F8B20 | 6C | 5F7F20 | `_jinit_c_main_controller` |  |
| 5F8B90 | 1C9 | 5F7F90 | `_initial_setup` |  |
| 5F8D60 | 3FB | 5F8160 | `_validate_script` |  |
| 5F9160 | E7 | 5F8560 | `_select_scan_parameters` |  |
| 5F9250 | 1C7 | 5F8650 | `_per_scan_setup` |  |
| 5F9420 | 1A5 | 5F8820 | `_prepare_for_pass` |  |
| 5F95D0 | 2C | 5F89D0 | `_pass_startup` |  |
| 5F9600 | 6A | 5F8A00 | `_finish_pass_master` |  |
| 5F9670 | 95 | 5F8A70 | `_jinit_c_master_control` |  |
| 5F9710 | 46 | 5F8B10 | `_start_iMCU_row` |  |
| 5F9760 | AC | 5F8B60 | `_start_pass_coef` |  |
| 5F9810 | 234 | 5F8C10 | `_compress_data` |  |
| 5F9A50 | 212 | 5F8E50 | `_compress_first_pass` |  |
| 5F9C70 | 1B5 | 5F9070 | `_compress_output` |  |
| 5F9E30 | F6 | 5F9230 | `_jinit_c_coef_controller` |  |
| 5F9F30 | 48 | 5F9330 | `_start_pass_prep` |  |
| 5F9F80 | 30 | 5F9380 | `_expand_bottom_edge` |  |
| 5F9FB0 | 18E | 5F93B0 | `_pre_process_data` |  |
| 5FA140 | 1C6 | 5F9540 | `_pre_process_context` |  |
| 5FA310 | 11D | 5F9710 | `_create_context_buffer` |  |
| 5FA430 | 9E | 5F9830 | `_jinit_c_prep_controller` |  |
| 5FA4D0 | 30E | 5F98D0 | `_start_pass_fdctmgr` |  |
| 5FA7E0 | 403 | 5F9BE0 | `_forward_DCT` |  |
| 5FABF0 | 775 | 5F9FF0 | `_forward_DCT_float` |  |
| 5FB370 | 8C | 5FA770 | `_jinit_forward_dct` |  |
| 5FB400 | 4C | 5FA800 | `_expand_right_edge` |  |
| 5FB450 | 89 | 5FA850 | `_sep_downsample` |  |
| 5FB4E0 | 129 | 5FA8E0 | `_int_downsample` |  |
| 5FB610 | 48 | 5FAA10 | `_fullsize_downsample` |  |
| 5FB660 | A4 | 5FAA60 | `_h2v1_downsample` |  |
| 5FB710 | CD | 5FAB10 | `_h2v2_downsample` |  |
| 5FB7E0 | 27E | 5FABE0 | `_h2v2_smooth_downsample` |  |
| 5FBA60 | 18D | 5FAE60 | `_fullsize_smooth_downsample` |  |
| 5FBBF0 | 177 | 5FAFF0 | `_jinit_downsampler` |  |
| 5FBD70 | 188 | 5FB170 | `_start_pass_phuff` |  |
| 5FBF00 | 3A | 5FB300 | `_dump_buffer` |  |
| 5FBF40 | BD | 5FB340 | `_emit_bits` |  |
| 5FC000 | 1A | 5FB400 | `_flush_bits` |  |
| 5FC020 | 29 | 5FB420 | `_emit_symbol` |  |
| 5FC050 | 2E | 5FB450 | `_emit_buffered_bits` |  |
| 5FC080 | 77 | 5FB480 | `_emit_eobrun` |  |
| 5FC100 | 81 | 5FB500 | `_emit_restart` |  |
| 5FC190 | 146 | 5FB590 | `_encode_mcu_DC_first` |  |
| 5FC2E0 | 1BF | 5FB6E0 | `_encode_mcu_AC_first` |  |
| 5FC4A0 | BC | 5FB8A0 | `_encode_mcu_DC_refine` |  |
| 5FC560 | 221 | 5FB960 | `_encode_mcu_AC_refine` |  |
| 5FC790 | 3D | 5FBB90 | `_finish_pass_phuff` |  |
| 5FC7D0 | C1 | 5FBBD0 | `_finish_pass_gather_phuff` |  |
| 5FC8A0 | 39 | 5FBCA0 | `_jinit_phuff_encoder` |  |
| 5FC8E0 | 183 | 5FBCE0 | `_start_pass_huff` |  |
| 5FCA70 | 204 | 5FBE70 | `_jpeg_make_c_derived_tbl` |  |
| 5FCC80 | 24 | 5FC080 | `_dump_buffer` |  |
| 5FCCB0 | AB | 5FC0B0 | `_emit_bits` |  |
| 5FCD60 | 21 | 5FC160 | `_flush_bits` |  |
| 5FCD90 | 19F | 5FC190 | `_encode_one_block` |  |
| 5FCF30 | 7D | 5FC330 | `_emit_restart` |  |
| 5FCFB0 | 163 | 5FC3B0 | `_encode_mcu_huff` |  |
| 5FD120 | B2 | 5FC520 | `_finish_pass_huff` |  |
| 5FD1E0 | E3 | 5FC5E0 | `_htest_one_block` |  |
| 5FD2D0 | CF | 5FC6D0 | `_encode_mcu_gather` |  |
| 5FD3A0 | 2C2 | 5FC7A0 | `_jpeg_gen_optimal_table` |  |
| 5FD670 | DA | 5FCA70 | `_finish_pass_gather` |  |
| 5FD750 | 4E | 5FCB50 | `_jinit_huff_encoder` |  |
| 5FD7A0 | 14A | 601190 | `_start_pass_huff_decoder` |  |
| 5FD8F0 | 2D4 | 6012E0 | `_jpeg_make_d_derived_tbl` |  |
| 5FDBD0 | 12B | 6015C0 | `_jpeg_fill_bit_buffer` |  |
| 5FDD00 | D2 | 6016F0 | `_jpeg_huff_decode` |  |
| 5FDDE0 | 7E | 6017D0 | `_process_restart` |  |
| 5FDE60 | 40F | 601850 | `_decode_mcu` |  |
| 5FE270 | 40 | 601C60 | `_jinit_huff_decoder` |  |
| 5FE2B0 | E7 | 601CA0 | `_select_ncolors` |  |
| 5FE3A0 | 15 | 601D90 | `_output_value` |  |
| 5FE3C0 | 13 | 601DB0 | `_largest_input_value` |  |
| 5FE3E0 | 16D | 601DD0 | `_create_colormap` |  |
| 5FE550 | 145 | 601F40 | `_create_colorindex` |  |
| 5FE6A0 | 74 | 602090 | `_make_odither_array` |  |
| 5FE720 | 50 | 602110 | `_create_odither_tables` |  |
| 5FE770 | AC | 602160 | `_color_quantize` |  |
| 5FE820 | B8 | 602210 | `_color_quantize3` |  |
| 5FE8E0 | 118 | 6022D0 | `_quantize_ord_dither` |  |
| 5FEA00 | 12D | 6023F0 | `_quantize3_ord_dither` |  |
| 5FEB30 | 192 | 602520 | `_quantize_fs_dither` |  |
| 5FECD0 | 40 | 6026C0 | `_alloc_fs_workspace` |  |
| 5FED10 | E0 | 602700 | `_start_pass_1_quant` |  |
| 5FEDF0 | 17 | 6027E0 | `_new_color_map_1_quant` |  |
| 5FEE10 | 94 | 602800 | `_jinit_1pass_quantizer` |  |
| 5FEEB0 | 2FA | 6028A0 | `_start_pass` |  |
| 5FF1D0 | 6B | 602BC0 | `_jinit_inverse_dct` |  |
| 5FF240 | 1A | 602C30 | `_start_pass_upsample` |  |
| 5FF260 | CE | 602C50 | `_sep_upsample` |  |
| 5FF330 | B | 602D20 | `_fullsize_upsample` |  |
| 5FF340 | B | 602D30 | `_noop_upsample` |  |
| 5FF350 | DD | 602D40 | `_int_upsample` |  |
| 5FF430 | 5A | 602E20 | `_h2v1_upsample` |  |
| 5FF490 | 70 | 602E80 | `_h2v2_upsample` |  |
| 5FF500 | C2 | 602EF0 | `_h2v1_fancy_upsample` |  |
| 5FF5D0 | 13F | 602FC0 | `_h2v2_fancy_upsample` |  |
| 5FF710 | 1DD | 603100 | `_jinit_upsampler` |  |
| 5FF8F0 | 264 | 5FCBA0 | `_start_pass_phuff_decoder` |  |
| 5FFB60 | 85 | 5FCE10 | `_process_restart` |  |
| 5FFBF0 | 242 | 5FCEA0 | `_decode_mcu_DC_first` |  |
| 5FFE40 | 23D | 5FD0F0 | `_decode_mcu_AC_first` |  |
| 600080 | E5 | 5FD330 | `_decode_mcu_DC_refine` |  |
| 600170 | 3F2 | 5FD420 | `_decode_mcu_AC_refine` |  |
| 600570 | 6D | 5FD820 | `_jinit_phuff_decoder` |  |
| 6005E0 | C4 | 5FD890 | `_build_ycc_rgb_table` |  |
| 6006B0 | 11F | 5FD960 | `_ycc_rgb_convert` |  |
| 6007D0 | 8E | 5FDA80 | `_null_convert` |  |
| 600860 | 27 | 5FDB10 | `_grayscale_convert` |  |
| 600890 | 58 | 5FDB40 | `_gray_rgb_convert` |  |
| 6008F0 | 152 | 5FDBA0 | `_ycck_cmyk_convert` |  |
| 600A50 | 16B | 5FDD00 | `_jinit_color_deconverter` |  |
| 600BD0 | 49 | 5FDE80 | `_start_iMCU_row` |  |
| 600C20 | 13 | 5FDED0 | `_start_input_pass` |  |
| 600C40 | 49 | 5FDEF0 | `_start_output_pass` |  |
| 600C90 | 23F | 5FDF40 | `_decompress_onepass` |  |
| 600ED0 | 1E5 | 5FE180 | `_consume_data` |  |
| 6010C0 | 18F | 5FE370 | `_decompress_data` |  |
| 601250 | 15E | 5FE500 | `_smoothing_ok` |  |
| 6013B0 | 63C | 5FE660 | `_decompress_smooth_data` |  |
| 6019F0 | 142 | 5FECA0 | `_jinit_d_coef_controller` |  |
| 601B40 | 78 | 5FEDF0 | `_prescan_quantize` |  |
| 601BC0 | 2C | 5FEE70 | `_find_biggest_color_pop` |  |
| 601BF0 | 26 | 5FEEA0 | `_find_biggest_volume` |  |
| 601C20 | 3F7 | 5FEED0 | `_update_box` |  |
| 602020 | 14E | 5FF2D0 | `_median_cut` |  |
| 602170 | 173 | 5FF420 | `_compute_color` |  |
| 6022F0 | 88 | 5FF5A0 | `_select_colors` |  |
| 602380 | 1C7 | 5FF630 | `_find_nearby_colors` |  |
| 602550 | 173 | 5FF800 | `_find_best_colors` |  |
| 6026D0 | 13E | 5FF980 | `_fill_inverse_cmap` |  |
| 602810 | C8 | 5FFAC0 | `_pass2_no_dither` |  |
| 6028E0 | 2BE | 5FFB90 | `_pass2_fs_dither` |  |
| 602BA0 | A6 | 5FFE50 | `_init_error_limit` |  |
| 602C50 | 25 | 5FFF00 | `_finish_pass1` |  |
| 602C80 | 111 | 5FFF30 | `_start_pass_2_quant` |  |
| 602DA0 | F | 600050 | `_new_color_map_2_quant` |  |
| 602DB0 | 134 | 600060 | `_jinit_2pass_quantizer` |  |
| 602EF0 | C4 | 6001A0 | `_build_ycc_rgb_table` |  |
| 602FC0 | 15 | 600270 | `_start_pass_merged_upsample` |  |
| 602FE0 | C0 | 600290 | `_merged_2v_upsample` |  |
| 6030A0 | 38 | 600350 | `_merged_1v_upsample` |  |
| 6030E0 | 150 | 600390 | `_h2v1_merged_upsample` |  |
| 603230 | 21A | 6004E0 | `_h2v2_merged_upsample` |  |
| 603450 | 79 | 600700 | `_jinit_merged_upsampler` |  |
| 6034D0 | AA | 600780 | `_alloc_funny_pointers` |  |
| 603580 | 142 | 600830 | `_make_funny_pointers` |  |
| 6036D0 | D7 | 600980 | `_set_wraparound_pointers` |  |
| 6037B0 | A2 | 600A60 | `_set_bottom_pointers` |  |
| 603860 | 78 | 600B10 | `_start_pass_main` |  |
| 6038E0 | 6F | 600B90 | `_process_data_simple_main` |  |
| 603950 | 13F | 600C00 | `_process_data_context_main` |  |
| 603A90 | 29 | 600D40 | `_process_data_crank_post` |  |
| 603AC0 | C0 | 600D70 | `_jinit_d_main_controller` |  |
| 603B80 | FF | 600E30 | `_start_pass_dpost` |  |
| 603C80 | 79 | 600F30 | `_post_process_1pass` |  |
| 603D00 | A1 | 600FB0 | `_post_process_prepass` |  |
| 603DB0 | 97 | 601060 | `_post_process_2pass` |  |
| 603E50 | 8B | 601100 | `_jinit_d_post_controller` |  |
| 603EE0 | 21 | 6041A0 | `_res0_free_info` |  |
| 603F10 | 8F | 6041D0 | `_res0_free_look` |  |
| 603FA0 | 12 | 604260 | `_icount` |  |
| 603FC0 | 13B | 604280 | `_res0_unpack` |  |
| 604100 | 1E0 | 6043C0 | `_res0_look` |  |
| 6042E0 | 1E0 | 6045A0 | `__01inverse` |  |
| 6044C0 | 56 | 604780 | `_res0_inverse` |  |
| 604520 | 56 | 6047E0 | `_res1_inverse` |  |
| 604580 | 188 | 604840 | `_res2_inverse` |  |
| 604710 | 21 | 6049D0 | `_mapping0_free_info` |  |
| 604740 | 91 | 604A00 | `_mapping0_free_look` |  |
| 6047E0 | 149 | 604AA0 | `_mapping0_look` |  |
| 604930 | 1C8 | 604BF0 | `_mapping0_unpack` |  |
| 604B00 | 34B | 604DC0 | `_mapping0_inverse` |  |
| 604E50 | 21 | 605110 | `_floor1_free_info` |  |
| 604E80 | 21 | 605140 | `_floor1_free_look` |  |
| 604EB0 | E | 605170 | `_ilog` |  |
| 604EC0 | 22B | 605180 | `_floor1_unpack` |  |
| 6050F0 | 13 | 6053B0 | `_icomp` |  |
| 605110 | 1CA | 6053D0 | `_floor1_look` |  |
| 6052F0 | 43 | 6055B0 | `_render_point` |  |
| 605340 | D1 | 605600 | `_render_line` |  |
| 605420 | 2B0 | 6056E0 | `_floor1_inverse1` |  |
| 6056D0 | 106 | 605990 | `_floor1_inverse2` |  |
| 6057E0 | 75 | 605AA0 | `_toBARK` |  |
| 605860 | 3E9 | 605B20 | `_vorbis_lsp_to_curve` |  |
| 605C50 | 1E | 605F10 | `_floor0_free_info` |  |
| 605C70 | 47 | 605F30 | `_floor0_free_look` |  |
| 605CC0 | CB | 605F80 | `_floor0_unpack` |  |
| 605D90 | 13B | 606050 | `_floor0_look` |  |
| 605ED0 | 11E | 606190 | `_floor0_inverse1` |  |
| 605FF0 | 59 | 6062B0 | `_floor0_inverse2` |  |
| 606050 | 354 | 608650 | `_inflate_fast` |  |
| 6063B0 | 32F | 606310 | `_jpeg_fdct_float` |  |
| 6066E0 | 312 | 606640 | `_jpeg_fdct_islow` |  |
| 606A00 | 6CC | 606960 | `_jpeg_fdct_ifast` |  |
| 6070D0 | 319 | 607030 | `_jpeg_idct_4x4` |  |
| 6073F0 | 470 | 607350 | `_jpeg_idct_2x2` |  |
| 607860 | 3B | 6077C0 | `_jpeg_idct_1x1` |  |
| 6078A0 | 542 | 607800 | `_jpeg_idct_float` |  |
| 607DF0 | 3D9 | 607D50 | `_jpeg_idct_ifast` |  |
| 6081D0 | 51C | 608130 | `_jpeg_idct_islow` |  |
| 6086F0 | 81 | 6089B0 | `_mdct_butterfly_8` |  |
| 608780 | 110 | 608A40 | `_mdct_butterfly_16` |  |
| 608890 | 367 | 608B50 | `_mdct_butterfly_32` |  |
| 608C00 | C01 | 608EC0 | `_mdct_butterfly_generic` |  |
| 609810 | AE | 609AD0 | `_mdct_butterflies` |  |
| 6098C0 | 66F | 609B80 | `_mdct_bitreverse` |  |
| 609F30 | C2D | 60A1F0 | `_mdct_backward` |  |
| 60AB5D | 3E | 60AE1D | `std::_String_base::_Xlen` |  |
| 60AB9C | 3E | 60AE5C | `std::_String_base::_Xran` |  |
| 60ABDB | 5 | 60AE9B | `operator new[]` |  |
| 60ABE0 | 10F | 60B312 | `__Tolower` |  |
| 60ACEF | 5B | 60B421 | `__Getctype` |  |
| 60AD4A | 15 | 60AEE4 | `std::_Fac_node::~_Fac_node` |  |
| 60AD5F | 1C | 60AEF9 | `__Deletegloballocale` |  |
| 60AD7B | 2A | 60AF15 | `_tidy_global` |  |
| 60ADA5 | 6 | 60AF3F | `std::locale::_Getgloballocale` |  |
| 60ADAB | 25 | 60AF45 | `std::locale::_Setgloballocale` |  |
| 60ADD0 | 60 | 60AF6A | `std::locale::_Locimp::_Locimp_dtor` |  |
| 60AE30 | 43 | 60AFCA | `__Fac_tidy` |  |
| 60AE73 | 39 | 60B00D | `std::locale::facet::facet_Register` |  |
| 60AEAC | 23 | 60B046 | `std::_Locinfo::_Locinfo_dtor` |  |
| 60AECF | 9A | 60B069 | `std::locale::_Init` |  |
| 60AF69 | 4A | 60B103 | `std::_Locinfo::_Locinfo_ctor` |  |
| 60AFB3 | 2F | 60B522 | `std::_Init_locks::_Init_locks` |  |
| 60AFE2 | 29 | 60B551 | `std::_Init_locks::~_Init_locks` |  |
| 60B00B | 21 | 60B57A | `std::_Lockit::_Lockit` |  |
| 60B02C | 12 | 60B59B | `std::_Lockit::~_Lockit` |  |
| 60B03E | 81 | 60B6C1 | `__Wcrtomb` |  |
| 60B0BF | 14 | 60B742 | `__Getcvt` |  |
| 60B0D3 | 18 | 60AEA0 | `std::_Mutex::_Mutex` |  |
| 60B0EB | 15 | 60AEB8 | `std::_Mutex::~_Mutex` |  |
| 60B100 | 9 | 60AECD | `std::_Mutex::_Lock` |  |
| 60B109 | 9 | 60AED6 | `std::_Mutex::_Unlock` |  |
| 60B112 | 114 | 60B5AD | `__Toupper` |  |
| 60B226 | 5 | 60AEDF | `std::uncaught_exception` |  |
| 60B22B | B5 | 60B14D | `std::_Xfsopen` |  |
| 60B2E0 | B5 | 60B202 | `std::_Fiopen` |  |
| 60B395 | 5B | 60B2B7 | `std::_Fiopen` |  |
| 60B3F0 | 22 | 60B47C | `std::ios_base::_Callfns` |  |
| 60B412 | 46 | 60B49E | `std::ios_base::_Tidy` |  |
| 60B458 | 3E | 60B4E4 | `std::ios_base::_Ios_base_dtor` |  |
| 60B496 | 19 | 60B756 | `std::bad_alloc::bad_alloc` |  |
| 60B4AF | 1F | 60B76F | `std::ctype<char>::ctype<char>` |  |
| 60B4CE | E5 | 60B78E | `std::locale::_Locimp::_Locimp_Addfac` |  |
| 60B5B3 | 21 | 60B873 | `std::num_get<char>::num_get<char>` |  |
| 60B5D4 | 21 | 60B894 | `std::num_put<char>::num_put<char>` |  |
| 60B5F5 | 24 | 60B8B5 | `std::istreambuf_iterator<char, std::char_traits<char>>::_Inc` |  |
| 60B619 | 26 | 60B8D9 | `std::istreambuf_iterator<char, std::char_traits<char>>::_Peek` |  |
| 60B63F | 42 | 60B8FF | `std::istreambuf_iterator<char, std::char_traits<char>>::equal` |  |
| 60B681 | 33 | 60B941 | `std::numpunct<char>::numpunct<char>` |  |
| 60B6B4 | 13 | 60B974 | `std::istreambuf_iterator<char, std::char_traits<char>>::operator*` |  |
| 60B6C7 | 150 | 60B987 | `std::_Getloctxt<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |  |
| 60B817 | 85 | 60BAD7 | `std::_Locinfo::_Locinfo_Addcats` |  |
| 60B89C | 54 | 60BB5C | `std::num_get<char>::num_get<char>` |  |
| 60B8F0 | 35 | 60BBB0 | `std::_Locinfo::_Locinfo_ctor` |  |
| 60B925 | 43 | 60BBE5 | `std::num_get<char>::_Getcat` |  |
| 60B968 | 99 | 60BC28 | `std::use_facet<std::num_get<char>>` |  |
| 60BA01 | 263 | 60BCC1 | `std::locale::_Locimp::_Makeloc` |  |
| 60BC64 | 2C3 | 60BF24 | `std::num_get<char>::_Getifld` |  |
| 60BF27 | 44F | 60C1E7 | `std::num_get<char>::_Getffld` |  |
| 60C376 | 19A | 60C636 | `std::num_get<char>::do_get` |  |
| 60C510 | CC | 60C7D0 | `std::num_get<char>::do_get` |  |
| 60C5DC | C8 | 60C89C | `std::num_get<char>::do_get` |  |
| 60C6A4 | AB | 60C964 | `std::num_get<char>::do_get` |  |
| 60C74F | AB | 60CA0F | `std::num_get<char>::do_get` |  |
| 60C7FA | A3 | 60CABA | `std::num_get<char>::do_get` |  |
| 60C89D | A3 | 60CB5D | `std::num_get<char>::do_get` |  |
| 60C940 | A5 | 60CC00 | `std::num_get<char>::do_get` |  |
| 60C9E5 | A5 | 60CCA5 | `std::num_get<char>::do_get` |  |
| 60CA8A | A5 | 60CD4A | `std::num_get<char>::do_get` |  |
| 60CB2F | B7 | 60CDEF | `std::num_get<char>::do_get` |  |
| 60CBE6 | 20 | 60CED2 | `_Atexit` |  |
| 60CC06 | 25 | 60CEF2 | `_Init_atexit::~_Init_atexit` |  |
| 60CC2B | B | 60CEA6 | `__Mtxinit` |  |
| 60CC36 | B | 60CEB1 | `__Mtxdst` |  |
| 60CC41 | B | 60CEBC | `__Mtxlock` |  |
| 60CC4C | B | 60CEC7 | `__Mtxunlock` |  |
| 60CC57 | 40 | 60CF17 | `__CreateLocForCP` |  |
| 60CC97 | 92 | 60CF57 | `__GetLocaleForCP` |  |
| 60CD29 | 3E | 60CFE9 | `__ReleaseCPLocHash` |  |
| 60CD67 | 13 | 60D027 | `__InitCPLocHash` |  |
| 60CD7A | 171 | 60D03A | `__Mbrtowc` |  |
| 60CEEB | 9 | 60D1AB | `std::_Timevec::~_Timevec` |  |
| 60CEF4 | 18 | 60D1B4 | `std::_Locinfo::_Gettnames` |  |
| 60CF0C | 2C | 60D1CC | `std::_Maklocchr<wchar_t>` |  |
| 60CF38 | 9A | 60D1F8 | `std::_Maklocstr<wchar_t>` |  |
| 60CFD2 | 32 | 60D292 | `std::ctype<unsigned short>::_Init` |  |
| 60D004 | 7 | 60D2C4 | `std::time_base::~time_base` |  |
| 60D00B | 20 | 60D2CB | `std::numpunct<unsigned short>::_Tidy` |  |
| 60D02B | 33 | 60D32A | `std::time_put<unsigned short>::_Init` |  |
| 60D05E | 4A | 60D35D | `std::_Mpunct<unsigned short>::_Makpat` |  |
| 60D0A8 | 21 | 60D3A7 | `std::codecvt<wchar_t, char, int>::codecvt<wchar_t, char, int>` |  |
| 60D0C9 | 94 | 60D4BA | `std::codecvt<wchar_t, char, int>::do_unshift` |  |
| 60D15D | 3 | 60D679 | `std::codecvt<unsigned short, char, int>::do_always_noconv` |  |
| 60D160 | 21 | 60D5C4 | `std::codecvt<unsigned short, char, int>::codecvt<unsigned short, char, int>` |  |
| 60D181 | 94 | 60D5E5 | `std::codecvt<unsigned short, char, int>::do_in` |  |
| 60D215 | F2 | 60D3C8 | `std::codecvt<wchar_t, char, int>::do_out` |  |
| 60D307 | 6F | 60D54E | `std::codecvt<wchar_t, char, int>::do_length` |  |
| 60D376 | 4 | 60D5BD | `std::codecvt<wchar_t, char, int>::do_max_length` |  |
| 60D37A | 1F | 60D67C | `std::ctype<wchar_t>::ctype<wchar_t>` |  |
| 60D399 | 20 | 60D69B | `std::ctype<wchar_t>::~ctype<wchar_t>` |  |
| 60D3B9 | 1B | 60D853 | `std::ctype<unsigned short>::do_is` |  |
| 60D3D4 | 2C | 60D6BB | `std::ctype<wchar_t>::do_scan_is` |  |
| 60D400 | 2D | 60D880 | `std::ctype<unsigned short>::do_tolower` |  |
| 60D42D | 2D | 60D713 | `std::ctype<wchar_t>::do_toupper` |  |
| 60D45A | 34 | 60D740 | `std::ctype<wchar_t>::_Dowiden` |  |
| 60D48E | 5 | 60D774 | `std::ctype<wchar_t>::do_widen` |  |
| 60D493 | 45 | 60D795 | `std::ctype<wchar_t>::_Do_narrow_s` |  |
| 60D4D8 | 1C | 60D7DA | `` std::ctype<wchar_t>::`scalar deleting destructor' `` |  |
| 60D4F4 | 1F | 60D7F6 | `std::ctype<unsigned short>::ctype<unsigned short>` |  |
| 60D513 | 20 | 60D815 | `std::ctype<unsigned short>::~ctype<unsigned short>` |  |
| 60D533 | 1E | 60D835 | `std::ctype<unsigned short>::do_is` |  |
| 60D551 | 2C | 60D6E7 | `std::ctype<wchar_t>::do_scan_not` |  |
| 60D57D | 12 | 60D86E | `std::ctype<unsigned short>::do_tolower` |  |
| 60D58F | 12 | 60D8AD | `std::ctype<unsigned short>::do_toupper` |  |
| 60D5A1 | 1C | 60D779 | `std::ctype<wchar_t>::do_widen` |  |
| 60D5BD | 41 | 60D8BF | `std::ctype<unsigned short>::_Do_widen_s` |  |
| 60D5FE | 46 | 60D900 | `std::ctype<unsigned short>::_Donarrow` |  |
| 60D644 | 5 | 60D946 | `std::ctype<unsigned short>::do_narrow` |  |
| 60D649 | 21 | 60D94B | `std::ctype<unsigned short>::do_narrow` |  |
| 60D66A | 1C | 60D96C | `` std::ctype<unsigned short>::`scalar deleting destructor' `` |  |
| 60D686 | 23 | 60D988 | `std::time_put<wchar_t>::time_put<wchar_t>` |  |
| 60D6A9 | 1A | 60D9AB | `std::time_put<wchar_t>::~time_put<wchar_t>` |  |
| 60D6C3 | 1C | 60D9C5 | `` std::time_put<wchar_t>::`scalar deleting destructor' `` |  |
| 60D6DF | 21 | 60D9E1 | `std::num_get<wchar_t>::num_get<wchar_t>` |  |
| 60D700 | 21 | 60DA2A | `std::num_put<wchar_t>::num_put<wchar_t>` |  |
| 60D721 | 5B | 60DA4B | `std::num_put<wchar_t>::_Ffmt` |  |
| 60D77C | 21 | 60DB1A | `std::collate<wchar_t>::collate<wchar_t>` |  |
| 60D79D | 1F | 60DB3B | `std::collate<wchar_t>::do_compare` |  |
| 60D7BC | 1B | 60DCF3 | `std::collate<unsigned short>::do_hash` |  |
| 60D7D7 | 38 | 60DD2B | `std::_String_const_iterator<unsigned short>::operator*` |  |
| 60D80F | 21 | 60DB5A | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |  |
| 60D830 | 2C | 60DB7B | `std::_String_const_iterator<wchar_t>::operator==` |  |
| 60D85C | 21 | 60DBA7 | `std::money_put<wchar_t>::money_put<wchar_t>` |  |
| 60D87D | 16 | 60DBC8 | `std::_Mpunct<wchar_t>::~_Mpunct<wchar_t>` |  |
| 60D893 | 5 | 60E71E | `std::numpunct<unsigned short>::do_thousands_sep` |  |
| 60D898 | C | 60DF6E | `std::_Mpunct<unsigned short>::do_pos_format` |  |
| 60D8A4 | 21 | 60DBE7 | `std::num_get<unsigned short>::num_get<unsigned short>` |  |
| 60D8C5 | 1C | 60DC08 | `std::char_traits<unsigned short>::_Copy_s` |  |
| 60D8E1 | 28 | 60DA02 | `std::_Maklocbyte<wchar_t>` |  |
| 60D909 | 4C | 60DC24 | `std::_Allocate<unsigned short>` |  |
| 60D956 | 24 | 60DC71 | `std::basic_streambuf<unsigned short>::sgetc` |  |
| 60D97A | 21 | 60DC95 | `std::num_put<unsigned short>::num_put<unsigned short>` |  |
| 60D99B | 1C | 60DCB6 | `std::char_traits<unsigned short>::_Move_s` |  |
| 60D9B7 | 1D | 60DD0E | `` std::collate<unsigned short>::`scalar deleting destructor' `` |  |
| 60D9D4 | 74 | 60DAA6 | `std::num_put<wchar_t>::_Ifmt` |  |
| 60DA48 | 21 | 60DCD2 | `std::collate<unsigned short>::collate<unsigned short>` |  |
| 60DA69 | 50 | 60DD63 | `std::_String_const_iterator<unsigned short>::_String_const_iterator<unsigned short>` |  |
| 60DAB9 | 41 | 60DDB3 | `std::_LStrcoll<unsigned short>` |  |
| 60DAFA | 32 | 60DDF4 | `std::_LStrxfrm<unsigned short>` |  |
| 60DB2C | 1F | 60DE26 | `std::collate<unsigned short>::do_compare` |  |
| 60DB4B | 6 | 618C9C | `std::messages<char>::do_open` |  |
| 60DB51 | 21 | 60DE48 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |  |
| 60DB72 | 3B | 60DE69 | `std::_String_const_iterator<unsigned short>::operator++` |  |
| 60DBAD | 21 | 60DEA4 | `std::money_put<unsigned short>::money_put<unsigned short>` |  |
| 60DBCE | 35 | 60DEC5 | `std::wstring::_Inside` |  |
| 60DC03 | 5E | 60DEFA | `std::_String_const_iterator<unsigned short>::operator+=` |  |
| 60DC61 | 16 | 60DF58 | `std::_Mpunct<unsigned short>::~_Mpunct<unsigned short>` |  |
| 60DC77 | 5 | 60DBDE | `std::_Mpunct<wchar_t>::do_decimal_point` |  |
| 60DC7C | 4 | 60DBE3 | `std::_Mpunct<wchar_t>::do_frac_digits` |  |
| 60DC80 | 23 | 60DF7A | `std::time_put<unsigned short>::time_put<unsigned short>` |  |
| 60DCA3 | 1A | 60DF9D | `std::time_put<unsigned short>::~time_put<unsigned short>` |  |
| 60DCBD | 1C | 60DFB7 | `` std::time_put<unsigned short>::`scalar deleting destructor' `` |  |
| 60DCD9 | 1C | 60DFD3 | `` std::_Mpunct<wchar_t>::`vector deleting destructor' `` |  |
| 60DCF5 | 1C | 60DFEF | `` std::_Mpunct<unsigned short>::`scalar deleting destructor' `` |  |
| 60DD11 | 31 | 60E00B | `std::basic_streambuf<wchar_t>::sbumpc` |  |
| 60DD42 | 3C | 60E03C | `std::basic_streambuf<wchar_t>::sputc` |  |
| 60DD7E | 23 | 60E078 | `std::ostreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::operator=` |  |
| 60DDA1 | C8 | 60E09B | `std::numpunct<wchar_t>::_Init` |  |
| 60DE7B | C8 | 60E175 | `std::numpunct<unsigned short>::_Init` |  |
| 60DF55 | 28 | 60E24F | `std::wstring::operator[]` |  |
| 60DF7D | 45 | 60E3E7 | `std::num_put<unsigned short>::_Putc` |  |
| 60DFC2 | 2A | 60E42C | `std::money_put<unsigned short>::_Rep` |  |
| 60DFEC | 123 | 60E2B2 | `std::_Mpunct<wchar_t>::_Init` |  |
| 60E121 | 3B | 60E277 | `std::money_put<wchar_t>::_Put` |  |
| 60E15C | 4B | 60E456 | `std::wstring::_Chassign` |  |
| 60E1A7 | 1D | 60E4A1 | `std::wstring::_Eos` |  |
| 60E1C4 | 123 | 60E4BE | `std::_Mpunct<unsigned short>::_Init` |  |
| 60E2F9 | 25 | 60E5F3 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::_Inc` |  |
| 60E31E | 2C | 60E618 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::_Peek` |  |
| 60E34A | 42 | 60E644 | `std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>::equal` |  |
| 60E38C | 33 | 60E686 | `std::numpunct<wchar_t>::numpunct<wchar_t>` |  |
| 60E3BF | 16 | 60E6B9 | `std::numpunct<wchar_t>::~numpunct<wchar_t>` |  |
| 60E3D5 | 1C | 60E6CF | `` std::numpunct<wchar_t>::`scalar deleting destructor' `` |  |
| 60E3F1 | 33 | 60E6EB | `std::numpunct<unsigned short>::numpunct<unsigned short>` |  |
| 60E424 | 16 | 60E723 | `std::numpunct<unsigned short>::~numpunct<unsigned short>` |  |
| 60E43A | 1C | 60E739 | `` std::numpunct<unsigned short>::`scalar deleting destructor' `` |  |
| 60E456 | 34 | 60E755 | `std::num_put<wchar_t>::_Put` |  |
| 60E48A | 2A | 60E789 | `std::num_put<wchar_t>::_Rep` |  |
| 60E4B4 | 39 | 60E7B3 | `std::_Mpunct<wchar_t>::_Mpunct<wchar_t>` |  |
| 60E4ED | 20 | 60E7EC | `std::wstring::begin` |  |
| 60E50D | 39 | 60E80C | `std::_Mpunct<unsigned short>::_Mpunct<unsigned short>` |  |
| 60E546 | 14 | 60E845 | `std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>::operator*` |  |
| 60E55A | 95 | 60E859 | `std::num_put<wchar_t>::_Putgrouped` |  |
| 60E5EF | 80 | 60E8EE | `std::wstring::erase` |  |
| 60E66F | 26 | 60E96E | `std::wstring::end` |  |
| 60E695 | 4B | 60E994 | `std::wstring::_Tidy` |  |
| 60E6E0 | 30 | 60E9DF | `std::_String_iterator<wchar_t>::operator-` |  |
| 60E710 | 2D | 60EA0F | `std::_String_iterator<unsigned short>::operator+` |  |
| 60E73D | 30 | 60EA3C | `std::_String_iterator<unsigned short>::operator-` |  |
| 60E76D | 60 | 60EA6C | `std::wstring::_Copy` |  |
| 60E854 | 1E | 60EB53 | `std::moneypunct<wchar_t, 0>::moneypunct<wchar_t, 0>` |  |
| 60E872 | 22 | 60EB71 | `` std::moneypunct<wchar_t, 0>::`vector deleting destructor' `` |  |
| 60E894 | 1E | 60EB93 | `std::moneypunct<wchar_t, 1>::moneypunct<wchar_t, 1>` |  |
| 60E8B2 | 22 | 60EBB1 | `` std::moneypunct<wchar_t, 1>::`vector deleting destructor' `` |  |
| 60E8D4 | 1E | 60EBD3 | `std::moneypunct<unsigned short, 0>::moneypunct<unsigned short, 0>` |  |
| 60E8F2 | 22 | 60EBF1 | `` std::moneypunct<unsigned short, 0>::`vector deleting destructor' `` |  |
| 60E914 | 1E | 60EC13 | `std::moneypunct<unsigned short, 1>::moneypunct<unsigned short, 1>` |  |
| 60E932 | 22 | 60EC31 | `` std::moneypunct<unsigned short, 1>::`scalar deleting destructor' `` |  |
| 60E954 | 15 | 60EC53 | `std::wstring::wstring` |  |
| 60E969 | A | 60EC68 | `std::wstring::~wstring` |  |
| 60E973 | 17 | 60EDAA | `std::numpunct<unsigned short>::truename` |  |
| 60E98A | 17 | 60EC72 | `std::_Mpunct<wchar_t>::grouping` |  |
| 60E9A1 | 61 | 60EC89 | `std::wstring::_Grow` |  |
| 60EA02 | 17 | 60ECEA | `std::_Mpunct<unsigned short>::curr_symbol` |  |
| 60EA19 | 17 | 618FED | `std::_Mpunct<char>::negative_sign` |  |
| 60EA30 | A9 | 60ED01 | `std::wstring::append` |  |
| 60EAD9 | 4E | 60EDC1 | `std::wstring::append` |  |
| 60EB27 | 3D | 5C4770 | `std::wstring::assign` | 不同 |
| 60EB64 | 9E | 60EE0F | `std::wstring::insert` |  |
| 60EC02 | 24 | 60EEAD | `std::wstring::resize` |  |
| 60EC26 | 93 | 60EED1 | `std::wstring::assign` |  |
| 60ECB9 | 74 | 60EF64 | `std::wstring::assign` |  |
| 60ED2D | 1D | 60EFD8 | `std::wstring::assign` |  |
| 60ED4A | 3D | 60EFF5 | `std::wstring::assign` |  |
| 60ED87 | 9E | 60F032 | `std::wstring::insert` |  |
| 60EE25 | 24 | 60F0D0 | `std::wstring::resize` |  |
| 60EE49 | 161 | 60F0F4 | `std::_Getloctxt<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |  |
| 60EFAA | 161 | 60F255 | `std::_Getloctxt<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |  |
| 60F10B | 147 | 60F3B6 | `std::time_put<wchar_t>::do_put` |  |
| 60F252 | 147 | 60F4FD | `std::time_put<unsigned short>::do_put` |  |
| 60F399 | 26 | 60F644 | `std::wstring::wstring` |  |
| 60F3BF | 26 | 60F66A | `std::wstring::wstring` |  |
| 60F3E5 | 22 | 60F690 | `std::wstring::wstring` |  |
| 60F407 | 26 | 60F6B2 | `std::wstring::wstring` |  |
| 60F42D | 26 | 60F6D8 | `std::wstring::wstring` |  |
| 60F453 | AE | 60F718 | `std::collate<wchar_t>::do_transform` |  |
| 60F501 | 1A | 60F7C6 | `std::messages<wchar_t>::do_get` |  |
| 60F51B | 1A | 60F6FE | `std::numpunct<wchar_t>::do_falsename` |  |
| 60F535 | 1A | 60F7E0 | `std::_Mpunct<wchar_t>::do_positive_sign` |  |
| 60F54F | 1A | 60F7FA | `std::_Mpunct<wchar_t>::do_negative_sign` |  |
| 60F569 | 1A | 6191BE | `std::_Mpunct<char>::do_grouping` |  |
| 60F583 | 1A | 60F8F6 | `std::_Mpunct<unsigned short>::do_curr_symbol` |  |
| 60F59D | AE | 60F82E | `std::collate<unsigned short>::do_transform` |  |
| 60F64B | 1A | 60F8DC | `std::messages<unsigned short>::do_get` |  |
| 60F665 | 1A | 60F814 | `std::numpunct<unsigned short>::do_truename` |  |
| 60F67F | 1A | 60F910 | `std::_Mpunct<unsigned short>::do_negative_sign` |  |
| 60F699 | 3D | 60F92A | `std::_Locinfo::_Getdays` |  |
| 60F6D6 | 3D | 60F967 | `std::_Locinfo::_Getmonths` |  |
| 60F713 | 54 | 60F9A4 | `std::codecvt<wchar_t, char, int>::codecvt<wchar_t, char, int>` |  |
| 60F767 | 43 | 60F9F8 | `std::codecvt<wchar_t, char, int>::_Getcat` |  |
| 60F7AA | 54 | 60FA3B | `std::codecvt<unsigned short, char, int>::codecvt<unsigned short, char, int>` |  |
| 60F7FE | 43 | 60FA8F | `std::codecvt<unsigned short, char, int>::_Getcat` |  |
| 60F841 | 57 | 60FAD2 | `std::ctype<wchar_t>::ctype<wchar_t>` |  |
| 60F898 | 43 | 60FB29 | `std::ctype<wchar_t>::_Getcat` |  |
| 60F8DB | 57 | 60FB6C | `std::ctype<unsigned short>::ctype<unsigned short>` |  |
| 60F932 | 43 | 60FBC3 | `std::ctype<unsigned short>::_Getcat` |  |
| 60F975 | 5F | 60FC06 | `std::time_put<wchar_t>::time_put<wchar_t>` |  |
| 60F9D4 | 54 | 60FC65 | `std::num_get<wchar_t>::num_get<wchar_t>` |  |
| 60FA28 | 54 | 60FCB9 | `std::num_put<wchar_t>::num_put<wchar_t>` |  |
| 60FA7C | 91 | 60FD0D | `std::numpunct<wchar_t>::numpunct<wchar_t>` |  |
| 60FB0D | 54 | 60FD9E | `std::collate<wchar_t>::collate<wchar_t>` |  |
| 60FB61 | 49 | 60FDF2 | `std::messages<wchar_t>::messages<wchar_t>` |  |
| 60FBAA | 54 | 60FE3B | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |  |
| 60FBFE | 54 | 60FE8F | `std::money_put<wchar_t>::money_put<wchar_t>` |  |
| 60FC52 | 65 | 60FEE3 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Init` |  |
| 60FCC9 | 54 | 60FF5A | `std::num_get<unsigned short>::num_get<unsigned short>` |  |
| 60FD1D | 54 | 60FFAE | `std::num_put<unsigned short>::num_put<unsigned short>` |  |
| 60FD71 | 91 | 610002 | `std::numpunct<unsigned short>::numpunct<unsigned short>` |  |
| 60FE02 | 54 | 610093 | `std::collate<unsigned short>::collate<unsigned short>` |  |
| 60FE56 | 49 | 6100E7 | `std::messages<unsigned short>::messages<unsigned short>` |  |
| 60FE9F | 54 | 610130 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |  |
| 60FEF3 | 54 | 610184 | `std::money_put<unsigned short>::money_put<unsigned short>` |  |
| 60FF47 | 65 | 6101D8 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Init` |  |
| 60FFBE | 5F | 61024F | `std::time_put<unsigned short>::time_put<unsigned short>` |  |
| 61001D | 65 | 6102AE | `std::_Mpunct<wchar_t>::_Mpunct<wchar_t>` |  |
| 610082 | 65 | 610313 | `std::_Mpunct<unsigned short>::_Mpunct<unsigned short>` |  |
| 6100E7 | 99 | 610378 | `std::use_facet<std::ctype<wchar_t>>` |  |
| 610180 | 99 | 610411 | `std::use_facet<std::ctype<unsigned short>>` |  |
| 610219 | 99 | 6104AA | `std::use_facet<std::codecvt<wchar_t, char, int>>` |  |
| 6102B2 | 99 | 610543 | `std::use_facet<std::codecvt<unsigned short, char, int>>` |  |
| 61034B | 43 | 6105DC | `std::time_put<wchar_t>::_Getcat` |  |
| 61038E | 43 | 61061F | `std::num_get<wchar_t>::_Getcat` |  |
| 6103D1 | 43 | 610662 | `std::num_put<wchar_t>::_Getcat` |  |
| 610414 | 43 | 6106A5 | `std::numpunct<wchar_t>::_Getcat` |  |
| 610457 | 43 | 6106E8 | `std::collate<wchar_t>::_Getcat` |  |
| 61049A | 43 | 61072B | `std::messages<wchar_t>::_Getcat` |  |
| 6104DD | 43 | 61076E | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getcat` |  |
| 610520 | 43 | 6107B1 | `std::money_put<wchar_t>::_Getcat` |  |
| 610563 | 33 | 6107F4 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |  |
| 610596 | 35 | 610860 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::get_year` |  |
| 6105CB | 16 | 610895 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::~time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |  |
| 6105E1 | 1C | 6108AB | `` std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::`scalar deleting destructor' `` |  |
| 6105FD | 195 | 6108C7 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getint` |  |
| 610792 | 6D | 610A5C | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_year` |  |
| 6107FF | 3F | 610AC9 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_weekday` |  |
| 61083E | 3F | 610B08 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get_monthname` |  |
| 61087D | 43 | 610B47 | `std::num_get<unsigned short>::_Getcat` |  |
| 6108C0 | 43 | 610B8A | `std::num_put<unsigned short>::_Getcat` |  |
| 610903 | 43 | 610BCD | `std::numpunct<unsigned short>::_Getcat` |  |
| 610946 | 43 | 610C10 | `std::collate<unsigned short>::_Getcat` |  |
| 610989 | 43 | 610C53 | `std::messages<unsigned short>::_Getcat` |  |
| 6109CC | 43 | 610C96 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getcat` |  |
| 610A0F | 43 | 610CD9 | `std::money_put<unsigned short>::_Getcat` |  |
| 610A52 | 33 | 610D1C | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |  |
| 610A85 | 4 | 610827 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_date_order` |  |
| 610A89 | 16 | 610D4F | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::~time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |  |
| 610A9F | 1C | 610D65 | `` std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::`scalar deleting destructor' `` |  |
| 610ABB | D3 | 610D81 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_time` |  |
| 610B8E | 489 | 610E54 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_date` |  |
| 611017 | 3F | 6112DD | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_weekday` |  |
| 611056 | 3F | 61131C | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get_monthname` |  |
| 611095 | 43 | 61135B | `std::time_put<unsigned short>::_Getcat` |  |
| 6110D8 | 1A | 61139E | `std::moneypunct<wchar_t, 0>::moneypunct<wchar_t, 0>` |  |
| 6110F2 | 1A | 6113B8 | `std::moneypunct<wchar_t, 1>::moneypunct<wchar_t, 1>` |  |
| 61110C | 5F | 6113D2 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` |  |
| 61116B | 1A | 611431 | `std::moneypunct<unsigned short, 0>::moneypunct<unsigned short, 0>` |  |
| 611185 | 1A | 61144B | `std::moneypunct<unsigned short, 1>::moneypunct<unsigned short, 1>` |  |
| 61119F | 5F | 611465 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` |  |
| 6111FE | 99 | 6114C4 | `std::use_facet<std::num_get<wchar_t>>` |  |
| 611297 | 99 | 61155D | `std::use_facet<std::num_put<wchar_t>>` |  |
| 611330 | 99 | 6115F6 | `std::use_facet<std::numpunct<wchar_t>>` |  |
| 6113C9 | 99 | 61168F | `std::use_facet<std::collate<wchar_t>>` |  |
| 611462 | 99 | 611728 | `std::use_facet<std::messages<wchar_t>>` |  |
| 6114FB | 99 | 6117C1 | `std::use_facet<std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>>` |  |
| 611594 | 99 | 61185A | `std::use_facet<std::money_put<wchar_t>>` |  |
| 61162D | 99 | 6118F3 | `std::use_facet<std::time_put<wchar_t>>` |  |
| 6116C6 | 99 | 61198C | `std::use_facet<std::num_get<unsigned short>>` |  |
| 61175F | 99 | 611A25 | `std::use_facet<std::num_put<unsigned short>>` |  |
| 6117F8 | 99 | 611ABE | `std::use_facet<std::numpunct<unsigned short>>` |  |
| 611891 | 99 | 611B57 | `std::use_facet<std::collate<unsigned short>>` |  |
| 61192A | 99 | 611BF0 | `std::use_facet<std::messages<unsigned short>>` |  |
| 6119C3 | 99 | 611C89 | `std::use_facet<std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>>` |  |
| 611A5C | 99 | 611D22 | `std::use_facet<std::money_put<unsigned short>>` |  |
| 611AF5 | 99 | 611DBB | `std::use_facet<std::time_put<unsigned short>>` |  |
| 611B8E | 16E | 611E54 | `std::num_put<wchar_t>::do_put` |  |
| 611CFC | 43 | 611FC2 | `std::moneypunct<wchar_t, 0>::_Getcat` |  |
| 611D3F | 43 | 612005 | `std::moneypunct<wchar_t, 1>::_Getcat` |  |
| 611D82 | 43 | 612048 | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getcat` |  |
| 611DC5 | 16E | 61208B | `std::num_put<unsigned short>::do_put` |  |
| 611F33 | 43 | 6121F9 | `std::moneypunct<unsigned short, 0>::_Getcat` |  |
| 611F76 | 43 | 61223C | `std::moneypunct<unsigned short, 1>::_Getcat` |  |
| 611FB9 | 43 | 61227F | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getcat` |  |
| 611FFC | 349 | 6122C2 | `std::num_get<wchar_t>::_Getifld` |  |
| 612345 | 545 | 61260B | `std::num_get<wchar_t>::_Getffld` |  |
| 61288A | 472 | 612B50 | `std::num_put<wchar_t>::_Fput` |  |
| 612CFC | 1EF | 612FC2 | `std::num_put<wchar_t>::_Iput` |  |
| 612EEB | 349 | 6131B1 | `std::num_get<unsigned short>::_Getifld` |  |
| 613234 | 545 | 6134FA | `std::num_get<unsigned short>::_Getffld` |  |
| 613779 | 472 | 613A3F | `std::num_put<unsigned short>::_Fput` |  |
| 613BEB | 1EF | 613EB1 | `std::num_put<unsigned short>::_Iput` |  |
| 613DDA | 99 | 6140A0 | `std::use_facet<std::moneypunct<wchar_t, 0>>` |  |
| 613E73 | 99 | 614139 | `std::use_facet<std::moneypunct<wchar_t, 1>>` |  |
| 613F0C | 99 | 6141D2 | `std::use_facet<std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>>` |  |
| 613FA5 | 99 | 61426B | `std::use_facet<std::moneypunct<unsigned short, 0>>` |  |
| 61403E | 99 | 614304 | `std::use_facet<std::moneypunct<unsigned short, 1>>` |  |
| 6140D7 | 99 | 61439D | `std::use_facet<std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>>` |  |
| 614170 | 518 | 614436 | `std::locale::_Locimp::_Makewloc` |  |
| 614688 | 518 | 61494E | `std::locale::_Locimp::_Makeushloc` |  |
| 614BA0 | 19A | 614E66 | `std::num_get<wchar_t>::do_get` |  |
| 614D3A | CC | 615000 | `std::num_get<wchar_t>::do_get` |  |
| 614E06 | C8 | 6150CC | `std::num_get<wchar_t>::do_get` |  |
| 614ECE | AB | 615194 | `std::num_get<wchar_t>::do_get` |  |
| 614F79 | AB | 61523F | `std::num_get<wchar_t>::do_get` |  |
| 615024 | A3 | 6152EA | `std::num_get<wchar_t>::do_get` |  |
| 6150C7 | A3 | 61538D | `std::num_get<wchar_t>::do_get` |  |
| 61516A | A5 | 615430 | `std::num_get<wchar_t>::do_get` |  |
| 61520F | A5 | 6154D5 | `std::num_get<wchar_t>::do_get` |  |
| 6152B4 | A5 | 61557A | `std::num_get<wchar_t>::do_get` |  |
| 615359 | B7 | 61561F | `std::num_get<wchar_t>::do_get` |  |
| 615410 | 77 | 6156D6 | `std::num_put<wchar_t>::do_put` |  |
| 615487 | 77 | 61574D | `std::num_put<wchar_t>::do_put` |  |
| 6154FE | 7A | 6157C4 | `std::num_put<wchar_t>::do_put` |  |
| 615578 | 7A | 61583E | `std::num_put<wchar_t>::do_put` |  |
| 6155F2 | 165 | 6158B8 | `std::num_put<wchar_t>::do_put` |  |
| 615757 | 15D | 615A1D | `std::num_put<wchar_t>::do_put` |  |
| 6158B4 | 66 | 615B7A | `std::num_put<wchar_t>::do_put` |  |
| 61591A | 19A | 615BE0 | `std::num_get<unsigned short>::do_get` |  |
| 615AB4 | CC | 615D7A | `std::num_get<unsigned short>::do_get` |  |
| 615B80 | C8 | 615E46 | `std::num_get<unsigned short>::do_get` |  |
| 615C48 | AB | 615F0E | `std::num_get<unsigned short>::do_get` |  |
| 615CF3 | AB | 615FB9 | `std::num_get<unsigned short>::do_get` |  |
| 615D9E | A3 | 616064 | `std::num_get<unsigned short>::do_get` |  |
| 615E41 | A3 | 616107 | `std::num_get<unsigned short>::do_get` |  |
| 615EE4 | A5 | 6161AA | `std::num_get<unsigned short>::do_get` |  |
| 615F89 | A5 | 61624F | `std::num_get<unsigned short>::do_get` |  |
| 61602E | A5 | 6162F4 | `std::num_get<unsigned short>::do_get` |  |
| 6160D3 | B7 | 616399 | `std::num_get<unsigned short>::do_get` |  |
| 61618A | 77 | 616450 | `std::num_put<unsigned short>::do_put` |  |
| 616201 | 77 | 6164C7 | `std::num_put<unsigned short>::do_put` |  |
| 616278 | 7A | 61653E | `std::num_put<unsigned short>::do_put` |  |
| 6162F2 | 7A | 6165B8 | `std::num_put<unsigned short>::do_put` |  |
| 61636C | 165 | 616632 | `std::num_put<unsigned short>::do_put` |  |
| 6164D1 | 15D | 616797 | `std::num_put<unsigned short>::do_put` |  |
| 61662E | 66 | 6168F4 | `std::num_put<unsigned short>::do_put` |  |
| 616694 | 800 | 61695A | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::_Getmfld` |  |
| 616E94 | 59A | 61715A | `std::money_put<wchar_t>::_Putmfld` |  |
| 61742E | 800 | 6176F4 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Getmfld` |  |
| 617C2E | 59A | 617EF4 | `std::money_put<unsigned short>::_Putmfld` |  |
| 6181C8 | 155 | 61848E | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get` |  |
| 61831D | 7C | 6185E3 | `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::do_get` |  |
| 618399 | 12E | 61865F | `std::money_put<wchar_t>::do_put` |  |
| 6184C7 | DB | 61878D | `std::money_put<wchar_t>::do_put` |  |
| 6185A2 | 155 | 618868 | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get` |  |
| 6186F7 | 7C | 6189BD | `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::do_get` |  |
| 618773 | 12E | 618A39 | `std::money_put<unsigned short>::do_put` |  |
| 6188A1 | DB | 618B67 | `std::money_put<unsigned short>::do_put` |  |
| 61897C | 28 | 60D2EB | `std::_Mpunct<unsigned short>::_Tidy` |  |
| 6189A4 | 17 | 60D313 | `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>::_Tidy` |  |
| 6189BB | 21 | 618C42 | `std::collate<char>::collate<char>` |  |
| 6189DC | 1F | 618C63 | `std::collate<char>::do_compare` |  |
| 6189FB | 1A | 618C82 | `std::collate<char>::do_hash` |  |
| 618A15 | 3 | 60DE45 | `std::messages<unsigned short>::do_close` |  |
| 618A18 | 21 | 618CA2 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |  |
| 618A39 | 21 | 618CC3 | `std::money_put<char>::money_put<char>` |  |
| 618A5A | 16 | 618CE4 | `std::_Mpunct<char>::~_Mpunct<char>` |  |
| 618A70 | 4 | 618CFA | `std::_Mpunct<char>::do_decimal_point` |  |
| 618A74 | 4 | 618CFE | `std::_Mpunct<char>::do_thousands_sep` |  |
| 618A78 | C | 618D02 | `std::_Mpunct<char>::do_neg_format` |  |
| 618A84 | 23 | 618D0E | `std::time_put<char>::time_put<char>` |  |
| 618AA7 | 1A | 618D31 | `std::time_put<char>::~time_put<char>` |  |
| 618AC1 | 1C | 618D4B | `` std::time_put<char>::`scalar deleting destructor' `` |  |
| 618ADD | 1C | 618D67 | `` std::_Mpunct<char>::`scalar deleting destructor' `` |  |
| 618AF9 | 3B | 618D83 | `std::money_put<char>::_Put` |  |
| 618B34 | 2A | 618DBE | `std::money_put<char>::_Rep` |  |
| 618B5E | 10A | 618DE8 | `std::_Mpunct<char>::_Init` |  |
| 618C7A | 39 | 618F04 | `std::_Mpunct<char>::_Mpunct<char>` |  |
| 618CB3 | 30 | 618F3D | `std::_String_iterator<char>::operator-` |  |
| 618CE3 | 1E | 618F6D | `std::moneypunct<char, 0>::moneypunct<char, 0>` |  |
| 618D01 | 22 | 618F8B | `` std::moneypunct<char, 0>::`vector deleting destructor' `` |  |
| 618D23 | 1E | 618FAD | `std::moneypunct<char, 1>::moneypunct<char, 1>` |  |
| 618D41 | 22 | 618FCB | `` std::moneypunct<char, 1>::`vector deleting destructor' `` |  |
| 618D63 | 1A | 619004 | `std::messages<char>::do_get` |  |
| 618D7D | F5 | 61901E | `std::time_put<char>::do_put` |  |
| 618E72 | AB | 619113 | `std::collate<char>::do_transform` |  |
| 618F1D | 1A | 6191D8 | `std::_Mpunct<char>::do_curr_symbol` |  |
| 618F37 | 1A | 6191F2 | `std::_Mpunct<char>::do_positive_sign` |  |
| 618F51 | 1A | 61920C | `std::_Mpunct<char>::do_negative_sign` |  |
| 618F6B | 54 | 619226 | `std::collate<char>::collate<char>` |  |
| 618FBF | 49 | 61927A | `std::messages<char>::messages<char>` |  |
| 619008 | 54 | 6192C3 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |  |
| 61905C | 54 | 619317 | `std::money_put<char>::money_put<char>` |  |
| 6190B0 | 65 | 61936B | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Init` |  |
| 619127 | 5F | 6193E2 | `std::time_put<char>::time_put<char>` |  |
| 619186 | 65 | 619441 | `std::_Mpunct<char>::_Mpunct<char>` |  |
| 6191EB | 43 | 6194A6 | `std::collate<char>::_Getcat` |  |
| 61922E | 43 | 6194E9 | `std::messages<char>::_Getcat` |  |
| 619271 | 43 | 61952C | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getcat` |  |
| 6192B4 | 43 | 61956F | `std::money_put<char>::_Getcat` |  |
| 6192F7 | 33 | 6195B2 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |  |
| 61932A | 35 | 61082B | `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>::get_monthname` |  |
| 61935F | 16 | 6195E5 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::~time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |  |
| 619375 | 1C | 6195FB | `` std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::`scalar deleting destructor' `` |  |
| 619391 | 146 | 619617 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getint` |  |
| 6194D7 | B9 | 61975D | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_time` |  |
| 619590 | 3F5 | 619816 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_date` |  |
| 619985 | 6D | 619C0B | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_year` |  |
| 6199F2 | 3F | 619C78 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_weekday` |  |
| 619A31 | 3F | 619CB7 | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get_monthname` |  |
| 619A70 | 43 | 619CF6 | `std::time_put<char>::_Getcat` |  |
| 619AB3 | 1A | 619D39 | `std::moneypunct<char, 0>::moneypunct<char, 0>` |  |
| 619ACD | 1A | 619D53 | `std::moneypunct<char, 1>::moneypunct<char, 1>` |  |
| 619AE7 | 5F | 619D6D | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` |  |
| 619B46 | 99 | 619DCC | `std::use_facet<std::collate<char>>` |  |
| 619BDF | 99 | 619E65 | `std::use_facet<std::messages<char>>` |  |
| 619C78 | 99 | 619EFE | `std::use_facet<std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>>` |  |
| 619D11 | 99 | 619F97 | `std::use_facet<std::money_put<char>>` |  |
| 619DAA | 99 | 61A030 | `std::use_facet<std::time_put<char>>` |  |
| 619E43 | 43 | 61A0C9 | `std::moneypunct<char, 0>::_Getcat` |  |
| 619E86 | 43 | 61A10C | `std::moneypunct<char, 1>::_Getcat` |  |
| 619EC9 | 43 | 61A14F | `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getcat` |  |
| 619F0C | 99 | 61A192 | `std::use_facet<std::moneypunct<char, 0>>` |  |
| 619FA5 | 99 | 61A22B | `std::use_facet<std::moneypunct<char, 1>>` |  |
| 61A03E | 99 | 61A2C4 | `std::use_facet<std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>>` |  |
| 61A0D7 | 346 | 61A35D | `std::locale::_Locimp::_Makexloc` |  |
| 61A41D | 792 | 61A6A3 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::_Getmfld` |  |
| 61ABAF | 58F | 61AE35 | `std::money_put<char>::_Putmfld` |  |
| 61B13E | 127 | 61B3C4 | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get` |  |
| 61B265 | 7C | 61B4EB | `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>::do_get` |  |
| 61B2E1 | 10B | 61B567 | `std::money_put<char>::do_put` |  |
| 61B3EC | AA | 61B672 | `std::money_put<char>::do_put` |  |
| 61B496 | 196 | 61B71C | `__Stoulx` |  |
| 61B62C | A3 | 61B8B2 | `__Stolx` |  |
| 61B6CF | 20 | 61B955 | `__Stofx` |  |
| 61B6EF | 67 | 61B975 | `__Stodx` |  |
| 61B756 | 5 | 61B9DC | `__Stoldx` |  |
| 61B75B | 91 | 61B9E1 | `__Strcoll` |  |
| 61B7EC | 14 | 61BA72 | `__Getcoll` |  |
| 61B800 | 49 | 61BA86 | `__Getdateorder` |  |
| 61B849 | 2D | 61BACF | `__Getwctype` |  |
| 61B876 | 2B | 61BAFC | `__Getwctypes` |  |
| 61B8A1 | 64 | 61BB27 | `__Towlower` |  |
| 61B905 | 63 | 61BB8B | `__Towupper` |  |
| 61B968 | AC | 61BBEE | `__Wcscoll` |  |
| 61BA14 | D7 | 61BC9A | `__Wcsxfrm` |  |
| 61BAEB | AA | 61BD71 | `__Strxfrm` |  |
| 61BB95 | 7B | 61BE1B | `_memcpy_s` |  |
| 61BC10 | 5B | 61BE96 | `_memmove_s` |  |
| 61BC6B | 11 | 61BEF1 | `std::exception::exception` |  |
| 61BC7C | 4E | 61BF02 | `std::exception::exception` |  |
| 61BCCA | 18 | 61BF50 | `std::exception::exception` |  |
| 61BCE2 | 58 | 61BF68 | `std::exception::exception` |  |
| 61BD3A | 16 | 61BFC0 | `std::exception::~exception` |  |
| 61BD50 | D | 61BFD6 | `std::exception::what` |  |
| 61BD5D | 19 | 61BFE3 | `std::bad_cast::bad_cast` |  |
| 61BD76 | 18 | 61BFFC | `std::bad_cast::bad_cast` |  |
| 61BD8E | B | 61C014 | `std::bad_cast::~bad_cast` |  |
| 61BD99 | 19 | 61C01F | `std::bad_typeid::bad_typeid` |  |
| 61BDB2 | 18 | 61C038 | `std::bad_typeid::bad_typeid` |  |
| 61BDCA | 18 | 61C050 | `std::__non_rtti_object::__non_rtti_object` |  |
| 61BDE2 | 18 | 61C068 | `std::__non_rtti_object::__non_rtti_object` |  |
| 61BDFA | B | 61C080 | `std::__non_rtti_object::~__non_rtti_object` |  |
| 61BE05 | 1C | 61C08B | `` std::exception::`scalar deleting destructor' `` |  |
| 61BE21 | 22 | 61C0A7 | `` std::bad_cast::`scalar deleting destructor' `` |  |
| 61BE43 | 22 | 61C0C9 | `` std::__non_rtti_object::`scalar deleting destructor' `` |  |
| 61BE65 | E | 61C0EB | `type_info::~type_info` |  |
| 61BE73 | 1C | 61C0F9 | `` type_info::`scalar deleting destructor' `` |  |
| 61BE8F | 1B | 61C115 | `type_info::operator==` |  |
| 61BEAA | 69 | 61C130 | `operator new` |  |
| 61BF14 | 5 | 61C19A | `operator delete` |  |
| 61BF19 | 5 | 61C19F | `operator delete[]` |  |
| 61BF20 | 365 | 61C1B0 | `_memmove` |  |
| 61C285 | A | 61C515 | `__initp_misc_invarg` |  |
| 61C28F | FC | 61C51F | `__invoke_watson` |  |
| 61C38B | 24 | 61C61B | `__invalid_parameter` |  |
| 61C3AF | 10 | 61C63F | `__invalid_parameter_noinfo` |  |
| 61C3BF | 39 | 61C64F | `__time32` |  |
| 61C400 | 5 | 61C690 | （strchr.obj 的返回片段，没有自己的名称） |  |
| 61C410 | BE | 61C6A0 | `_strchr` |  |
| 61C4CE | 82 | 61C75E | `_LocaleUpdate::_LocaleUpdate` |  |
| 61C550 | 54 | 61C7E0 | `__isalpha_l` |  |
| 61C5A4 | 2B | 61C834 | `_isalpha` |  |
| 61C5CF | 4F | 61C85F | `__isupper_l` |  |
| 61C61E | 29 | 61C8AE | `_isupper` |  |
| 61C647 | 4F | 61C8D7 | `__islower_l` |  |
| 61C696 | 29 | 61C926 | `_islower` |  |
| 61C6BF | 4F | 61C94F | `__isdigit_l` |  |
| 61C70E | 29 | 61C99E | `_isdigit` |  |
| 61C737 | 54 | 61C9C7 | `__isxdigit_l` |  |
| 61C78B | 2B | 61CA1B | `_isxdigit` |  |
| 61C7B6 | 4F | 61CA46 | `__isspace_l` |  |
| 61C805 | 29 | 61CA95 | `_isspace` |  |
| 61C82E | 54 | 61CABE | `__isalnum_l` |  |
| 61C882 | 2B | 61CB12 | `_isalnum` |  |
| 61C8AD | 68 | 61CB3D | `_vscan_fn` |  |
| 61C915 | 1F | 61CBA5 | `_sscanf` |  |
| 61C934 | 35 | 61CBC4 | `___ascii_stricmp` |  |
| 61C969 | D3 | 61CBF9 | `__stricmp_l` |  |
| 61CA3C | 50 | 61CCCC | `_stricmp` |  |
| 61CA8C | 11 | 61CD1C | `_atol` |  |
| 61CA9D | 5 | 61CD2D | `_atoi` |  |
| 61CAB0 | AD | 61CD40 | `_memchr` |  |
| 61CB5D | C4 | 61CDED | `__fsopen` |  |
| 61CC21 | 13 | 61CEB1 | `_fopen` |  |
| 61CC34 | 72 | 61CEC4 | `__fclose_nolock` |  |
| 61CCA6 | 7C | 61CF36 | `_fclose` |  |
| 61CD22 | 206 | 61CFB2 | `__fread_nolock_s` |  |
| 61CF28 | 96 | 61D1B8 | `_fread_s` |  |
| 61CFBE | 1B | 61D24E | `_fread` |  |
| 61CFD9 | 15F | 61D269 | `__fwrite_nolock` |  |
| 61D138 | 82 | 61D3C8 | `_fwrite` |  |
| 61D1C0 | 46 | 61D450 | `_strspn` |  |
| 61D210 | 46 | 61D4A0 | `_strcspn` |  |
| 61D260 | 124 | 61D580 | `_strncpy` |  |
| 61D384 | 7B | 61D4E6 | `_sprintf` |  |
| 61D3FF | 1C | 61D561 | `_sprintf_s` |  |
| 61D41B | 87 | 61D6A4 | `__fseek_nolock` |  |
| 61D4A2 | 85 | 61D72B | `_fseek` |  |
| 61D527 | 198 | 61D7B0 | `__ftell_nolock` |  |
| 61D6BF | 6E | 61D948 | `_ftell` |  |
| 61D72D | F0 | 61D9B6 | `__strnicmp_l` |  |
| 61D81D | 5C | 61DAA6 | `_strnicmp` |  |
| 61D879 | 24 | 61DB02 | `__amsg_exit` |  |
| 61D89D | 26 | 61DB26 | `___crtCorExitProcess` |  |
| 61D8C3 | 14 | 61DB4C | `___crtExitProcess` |  |
| 61D8D8 | 9 | 61DB61 | `__lockexit` |  |
| 61D8E1 | 9 | 61DB6A | `__unlockexit` |  |
| 61D8EA | 18 | 61DB73 | `__initterm` |  |
| 61D902 | 20 | 61DB8B | `__initterm_e` |  |
| 61D922 | 37 | 61DBAB | `__get_osplatform` |  |
| 61D959 | 3C | 61DBE2 | `__get_winmajor` |  |
| 61D995 | 92 | 61DC1E | `__cinit` |  |
| 61DA27 | E2 | 61DCB0 | `_doexit` |  |
| 61DB09 | 11 | 61DD92 | `_exit` |  |
| 61DB1A | 11 | 61DDA3 | `__exit` |  |
| 61DB2B | F | 61DDB4 | `__cexit` |  |
| 61DB3A | F | 61DDC3 | `__c_exit` |  |
| 61DB49 | 4C | 61DDD2 | `__init_pointers` |  |
| 61DB95 | 65 | 61DE1E | `` `eh vector constructor iterator' `` |  |
| 61DBFA | B9 | 61DE83 | `__onexit_nolock` |  |
| 61DCB3 | 2F | 61DF3C | `___onexitinit` |  |
| 61DCE2 | 3C | 61DF6B | `__onexit` |  |
| 61DD1E | 12 | 61DFA7 | `_atexit` |  |
| 61DD30 | 5E | 61DFB9 | `__ArrayUnwind` |  |
| 61DD8E | 63 | 61E017 | `` `eh vector destructor iterator' `` |  |
| 61DDF1 | D | 61E07A | `_srand` |  |
| 61DDFE | 22 | 61E087 | `_rand` |  |
| 61DE20 | 3C | 61E0A9 | `__time64` |  |
| 61DE5C | 2C5 | 61E0E5 | `__localtime64_s` |  |
| 61E121 | 24 | 61E3AA | `__localtime64` |  |
| 61E145 | 118 | 61E3CE | `__toupper_l` |  |
| 61E25D | 27 | 61E4E6 | `_toupper` |  |
| 61E290 | 86 | 61E510 | `_strstr` |  |
| 61E316 | B1 | 61E596 | `__vsnprintf_l` |  |
| 61E3C7 | 1B | 61E647 | `__vsnprintf` |  |
| 61E3E2 | BE | 61E7B1 | `_strncmp` |  |
| 61E4A0 | 117 | 61E86F | `__tolower_l` |  |
| 61E5B7 | 27 | 61E986 | `_tolower` |  |
| 61E5DE | 24 | 61E9AD | `_fast_error_exit` |  |
| 61E602 | 41 | 61E9D1 | `_check_managed_app` |  |
| 61E643 | 1E0 | 61EA12 | `___tmainCRTStartup` |  |
| 61E823 | A | 61EBF2 | `_WinMainCRTStartup` |  |
| 61E82D | F | 61EFD1 | `@__security_check_cookie@4` |  |
| 61E83C | 2A | 61EFE0 | `__purecall` |  |
| 61E866 | 16 | 61EBFC | `FindCompleteObject` |  |
| 61E87C | 75 | 61EC12 | `FindSITargetTypeInstance` |  |
| 61E8F1 | 1F | 61EC87 | `PMDtoOffset` |  |
| 61E910 | 102 | 61ECA6 | `FindMITargetTypeInstance` |  |
| 61EA12 | 154 | 61EDA8 | `FindVITargetTypeInstance` |  |
| 61EB66 | D5 | 61EEFC | `___RTDynamicCast` |  |
| 61EC3B | A1 | 61F24A | `__strtime_s` |  |
| 61ECDC | 18 | 61F2EB | `__strtime` |  |
| 61ED00 | 11D | 61F440 | `_ceil` |  |
| 61ED40 | DD | 61F480 | `__ceil_pentium4` |  |
| 61EE1D | 137 | 61F303 | `_fgetc` |  |
| 61EF54 | FE | 61F55D | `_setvbuf` |  |
| 61F052 | 11E | 61F65B | `__ungetc_nolock` |  |
| 61F170 | 72 | 61F779 | `_ungetc` |  |
| 61F1E2 | 26 | 61F7EB | `_localeconv` |  |
| 61F208 | 49 | 61F811 | `__endthread` |  |
| 61F251 | 40 | 61F85A | `__callthreadstart` |  |
| 61F292 | 73 | 61F89B | `__threadstart@4` |  |
| 61F306 | B7 | 61F90F | `__beginthread` |  |
| 61F3BD | 1EE | 61F9C6 | `_asctime_s` |  |
| 61F5AB | 47 | 61FBB4 | `_asctime` |  |
| 61F5F2 | 8E | 61FC66 | `_free` |  |
| 61F680 | 6B | 61FBFB | `_fgetpos` |  |
| 61F6EB | 13F | 61F00A | `_fputc` |  |
| 61F82A | 62 | 61FCF4 | `__flush` |  |
| 61F88C | 42 | 61FD56 | `__fflush_nolock` |  |
| 61F8CE | DA | 61FD98 | `_flsall` |  |
| 61F9A8 | 53 | 61FE72 | `_fflush` |  |
| 61F9FB | 9 | 61FEC5 | `__flushall` |  |
| 61FA04 | 42 | 61F149 | `_fsetpos` |  |
| 61FA46 | 14F | 61E662 | `_fprintf` |  |
| 61FB95 | BF | 61F18B | `_strtok` |  |
| 61FC54 | 2F | 620521 | `_feof` |  |
| 61FC83 | 2F | 620550 | `_ferror` |  |
| 61FCC0 | 28 | 620060 | `_swap` |  |
| 61FCF0 | 87 | 620090 | `_shortsort` |  |
| 61FD80 | 2A7 | 620120 | `_qsort` |  |
| 620027 | 13D | 6203C7 | `_vfscanf` |  |
| 620164 | 1D | 620504 | `_fscanf` |  |
| 620181 | 187 | 61FECE | `_fgets` |  |
| 620308 | 37 | 62095B | `__validdrive` |  |
| 62033F | 135 | 620992 | `__getdcwd_nolock` |  |
| 620474 | 49 | 620AC7 | `__getcwd` |  |
| 6204C0 | 2D | 620BF0 | `_strrchr` |  |
| 6204ED | 21B | 620C1D | `_realloc` |  |
| 620708 | 79 | 620E38 | `__recalloc` |  |
| 620781 | 2C | 620B10 | `__mkdir` |  |
| 6207AD | AD | 620B3C | `__towlower_l` |  |
| 62085A | 36 | 620843 | `__isleadbyte_l` |  |
| 620890 | E | 620879 | `_isleadbyte` |  |
| 62089E | E | 620887 | `_iswspace` |  |
| 6208AC | 188 | 62057F | `__mbstowcs_l_helper` |  |
| 620A34 | 28 | 620707 | `_mbstowcs` |  |
| 620A5C | F6 | 62072F | `__mbstowcs_s_l` |  |
| 620B52 | 1E | 620825 | `_mbstowcs_s` |  |
| 620B70 | B1 | 620EB4 | `_longjmp` |  |
| 620C21 | 11E | 620F65 | `__calloc_impl` |  |
| 620D3F | 3F | 621083 | `_calloc` |  |
| 620D7E | 4F | 6210C2 | `_V6_HeapAlloc` |  |
| 620DCD | C3 | 621111 | `_malloc` |  |
| 620E90 | 3B | 6211D4 | `__get_errno_from_oserr` |  |
| 620ECB | 13 | 62120F | `__errno` |  |
| 620EDE | 13 | 621222 | `___doserrno` |  |
| 620EF1 | 1E | 621235 | `__dosmaperr` |  |
| 620F0F | 23C | 621253 | `__gmtime64_s` |  |
| 62114B | 6 | 62148F | `___iob_func` |  |
| 621151 | B1 | 621495 | `___initstdio` |  |
| 621202 | 20 | 621546 | `___endstdio` |  |
| 621222 | 3C | 621566 | `__lock_file` |  |
| 62125E | 2E | 6215A2 | `__lock_file2` |  |
| 62128C | 36 | 6215D0 | `__unlock_file` |  |
| 6212C2 | 2A | 621606 | `__unlock_file2` |  |
| 6212EC | 81 | 621630 | `__getenv_helper_nolock` |  |
| 62136D | 83 | 6216B1 | `_getenv` |  |
| 6213F0 | 8B | 621740 | `_strlen` |  |
| 62147B | 4A | 6217CB | `__CxxThrowException@8` |  |
| 6214C5 | 30 | 621815 | `_JumpToContinuation` |  |
| 6214F5 | 7 | 621845 | `_CallMemberFunction1` |  |
| 6214FC | 52 | 62184C | `_UnwindNestedFrames` |  |
| 62154E | 36 | 62189E | `___CxxFrameHandler3` |  |
| 621584 | 30 | 6218D4 | `CatchGuardHandler` |  |
| 6215B4 | D5 | 621904 | `_CallSETranslator` |  |
| 621689 | 9D | 6219D9 | `TranslatorGuardHandler` |  |
| 621726 | 73 | 621A76 | `_GetRangeOfTrysToCheck` |  |
| 621799 | 28 | 621AE9 | `__CreateFrameInfo` |  |
| 6217C1 | 21 | 621B11 | `__IsExceptionObjectToBeDestroyed` |  |
| 6217E2 | 4C | 621B32 | `__FindAndUnlinkFrame` |  |
| 62182E | 5E | 621B7E | `_CallCatchBlock2` |  |
| 62188C | 33 | 621BDC | `__EH_prolog3` |  |
| 6218BF | 36 | 621C0F | `__EH_prolog3_catch` |  |
| 6218F5 | 36 | 621C45 | `__EH_prolog3_GS` |  |
| 62192B | 14 | 621C7B | `__EH_epilog3` |  |
| 62193F | F | 621C8F | `__EH_epilog3_GS` |  |
| 62194E | 1B | 623CA1 | `__freea` |  |
| 621969 | 3A2 | 623CBC | `__crtLCMapStringA_stat` |  |
| 621D0B | 43 | 62405E | `___crtLCMapStringA` |  |
| 621D4E | 29 | 6240A1 | `___pctype_func` |  |
| 621D77 | 395 | 6240CA | `___init_ctype` |  |
| 62210C | 29 | 62445F | `____mb_cur_max_func` |  |
| 622135 | 16 | 624488 | `____mb_cur_max_l_func` |  |
| 62214B | 26 | 62449E | `____lc_codepage_func` |  |
| 622171 | 26 | 6244C4 | `____lc_collate_cp_func` |  |
| 622197 | 26 | 6244EA | `____lc_handle_func` |  |
| 6221C0 | 365 | 624510 | `_memcpy` |  |
| 622525 | 40 | 624875 | `__malloc_crt` |  |
| 622565 | 48 | 6248B5 | `__calloc_crt` |  |
| 6225AD | 4B | 6248FD | `__realloc_crt` |  |
| 6225F8 | 50 | 624948 | `__recalloc_crt` |  |
| 622648 | 140 | 62293B | `___freetlocinfo` |  |
| 622788 | 86 | 622A7B | `___addlocaleref` |  |
| 62280E | 8C | 622B01 | `___removelocaleref` |  |
| 62289A | 24 | 622B8D | `__copytlocinfo_nolock` |  |
| 6228BE | 3E | 622BB1 | `__updatetlocinfoEx_nolock` |  |
| 6228FC | 76 | 622BEF | `___updatetlocinfo` |  |
| 622972 | 53 | 622C65 | `_sync_legacy_variables_lk` |  |
| 6229C5 | 96 | 622CB8 | `__free_locale` |  |
| 622A5B | 3E | 622D4E | `__strcats` |  |
| 622A99 | 129 | 622D8C | `___lc_strtolc` |  |
| 622BC2 | 6B | 622EB5 | `___lc_lctostr` |  |
| 622C2D | 171 | 622F20 | `__setlocale_get_all` |  |
| 622D9E | 1D4 | 623091 | `__expandlocale` |  |
| 622F72 | 2F6 | 623265 | `__setlocale_set_cat` |  |
| 623268 | 1CE | 62355B | `__setlocale_nolock` |  |
| 623436 | F3 | 623729 | `__create_locale` |  |
| 623529 | 170 | 62381C | `_setlocale` |  |
| 623699 | B | 621C9E | `std::bad_exception::~bad_exception` |  |
| 6236A4 | 22 | 621CA9 | `` std::bad_exception::`scalar deleting destructor' `` |  |
| 6236C6 | 5C | 621CCB | `___TypeMatch` |  |
| 623722 | 44 | 621D27 | `___FrameUnwindFilter` |  |
| 623766 | E1 | 621D6B | `___FrameUnwindToState` |  |
| 623847 | 45 | 621E4C | `ExFilterRethrow` |  |
| 62388C | 54 | 621E91 | `___DestructExceptionObject` |  |
| 6238E0 | 25 | 621EE5 | `___AdjustPointer` |  |
| 623905 | 13 | 621F0A | `__uncaught_exception` |  |
| 623918 | 79 | 621F1D | `IsInExceptionSpec` |  |
| 623991 | 31 | 621F96 | `CallUnexpected` |  |
| 6239DA | 19C | 621FDF | `CallCatchBlock` |  |
| 623B76 | 17F | 62217B | `___BuildCatchObjectHelper` |  |
| 623CF5 | 91 | 6222FA | `___BuildCatchObject` |  |
| 623D86 | 6C | 62238B | `CatchIt` |  |
| 623DF2 | F2 | 6223F7 | `FindHandlerForForeignException` |  |
| 623EE4 | 356 | 6224E9 | `FindHandler` |  |
| 62423A | 18 | 62283F | `std::bad_exception::bad_exception` |  |
| 624252 | E4 | 622857 | `___InternalCxxFrameHandler` |  |
| 624336 | 246 | 62398C | `__wcstombs_l_helper` |  |
| 62457C | B1 | 623BD2 | `__wcstombs_s_l` |  |
| 62462D | 1E | 623C83 | `_wcstombs_s` |  |
| 62464B | C6 | 620895 | `__wfsopen` |  |
| 624711 | 15FE | 624998 | `_memcmp` |  |
| 625DA0 | 7A | 626020 | `_memset` |  |
| 625E1A | 294 | 62609A | `strtoxq` |  |
| 6260AE | 29 | 62632E | `__strtoi64` |  |
| 6260D7 | 2A | 626357 | `__strtoui64` |  |
| 626101 | 1 | 626381 | `__fpclear` |  |
| 626102 | 60 | 626382 | `__cfltcvt_init` |  |
| 626162 | 1E | 6263E2 | `__fpmath` |  |
| 626180 | F2 | 626400 | `_abort` |  |
| 626273 | 1E | 6264F3 | `__set_abort_behavior` |  |
| 626291 | DB | 626511 | `_xtoa_s@20` |  |
| 62636C | 28 | 6265EC | `__itoa_s` |  |
| 626394 | F6 | 626614 | `@x64toa_s@24` |  |
| 62648A | 1D | 62670A | `__ui64toa_s` |  |
| 6264A7 | FE | 626727 | `__Getdays_l` |  |
| 6265A5 | 9 | 626825 | `__Getdays` |  |
| 6265AE | FE | 62682E | `__Getmonths_l` |  |
| 6266AC | 9 | 62692C | `__Getmonths` |  |
| 6266B5 | 355 | 626935 | `__Gettnames_l` |  |
| 626A0A | 9 | 626C8A | `__Gettnames` |  |
| 626A13 | 20 | 626C93 | `_store_str` |  |
| 626A33 | 79 | 626CB3 | `_store_num` |  |
| 626AAC | 3E6 | 626D2C | `_expandtime` |  |
| 626E92 | 45D | 627112 | `_store_winword` |  |
| 6272EF | 1AF | 62756F | `__Strftime_l` |  |
| 62749E | 1E | 62771E | `__Strftime` |  |
| 6274BC | 16 | 62773C | `_wcslen` |  |
| 6274D2 | 11B | 627752 | `__strtod_l` |  |
| 6275ED | 13 | 62786D | `_strtod` |  |
| 627600 | 389 | 627880 | `__crtCompareStringA_stat` |  |
| 627989 | 40 | 627C09 | `___crtCompareStringA` |  |
| 6279C9 | 224 | 627C49 | `__crtGetStringTypeW_stat` |  |
| 627BED | 3E | 627E6D | `___crtGetStringTypeW` |  |
| 627C2B | 261 | 627EAB | `__crtLCMapStringW_stat` |  |
| 627E8C | 40 | 62810C | `___crtLCMapStringW` |  |
| 627ECC | 1C | 62814C | `wcsncnt` |  |
| 627EE8 | 250 | 628168 | `__crtCompareStringW_stat` |  |
| 628138 | 40 | 6283B8 | `___crtCompareStringW` |  |
| 628178 | 65 | 6283F8 | `_strcpy_s` |  |
| 6281DD | 70 | 62845D | `type_info::_Type_info_dtor` |  |
| 628250 | 88 | 6284D0 | `_strcmp` |  |
| 6282D8 | A | 628558 | `__initp_heap_handler` |  |
| 6282E2 | 22 | 628562 | `__callnewh` |  |
| 628304 | 87 | 628584 | `_fastcopy_I` |  |
| 62838B | E3 | 62860B | `__VEC_memcpy` |  |
| 62846E | 14 | 6286EE | `__sse2_mathfcns_init` |  |
| 628482 | 8 | 628702 | `__crt_debugger_hook` |  |
| 62848A | 6C | 62870A | `__use_encode_pointer` |  |
| 6284F6 | 6E | 628776 | `__encode_pointer` |  |
| 628564 | 9 | 6287E4 | `__encoded_null` |  |
| 62856D | 6E | 6287ED | `__decode_pointer` |  |
| 6285DB | 9 | 62885B | `___crtTlsAlloc@4` |  |
| 6285E4 | 15 | 628864 | `___fls_getvalue@4` |  |
| 6285F9 | 6 | 628879 | `___get_flsindex` |  |
| 6285FF | 32 | 62887F | `___set_flsgetvalue` |  |
| 628631 | 19 | 6288B1 | `___fls_setvalue@8` |  |
| 62864A | 3D | 6288CA | `__mtterm` |  |
| 628687 | BF | 628907 | `__initptd` |  |
| 628746 | 77 | 6289C6 | `__getptd_noexit` |  |
| 6287BD | 18 | 628A3D | `__getptd` |  |
| 6287D5 | 121 | 628A55 | `__freefls@4` |  |
| 6288F6 | 69 | 628B76 | `__freeptd` |  |
| 62895F | 184 | 628BDF | `__mtinit` |  |
| 628AF0 | 68 | 628D70 | `__aulldiv` |  |
| 628B58 | 2F | 628DD8 | `CPtoLCID` |  |
| 628B87 | 55 | 628E07 | `setSBCS` |  |
| 628BDC | 18A | 628E5C | `setSBUpLow` |  |
| 628D66 | A4 | 628FE6 | `___updatetmbcinfo` |  |
| 628E0A | 7A | 62908A | `getSystemCP` |  |
| 628E84 | 1D9 | 629104 | `__setmbcp_nolock` |  |
| 62905D | 19A | 6292DD | `__setmbcp` |  |
| 6291F7 | 1E | 629477 | `___initmbctable` |  |
| 629215 | B6 | 629495 | `__isctype_l` |  |
| 6292CB | 54 | 62954B | `___check_float_string` |  |
| 62931F | 16 | 62959F | `__inc` |  |
| 629335 | 25 | 6295B5 | `__whiteout` |  |
| 62935A | C4D | 6295DA | `__input_l` |  |
| 629FA7 | 22B | 62A227 | `strtoxl` |  |
| 62A1D2 | 29 | 62A452 | `_strtol` |  |
| 62A1FB | 2A0 | 62A47B | `__openfile` |  |
| 62A49B | 130 | 62A71B | `__getstream` |  |
| 62A5CC | 45 | 62A84C | `__SEH_prolog4` |  |
| 62A611 | 14 | 62A891 | `__SEH_epilog4` |  |
| 62A630 | 196 | 62A8B0 | `__except_handler4` |  |
| 62A7C8 | 90 | 62AA48 | `__local_unwind4` |  |
| 62A858 | 46 | 62AAD8 | `__unwind_handler4` |  |
| 62A89E | 1C | 62AB1E | `__seh_longjmp_unwind4@4` |  |
| 62A8BA | 17 | 62AB3A | `@_EH4_CallFilterFunc@8` |  |
| 62A8D1 | 19 | 62AB51 | `@_EH4_TransferToHandler@8` |  |
| 62A8EA | 1A | 62AB6A | `@_EH4_GlobalUnwind@4` |  |
| 62A904 | 17 | 62AB84 | `@_EH4_LocalUnwind@16` |  |
| 62A91B | 94 | 62AB9B | `__close_nolock` |  |
| 62A9AF | CD | 62AC2F | `__close` |  |
| 62AA7C | 2D | 62ACFC | `__fileno` |  |
| 62AAA9 | 2C | 62AD29 | `__freebuf` |  |
| 62AAD5 | 120 | 62AD55 | `__filbuf` |  |
| 62ABF5 | 5C1 | 62AE75 | `__read_nolock` |  |
| 62B1B6 | FD | 62B436 | `__read` |  |
| 62B2B3 | 160 | 62B533 | `__flsbuf` |  |
| 62B413 | 5C6 | 62B693 | `__write_nolock` |  |
| 62B9D9 | DC | 62BC59 | `__write` |  |
| 62BAB5 | 33 | 6342C8 | `_write_char` |  |
| 62BAE8 | 24 | 6342FB | `_write_multi_char` |  |
| 62BB0C | 974 | 62BD35 | `__output_l` |  |
| 62C4A0 | CA | 62C6C9 | `__vsnprintf_helper` |  |
| 62C56A | 86 | 62C793 | `__vsprintf_s_l` |  |
| 62C5F0 | 72 | 62C819 | `__lseek_nolock` |  |
| 62C662 | DC | 62C88B | `__lseek` |  |
| 62C73E | 240 | 62C967 | `__ioinit` |  |
| 62C980 | 61 | 62CBB0 | `___ascii_strnicmp` |  |
| 62C9E1 | 1A0 | 62CC11 | `__NMSG_WRITE` |  |
| 62CB81 | 39 | 62CDB1 | `__FF_MSGBANNER` |  |
| 62CBBA | 49 | 62CDEA | `__mtinitlocks` |  |
| 62CC03 | 55 | 62CE33 | `__mtdeletelocks` |  |
| 62CC58 | 15 | 62CE88 | `__unlock` |  |
| 62CC6D | C3 | 62CE9D | `__mtinitlocknum` |  |
| 62CD30 | 31 | 62CF60 | `__lock` |  |
| 62CD61 | 24 | 62CF91 | `__RTC_Initialize` |  |
| 62CD85 | 24 | 62CFB5 | `__RTC_Terminate` |  |
| 62CDA9 | 1F | 62CFD9 | `__initp_misc_cfltcvt_tab` |  |
| 62CDD0 | 29 | 62D000 | `__ValidateImageBase` |  |
| 62CE00 | 42 | 62D030 | `__FindPESection` |  |
| 62CE50 | BB | 62D080 | `__IsNonwritableInCurrentImage` |  |
| 62CF0B | 39 | 62D13B | `terminate` |  |
| 62CF44 | 13 | 62D174 | `unexpected` |  |
| 62CF57 | 37 | 62D187 | `_inconsistency` |  |
| 62CF8E | 11 | 62D1BE | `__initp_eh_hooks` |  |
| 62CF9F | 15E | 62D1CF | `__XcptFilter` |  |
| 62D0FD | 19 | 62D32D | `__initp_misc_winsig` |  |
| 62D116 | 34 | 62D346 | `_siglookup` |  |
| 62D14A | D | 62D37A | `___get_sigabrt` |  |
| 62D157 | 1B0 | 62D387 | `_raise` |  |
| 62D307 | A | 62D537 | `__initp_misc_rand_s` |  |
| 62D311 | 15A | 62D541 | `___getlocaleinfo` |  |
| 62D46B | A | 62D69B | `__initp_misc_purevirt` |  |
| 62D475 | A | 62D6A5 | `__initp_misc_initcrit` |  |
| 62D47F | 10 | 62D6AF | `___crtInitCritSecNoSpinCount@8` |  |
| 62D48F | C5 | 62D6BF | `___crtInitCritSecAndSpinCount` |  |
| 62D554 | A3 | 62D784 | `__msize` |  |
| 62D5F7 | 349 | 62D827 | `__tzset_nolock` |  |
| 62D940 | 1F5 | 62DB70 | `_cvtdate` |  |
| 62DB35 | 1AE | 62DD65 | `__isindst_nolock` |  |
| 62DCE3 | 4F | 62DF13 | `___tzset` |  |
| 62DD32 | 41 | 62DF62 | `__isindst` |  |
| 62DD73 | 34 | 62DFA3 | `__get_daylight` |  |
| 62DDA7 | 34 | 62DFD7 | `__get_dstbias` |  |
| 62DDDB | 34 | 62E00B | `__get_timezone` |  |
| 62DE0F | 6 | 62E03F | `___daylight` |  |
| 62DE15 | 6 | 62E045 | `___dstbias` |  |
| 62DE1B | 6 | 62E04B | `___timezone` |  |
| 62DE21 | 6 | 62E051 | `___tzname` |  |
| 62DE30 | AA | 62E060 | `__alldiv` |  |
| 62DEE0 | B2 | 62E110 | `__allrem` |  |
| 62DF92 | 48 | 62E1C2 | `___getgmtimebuf` |  |
| 62DFDA | 51 | 62E20A | `x_ismbbtype_l` |  |
| 62E02B | 13 | 62E25B | `__ismbblead` |  |
| 62E03E | 3D | 62E333 | `__CxxUnhandledExceptionFilter` |  |
| 62E07B | E | 62E370 | `___CxxSetUnhandledExceptionFilter` |  |
| 62E089 | 5D | 62E37E | `__wincmdln` |  |
| 62E0E6 | DB | 62E3DB | `__setenvp` |  |
| 62E1C1 | 198 | 62E4B6 | `_parse_cmdline` |  |
| 62E359 | B9 | 62E64E | `__setargv` |  |
| 62E412 | 135 | 62E707 | `___crtGetEnvironmentStringsA` |  |
| 62E547 | 5B | 62E83C | `___heap_select` |  |
| 62E5A2 | 5A | 62E897 | `__heap_init` |  |
| 62E5FC | 94 | 62E8F1 | `___security_init_cookie` |  |
| 62E690 | 104 | 62E985 | `___report_gsfailure` |  |
| 62E794 | 27A | 62EB71 | `___libm_error_support` |  |
| 62EA44 | D1 | 62EE21 | `__ceil_default` |  |
| 62EB15 | 44 | 62EEF2 | `__getbuf` |  |
| 62EB59 | 48 | 62F25C | `___sbh_heap_init` |  |
| 62EBA1 | 2B | 62F2A4 | `___sbh_find_block` |  |
| 62EBCC | 314 | 62F2CF | `___sbh_free_block` |  |
| 62EEE0 | B0 | 62F5E3 | `___sbh_alloc_new_region` |  |
| 62EF90 | 106 | 62F693 | `___sbh_alloc_new_group` |  |
| 62F096 | 2DF | 62F799 | `___sbh_resize_block` |  |
| 62F375 | 2E3 | 62FA78 | `___sbh_alloc_block` |  |
| 62F658 | 2DC | 62EF36 | `__ftelli64_nolock` |  |
| 62F934 | 4A | 62F212 | `__ftelli64` |  |
| 62F97E | E1 | 62FD5B | `__commit` |  |
| 62FA5F | 99 | 62EA89 | `__fseeki64_nolock` |  |
| 62FAF8 | 4F | 62EB22 | `__fseeki64` |  |
| 62FB47 | 96 | 62E26E | `__stbuf` |  |
| 62FBDD | 2F | 62E304 | `__ftbuf` |  |
| 62FC0C | C6 | 6301B8 | `__getdrive` |  |
| 62FCD2 | 82 | 62FE3C | `__iswctype_l` |  |
| 62FD54 | 6E | 62FEBE | `_iswctype` |  |
| 62FDC4 | 20 | 630280 | `__global_unwind2` |  |
| 62FDE4 | 45 | 6302A0 | `__unwind_handler` |  |
| 62FE29 | 84 | 6302E5 | `__local_unwind2` |  |
| 62FEAD | 23 | 630369 | `__abnormal_termination` |  |
| 62FED0 | 9 | 63038C | `__NLG_Notify1` |  |
| 62FED9 | 1F | 630395 | `__NLG_Notify` |  |
| 62FEF8 | 3 | 6303B4 | `__NLG_Call` |  |
| 62FEFB | 4B | 6303B7 | `__rt_probe_read4@4` |  |
| 62FF50 | 34 | 630410 | `__allmul` |  |
| 62FF84 | 9F | 630444 | `__fcloseall` |  |
| 630023 | EC | 6304E3 | `__mbsnbicoll_l` |  |
| 63010F | 17 | 6305CF | `__mbsnbicoll` |  |
| 630126 | 95 | 6305E6 | `___wtomb_environ` |  |
| 6301BB | 1A | 63067B | `_strnlen` |  |
| 6301E0 | 4C | 6306A0 | `__CallSettingFrame@12` |  |
| 63022C | 47 | 631D30 | `___ansicp` |  |
| 630273 | 1B2 | 631D77 | `___convertcp` |  |
| 630430 | 16 | 631F30 | `__alloca_probe_16` |  |
| 63045C | 1B8 | 631AEB | `__crtGetStringTypeA_stat` |  |
| 630614 | 40 | 631CA3 | `___crtGetStringTypeA` |  |
| 630654 | 419 | 6306F9 | `__get_lc_time` |  |
| 630A6D | 190 | 630B12 | `___free_lc_time` |  |
| 630BFD | 73 | 630CA2 | `___init_time` |  |
| 630C70 | 40 | 630D15 | `___free_lconv_num` |  |
| 630CB0 | 1C8 | 630D55 | `___init_numeric` |  |
| 630E78 | 89 | 630F1D | `___free_lconv_mon` |  |
| 630F01 | 2C4 | 630FA6 | `___init_monetary` |  |
| 6311C5 | 71 | 63126A | `_strcat_s` |  |
| 631236 | B3 | 6312DB | `_strncpy_s` |  |
| 6312E9 | 60 | 63138E | `_TranslateName` |  |
| 631349 | 77 | 6313EE | `_ProcessCodePage` |  |
| 6313C0 | 1E | 631465 | `_TestDefaultCountry` |  |
| 6313DE | 32 | 631483 | `_LcidFromHexString` |  |
| 631410 | 1B | 6314B5 | `_GetPrimaryLen` |  |
| 63142B | 96 | 6314D0 | `_CountryEnumProc@4` |  |
| 6314C1 | 72 | 631566 | `_TestDefaultLanguage` |  |
| 631533 | 1D0 | 6315D8 | `_LangCountryEnumProc@4` |  |
| 631703 | BF | 6317A8 | `_LanguageEnumProc@4` |  |
| 6317C2 | 65 | 631867 | `_GetLcidFromLangCountry` |  |
| 631827 | 3C | 6318CC | `_GetLcidFromLanguage` |  |
| 631863 | 1E3 | 631908 | `___get_qualified_locale` |  |
| 631A50 | 40 | 631CF0 | `_strpbrk` |  |
| 631A90 | D | 6306EC | `_ValidateExecute` |  |
| 631A9D | 28C | 62FF2C | `__wopenfile` |  |
| 631D29 | 57 | 631F5C | `_fastzero_I` |  |
| 631D80 | 8F | 631FB3 | `__VEC_memzero` |  |
| 631E10 | 95 | 632050 | `__aulldvrm` |  |
| 631EA5 | 71 | 6320E5 | `__forcdecpt_l` |  |
| 631F16 | 80 | 632156 | `__cropzeros_l` |  |
| 631F96 | 16 | 6321D6 | `__positive` |  |
| 631FAC | 40 | 6321EC | `__fassign_l` |  |
| 631FEC | 17 | 63222C | `__fassign` |  |
| 632003 | 1D | 632243 | `__shift` |  |
| 632020 | E | 632260 | `__forcdecpt` |  |
| 63202E | E | 63226E | `__cropzeros` |  |
| 63203C | 16D | 63227C | `__cftoe2_l` |  |
| 6321A9 | CE | 6323E9 | `__cftoe_l` |  |
| 632277 | 1E | 6324B7 | `__cftoe` |  |
| 632295 | 371 | 6324D5 | `__cftoa_l` |  |
| 632606 | F5 | 632846 | `__cftof2_l` |  |
| 6326FB | B9 | 63293B | `__cftof_l` |  |
| 6327B4 | F8 | 6329F4 | `__cftog_l` |  |
| 6328AC | 86 | 632AEC | `__cfltcvt_l` |  |
| 632932 | 21 | 632B72 | `__cfltcvt` |  |
| 632953 | 29 | 632B93 | `__setdefaultprecision` |  |
| 63297C | 3C | 632BBC | `__ms_p5_test_fdiv` |  |
| 6329B8 | 29 | 632BF8 | `__ms_p5_mp_test_fdiv` |  |
| 6329F0 | A5 | 632C30 | `__fltin2` |  |
| 632A95 | 50 | 632CD5 | `_has_osfxsr_set` |  |
| 632AE5 | 60 | 632D25 | `__get_sse2_info` |  |
| 632B45 | D | 632D85 | `___sse2_available_init` |  |
| 632B52 | 113 | 632D92 | `__mbtowc_l` |  |
| 632C65 | 17 | 632EA5 | `_mbtowc` |  |
| 632C7C | 759 | 632EBC | `__tsopen_nolock` |  |
| 6333D5 | CC | 633615 | `__sopen_helper` |  |
| 6334A1 | 1E | 6336E1 | `__sopen_s` |  |
| 6334BF | 21A | 6336FF | `__mbsicmp_l` |  |
| 6336D9 | 13 | 633919 | `__mbsicmp` |  |
| 6336EC | 169 | 63392C | `__mbsnbcmp_l` |  |
| 633855 | 17 | 633A95 | `__mbsnbcmp` |  |
| 63386C | 7D | 633AAC | `__set_osfhnd` |  |
| 6338E9 | 81 | 633B29 | `__free_osfhnd` |  |
| 63396A | 71 | 633BAA | `__get_osfhandle` |  |
| 6339DB | A0 | 633C1B | `___lock_fhandle` |  |
| 633A7B | 22 | 633CBB | `__unlock_fhandle` |  |
| 633A9D | 19F | 633CDD | `__alloc_osfhnd` |  |
| 633C3C | 83 | 633E7C | `__lseeki64_nolock` |  |
| 633CBF | 119 | 633EFF | `__lseeki64` |  |
| 633DD8 | 5E | 634018 | `__isatty` |  |
| 633E36 | C2 | 634076 | `__putwch_nolock` |  |
| 633EF8 | 16 | 634138 | `__get_printf_count_output` |  |
| 633F0E | 15F | 63414E | `__wctomb_s_l` |  |
| 63406D | 1B | 6342AD | `_wctomb_s` |  |
| 634088 | 4A | 63431F | `_write_string` |  |
| 6340D2 | 98F | 634369 | `__output_s_l` |  |
| 634A82 | 1BD | 634D19 | `___crtMessageBoxA` |  |
| 634C3F | 46 | 634ED6 | `__set_error_mode` |  |
| 634C85 | 9 | 634F1C | `__fptrap` |  |
| 634C8E | 13B | 634F25 | `__crtGetLocaleInfoW_stat` |  |
| 634DC9 | 3B | 635060 | `___crtGetLocaleInfoW` |  |
| 634E04 | 13D | 63509B | `__crtGetLocaleInfoA_stat` |  |
| 634F41 | 3B | 6351D8 | `___crtGetLocaleInfoA` |  |
| 634F7C | 3 | 60D5C1 | `std::codecvt<wchar_t, char, int>::do_encoding` |  |
| 634F7F | 2DA | 635213 | `__raise_exc_ex` |  |
| 635259 | 21 | 6354ED | `__raise_exc` |  |
| 63527A | 1E1 | 63550E | `__handle_exc` |  |
| 63545B | 28 | 6356EF | `__set_errno_from_matherr` |  |
| 635483 | 2D | 635717 | `__errcode` |  |
| 6354B0 | 9E | 635744 | `__umatherr` |  |
| 63554E | 53 | 6357E2 | `__handle_qnan1` |  |
| 6355A1 | BA | 635835 | `__except1` |  |
| 63565B | 11 | 6358EF | `__frnd` |  |
| 63566C | 2A | 635900 | `__set_exp` |  |
| 635696 | 5B | 63592A | `__sptype` |  |
| 6356F1 | AF | 635985 | `__decomp` |  |
| 6357A0 | B | 635A34 | `__statfp` |  |
| 6357AB | C | 635A3F | `__clrfp` |  |
| 6357B7 | 27 | 635A4B | `__ctrlfp` |  |
| 6357DE | 56 | 635A72 | `__set_statfp` |  |
| 635834 | 72 | 635AC8 | `___set_fpsr_sse2` |  |
| 6358B0 | 2B | 635B40 | `__alloca_probe` |  |
| 6358DB | F8 | 636584 | `__strnicoll_l` |  |
| 6359D3 | 4D | 63667C | `_findenv` |  |
| 635A20 | 5D | 6366C9 | `_copy_environ` |  |
| 635A7D | 24C | 636726 | `___crtsetenv` |  |
| 635CC9 | 75A | 635B6B | `__tsopen_nolock` |  |
| 636423 | CC | 6362C5 | `__wsopen_helper` |  |
| 6364EF | 1E | 636391 | `__wsopen_s` |  |
| 63650D | 10F | 6363AF | `__wcsicmp_l` |  |
| 63661C | 91 | 6364BE | `__wcsicmp` |  |
| 6366AD | 35 | 63654F | `_wcsncmp` |  |
| 6366E2 | A6 | 636972 | `__atodbl_l` |  |
| 636788 | A6 | 636A18 | `__atoflt_l` |  |
| 63682E | BD | 636ABE | `__fptostr` |  |
| 6368EB | BB | 636B7B | `___dtold` |  |
| 6369A6 | 8E | 636C36 | `__fltout2` |  |
| 636A40 | DF | 636CD0 | `__alldvrm` |  |
| 636B20 | 1F | 636DB0 | `__aullshr` |  |
| 636B3F | 6A | 636DCF | `__controlfp_s` |  |
| 636BA9 | 542 | 636E39 | `__ld12tod` |  |
| 6370EB | 542 | 63737B | `__ld12tof` |  |
| 63762D | 690 | 6378BD | `___strgtold12_l` |  |
| 637CED | 1B4 | 637F7D | `__chsize_nolock` |  |
| 637EA1 | BC | 638131 | `__setmode_nolock` |  |
| 637F5D | 34 | 6381ED | `__get_fmode` |  |
| 637F91 | 1F | 638221 | `___initconout` |  |
| 637FB0 | 2D | 638240 | `___termcon` |  |
| 637FDD | 50 | 63826D | `__strdup` |  |
| 63802D | BA | 6382BD | `__mbschr_l` |  |
| 6380E7 | 13 | 638377 | `__mbschr` |  |
| 6380FA | 8C6 | 63838A | `_$I10_OUTPUT` |  |
| 6389C0 | 8E | 638C50 | `__hw_cw` |  |
| 638A4E | A0 | 638CDE | `___hw_cw_sse2` |  |
| 638AEE | 303 | 638D7E | `__control87` |  |
| 638DF1 | 1CC | 639081 | `___mtold12` |  |
| 638FC0 | 37 | 639250 | `_com_error::~_com_error` |  |
| 639000 | 32 | 639290 | `_com_raise_error` |  |
| 639040 | 34 | 6392D0 | `_com_error::_com_error` |  |
| 639080 | 4B | 639310 | `` _com_error::`vector deleting destructor' `` |  |
| 6390CC | 6 | 639392 | `___WSAFDIsSet@8` |  |
| 6390D2 | 6 | 63939E | `_gethostbyname@4` |  |
| 6390D8 | 6 | 6393AA | `_WSAGetLastError@0` |  |
| 6390DE | 6 | 63935C | `_ioctlsocket@12` |  |
| 6390E4 | 6 | 6393A4 | `_socket@12` |  |
| 6390EA | 6 | 639362 | `_recv@16` |  |
| 6390F0 | 6 | 639368 | `_WSACleanup@0` |  |
| 6390F6 | 6 | 63936E | `_select@20` |  |
| 6390FC | 6 | 639374 | `_htons@4` |  |
| 639102 | 6 | 63937A | `_inet_addr@4` |  |
| 639108 | 6 | 63938C | `_WSAStartup@8` |  |
| 63910E | 6 | 639398 | `_connect@12` |  |
| 639114 | 6 | 639380 | `_closesocket@4` |  |
| 63911A | 6 | 639386 | `_send@16` |  |
| 639120 | 6 | 6393B0 | `_RtlUnwind@16` |  |
| 639126 | 123 | 6393B6 | `__chdir` |  |
| 639249 | 17C | 6394D9 | `_strupr_s_l_stat` |  |
| 6393C5 | 33 | 639655 | `__strupr_s_l` |  |
| 6393F8 | 62 | 639688 | `_strupr` |  |
| 63945A | 2A | 6396EA | `_rmdir` |  |
| 639484 | A4 | 639714 | `__mbctoupper_l` |  |
| 639528 | E | 6397B8 | `__mbctoupper` |  |
| 639540 | AB | 6397D0 | `__ftol2_sse` |  |
| 639549 | 13 | 6397D9 | `__ftol2_pentium4` |  |
| 63955C | 1A | 6397EC | `__ftol2_sse_excpt` |  |
| 639576 | 75 | 639806 | `__ftol2` |  |
| 6395F0 | 21 | 639880 | `__allshr` |  |
| 639620 | 3F | 6398B0 | `_pow` |  |
| 639660 | 54 | 6398F0 | `__CIpow` |  |
| 63969B | 19 | 63992B | `__CIpow_default` |  |
| 6398B0 | 3F | 639B40 | `_log10` |  |
| 6398F0 | 4F | 639B80 | `__CIlog10` |  |
| 63992B | 14 | 639BBB | `__CIlog10_default` |  |
| 639A00 | 121 | 639DC0 | `_floor` |  |
| 639A40 | E1 | 639E00 | `__floor_pentium4` |  |
| 639B30 | A | 639EF0 | `_atan2` |  |
| 639B3A | A | 639EFA | `__CIatan2` |  |
| 639B50 | A | 639F10 | `_fmod` |  |
| 639B5A | 28 | 639F1A | `__CIfmod` |  |
| 639B90 | 3F | 639F50 | `_cos` |  |
| 639BD0 | 4F | 639F90 | `__CIcos` |  |
| 639C0B | 14 | 639FCB | `__CIcos_default` |  |
| 639CC0 | 14 | 63A080 | `__CIsqrt` |  |
| 639D80 | 3F | 63A140 | `_sin` |  |
| 639DC0 | 4F | 63A180 | `__CIsin` |  |
| 639DFB | 14 | 63A1BB | `__CIsin_default` |  |
| 639EAC | 7B | 63A26C | `__setjmp3` |  |
| 639F30 | 19 | 63A2F0 | `__CIpow_pentium4` |  |
| 63ACA0 | 67 | 63B060 | `__trandisp1` |  |
| 63AD07 | 8C | 63B0C7 | `__trandisp2` |  |
| 63AE70 | 17 | 63B230 | `__startTwoArgErrorHandling` |  |
| 63AE87 | 3C | 63B247 | `__startOneArgErrorHandling` |  |
| 63AED0 | 15 | 63B290 | `__twoToTOS` |  |
| 63AEE5 | 17 | 63B2A5 | `__load_CW` |  |
| 63AEFC | 19 | 63B2BC | `__convertTOStoQNaN` |  |
| 63AF15 | 43 | 63B2D5 | `__fload_withFB` |  |
| 63AF58 | 16 | 63B318 | `__checkTOS_withFB` |  |
| 63AF6E | D | 63B32E | `__fast_exit` |  |
| 63AF7B | 2A | 63B33B | `__math_exit` |  |
| 63AFA5 | B7 | 63B365 | `__check_overflow_exit` |  |
| 63AFB9 | A3 | 63B379 | `__check_range_exit` |  |
| 63B05C | 64 | 63B41C | `__d_inttype` |  |
| 63B0C0 | 13E | 63B480 | `__powhlp` |  |
| 63B200 | 18 | 63B5C0 | `__CIlog10_pentium4` |  |
| 63B490 | D1 | 63BCF2 | `__floor_default` |  |
| 63B570 | 1C | 63BDD0 | （87triga.obj 的内部片段，没有自己的名称） |  |
| 63B620 | 3E | 63BE80 | `__cintrindisp2` |  |
| 63B65E | 3D | 63BEBE | `__cintrindisp1` |  |
| 63B69B | 196 | 63BEFB | `__ctrandisp2` |  |
| 63B831 | 33 | 63C091 | `__ctrandisp1` |  |
| 63B864 | 3C | 63C0C4 | `__fload` |  |
| 63B8A0 | 117 | 63C100 | `_fdiv_main_routine` |  |
| 63B9B7 | 49F | 63C217 | `__adj_fdiv_r` |  |
| 63BE56 | 13 | 63C6B6 | `__fdivp_sti_st` |  |
| 63BE69 | 13 | 63C6C9 | `__fdivrp_sti_st` |  |
| 63BE7C | 4C | 63C6DC | `__adj_fdiv_m32` |  |
| 63BEC8 | 4C | 63C728 | `__adj_fdiv_m64` |  |
| 63BF14 | 34 | 63C774 | `__adj_fdiv_m16i` |  |
| 63BF48 | 34 | 63C7A8 | `__adj_fdiv_m32i` |  |
| 63BF7C | 4C | 63C7DC | `__adj_fdivr_m32` |  |
| 63BFC8 | 4C | 63C828 | `__adj_fdivr_m64` |  |
| 63C014 | 34 | 63C874 | `__adj_fdivr_m16i` |  |
| 63C048 | 34 | 63C8A8 | `__adj_fdivr_m32i` |  |
| 63C07C | 15 | 63C8DC | `__safe_fdiv` |  |
| 63C091 | 15 | 63C8F1 | `__safe_fdivr` |  |
| 63C0A6 | 206 | 63C906 | `__fprem_common` |  |
| 63C2AC | B2 | 63CB0C | `__adj_fprem` |  |
| 63C35E | 206 | 63CBBE | `__fprem1_common` |  |
| 63C564 | B5 | 63CDC4 | `__adj_fprem1` |  |
| 63C619 | 6 | 63CE79 | `__safe_fprem` |  |
| 63C61F | 6 | 63CE7F | `__safe_fprem1` |  |
| 63C625 | 3 | 63CE85 | `__adj_fpatan` |  |
| 63C628 | 3 | 63CE88 | `__adj_fptan` |  |
| 63C630 | 18 | 63CE90 | `__CIcos_pentium4` |  |
| 63C7E0 | 18 | 63D040 | `__CIsin_pentium4` |  |
| 63C9A8 | FC | 63D208 | `__87except` |  |
| 63CAA4 | 94 | 63D304 | `__fpclass` |  |
| 64F3D0 | 10 | 64FC70 | `` `dynamic initializer for 'TimeEarlyDaveEnterEnd'' `` |  |
| 64F3E0 | 10 | 64FC80 | `` `dynamic initializer for 'TimeEarlyDaveLeaveStart'' `` |  |
| 64F3F0 | 10 | 64FC90 | `` `dynamic initializer for 'TimeEarlyDaveLeaveEnd'' `` |  |
| 64F400 | 10 | 64FCA0 | `` `dynamic initializer for 'TimeSeedChoserSlideOnStart'' `` |  |
| 64F410 | 10 | 64FCB0 | `` `dynamic initializer for 'TimeSeedChoserSlideOnEnd'' `` |  |
| 64F420 | 10 | 64FCC0 | `` `dynamic initializer for 'TimeSeedChoserSlideOffStart'' `` |  |
| 64F430 | 10 | 64FCD0 | `` `dynamic initializer for 'TimeSeedChoserSlideOffEnd'' `` |  |
| 64F440 | B | 64FCE0 | `` `dynamic initializer for 'TimeSeedBankOnStart'' `` |  |
| 64F450 | B | 64FCF0 | `` `dynamic initializer for 'TimeSeedBankOnEnd'' `` |  |
| 64F460 | B | 64FD00 | `` `dynamic initializer for 'TimePanLeftStart'' `` |  |
| 64F470 | 10 | 64FD10 | `` `dynamic initializer for 'TimePanLeftEnd'' `` |  |
| 64F480 | B | 64FD20 | `` `dynamic initializer for 'TimeSeedBankRightStart'' `` |  |
| 64F490 | B | 64FD30 | `` `dynamic initializer for 'TimeSeedBankRightEnd'' `` |  |
| 64F4A0 | B | 64FD40 | `` `dynamic initializer for 'TimeRollSodStart'' `` |  |
| 64F4B0 | 10 | 64FD50 | `` `dynamic initializer for 'TimeRollSodEnd'' `` |  |
| 64F4C0 | B | 64FD60 | `` `dynamic initializer for 'TimeGraveStoneStart'' `` |  |
| 64F4D0 | 10 | 64FD70 | `` `dynamic initializer for 'TimeGraveStoneEnd'' `` |  |
| 64F4E0 | 47 | 64FD80 | `` `dynamic initializer for 'TimeLawnMowerStart'' `` |  |
| 64F530 | B | 64FDD0 | `` `dynamic initializer for 'TimeReadySetPlantStart'' `` |  |
| 64F540 | 10 | 64FDE0 | `` `dynamic initializer for 'TimeReadySetPlantEnd'' `` |  |
| 64F550 | E | 64FDF0 | `` `dynamic initializer for 'TimeFogRollIn'' `` |  |
| 64F560 | 10 | 64FE00 | `` `dynamic initializer for 'TimeCrazyDaveEnterStart'' `` |  |
| 64F570 | 10 | 64FE10 | `` `dynamic initializer for 'TimeCrazyDaveEnterEnd'' `` |  |
| 64F580 | 10 | 64FE20 | `` `dynamic initializer for 'TimeCrazyDaveLeaveStart'' `` |  |
| 64F590 | 10 | 64FE30 | `` `dynamic initializer for 'TimeCrazyDaveLeaveEnd'' `` |  |
| 64F5A0 | B | 64FE40 | `` `dynamic initializer for 'TimeIntroEnd'' `` |  |
| 64F5B0 | 10 | 64FE50 | `` `dynamic initializer for 'LostTimeBrainGraphicStart'' `` |  |
| 64F5C0 | 10 | 64FE60 | `` `dynamic initializer for 'LostTimeBrainGraphicShake'' `` |  |
| 64F5D0 | 10 | 64FE70 | `` `dynamic initializer for 'LostTimeBrainGraphicCancelShake'' `` |  |
| 64F5E0 | 10 | 64FE80 | `` `dynamic initializer for 'LostTimeBrainGraphicEnd'' `` |  |
| 64F5F0 | B | 64FE90 | `` `dynamic initializer for 'LostTimeEnd'' `` |  |
| 64F600 | 10 | 64FEA0 | `` `dynamic initializer for 'TimeIntro_LogoEnd'' `` |  |
| 64F610 | 10 | 64FEB0 | `` `dynamic initializer for 'TimeIntro_PanRightEnd'' `` |  |
| 64F620 | 10 | 64FEC0 | `` `dynamic initializer for 'TimeIntro_FadeOut'' `` |  |
| 64F630 | 10 | 64FED0 | `` `dynamic initializer for 'TimeIntro_FadeOutEnd'' `` |  |
| 64F640 | 10 | 64FEE0 | `` `dynamic initializer for 'TimeIntro_End'' `` |  |
| 64F650 | 1F | 64FEF0 | `` `dynamic initializer for 'gTodVertexReservoir'' `` |  |
| 64F670 | 24 | 64FF10 | `` `dynamic initializer for 'gFilterMap'' `` |  |
| 64F6A0 | 239 | 64FF40 | `` `dynamic initializer for 'gLawnStringFormats'' `` |  |
| 64F8E0 | 17 | 650180 | `` `dynamic initializer for 'SAVE_FILE_DATE'' `` |  |
| 64F900 | 21 | 6501A0 | `` `dynamic initializer for 'gRenderCommandPool'' `` |  |
| 64F930 | 28 | 6501D0 | `` `dynamic initializer for 'gHesitation'' `` |  |
| 64F960 | 53 | 650200 | `` `dynamic initializer for 'gTodDefaultStringFormats'' `` |  |
| 64F9C0 | 18 | 650260 | `` `dynamic initializer for 'ZOMBIE_MINDCONTROLLED_COLOR'' `` |  |
| 64F9E0 | 1D | 650280 | `` Sexy::`dynamic initializer for 'DIALOG_YES_STRING'' `` |  |
| 64FA00 | 1D | 6502A0 | `` Sexy::`dynamic initializer for 'DIALOG_NO_STRING'' `` |  |
| 64FA20 | 1D | 6502C0 | `` Sexy::`dynamic initializer for 'DIALOG_OK_STRING'' `` |  |
| 64FA40 | 1D | 6502E0 | `` Sexy::`dynamic initializer for 'DIALOG_CANCEL_STRING'' `` |  |
| 64FA60 | 11 | 650300 | `` Sexy::`dynamic initializer for 'gSEHCatcher'' `` |  |
| 64FA80 | A | 650320 | `` `dynamic initializer for 'gFPSTimer'' `` |  |
| 64FA90 | 11 | 650330 | `` `dynamic initializer for 'public: static Sexy::Color Sexy::Color::Black'' `` |  |
| 64FAB0 | 17 | 650350 | `` `dynamic initializer for 'public: static Sexy::Color Sexy::Color::White'' `` |  |
| 64FAD0 | C | 650370 | `` `dynamic initializer for 'public: static std::string Sexy::D3DInterface::mErrorString'' `` |  |
| 64FAE0 | 16 | 650380 | `` `dynamic initializer for 'public: static Sexy::Image Sexy::GraphicsState::mStaticImage'' `` |  |
| 64FB00 | 1A | 6503A0 | `` `dynamic initializer for 'gRenderCritSec'' `` |  |
| 64FB20 | 21 | 6503C0 | `` `dynamic initializer for 'gRenderCommandPool'' `` |  |
| 64FB50 | C | 6503F0 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mErrorTitle'' `` |  |
| 64FB60 | C | 650400 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mErrorText'' `` |  |
| 64FB70 | C | 650410 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mUserText'' `` |  |
| 64FB80 | C | 650420 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mUploadFileName'' `` |  |
| 64FB90 | 16 | 650430 | `` `dynamic initializer for 'public: static Sexy::HTTPTransfer Sexy::SEHCatcher::mSubmitReportTransfer'' `` |  |
| 64FBB0 | 1D | 650450 | `` `dynamic initializer for 'public: static std::wstring Sexy::SEHCatcher::mCrashMessage'' `` |  |
| 64FBD0 | C | 650470 | `` `dynamic initializer for 'public: static std::string Sexy::SEHCatcher::mSubmitHost'' `` |  |
| 64FBE0 | 1D | 650480 | `` `dynamic initializer for 'public: static std::wstring Sexy::SEHCatcher::mSubmitMessage'' `` |  |
| 64FC00 | 1D | 6504A0 | `` `dynamic initializer for 'public: static std::wstring Sexy::SEHCatcher::mSubmitErrorMessage'' `` |  |
| 64FC20 | 3B | 6504C0 | `` `dynamic initializer for 'gPerfInfoSet'' `` |  |
| 64FC60 | C | 650500 | `` `dynamic initializer for 'gPerfRecordVector'' `` |  |
| 64FC70 | 11 | 650510 | `` `dynamic initializer for 'gSexyAllocMap'' `` |  |
| 64FC90 | 1D | 650530 | `` Sexy::`dynamic initializer for 'gAppDataFolder'' `` |  |
| 64FCB0 | 5 | 650550 | `` Sexy::`dynamic initializer for 'gCommonMTRand'' `` |  |
| 64FCC0 | 1D | 650560 | `` Sexy::NumberLocale::`dynamic initializer for 'gLocaleString'' `` |  |
| 64FCE0 | 1B | 650580 | `` Sexy::NumberLocale::`dynamic initializer for 'gLocaleObject'' `` |  |
| 64FD00 | 13 | 6505A0 | `` Sexy::NumberLocale::`dynamic initializer for 'gLocaleNumPunct'' `` |  |
| 64FD20 | 3B | 6505C0 | `` `dynamic initializer for 'gStringToIntMap'' `` |  |
| 64FD60 | 16 | 650600 | `` Sexy::`dynamic initializer for 'gSexyCache'' `` |  |
| 64FD80 | 1D | 650620 | `` `dynamic initializer for 'gJ2KCodecKey'' `` |  |
| 64FDA0 | C | 650640 | `` ImageLib::`dynamic initializer for 'gColorFileName'' `` |  |
| 64FDB0 | C | 650650 | `` ImageLib::`dynamic initializer for 'gAlphaFileName'' `` |  |
| 64FDC0 | 11 | 650660 | `` `dynamic initializer for 'gPakInterfaceStat'' `` |  |
| 64FDE0 | 461 | 650680 | `` `dynamic initializer for 'gSmallPrimes'' `` |  |
| 650241 | C | 650AE1 | `` std::`dynamic initializer for 'classic_locale'' `` |  |
| 65024D | 16 | 650AED | `` std::`dynamic initializer for 'initlocks'' `` |  |
| 650263 | 16 | 650B03 | `` std::`dynamic initializer for 'initlocks'' `` |  |
| 650279 | C | 650B19 | `` `dynamic initializer for 'init_atexit'' `` |  |
| 650290 | C | 650B30 | `` `dynamic initializer for 'vtMissing'' `` |  |
| 6502A0 | 14 | 650B40 | `` `dynamic atexit destructor for 'gFilterMap'' `` |  |
| 6502C0 | 8 | 650B60 | `` `Sexy::ResourceId __cdecl GetIdByVariable(void const *)'::`2'::`dynamic atexit destructor for 'aMap'' `` |  |
| 6502D0 | 2E | 650B70 | `` Sexy::`dynamic atexit destructor for 'DIALOG_YES_STRING'' `` |  |
| 650300 | 2E | 650BA0 | `` Sexy::`dynamic atexit destructor for 'DIALOG_NO_STRING'' `` |  |
| 650330 | 2E | 650BD0 | `` Sexy::`dynamic atexit destructor for 'DIALOG_OK_STRING'' `` |  |
| 650360 | 2E | 650C00 | `` Sexy::`dynamic atexit destructor for 'DIALOG_CANCEL_STRING'' `` |  |
| 650390 | 5 | 650C30 | `` Sexy::`dynamic atexit destructor for 'gSEHCatcher'' `` |  |
| 6503A0 | 8 | 650C40 | `` `int __stdcall ChangeDisplayWindowEnumProc(HWND__ *,long)'::`2'::`dynamic atexit destructor for 'aMap'' `` |  |
| 6503B0 | A | 650C50 | `` `void __cdecl CalculateFPS(void)'::`2'::`dynamic atexit destructor for 'aFont'' `` |  |
| 6503C0 | A | 650C60 | `` `void __cdecl FPSDrawCoords(int,int)'::`2'::`dynamic atexit destructor for 'aFont'' `` |  |
| 6503D0 | A | 650C70 | `` `void __cdecl CalculateDemoTimeLeft(void)'::`2'::`dynamic atexit destructor for 'aFont'' `` |  |
| 6503E0 | 2E | 650C80 | `` `dynamic atexit destructor for 'public: static std::string Sexy::D3DInterface::mErrorString'' `` |  |
| 650410 | A | 650CB0 | `` `dynamic atexit destructor for 'public: static Sexy::Image Sexy::GraphicsState::mStaticImage'' `` |  |
| 650420 | A | 650CC0 | `` `dynamic atexit destructor for 'gRenderCritSec'' `` |  |
| 650430 | 2E | 650CD0 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mErrorTitle'' `` |  |
| 650460 | 2E | 650D00 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mErrorText'' `` |  |
| 650490 | 2E | 650D30 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mUserText'' `` |  |
| 6504C0 | 2E | 650D60 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mUploadFileName'' `` |  |
| 6504F0 | A | 650D90 | `` `dynamic atexit destructor for 'public: static Sexy::HTTPTransfer Sexy::SEHCatcher::mSubmitReportTransfer'' `` |  |
| 650500 | 2F | 650DA0 | `` `dynamic atexit destructor for 'public: static std::wstring Sexy::SEHCatcher::mCrashMessage'' `` |  |
| 650530 | 2E | 650DD0 | `` `dynamic atexit destructor for 'public: static std::string Sexy::SEHCatcher::mSubmitHost'' `` |  |
| 650560 | 2F | 650E00 | `` `dynamic atexit destructor for 'public: static std::wstring Sexy::SEHCatcher::mSubmitMessage'' `` |  |
| 650590 | 2F | 650E30 | `` `dynamic atexit destructor for 'public: static std::wstring Sexy::SEHCatcher::mSubmitErrorMessage'' `` |  |
| 6505C0 | 5 | 650E60 | `` `dynamic atexit destructor for 'gPerfInfoSet'' `` |  |
| 6505D0 | 31 | 650E70 | `` `dynamic atexit destructor for 'gPerfRecordVector'' `` |  |
| 650610 | 24 | 650EB0 | `` `dynamic atexit destructor for 'gSexyAllocMap'' `` |  |
| 650640 | 2E | 650EE0 | `` Sexy::`dynamic atexit destructor for 'gAppDataFolder'' `` |  |
| 650670 | 2E | 650F10 | `` Sexy::NumberLocale::`dynamic atexit destructor for 'gLocaleString'' `` |  |
| 6506A0 | A | 650F40 | `` Sexy::NumberLocale::`dynamic atexit destructor for 'gLocaleObject'' `` |  |
| 6506B0 | A | 650F50 | `` `dynamic atexit destructor for 'gStringToIntMap'' `` |  |
| 6506C0 | 5 | 650F60 | `` Sexy::`dynamic atexit destructor for 'gSexyCache'' `` |  |
| 6506D0 | 2E | 650F70 | `` `dynamic atexit destructor for 'gJ2KCodecKey'' `` |  |
| 650700 | 2E | 650FA0 | `` ImageLib::`dynamic atexit destructor for 'gColorFileName'' `` |  |
| 650730 | 2E | 650FD0 | `` ImageLib::`dynamic atexit destructor for 'gAlphaFileName'' `` |  |
| 650760 | 5 | 651000 | `` `dynamic atexit destructor for 'gPakInterfaceStat'' `` |  |
| 650770 | 14 | 651010 | `` `dynamic atexit destructor for 'gSmallPrimes'' `` |  |
| 650784 | A | 651024 | `` std::`dynamic atexit destructor for 'classic_locale'' `` |  |
| 65078E | A | 65102E | `` std::`dynamic atexit destructor for 'initlocks'' `` |  |
| 650798 | 14 | 651038 | `` `private: static void __cdecl std::locale::_Locimp::_Locimp_Addfac(locale::_Locimp::_Locimp_Addfac *,locale::_Locimp::facet *,unsigned int)'::`11'::`dynamic atexit destructor for 'nomem'' `` |  |
| 6507AC | A | 65104C | `` std::`dynamic atexit destructor for 'initlocks'' `` |  |
| 6507B6 | A | 651056 | `` `dynamic atexit destructor for 'init_atexit'' `` |  |
| 6507C0 | 14 | 651060 | `` `void * __cdecl operator new(unsigned int)'::`6'::`dynamic atexit destructor for 'nomem'' `` |  |
| 6507E0 | C | 651080 | `` `dynamic atexit destructor for 'vtMissing'' `` |  |
