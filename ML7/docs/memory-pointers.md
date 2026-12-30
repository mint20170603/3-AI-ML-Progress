# 内存指针表（1051）

原版 1.0.0.1051 的主基址、从主基址走到各个对象的路径、类的成员、枚举和全局数据。ML7 和 ML9 的地址相同，直接查这张表；[ML4](../../ML4/docs/memory-pointers.md)、[ML3](../../ML3/docs/memory-pointers.md)、[ML1](../../ML1/docs/memory-pointers.md) 的主基址和数据的地址在各自的文件夹里，类的大小和成员的偏移都相同。

地址、偏移和类的大小都是十六进制，不写 `0x`；“字节”一栏是十进制。`[X]` 表示地址 X 处存着的 4 字节。

同样的内容画成树，从主基址一层一层往下看：[网页](../../docs/address-tables/memory-pointers-tree.md)、[文本文件](../../docs/address-tables/memory-pointers-tree.txt)。

- [基址与路径](#基址与路径)
- [类和结构](#类和结构)：[游戏主体](#游戏主体的类)、[游戏系统](#游戏系统的类)、[游戏界面](#游戏界面的类)、[TodLib](#todlib-的类)、[容器](#容器)、[框架](#框架和其他库的类)
- [枚举](#枚举)：[游戏](#游戏的枚举)、[特效](#特效和音效的枚举)、[资源编号](#资源编号)、[框架](#框架和其他库的枚举)
- [全局数据](#全局数据)：[变量](#变量)、[资源指针](#资源指针)、[常量表](#常量表)、[虚表](#虚表)、[类型信息](#类型信息)、[运行库](#运行库的数据)、[导入表](#导入表)、[浮点常数](#浮点常数)

## 基址与路径

主基址是 `6A9EC0`，那里存着 `LawnApp` 对象的地址。`[6A9EC0]+768` 处存着 `Board` 的地址，`[[6A9EC0]+768]` 才是 `Board` 对象；没有进入关卡时 `mBoard` 是 0。ML4、ML3、ML1 把 `6A9EC0` 换成自己的主基址，其余相同。

### 从主基址出发

| 对象 | 类 | 地址 | 说明 |
|---|---|---|---|
| `gLawnApp` | [`LawnApp`](#lawnapp) | `[6A9EC0]` | 应用程序对象 |
| `LawnApp::mWidgetManager` | [`Sexy::WidgetManager`](#sexy-widgetmanager) | `[[6A9EC0]+320]` | 控件管理器，分发输入并更新、绘制所有控件 |
| `LawnApp::mDDInterface` | [`Sexy::DDInterface`](#sexy-ddinterface) | `[[6A9EC0]+36C]` | DirectDraw 显示接口 |
| `LawnApp::mMusicInterface` | [`Sexy::MusicInterface`](#sexy-musicinterface) | `[[6A9EC0]+374]` | 音乐接口，本作为 BassMusicInterface |
| `LawnApp::mSoundManager` | [`Sexy::SoundManager`](#sexy-soundmanager) | `[[6A9EC0]+4B4]` | 音效管理器 |
| `LawnApp::mResourceManager` | [`Sexy::ResourceManager`](#sexy-resourcemanager) | `[[6A9EC0]+634]` | 资源管理器，按 resources.xml 载入图片、声音、字体 |
| `LawnApp::mBetaSupport` | [`Sexy::BetaSupport`](#sexy-betasupport) | `[[6A9EC0]+644]` | Beta 测试版的登录验证对象；启动时建立，析构时删除，正式版没有用到 |
| `LawnApp::mBoard` | [`Board`](#board) | `[[6A9EC0]+768]` | 当前关卡对象，禅境花园和智慧树也算；不在关卡中时为空 |
| 　`Board::mZombies` | [`Zombie`](#zombie) | `[[[6A9EC0]+768]+90]+i×15C` | 第 i 项：僵尸；用过的最大项数在 `[[6A9EC0]+768]+94` |
| 　`Board::mPlants` | [`Plant`](#plant) | `[[[6A9EC0]+768]+AC]+i×14C` | 第 i 项：植物；用过的最大项数在 `[[6A9EC0]+768]+B0` |
| 　`Board::mProjectiles` | [`Projectile`](#projectile) | `[[[6A9EC0]+768]+C8]+i×94` | 第 i 项：子弹；用过的最大项数在 `[[6A9EC0]+768]+CC` |
| 　`Board::mCoins` | [`Coin`](#coin) | `[[[6A9EC0]+768]+E4]+i×D8` | 第 i 项：掉落物：阳光、钱币、奖杯、植物卡等；用过的最大项数在 `[[6A9EC0]+768]+E8` |
| 　`Board::mLawnMowers` | [`LawnMower`](#lawnmower) | `[[[6A9EC0]+768]+100]+i×48` | 第 i 项：小推车；用过的最大项数在 `[[6A9EC0]+768]+104` |
| 　`Board::mGridItems` | [`GridItem`](#griditem) | `[[[6A9EC0]+768]+11C]+i×EC` | 第 i 项：场地物品：墓碑、弹坑、梯子、罐子、耙子等；用过的最大项数在 `[[6A9EC0]+768]+120` |
| 　`Board::mCursorObject` | [`CursorObject`](#cursorobject) | `[[[6A9EC0]+768]+138]` | 鼠标手持物对象，记录光标类型和拿着的植物或工具 |
| 　`Board::mCursorPreview` | [`CursorPreview`](#cursorpreview) | `[[[6A9EC0]+768]+13C]` | 鼠标所指格子上的种植预览对象，可种时显示半透明植物 |
| 　`Board::mAdvice` | [`MessageWidget`](#messagewidget) | `[[[6A9EC0]+768]+140]` | 屏幕提示文字控件（MessageWidget） |
| 　`Board::mSeedBank` | [`SeedBank`](#seedbank) | `[[[6A9EC0]+768]+144]` | 卡槽对象，含各张卡片 |
| 　　`SeedBank::mSeedPackets` | [`SeedPacket`](#seedpacket) | `[[[6A9EC0]+768]+144]+28+i×50` | 第 i 项，共 10 项：卡槽里的一张卡片 |
| 　`Board::mMenuButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+768]+148]` | 菜单按钮；花园、智慧树等模式中是“主菜单”按钮 |
| 　`Board::mStoreButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+768]+14C]` | 花园和智慧树的商店按钮、谁笑到最后的开始进攻按钮；一般关卡为空指针 |
| 　`Board::mToolTip` | [`ToolTipWidget`](#tooltipwidget) | `[[[6A9EC0]+768]+154]` | 鼠标悬停提示框（ToolTipWidget） |
| 　`Board::mDebugFont` | [`Sexy::Font`](#sexy-font) | `[[[6A9EC0]+768]+158]` | 调试文字用的字体（Arial Unicode MS，10 号） |
| 　`Board::mCutScene` | [`CutScene`](#cutscene) | `[[[6A9EC0]+768]+15C]` | 过场控制对象：开场、选卡、戴夫对话、失败等过场；内部计时单位为毫秒 |
| 　　`CutScene::mUpsellChallengeScreen` | [`ChallengeScreen`](#challengescreen) | `[[[[6A9EC0]+768]+15C]+44]` | 推销过场里展示的小游戏选关界面，平时为空指针 |
| 　`Board::mChallenge` | [`Challenge`](#challenge) | `[[[6A9EC0]+768]+160]` | 小游戏、解谜、生存等玩法的数据和控制对象 |
| 　`Board::mRowPickingArray` | [`TodSmoothArray`](#todsmootharray) | `[[6A9EC0]+768]+654+i×10` | 第 i 项，共 6 项：平滑随机数组的一项（选行用） |
| `LawnApp::mTitleScreen` | [`TitleScreen`](#titlescreen) | `[[6A9EC0]+76C]` | 加载界面；加载完成后删除，变为空 |
| `LawnApp::mGameSelector` | [`GameSelector`](#gameselector) | `[[6A9EC0]+770]` | 主菜单界面；不在主菜单时为空 |
| `LawnApp::mSeedChooserScreen` | [`SeedChooserScreen`](#seedchooserscreen) | `[[6A9EC0]+774]` | 选卡界面；每关开场时建立，开始战斗后为空 |
| 　`SeedChooserScreen::mStartButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+774]+88]` | 开始按钮；选满卡槽才能按，按下后开始关卡 |
| 　`SeedChooserScreen::mRandomButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+774]+8C]` | 随机选卡按钮（调试用）：补满空格并直接开始；开启作弊键时才显示 |
| 　`SeedChooserScreen::mViewLawnButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+774]+90]` | 查看草坪按钮；只在生存模式中途重新选卡时显示 |
| 　`SeedChooserScreen::mStoreButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+774]+94]` | 商店按钮：打开商店；商店未开放时隐藏 |
| 　`SeedChooserScreen::mAlmanacButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+774]+98]` | 图鉴按钮：打开图鉴；图鉴未开放时隐藏 |
| 　`SeedChooserScreen::mMenuButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+774]+9C]` | 菜单按钮：打开选项菜单 |
| 　`SeedChooserScreen::mImitaterButton` | [`GameButton`](#gamebutton) | `[[[6A9EC0]+774]+A0]` | 模仿者按钮：打开选择被模仿植物的窗口；没买时隐藏，已选模仿者时禁用 |
| 　`SeedChooserScreen::mChosenSeeds` | [`ChosenSeed`](#chosenseed) | `[[6A9EC0]+774]+A4+i×3C` | 第 i 项，共 53 项：选卡界面里的一张卡片 |
| 　`SeedChooserScreen::mToolTip` | [`ToolTipWidget`](#tooltipwidget) | `[[[6A9EC0]+774]+D28]` | 鼠标停在卡上时显示的提示框 |
| `LawnApp::mAwardScreen` | [`AwardScreen`](#awardscreen) | `[[6A9EC0]+778]` | 过关奖励界面，也用来显示帮助便条；未显示时为空 |
| `LawnApp::mCreditScreen` | [`CreditScreen`](#creditscreen) | `[[6A9EC0]+77C]` | 片尾 MV 界面；未播放时为空 |
| `LawnApp::mChallengeScreen` | [`ChallengeScreen`](#challengescreen) | `[[6A9EC0]+780]` | 小游戏、解谜、生存模式的选关界面；未显示时为空 |
| `LawnApp::mSoundSystem` | [`TodFoley`](#todfoley) | `[[6A9EC0]+784]` | 音效播放系统 TodFoley 的指针 |
| `LawnApp::mPoolEffect` | [`PoolEffect`](#pooleffect) | `[[6A9EC0]+818]` | 泳池水面效果对象 |
| `LawnApp::mZenGarden` | [`ZenGarden`](#zengarden) | `[[6A9EC0]+81C]` | 禅境花园管理对象 |
| `LawnApp::mEffectSystem` | [`EffectSystem`](#effectsystem) | `[[6A9EC0]+820]` | 特效系统，管理动画、粒子、拖尾和附件 |
| 　`EffectSystem::mParticleHolder` | [`TodParticleHolder`](#todparticleholder) | `[[[6A9EC0]+820]+0]` | 粒子管理器，存放所有粒子系统、发射器和粒子（各最多 1024 个） |
| 　　`TodParticleHolder::mParticleSystems` | [`TodParticleSystem`](#todparticlesystem) | `[[[[6A9EC0]+820]+0]+0]+i×2C` | 第 i 项：一个正在播放的粒子效果；用过的最大项数在 `[[[6A9EC0]+820]+0]+4` |
| 　　`TodParticleHolder::mEmitters` | [`TodParticleEmitter`](#todparticleemitter) | `[[[[6A9EC0]+820]+0]+1C]+i×B0` | 第 i 项：一个粒子发射器；用过的最大项数在 `[[[6A9EC0]+820]+0]+20` |
| 　　`TodParticleHolder::mParticles` | [`TodParticle`](#todparticle) | `[[[[6A9EC0]+820]+0]+38]+i×A0` | 第 i 项：一个粒子；用过的最大项数在 `[[[6A9EC0]+820]+0]+3C` |
| 　`EffectSystem::mTrailHolder` | [`TrailHolder`](#trailholder) | `[[[6A9EC0]+820]+4]` | 拖尾管理器，最多 1024 个，每项 0xEC 字节；正式版没有生成拖尾的代码 |
| 　　`TrailHolder::mTrails` | [`Trail`](#trail) | `[[[[6A9EC0]+820]+4]+0]+i×EC` | 第 i 项：一条拖尾；用过的最大项数在 `[[[6A9EC0]+820]+4]+4` |
| 　`EffectSystem::mReanimationHolder` | [`ReanimationHolder`](#reanimationholder) | `[[[6A9EC0]+820]+8]` | 动画管理器，存放所有动画（最多 1024 个） |
| 　　`ReanimationHolder::mReanimations` | [`Reanimation`](#reanimation) | `[[[[6A9EC0]+820]+8]+0]+i×A0` | 第 i 项：一个正在播放的动画；用过的最大项数在 `[[[6A9EC0]+820]+8]+4` |
| 　`EffectSystem::mAttachmentHolder` | [`AttachmentHolder`](#attachmentholder) | `[[[6A9EC0]+820]+C]` | 附件管理器，存放所有附件（把动画、粒子绑到物件上的记录，最多 1024 个） |
| 　　`AttachmentHolder::mAttachments` | [`Attachment`](#attachment) | `[[[[6A9EC0]+820]+C]+0]+i×30C` | 第 i 项：附件：最多 16 个挂接项；用过的最大项数在 `[[[6A9EC0]+820]+C]+4` |
| `LawnApp::mReanimatorCache` | [`ReanimatorCache`](#reanimatorcache) | `[[6A9EC0]+824]` | 动画预先画成的图像缓存（植物、僵尸、小推车） |
| `LawnApp::mProfileMgr` | [`ProfileMgr`](#profilemgr) | `[[6A9EC0]+828]` | 用户档案管理器，保存所有用户 |
| `LawnApp::mPlayerInfo` | [`PlayerInfo`](#playerinfo) | `[[6A9EC0]+82C]` | 当前用户的存档数据；没有用户时为空 |
| `LawnApp::mLastLevelStats` | [`LevelStats`](#levelstats) | `[[6A9EC0]+830]` | 上一关的统计对象，只记过关时未启动的小推车数；只写不读 |
| `LawnApp::mMusic` | [`Music`](#music) | `[[6A9EC0]+83C]` | 背景音乐管理对象 |
| `LawnApp::mDRM` | [`PopDRMComm`](#popdrmcomm) | `[[6A9EC0]+878]` | DRM 通信对象，启动时建立，用来查询是否已注册和发起购买 |
| `LawnApp::mKonamiCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+890]` | 检测按键“上上下下左右左右BA”；输入后只播放一个音效 |
| `LawnApp::mMustacheCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+894]` | 检测输入 mustache，切换胡子模式 |
| `LawnApp::mMoustacheCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+898]` | 检测输入 moustache（英式拼写），同样切换胡子模式 |
| `LawnApp::mSuperMowerCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+89C]` | 检测输入 trickedout，切换超级小推车模式 |
| `LawnApp::mSuperMowerCheck2` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+8A0]` | 检测输入 tricked out（带空格），作用相同 |
| `LawnApp::mFutureCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+8A4]` | 检测输入 future，切换未来模式 |
| `LawnApp::mPinataCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+8A8]` | 检测输入 pinata，切换皮纳塔模式；智慧树高度要达到 1000 |
| `LawnApp::mDanceCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+8AC]` | 检测输入 dance，切换跳舞模式；智慧树高度要达到 500 |
| `LawnApp::mDaisyCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+8B0]` | 检测输入 daisies，切换雏菊模式；智慧树高度要达到 100 |
| `LawnApp::mSukhbirCheck` | [`TypingCheck`](#typingcheck) | `[[6A9EC0]+8B4]` | 检测输入 sukhbir，切换 Sukhbir 模式 |

`DataArray` 里已经消失的对象仍占着位置：每项里接在对象后面的编号 `mID`，高 16 位是 0 就是空位。

### 其他常用的全局数据

| 名字 | 地址 | 类型 | 说明 |
|---|---|---|---|
| `gSexyAppBase` | `6A9F38` | `SexyAppBase*` | 程序主对象的指针（实际是 LawnApp）；SexyAppBase 构造时设置，析构时清空 |
| `gSexyApp` | `6AA00C` | `SexyApp*` | 程序主对象的指针（SexyApp 类型），SexyApp 构造时设置；本版只写不读 |
| `gEffectSystem` | `6A9EB8` | `EffectSystem*` | 特效系统对象的指针（管理粒子、拖尾、动画、附着物），初始化时设置，释放时清空 |
| `gReanimatorDefArray` | `6A9EE8` | `ReanimatorDefinition*` | 各种动画的定义数组，下标为 ReanimationType；内容在首次用到或预载时才载入 |
| `gReanimatorDefCount` | `6A9EE4` | `int` | gReanimatorDefArray 的项数，载入后为 143（动画的种类数），释放时清零 |
| `gParticleDefArray` | `6A9F0C` | `TodParticleDefinition*` | 各种粒子效果的定义数组，下标为 ParticleEffect；载入时读取全部文件 |
| `gParticleDefCount` | `6A9F08` | `int` | gParticleDefArray 的项数，载入后为 106（粒子效果的种类数），释放时清零 |
| `gTrailDefArray` | `6A9F24` | `TrailDefinition*` | 各种拖尾的定义数组，下标为 TrailType |
| `gFoleyParamArray` | `6A9F00` | `FoleyParams*` | 各种音效组的参数表（音高范围、音效编号、标志）的指针，下标为 FoleyType |
| `gReanimationParamArray` | `6A9EF0` | `ReanimationParams*` | 各种动画的参数表（种类、文件名、标志）的指针，下标为 ReanimationType |
| `gParticleParamArray` | `6A9F14` | `ParticleParams*` | 粒子效果参数表（种类、文件名）的指针；只写不读 |
| `gZombieDefs` | `69DA80` | `ZombieDefinition[33]` | 33 种僵尸的定义：动画、出怪点数、起始关卡、最早波次、出怪权重、名字，下标为 ZombieType |
| `gPlantDefs` | `69F2B0` | `PlantDefinition[53]` | 53 种植物的定义：动画、阳光价格、冷却时间、攻击或产出间隔、名字等，下标为 SeedType |
| `gProjectileDefinition` | `69F1C0` | `ProjectileDefinition[14]` | 14 种子弹的定义：类型、贴图行号（全为 0）、伤害，下标为 ProjectileType |
| `gZombieAllowedLevels` | `6A35B0` | `ZombieAllowedLevels[33]` | 冒险模式出怪表：33 种僵尸在 50 关里各自能否出现（1 能），下标为 ZombieType |
| `gChallengeDefs` | `6A2BA0` | `ChallengeDefinition[72]` | 72 个模式（生存、小游戏、解谜等）的定义：图标、所在页和行列、名字，下标为 GameMode 减 1 |
| `gZombieWaves` | `6A34E8` | `int[50]` | 冒险模式 50 关的僵尸波数（4～30），下标为关卡减 1；二周目起多数关再增加 |
| `gBossZombieList` | `69DE1C` | `ZombieType[12]` | 僵王博士后期放出的 12 种僵尸，随机选一种；最后的伽刚特尔不在第一行出现 |
| `gLawnApp` | `6A9EC0` | `LawnApp*` | 游戏主对象的指针（LawnApp），WinMain 里创建；与 gSexyAppBase 是同一个对象 |
| `gBass` | `6A9FF0` | `BASS_INSTANCE*` | BASS 音频库的接口对象（bass.dll 的各函数指针）；首次加载时创建，没人使用时释放 |
| `gJ2KCodec` | `6AA008` | `HINSTANCE__*` | JPEG2000 解码库 j2k-codec.dll 的模块句柄；为空时不能读 jp2、j2k 图片 |
| `gPakInterface` | `69CC24` | `PakInterface*` | 指向唯一的资源包对象 PakInterface（读 main.pak）；代码直接用那个对象，不读这个指针 |
| `gSexyCache` | `75B2D4` | `Sexy::SexyCache` | 与外部缓存程序 SexyCache.exe 的连接（共享内存）；该程序没运行或没开调试键时不使用 |
| `gSlowMo` | `6A9EAA` | `bool` | 是否慢速运行（每 4 帧才更新一次），调试键 7 切换 |
| `gFastMo` | `6A9EAB` | `bool` | 是否快速运行（每帧更新 20 次），调试键 6 切换 |

## 类和结构

类的大小、成员的偏移和类型取自反编译项目的调试信息，在 ML7、ML4、ML3、ML1 里都相同；原版能证明到什么程度，见[数据说明](../../docs/address-tables/data/README.zh-CN.md#内存表的说明)。整数类型没有特别说明的都是 4 字节。

### 游戏主体的类

`LawnApp`、`Board`、植物、僵尸、子弹、掉落物等。

| 类 | 大小 | 说明 |
|---|---|---|
| [`BeghouledBoardState`](#beghouledboardstate) | D8 | 宝石迷阵棋盘的临时副本 |
| [`Board`](#board) | 57B0 | 战场 |
| [`BungeeDropGrid`](#bungeedropgrid) | 28C | 蹦极僵尸空降时可选的格子表 |
| [`Challenge`](#challenge) | BC | 小游戏、解谜和生存模式的关卡状态 |
| [`Coin`](#coin) | D0 | 掉落物：阳光、钱币、奖杯、植物卡等 |
| [`CursorObject`](#cursorobject) | 4C | 鼠标上拿着的东西 |
| [`CursorPreview`](#cursorpreview) | 2C | 种植预览（格子上半透明的植物） |
| [`CutScene`](#cutscene) | 4C | 开场动画（选卡前后的镜头和僵尸列队） |
| [`GameObject`](#gameobject) | 24 | 战场物体的基类 |
| [`GridItem`](#griditem) | E8 | 场地物品：墓碑、弹坑、梯子、罐子、耙子等 |
| [`HitResult`](#hitresult) | 8 | 鼠标点中的物体 |
| [`LawnApp`](#lawnapp) | 8C8 | 游戏的应用程序对象（主基址指向它） |
| [`LawnEditWidget`](#lawneditwidget) | 12C | 游戏的输入框 |
| [`LawnMower`](#lawnmower) | 44 | 小推车 |
| [`LevelStats`](#levelstats) | 4 | 本关的统计 |
| [`MagnetItem`](#magnetitem) | 14 | 磁力菇或吸金磁吸到的一件物品 |
| [`MessageWidget`](#messagewidget) | 31C | 战场上的提示文字 |
| [`MotionTrailFrame`](#motiontrailframe) | C | 蜗牛残影的一帧 |
| [`Plant`](#plant) | 148 | 植物 |
| [`PlantDefinition`](#plantdefinition) | 24 | 一种植物的定义 |
| [`PlantsOnLawn`](#plantsonlawn) | 10 | 一个格子上的各层植物 |
| [`Projectile`](#projectile) | 90 | 子弹 |
| [`ProjectileDefinition`](#projectiledefinition) | C | 一种子弹的定义 |
| [`RenderItem`](#renderitem) | C | 一个要绘制的物体和它的图层 |
| [`SeedBank`](#seedbank) | 350 | 卡槽 |
| [`SeedPacket`](#seedpacket) | 50 | 卡槽里的一张卡片 |
| [`SpecialGridPlacement`](#specialgridplacement) | 10 | 禅境花园特殊场地里一个盆位的坐标 |
| [`ToolTipWidget`](#tooltipwidget) | 78 | 悬停提示 |
| [`ZenGarden`](#zengarden) | C | 禅境花园 |
| [`Zombie`](#zombie) | 158 | 僵尸 |
| [`ZombieAllowedLevels`](#zombieallowedlevels) | CC | 一种僵尸在各关能否出现 |
| [`ZombieDefinition`](#zombiedefinition) | 1C | 一种僵尸的定义 |
| [`ZombieDrawPosition`](#zombiedrawposition) | 1C | 绘制僵尸时的位置和各部分偏移 |
| [`ZombiePicker`](#zombiepicker) | 110 | 出怪选择器：本波还剩的点数和各种僵尸已选数 |

<a id="beghouledboardstate"></a>
#### BeghouledBoardState

宝石迷阵棋盘的临时副本；大小 `D8`（216 字节）；源码 `Lawn/Challenge.h:44`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `SeedType[9][6]` | `mSeedType` | 宝石迷阵棋盘快照 [列][行]：每格的植物类型，-1 为空格 |

<a id="board"></a>
#### Board

战场；大小 `57B0`（22448 字节）；源码 `Lawn/Board.h:114`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 |  |  | 继承自 [`Sexy::ButtonListener`](#sexy-buttonlistener)（只有虚表指针） |
| 8C | `LawnApp*` | `mApp` | 指向 LawnApp 的指针 |
| 90 | `DataArray<Zombie>` | `mZombies` | 僵尸对象数组，容量 1024 |
| AC | `DataArray<Plant>` | `mPlants` | 植物对象数组，容量 1024 |
| C8 | `DataArray<Projectile>` | `mProjectiles` | 子弹对象数组，容量 1024 |
| E4 | `DataArray<Coin>` | `mCoins` | 掉落物（阳光、钱币、奖励、可用卡片等）对象数组，容量 1024 |
| 100 | `DataArray<LawnMower>` | `mLawnMowers` | 小推车对象数组，容量 32 |
| 11C | `DataArray<GridItem>` | `mGridItems` | 场地物品（墓碑、弹坑、梯子、传送门、罐子、钉耙等）对象数组，容量 128 |
| 138 | `CursorObject*` | `mCursorObject` | 鼠标手持物对象，记录光标类型和拿着的植物或工具 |
| 13C | `CursorPreview*` | `mCursorPreview` | 鼠标所指格子上的种植预览对象，可种时显示半透明植物 |
| 140 | `MessageWidget*` | `mAdvice` | 屏幕提示文字控件（MessageWidget） |
| 144 | `SeedBank*` | `mSeedBank` | 卡槽对象，含各张卡片 |
| 148 | `GameButton*` | `mMenuButton` | 菜单按钮；花园、智慧树等模式中是“主菜单”按钮 |
| 14C | `GameButton*` | `mStoreButton` | 花园和智慧树的商店按钮、谁笑到最后的开始进攻按钮；一般关卡为空指针 |
| 150 | `bool` | `mIgnoreMouseUp` | 按下鼠标时若不能操作按钮则为 true，随后的松开事件被忽略 |
| 154 | `ToolTipWidget*` | `mToolTip` | 鼠标悬停提示框（ToolTipWidget） |
| 158 | `Sexy::Font*` | `mDebugFont` | 调试文字用的字体（Arial Unicode MS，10 号） |
| 15C | `CutScene*` | `mCutScene` | 过场控制对象：开场、选卡、戴夫对话、失败等过场；内部计时单位为毫秒 |
| 160 | `Challenge*` | `mChallenge` | 小游戏、解谜、生存等玩法的数据和控制对象 |
| 164 | `bool` | `mPaused` | 游戏是否暂停，true 时场上不更新 |
| 168 | `GridSquareType[9][6]` | `mGridSquareType` | 每格类型 [列][行]：1 草地，2 裸土，3 水池，4 高地 |
| 240 | `int[9][6]` | `mGridCelLook` | 每格的随机外观编号（0～19），决定墓碑和雾的图案 |
| 318 | `int[9][6][2]` | `mGridCelOffset` | 每格墓碑图案的随机偏移（-5～4 像素），末维 0 为横向，1 为纵向 |
| 4C8 | `int[9][7]` | `mGridCelFog` | 每格浓雾的浓度 [列][行]，0 为无雾，最大 255（最左一列雾为 200） |
| 5C4 | `bool` | `mEnableGraveStones` | true 时墓碑从地下升起；开场过场演到墓碑出现时设为 true |
| 5C8 | `int` | `mSpecialGraveStoneX` | 没有使用，只在构造函数里设为 -1 |
| 5CC | `int` | `mSpecialGraveStoneY` | 没有使用，只在构造函数里设为 -1 |
| 5D0 | `float` | `mFogOffset` | 浓雾向右的偏移（像素）；被吹散时变大，雾回来时减到 0 |
| 5D4 | `int` | `mFogBlownCountDown` | 浓雾吹散后的倒计时（帧），三叶草设为 4000，低于 2000 时雾逐渐飘回 |
| 5D8 | `PlantRowType[6]` | `mPlantRow` | 每行地形：0 裸土，1 普通，2 水池，3 高地 |
| 5F0 | `int[6]` | `mWaveRowGotLawnMowered` | 每行最近一次启动小推车时的波数，初值 -100；两波内该行出怪权重降低 |
| 608 | `int` | `mBonusLawnMowersRemaining` | 备用小推车剩余数；没有代码增加它，始终为 0，功能未启用 |
| 60C | `int[6]` | `mIceMinX` | 每行冰道最左端的横坐标，没有冰时为 800 |
| 624 | `int[6]` | `mIceTimer` | 每行冰道的剩余时间（帧），雪橇车驶过时设为 3000，0 为没有冰 |
| 63C | `ParticleSystemID[6]` | `mIceParticleID` | 每行冰道前端闪光粒子的 ID |
| 654 | `TodSmoothArray[6]` | `mRowPickingArray` | 选择出怪行用的平滑随机数组，存放每行的权重和历史 |
| 6B4 | `ZombieType[100][50]` | `mZombiesInWave` | 出怪列表 [波][序号]：最多 100 波、每波 50 只，-1 为该波结尾 |
| 54D4 | `bool[100]` | `mZombieAllowed` | 每种僵尸是否允许在本关出现，下标为僵尸类型 |
| 5538 | `int` | `mSunCountDown` | 下一个天降阳光的倒计时（帧），到 0 时掉落并重新计时 |
| 553C | `int` | `mNumSunsFallen` | 本关已掉落的天降阳光数，越多间隔越长 |
| 5540 | `int` | `mShakeCounter` | 画面震动的剩余时间（帧），开始时为 12，到 0 时画面归位 |
| 5544 | `int` | `mShakeAmountX` | 画面横向震动的幅度（像素），震动时随机反向 |
| 5548 | `int` | `mShakeAmountY` | 画面纵向震动的幅度（像素） |
| 554C | `BackgroundType` | `mBackground` | 场景：0 白天，1 夜晚，2 泳池，3 浓雾，4 屋顶，5 僵王屋顶，6 蘑菇园，7 温室，8 水族馆，9 智慧树 |
| 5550 | `int` | `mLevel` | 冒险模式的关卡编号（1～50），其他模式为 0 |
| 5554 | `int` | `mSodPosition` | 铺草皮过场的进度，0～1000，1000 为已铺满 |
| 5558 | `int` | `mPrevMouseX` | 上一次更新时的鼠标横坐标，用于判断玉米加农炮准星是否显示 |
| 555C | `int` | `mPrevMouseY` | 上一次更新时的鼠标纵坐标，用于判断玉米加农炮准星是否显示 |
| 5560 | `int` | `mSunMoney` | 当前阳光数，上限 9990 |
| 5564 | `int` | `mNumWaves` | 本关的总波数；生存模式为每轮的波数 |
| 5568 | `int` | `mMainCounter` | 本关进行的帧数，开场选卡和暂停时不增加 |
| 556C | `int` | `mEffectCounter` | 场地运行的帧数，选卡时也增加，暂停时不增加；只用来画雨 |
| 5570 | `int` | `mDrawCount` | 画面已绘制的次数，用于计算帧率；窗口失去焦点或最小化时重置为 1 |
| 5574 | `int` | `mRiseFromGraveCounter` | 最后一波刷新后，僵尸从墓碑、水中或空中出现的倒计时（帧），初值 200 |
| 5578 | `int` | `mOutOfMoneyCounter` | 阳光不足时阳光数字闪红的剩余时间（帧），初值 70 |
| 557C | `int` | `mCurrentWave` | 已刷新的波数，从 0 开始，生存模式每轮重新计数 |
| 5580 | `int` | `mTotalSpawnedWaves` | 本关（轮）实际刷新的总波数，含重复的波；超过 70 后不再掉落战利品 |
| 5584 | `TutorialState` | `mTutorialState` | 新手教程的进度（TutorialState），0 为没有教程 |
| 5588 | `ParticleSystemID` | `mTutorialParticleID` | 教程箭头粒子的 ID |
| 558C | `int` | `mTutorialTimer` | 教程提示的倒计时（帧），到 0 时显示下一条提示，-1 为停用 |
| 5590 | `int` | `mLastBungeeWave` | 没有使用，只在初始化出怪时设为 0 |
| 5594 | `int` | `mZombieHealthToNextWave` | 本波总血量降到此值就提前刷新下一波：初始的 50%～65%，旗帜波前为 0，-1 为未设定 |
| 5598 | `int` | `mZombieHealthWaveStart` | 本波僵尸刷新完时，由 TotalZombiesHealthInWave 算出的血量：二类饰品只算 20%；蹦极僵尸、被魅惑的、已死或垂死的、mRelatedZombieID 不为 0 的僵尸不算 |
| 559C | `int` | `mZombieCountDown` | 下一波刷新的倒计时（帧），到 0 时刷新；血量条件达成时缩短为 200 |
| 55A0 | `int` | `mZombieCountDownStart` | 下一波倒计时的初始值（帧） |
| 55A4 | `int` | `mHugeWaveCountDown` | “一大波僵尸”提示后的倒计时（帧），初值 750，到 0 时刷新旗帜波 |
| 55A8 | `bool[66]` | `mHelpDisplayed` | 每条提示是否已显示过（下标为 AdviceType，共 66 项），显示过的不再出现 |
| 55EC | `AdviceType` | `mHelpIndex` | 当前提示的编号（AdviceType），-1 为没有编号 |
| 55F0 | `bool` | `mFinalBossKilled` | 没有使用，只在构造函数里设为 false |
| 55F1 | `bool` | `mShowShovel` | 是否显示铲子，显示时才能拿起 |
| 55F4 | `int` | `mCoinBankFadeCount` | 金钱显示的剩余时间（帧），显示时设为 1000，最后 15 帧淡出 |
| 55F8 | `DebugTextMode` | `mDebugTextMode` | 调试文字：0 无，1 出怪，2 音乐，3 内存，4 碰撞框；1051 没有按键能切换 |
| 55FC | `bool` | `mLevelComplete` | true 表示过关（或本轮）流程已结束，随即结算并离开关卡或进入下一轮 |
| 5600 | `int` | `mBoardFadeOutCounter` | 过关后离开关卡的倒计时（帧），初值 600（每大关第 9 关为 500），-1 为未开始 |
| 5604 | `int` | `mNextSurvivalStageCounter` | 生存、砸罐子等多轮玩法完成一轮后，进入下一轮的倒计时（帧），初值 500 |
| 5608 | `int` | `mScoreNextMowerCounter` | 过关后下一辆小推车换成金币的倒计时（帧），首次 200，之后每次 40 |
| 560C | `bool` | `mLevelAwardSpawned` | 过关奖励是否已产生；为 true 后不再出怪，也不再掉落天降阳光 |
| 5610 | `int` | `mProgressMeterWidth` | 进度条已推进的长度，0～150 |
| 5614 | `int` | `mFlagRaiseCounter` | 进度条上旗帜升起动画的倒计时（帧），刷新旗帜波时设为 100 |
| 5618 | `int` | `mIceTrapCounter` | 寒冰菇冻结的剩余时间（帧），设为 300；期间水面静止，水中和空中不刷出僵尸 |
| 561C | `int` | `mBoardRandSeed` | 出怪随机种子的一部分：一般为程序启动时间（Unix 秒），生存模式为随机数 |
| 5620 | `ParticleSystemID` | `mPoolSparklyParticleID` | 泳池水面闪光粒子的 ID |
| 5624 | `ReanimationID[6][12]` | `mFwooshID` | 火爆辣椒的火焰动画 ID：6 行，每行 12 个 |
| 5744 | `int` | `mFwooshCountDown` | 火爆辣椒火焰的剩余时间（帧），初值 100，最后 50 帧逐个熄灭 |
| 5748 | `int` | `mTimeStopCounter` | 大于 0 时场上停止更新并蒙上灰白色；没有代码把它设为非 0，功能未启用 |
| 574C | `bool` | `mDroppedFirstCoin` | 本关是否已掉落过战利品；首次冒险 2-1 第 6 波后仍未掉过时必掉银币 |
| 5750 | `int` | `mFinalWaveSoundCounter` | “最后一波”音效的倒计时（帧），初值 60，到 0 时播放 |
| 5754 | `int` | `mCobCannonCursorDelayCounter` | 点击玉米加农炮后的倒计时（帧），初值 30；期间在原处 100 像素内点击不发射 |
| 5758 | `int` | `mCobCannonMouseX` | 点击玉米加农炮时的鼠标横坐标 |
| 575C | `int` | `mCobCannonMouseY` | 点击玉米加农炮时的鼠标纵坐标 |
| 5760 | `bool` | `mKilledYeti` | 本关是否击败过雪人僵尸；为 true 时重新开始本关不再保证出现雪人 |
| 5761 | `bool` | `mMustacheMode` | 胡子秘籍（mustache）是否开启：僵尸长出胡子 |
| 5762 | `bool` | `mSuperMowerMode` | 改装小推车秘籍（trickedout）是否开启：草坪小推车换成改装外观 |
| 5763 | `bool` | `mFutureMode` | 未来秘籍（future）是否开启：僵尸戴上未来墨镜 |
| 5764 | `bool` | `mPinataMode` | 糖果秘籍（pinata）是否开启：僵尸掉头时撒出糖果 |
| 5765 | `bool` | `mDanceMode` | 跳舞秘籍（dance）是否开启：普通、路障、铁桶僵尸跳着舞前进 |
| 5766 | `bool` | `mDaisyMode` | 雏菊秘籍（daisies）是否开启：僵尸倒下处留下雏菊 |
| 5767 | `bool` | `mSukhbirMode` | sukhbir 秘籍是否开启，这里只用来切换；换不换呻吟声看 LawnApp 的同名字段 |
| 5768 | `BoardResult` | `mPrevBoardResult` | 进入本关前上一局的结果（BoardResult）；2 输、3 重新开始时冒险僵王关不再播放戴夫对话 |
| 576C | `int` | `mTriggeredLawnMowers` | 本关启动过的小推车数量；只写不读 |
| 5770 | `int` | `mPlayTimeActiveLevel` | 本关有操作的时间（秒）；1051 没有编入计时代码，始终为 0，没有使用 |
| 5774 | `int` | `mPlayTimeInactiveLevel` | 本关暂停或无操作的时间（秒）；1051 没有编入计时代码，始终为 0，没有使用 |
| 5778 | `int` | `mMaxSunPlants` | 本局场上向日葵和阳光菇总数的最大值；只作统计，没有其他用处 |
| 577C | `int` | `mStartDrawTime` | 开始统计帧率的时刻（GetTickCount 毫秒）；只写不读 |
| 5780 | `int` | `mIntervalDrawTime` | 当前帧率统计区间的开始时刻（毫秒），每超过 10 秒重新开始 |
| 5784 | `int` | `mIntervalDrawCountStart` | 当前帧率统计区间开始时的 mDrawCount |
| 5788 | `float` | `mMinFPS` | 各 10 秒区间平均帧率的最小值，初值 1000；只作统计 |
| 578C | `int` | `mPreloadTime` | 进关时预加载资源所用的时间（毫秒）；只写不读 |
| 5790 | `int` | `mGameID` | 本局编号，取创建时的系统时间（Unix 秒）；只写不读 |
| 5794 | `int` | `mGravesCleared` | 本关被墓碑吞噬者清除的墓碑数；只写不读 |
| 5798 | `int` | `mPlantsEaten` | 本关被僵尸吃掉、压扁、偷走或炸毁的植物数；只写不读 |
| 579C | `int` | `mPlantsShoveled` | 本关用铲子铲掉的植物数；只写不读 |
| 57A0 | `int` | `mCoinsCollected` | 本关获得的金钱，单位为 10 元（银币 1、金币 5、钻石 100）；只写不读 |
| 57A4 | `int` | `mDiamondsCollected` | 本关收集的钻石数；只写不读 |
| 57A8 | `int` | `mPottedPlantsCollected` | 本关获得的花园盆栽数；只写不读 |
| 57AC | `int` | `mChocolateCollected` | 本关获得的巧克力数；只写不读 |

<a id="bungeedropgrid"></a>
#### BungeeDropGrid

蹦极僵尸空降时可选的格子表；大小 `28C`（652 字节）；源码 `Lawn/Board.h:107`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodWeightedGridArray[54]` | `mGridArray` | 蹦极投放僵尸的候选格及权重：第 5～9 列共 25 格，初始 10000，选过的降为 1 |
| 288 | `int` | `mGridArrayCount` | mGridArray 的有效项数，固定为 25 |

<a id="challenge"></a>
#### Challenge

小游戏、解谜和生存模式的关卡状态；大小 `BC`（188 字节）；源码 `Lawn/Challenge.h:50`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向 LawnApp 的指针 |
| 4 | `Board*` | `mBoard` | 指向 Board 的指针 |
| 8 | `bool` | `mBeghouledMouseCapture` | 宝石迷阵中是否正按住植物拖动 |
| C | `int` | `mBeghouledMouseDownX` | 宝石迷阵中按下植物时的鼠标横坐标 |
| 10 | `int` | `mBeghouledMouseDownY` | 宝石迷阵中按下植物时的鼠标纵坐标 |
| 14 | `bool[9][6]` | `mBeghouledEated` | 宝石迷阵 [列][行] 的植物是否被吃掉而留下弹坑，true 的格不再补植物 |
| 4A | `bool[3]` | `mBeghouledPurcasedUpgrade` | 宝石迷阵是否已购买升级：[0] 双发射手，[1] 大喷菇，[2] 高坚果 |
| 50 | `int` | `mBeghouledMatchesThisMove` | 宝石迷阵中本次移动引发的连续消除次数，越多掉落的阳光越多 |
| 54 | `ChallengeState` | `mChallengeState` | 玩法状态：0 正常，1～3 宝石迷阵，4 老虎机转动，5～7 雷雨闪电，8 花园界面淡出，9 砸罐，10 谁笑到最后进攻，11～14 智慧树 |
| 58 | `int` | `mChallengeStateCounter` | 当前玩法状态的计时（帧），多为倒计时，谁笑到最后进攻时递增 |
| 5C | `int` | `mConveyorBeltCounter` | 传送带下一张卡片的倒计时（帧），到 0 时给出一张；带上卡片越多间隔越长 |
| 60 | `int` | `mChallengeScore` | 小游戏得分：宝石迷阵消除数（75 过关）、我是僵尸吃掉的脑子数（5 过关）、找到的松鼠数（7 过关） |
| 64 | `bool` | `mShowBowlingLine` | 坚果保龄球是否显示红线，坚果只能放在红线左边 |
| 68 | `SeedType` | `mLastConveyorSeedType` | 传送带上一次选出的植物（卡槽满时也会更新），下次它的抽取权重减半 |
| 6C | `int` | `mSurvivalStage` | 已完成的轮数，从 0 开始（生存、砸罐子、我是僵尸无尽、谁笑到最后） |
| 70 | `int` | `mSlotMachineRollCount` | 老虎机已拉动的次数，少于 3 次时拉杆闪烁提示；误点卡片时减到最多 2 |
| 74 | `ReanimationID` | `mReanimChallenge` | 玩法专用动画的 ID：老虎机拉杆、砸罐木槌或智慧树 |
| 78 | `ReanimationID[6]` | `mReanimCloud` | 智慧树场景 6 朵云的动画 ID |
| 90 | `int[6]` | `mCloudCounter` | 每朵云再次飘出前的倒计时（帧），0 为正在飘动 |
| A8 | `int` | `mChallengeGridX` | 宝石迷阵转转看中鼠标所指 2×2 方块左上格的列，-1 为无；砸罐子中为被砸罐子的列 |
| AC | `int` | `mChallengeGridY` | 宝石迷阵转转看中鼠标所指 2×2 方块左上格的行，-1 为无；砸罐子中为被砸罐子的行 |
| B0 | `int` | `mScaryPotterPots` | 本轮放置的罐子数；只写不读 |
| B4 | `int` | `mRainCounter` | 下一次产生雨滴溅落效果的倒计时（帧），每次 10～20 |
| B8 | `int` | `mTreeOfWisdomTalkIndex` | 智慧树当前所说文字的编号（字符串 [TREE_OF_WISDOM_编号]） |

<a id="coin"></a>
#### Coin

掉落物：阳光、钱币、奖杯、植物卡等；大小 `D0`（208 字节）；在 `DataArray` 里每项占 `D8`，`+D0` 是 4 字节的编号，后面有 4 字节的填充；源码 `Lawn/Coin.h:14`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址）（继承自 GameObject） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board（继承自 GameObject） |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0（继承自 GameObject） |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0（继承自 GameObject） |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围（继承自 GameObject） |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围（继承自 GameObject） |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假（继承自 GameObject） |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1（继承自 GameObject） |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移（继承自 GameObject） |
| 24 | `float` | `mPosX` | 物品当前的 X 坐标（像素，浮点） |
| 28 | `float` | `mPosY` | 物品当前的 Y 坐标（像素，浮点） |
| 2C | `float` | `mVelX` | 水平速度，单位为像素/帧 |
| 30 | `float` | `mVelY` | 垂直速度（像素/帧，向下为正）；植物产生和掉落的物品逐帧加快，天降的不变 |
| 34 | `float` | `mScale` | 显示缩放比例，1 为原大小；小阳光 0.5、大阳光 2，收集途中会缩小 |
| 38 | `bool` | `mDead` | true 表示物品已消失，等待从列表中移除 |
| 3C | `int` | `mFadeCount` | 淡出倒计时（帧），开始消失时为 15，到 0 时删除；平时为 0 |
| 40 | `float` | `mCollectX` | 被收集那一刻的 X 坐标，关卡奖励由此飞向屏幕中央 |
| 44 | `float` | `mCollectY` | 被收集那一刻的 Y 坐标，关卡奖励由此飞向屏幕中央 |
| 48 | `int` | `mGroundY` | 落地的 Y 坐标，下落到这里就停住 |
| 4C | `int` | `mCoinAge` | 物品已存在的帧数，每帧加 1 |
| 50 | `bool` | `mIsBeingCollected` | true 表示已被收集、正飞向目标；卡片则表示正拿在鼠标上 |
| 54 | `int` | `mDisappearCounter` | 落地后每帧加 1，到时限就淡出：一般 750 帧，钻石等 1500，花园 6000 |
| 58 | `CoinType` | `mType` | 物品类型：1 银币、2 金币、3 钻石、4 阳光、5 小阳光、6 大阳光，其余见 CoinType |
| 5C | `CoinMotion` | `mCoinMotion` | 出现方式：0 天降、1 缓慢天降、2 植物产生、3 掉落、4 小推车、5 礼物散出、6 僵王 |
| 60 | `AttachmentID` | `mAttachmentID` | 附着的动画和粒子（阳光、钱币动画、弹跳箭头）的 ID，0 表示没有 |
| 64 | `float` | `mCollectionDistance` | 收集途中离目标的距离（像素），小于 8（钱币 12）时入账 |
| 68 | `SeedType` | `mUsableSeedType` | 可拾取卡片（类型 16）的植物编号，其他物品为 -1 |
| 70 | `PottedPlant` | `mPottedPlantSpec` | 盆栽礼盒（类型 17、19）里的盆栽数据，收集后加入禅境花园 |
| C8 | `bool` | `mNeedsBouncyArrow` | true 表示落地后要显示弹跳箭头：关卡奖励、解锁礼盒、2-1 的第一枚钱币 |
| C9 | `bool` | `mHasBouncyArrow` | true 表示弹跳箭头已加上，停留时限也变为 1500 帧 |
| CA | `bool` | `mHitGround` | 是否已落地，第一次落地时置 true 并播放落地声 |
| CC | `int` | `mTimesDropped` | 拿起的卡片被放回的次数，第一次放回时把消失计时压到 1200 帧以内 |

<a id="cursorobject"></a>
#### CursorObject

鼠标上拿着的东西；大小 `4C`（76 字节）；源码 `Lawn/CursorObject.h:6`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址）（继承自 GameObject） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board（继承自 GameObject） |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0（继承自 GameObject） |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0（继承自 GameObject） |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围（继承自 GameObject） |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围（继承自 GameObject） |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假（继承自 GameObject） |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1（继承自 GameObject） |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移（继承自 GameObject） |
| 24 | `int` | `mSeedBankIndex` | 手持植物来自卡槽第几格（从 0 起），不是取自卡槽时为 -1 |
| 28 | `SeedType` | `mType` | 手持植物的编号，48 为模仿者，没有手持植物时为 -1 |
| 2C | `SeedType` | `mImitaterType` | 手持模仿者时为所模仿的植物编号；放下后不会清除 |
| 30 | `CursorType` | `mCursorType` | 手持物：0 无、1 卡槽植物、2 掉落卡片、6 铲子、7 锤子、8 炮的准星，其余为花园用品 |
| 34 | `CoinID` | `mCoinID` | 手持植物取自掉落卡片时该物品的 ID，否则为 0 |
| 38 | `PlantID` | `mGlovePlantID` | 禅境花园里用手套拿起的植物的 ID，否则为 0 |
| 3C | `PlantID` | `mDuplicatorPlantID` | 没有使用，代码里只有清零 |
| 40 | `PlantID` | `mCobCannonPlantID` | 正在瞄准的玉米加农炮的植物 ID，否则为 0 |
| 44 | `int` | `mHammerDownCounter` | 没有使用，代码里没有任何读写 |
| 48 | `ReanimationID` | `mReanimCursorID` | 锤子动画的 ID，只在锤僵尸的关卡有，其他关卡为 0 |

<a id="cursorpreview"></a>
#### CursorPreview

种植预览（格子上半透明的植物）；大小 `2C`（44 字节）；源码 `Lawn/CursorObject.h:28`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址）（继承自 GameObject） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board（继承自 GameObject） |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0（继承自 GameObject） |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0（继承自 GameObject） |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围（继承自 GameObject） |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围（继承自 GameObject） |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假（继承自 GameObject） |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1（继承自 GameObject） |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移（继承自 GameObject） |
| 24 | `int` | `mGridX` | 鼠标所指格子的列（0～8），在草坪左侧之外为 -1 |
| 28 | `int` | `mGridY` | 鼠标所指格子的行（0～5），在草坪上方或左侧之外为 -1 |

<a id="cutscene"></a>
#### CutScene

开场动画（选卡前后的镜头和僵尸列队）；大小 `4C`（76 字节）；源码 `Lawn/Cutscene.h:13`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board |
| 8 | `int` | `mCutsceneTime` | 过场已进行的时间（毫秒，每帧加 10），选卡和戴夫说话时暂停 |
| C | `int` | `mSodTime` | 铺草皮占用的过场时间（毫秒）：首轮冒险 1-1、1-2、1-4 为 2000，其余为 0 |
| 10 | `int` | `mGraveStoneTime` | 墓碑出现占用的过场时间（毫秒）：有墓碑的关卡为 1000，锤僵尸关等为 0 |
| 14 | `int` | `mReadySetPlantTime` | “准备安放植物”字幕占用的过场时间（毫秒）：1830，没有字幕时为 0 |
| 18 | `int` | `mFogTime` | 起雾占用的过场时间（毫秒）：有雾的关卡是 1950 - mSodTime - mLawnMowerTime，通常是 1400，重新选卡时是 1950；其他关是 0 |
| 1C | `int` | `mBossTime` | 僵王登场占用的过场时间（毫秒）：僵王关 4000，其他关为 0 |
| 20 | `int` | `mCrazyDaveTime` | 戴夫开场对话占用的过场时间（毫秒）：有对话 2500，冒险僵王关 6500，否则 0 |
| 24 | `int` | `mLawnMowerTime` | 小推车开出占用的过场时间（毫秒）：550，生存重新选卡时为 0 |
| 28 | `int` | `mCrazyDaveDialogStart` | 开场时戴夫第一句话的编号，-1 表示没有对话或已经开始 |
| 2C | `bool` | `mSeedChoosing` | true 表示正在选卡、过场暂停；选完变为 false，过场继续 |
| 30 | `ReanimationID` | `mZombiesWonReanimID` | 失败过场里“僵尸吃掉了你的脑子”动画的 ID |
| 34 | `bool` | `mPreloaded` | 本关资源是否已预加载；为 false 时选卡界面和卡槽不绘制 |
| 35 | `bool` | `mPlacedZombies` | 选卡时街上的预览僵尸是否已放好；为 false 时会再放一次 |
| 36 | `bool` | `mPlacedLawnItems` | 小推车、屋顶花盆和钉耙是否已放好 |
| 38 | `int` | `mCrazyDaveCountDown` | 推销过场里戴夫当前一句话或停顿的剩余帧数，到 0 时进行下一步 |
| 3C | `int` | `mCrazyDaveLastTalkIndex` | 推销过场里戴夫最近一句话的编号（3300～3317），未开始时为 -1 |
| 40 | `bool` | `mUpsellHideBoard` | 推销过场里是否用黑幕盖住关卡；为 true 时关卡也不更新 |
| 44 | `ChallengeScreen*` | `mUpsellChallengeScreen` | 推销过场里展示的小游戏选关界面，平时为空指针 |
| 48 | `bool` | `mPreUpdatingBoard` | 推销和片头布置场景时为 true：先把关卡快进 100 帧，过场本身不更新 |

<a id="gameobject"></a>
#### GameObject

战场物体的基类；大小 `24`（36 字节）；源码 `Lawn/GameObject.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0 |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0 |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围 |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围 |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假 |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1 |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移 |

<a id="griditem"></a>
#### GridItem

场地物品：墓碑、弹坑、梯子、罐子、耙子等；大小 `E8`（232 字节）；在 `DataArray` 里每项占 `EC`，`+E8` 是 4 字节的编号；源码 `Lawn/GridItem.h:24`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board |
| 8 | `GridItemType` | `mGridItemType` | 类型：1 墓碑、2 弹坑、3 梯子、4/5 圆/方传送门、6 水族馆脑子、7 罐子、8 松鼠、9 花园工具、10 蜗牛、11 钉耙、12 IZ 脑子 |
| C | `GridItemState` | `mGridItemState` | 状态：2 传送门关闭、3～5 罐子外观、6～13 松鼠、14～18 花园工具、19～25 蜗牛、26～28 钉耙、29 脑子压扁 |
| 10 | `int` | `mGridX` | 所在列，从 0 开始 |
| 14 | `int` | `mGridY` | 所在行，从 0 开始 |
| 18 | `int` | `mGridItemCounter` | 墓碑升起进度（到 100）、弹坑倒计时（18000 帧）、IZ 脑子血量（70）、压扁脑子和钉耙的消失倒计时、松鼠和蜗牛的计时 |
| 1C | `int` | `mRenderOrder` | 绘制次序，越大越靠上 |
| 20 | `bool` | `mDead` | 为真表示已消失，等待删除 |
| 24 | `float` | `mPosX` | 像素横坐标；脑子、蜗牛、钉耙和花园工具使用 |
| 28 | `float` | `mPosY` | 像素纵坐标；脑子、蜗牛、钉耙和花园工具使用 |
| 2C | `float` | `mGoalX` | 蜗牛要走到的目标横坐标（像素） |
| 30 | `float` | `mGoalY` | 蜗牛要走到的目标纵坐标（像素） |
| 34 | `ReanimationID` | `mGridItemReanimID` | 动画 ID；传送门、钉耙、蜗牛和花园工具使用 |
| 38 | `ParticleSystemID` | `mGridItemParticleID` | 粒子系统 ID，只有传送门使用 |
| 3C | `ZombieType` | `mZombieType` | 罐子里僵尸的类型；-1 为没有 |
| 40 | `SeedType` | `mSeedType` | 罐子里植物的类型；-1 为没有 |
| 44 | `ScaryPotType` | `mScaryPotType` | 罐子内容：0 无、1 植物卡、2 僵尸、3 阳光 |
| 48 | `bool` | `mHighlighted` | 鼠标指着时为真，画成发亮；罐子和蜗牛使用 |
| 4C | `int` | `mTransparentCounter` | 罐子的透视程度（0～50，被灯笼草照到时每帧加 1，否则减 1）；IZ 脑子被啃时发亮的倒计时（帧） |
| 50 | `int` | `mSunCount` | 阳光罐子打开后掉出的阳光个数（1～3） |
| 54 | `MotionTrailFrame[12]` | `mMotionTrailFrames` | 蜗牛吃巧克力后的残影，12 帧，每帧为横坐标、纵坐标、动画进度，第 0 帧最新 |
| E4 | `int` | `mMotionTrailCount` | 已记录的蜗牛残影帧数（0～12） |

<a id="hitresult"></a>
#### HitResult

鼠标点中的物体；大小 `8`（8 字节）；源码 `Lawn/Board.h:56`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `void*` | `mObject` | 鼠标点中的对象（植物、卡牌、掉落物或罐子）；点中按钮、铲子、工具或蜗牛时没有设定 |
| 4 | `GameObjectType` | `mObjectType` | 点中的对象类型（GameObjectType），0 为没有点中 |

<a id="lawnapp"></a>
#### LawnApp

游戏的应用程序对象（主基址指向它）；大小 `8C8`（2248 字节）；源码 `LawnApp.h:60`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`767` 继承自 [`Sexy::SexyApp`](#sexy-sexyapp) |
| 768 | `Board*` | `mBoard` | 当前关卡对象，禅境花园和智慧树也算；不在关卡中时为空 |
| 76C | `TitleScreen*` | `mTitleScreen` | 加载界面；加载完成后删除，变为空 |
| 770 | `GameSelector*` | `mGameSelector` | 主菜单界面；不在主菜单时为空 |
| 774 | `SeedChooserScreen*` | `mSeedChooserScreen` | 选卡界面；每关开场时建立，开始战斗后为空 |
| 778 | `AwardScreen*` | `mAwardScreen` | 过关奖励界面，也用来显示帮助便条；未显示时为空 |
| 77C | `CreditScreen*` | `mCreditScreen` | 片尾 MV 界面；未播放时为空 |
| 780 | `ChallengeScreen*` | `mChallengeScreen` | 小游戏、解谜、生存模式的选关界面；未显示时为空 |
| 784 | `TodFoley*` | `mSoundSystem` | 音效播放系统 TodFoley 的指针 |
| 788 | `std::list<Sexy::ButtonWidget*>` | `mControlButtonList` | 没有使用：按钮列表，恒为空 |
| 794 | `std::list<Sexy::Image*>` | `mCreatedImageList` | 没有使用：图像列表，恒为空 |
| 7A0 | `std::string` | `mReferId` | 没有使用：推广来源编号，实际用的是基类 SexyApp 的同名字段 |
| 7BC | `std::string` | `mRegisterLink` | 没有使用：注册网址，实际用的是基类的同名字段 |
| 7D8 | `std::string` | `mMod` | 没有使用：字符串，恒为空 |
| 7F4 | `bool` | `mRegisterResourcesLoaded` | 没有使用：只在构造时设为假 |
| 7F5 | `bool` | `mTodCheatKeys` | 开发者调试开关，本版不会设为真；改成真时有 Limbo 页、Debug Play 按钮、跳过过场、Shift 透视罐子、失焦不暂停等功能 |
| 7F8 | `GameMode` | `mGameMode` | 当前游戏模式（GameMode）；0 为冒险模式 |
| 7FC | `GameScenes` | `mGameScene` | 当前场景：0 加载、1 主菜单、2 关卡开场、3 战斗中、4 僵尸胜利、5 奖励、6 片尾、7 选关 |
| 800 | `bool` | `mLoadingZombiesThreadCompleted` | 没有使用：只在构造时设为真 |
| 801 | `bool` | `mFirstTimeGameSelector` | 启动后还没有开始过游戏时为真；只写不读 |
| 804 | `int` | `mGamesPlayed` | 没有使用：只在构造时清零 |
| 808 | `int` | `mMaxExecutions` | 试用启动次数上限，从程序属性 MaxExecutions 读入；只写不读 |
| 80C | `int` | `mMaxPlays` | 试用游玩次数上限，从程序属性 MaxPlays 读入；只写不读 |
| 810 | `int` | `mMaxTime` | 试用时间上限，从程序属性 MaxTime 读入，缺省 60；只写不读 |
| 814 | `bool` | `mEasyPlantingCheat` | 免费种植：为真时不花阳光、不看冷却，升级植物可直接种；本版没有按键能打开 |
| 818 | `PoolEffect*` | `mPoolEffect` | 泳池水面效果对象 |
| 81C | `ZenGarden*` | `mZenGarden` | 禅境花园管理对象 |
| 820 | `EffectSystem*` | `mEffectSystem` | 特效系统，管理动画、粒子、拖尾和附件 |
| 824 | `ReanimatorCache*` | `mReanimatorCache` | 动画预先画成的图像缓存（植物、僵尸、小推车） |
| 828 | `ProfileMgr*` | `mProfileMgr` | 用户档案管理器，保存所有用户 |
| 82C | `PlayerInfo*` | `mPlayerInfo` | 当前用户的存档数据；没有用户时为空 |
| 830 | `LevelStats*` | `mLastLevelStats` | 上一关的统计对象，只记过关时未启动的小推车数；只写不读 |
| 834 | `bool` | `mCloseRequest` | 为真表示已要求关闭程序，下次更新时退出 |
| 838 | `int` | `mAppCounter` | 程序启动后的更新计数，每帧加 1，暂停时也走；舞王和伴舞按它决定舞步 |
| 83C | `Music*` | `mMusic` | 背景音乐管理对象 |
| 840 | `ReanimationID` | `mCrazyDaveReanimID` | 疯狂戴夫的动画 ID；没出场时为空 |
| 844 | `CrazyDaveState` | `mCrazyDaveState` | 疯狂戴夫状态：0 未出场、1 进场、2 离场、3 站立、4 说话、5 递东西说话、6 递东西站立 |
| 848 | `int` | `mCrazyDaveBlinkCounter` | 距下次眨眼的倒计时（帧），到 0 时重设为 400～800 |
| 84C | `ReanimationID` | `mCrazyDaveBlinkReanimID` | 疯狂戴夫眨眼动画的 ID；没在眨眼时为空 |
| 850 | `int` | `mCrazyDaveMessageIndex` | 正在说的话的编号，对应字串 [CRAZY_DAVE_编号]；没说话时为 -1 |
| 854 | `std::string` | `mCrazyDaveMessageText` | 正在说的话的文字，含 {…} 控制标记；没说话时为空 |
| 870 | `int` | `mAppRandSeed` | 程序启动时的系统时间（秒），用作生存模式以外各关的随机种子（墓碑位置、戴夫选卡等） |
| 874 | `HICON__*` | `mBigArrowCursor` | 大箭头光标的句柄，构造时载入；只写不读 |
| 878 | `PopDRMComm*` | `mDRM` | DRM 通信对象，启动时建立，用来查询是否已注册和发起购买 |
| 87C | `int` | `mSessionID` | 程序启动时的系统时间（秒）；只写不读 |
| 880 | `int` | `mPlayTimeActiveSession` | 本意是本次运行中玩家操作的时间（秒）；本版不更新，恒为 0 |
| 884 | `int` | `mPlayTimeInactiveSession` | 本意是本次运行中闲置的时间（秒）；本版不更新，恒为 0 |
| 888 | `BoardResult` | `mBoardResult` | 上一局的结果：0 无、1 胜利、2 失败、3 重新开始、4 退出、5 关闭程序、6 作弊 |
| 88C | `bool` | `mKilledYetiAndRestarted` | 上一局打死雪人后重新开始时为真，这一局不再出雪人 |
| 890 | `TypingCheck*` | `mKonamiCheck` | 检测按键“上上下下左右左右BA”；输入后只播放一个音效 |
| 894 | `TypingCheck*` | `mMustacheCheck` | 检测输入 mustache，切换胡子模式 |
| 898 | `TypingCheck*` | `mMoustacheCheck` | 检测输入 moustache（英式拼写），同样切换胡子模式 |
| 89C | `TypingCheck*` | `mSuperMowerCheck` | 检测输入 trickedout，切换超级小推车模式 |
| 8A0 | `TypingCheck*` | `mSuperMowerCheck2` | 检测输入 tricked out（带空格），作用相同 |
| 8A4 | `TypingCheck*` | `mFutureCheck` | 检测输入 future，切换未来模式 |
| 8A8 | `TypingCheck*` | `mPinataCheck` | 检测输入 pinata，切换皮纳塔模式；智慧树高度要达到 1000 |
| 8AC | `TypingCheck*` | `mDanceCheck` | 检测输入 dance，切换跳舞模式；智慧树高度要达到 500 |
| 8B0 | `TypingCheck*` | `mDaisyCheck` | 检测输入 daisies，切换雏菊模式；智慧树高度要达到 100 |
| 8B4 | `TypingCheck*` | `mSukhbirCheck` | 检测输入 sukhbir，切换 Sukhbir 模式 |
| 8B8 | `bool` | `mMustacheMode` | 胡子模式：僵尸长胡子；建立关卡时复制到 Board 使用 |
| 8B9 | `bool` | `mSuperMowerMode` | 超级小推车模式：草地小推车变成改装车；建立关卡时复制到 Board 使用 |
| 8BA | `bool` | `mFutureMode` | 未来模式：僵尸戴未来眼镜；建立关卡时复制到 Board 使用 |
| 8BB | `bool` | `mPinataMode` | 皮纳塔模式：僵尸掉头时爆出糖果；建立关卡时复制到 Board 使用 |
| 8BC | `bool` | `mDanceMode` | 跳舞模式：普通、路障、铁桶僵尸跳着舞走；建立关卡时复制到 Board 使用 |
| 8BD | `bool` | `mDaisyMode` | 雏菊模式：僵尸倒下时长出雏菊；建立关卡时复制到 Board 使用 |
| 8BE | `bool` | `mSukhbirMode` | Sukhbir 模式：僵尸的普通叫声换成 Sukhbir 的声音 |
| 8C0 | `TrialType` | `mTrialType` | 试用类型：0 无限制；1 锁关试用版，未注册时只能玩到第 3-4 关 |
| 8C4 | `bool` | `mDebugTrialLocked` | 为真时强制当作锁关试用版；只在构造时设为假，从不变真 |
| 8C5 | `bool` | `mMuteSoundsForCutscene` | 为真时不播放任何音效；片头动画和试用推销画面用它静音 |

<a id="lawneditwidget"></a>
#### LawnEditWidget

游戏的输入框；大小 `12C`（300 字节）；源码 `Lawn/LawnCommon.h:22`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`123` 继承自 [`Sexy::EditWidget`](#sexy-editwidget) |
| 124 | `Sexy::Dialog*` | `mDialog` | 所属的对话框；在编辑框里按 Esc 时把按键转交给它 |
| 128 | `bool` | `mAutoCapFirstLetter` | 是否把输入的第一个字母转成大写，初值 true；转换一次后变为 false |

<a id="lawnmower"></a>
#### LawnMower

小推车；大小 `44`（68 字节）；在 `DataArray` 里每项占 `48`，`+44` 是 4 字节的编号；源码 `Lawn/LawnMower.h:16`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象（LawnApp） |
| 4 | `Board*` | `mBoard` | 指向所在的场地对象（Board） |
| 8 | `float` | `mPosX` | X 坐标（浮点，像素），就绪停在草坪左侧时为 -21 |
| C | `float` | `mPosY` | Y 坐标（浮点，像素），启动后随所在行的地形更新 |
| 10 | `int` | `mRenderOrder` | 绘制层次，数值大的后画（在上层） |
| 14 | `int` | `mRow` | 所在行，从 0 开始 |
| 18 | `int` | `mAnimTicksPerFrame` | 没有使用，源码里既不写也不读 |
| 1C | `ReanimationID` | `mReanimID` | 小推车动画的 ID |
| 20 | `int` | `mChompCounter` | 碾到僵尸后的减速倒计时（帧）：启动时设 25，之后每碾一只设 50 |
| 24 | `int` | `mRollingInCounter` | 补发的小推车滚入场地的计时（帧），从 0 增到 100 后就绪 |
| 28 | `int` | `mSquishedCounter` | 被压扁后的消失倒计时（帧），压扁时设为 500，到 0 消失 |
| 2C | `LawnMowerState` | `mMowerState` | 状态：0 滚入场地，1 就绪，2 已启动，3 被压扁 |
| 30 | `bool` | `mDead` | true 表示已消失，等待从列表删除 |
| 31 | `bool` | `mVisible` | false 时不绘制；开场动画推出小推车时才变为 true |
| 34 | `LawnMowerType` | `mMowerType` | 类型：0 草坪小推车，1 泳池清洁车，2 屋顶清洁车 |
| 38 | `float` | `mAltitude` | 绘制时的高度偏移（像素），向上为正；泳池清洁车出入水时为 -28～0 |
| 3C | `MowerHeight` | `mMowerHeight` | 泳池清洁车的高度状态：0 在地面，1 下水中，2 在水中，3 上岸中 |
| 40 | `int` | `mLastPortalX` | 上次从传送门出来的列（从 0 开始），-1 为没有；防止马上又被传回 |

<a id="levelstats"></a>
#### LevelStats

本关的统计；大小 `4`（4 字节）；源码 `LawnApp.h:50`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mUnusedLawnMowers` | 过关时没有启动的小推车数量；只写不读 |

<a id="magnetitem"></a>
#### MagnetItem

磁力菇或吸金磁吸到的一件物品；大小 `14`（20 字节）；源码 `Lawn/Plant.h:130`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `mPosX` | 物品图片左上角当前的 X 坐标（像素），每帧移向植物 |
| 4 | `float` | `mPosY` | 物品图片左上角当前的 Y 坐标（像素），每帧移向植物 |
| 8 | `float` | `mDestOffsetX` | 吸附位置相对植物 X 坐标的偏移（像素），带少量随机偏差 |
| C | `float` | `mDestOffsetY` | 吸附位置相对植物 Y 坐标的偏移（像素），带少量随机偏差 |
| 10 | `MagnetItemType` | `mItemType` | 物品类型：0 空，1～17 僵尸的铁器（铁桶、橄榄球头盔、铁栅门、跳跳杆、玩偶盒、梯子），18～20 银币、金币、钻石，21 矿工镐 |

<a id="messagewidget"></a>
#### MessageWidget

战场上的提示文字；大小 `31C`（796 字节）；源码 `Lawn/MessageWidget.h:17`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象（LawnApp） |
| 4 | `char[128]` | `mLabel` | 当前字幕的文本，以 0 结尾的字符串 |
| 84 | `int` | `mDisplayTime` | 当前字幕的总显示时长（帧），设置字幕时写入，之后不变 |
| 88 | `int` | `mDuration` | 当前字幕的剩余显示时间（帧），到 0 消失；不小于 10000 时不减少 |
| 8C | `MessageStyle` | `mMessageStyle` | 当前字幕的样式，决定时长、位置、颜色和字体；0 表示没有字幕 |
| 90 | `ReanimationID[128]` | `mTextReanimID` | 每个字的动画 ID；只有“一大波僵尸”字幕（样式 15）使用 |
| 290 | `ReanimationType` | `mReanimType` | 当前字幕逐字动画的类型；-1 为没有动画，“一大波僵尸”字幕用淡入动画 |
| 294 | `int` | `mSlideOffTime` | 逐字动画字幕的离场时长（帧），为字数 + 100 |
| 298 | `char[128]` | `mLabelNext` | 等待显示的下一条字幕文本；逐字动画字幕未结束时来了新字幕才写入 |
| 318 | `MessageStyle` | `mMessageStyleNext` | 等待显示的下一条字幕的样式；0 表示没有 |

<a id="motiontrailframe"></a>
#### MotionTrailFrame

蜗牛残影的一帧；大小 `C`（12 字节）；源码 `Lawn/GridItem.h:16`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `mPosX` | 蜗牛残影的 X 坐标（吃巧克力后快速爬行时记录） |
| 4 | `float` | `mPosY` | 蜗牛残影的 Y 坐标（吃巧克力后快速爬行时记录） |
| 8 | `float` | `mAnimTime` | 记录残影时蜗牛动画的进度（0～1），画残影时使用 |

<a id="plant"></a>
#### Plant

植物；大小 `148`（328 字节）；在 `DataArray` 里每项占 `14C`，`+148` 是 4 字节的编号；源码 `Lawn/Plant.h:145`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址）（继承自 GameObject） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board（继承自 GameObject） |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0（继承自 GameObject） |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0（继承自 GameObject） |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围（继承自 GameObject） |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围（继承自 GameObject） |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假（继承自 GameObject） |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1（继承自 GameObject） |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移（继承自 GameObject） |
| 24 | `SeedType` | `mSeedType` | 植物种类；模仿者变身前为 48，变身后为被模仿的种类 |
| 28 | `int` | `mPlantCol` | 所在列，从 0 开始 |
| 2C | `int` | `mAnimCounter` | 旧式逐帧图片动画的计时（帧），在 0 与 mFrameLength×5-1 之间来回；不影响画面 |
| 30 | `int` | `mFrame` | 旧式逐帧图片动画的当前格号（0～4）；植物都用动画绘制，它不影响画面 |
| 34 | `int` | `mFrameLength` | 旧式逐帧图片动画每格的时长（帧），种下时随机取 12～18 |
| 38 | `int` | `mNumFrames` | 旧式逐帧图片动画的格数，固定为 5 |
| 3C | `PlantState` | `mState` | 植物当前的状态（PlantState 枚举，0～48），如 16 土豆地雷已出土、37 玉米加农炮可发射 |
| 40 | `int` | `mPlantHealth` | 当前血量，被啃到 0 或因其他伤害低于 0 时死亡 |
| 44 | `int` | `mPlantMaxHealth` | 血量上限，等于种下时的血量；坚果、南瓜、大蒜低于 2/3、1/3 时换破损图 |
| 48 | `int` | `mSubclass` | 植物子类型：0 普通，1 射手类（按 mLaunchRate 定时射击） |
| 4C | `int` | `mDisappearCountdown` | 消失倒计时（帧），状态为 2（如三叶草吹风后）或被压扁后递减，低于 0 时消失；初值 200，压扁时设 500 |
| 50 | `int` | `mDoSpecialCountdown` | 技能发动的倒计时（帧），到 0 时生效：三叶草 50，樱桃炸弹、火爆辣椒、寒冰菇、毁灭菇、咖啡豆 100 |
| 54 | `int` | `mStateCountdown` | 当前状态的倒计时（帧），如土豆地雷出土 1500、大嘴花消化 4000、玉米加农炮开炮后 3000 |
| 58 | `int` | `mLaunchCounter` | 射击或产出的倒计时（帧），到 0 时射击或产出；保龄球关卡中改记坚果撞到的僵尸数 |
| 5C | `int` | `mLaunchRate` | 射击或产出的基准间隔（帧），取自植物定义；0 表示没有 |
| 60 | `Sexy::TRect<int>` | `mPlantRect` | 没有使用，源码里既不写也不读；受击范围由 GetPlantRect 即时计算 |
| 70 | `Sexy::TRect<int>` | `mPlantAttackRect` | 没有使用，源码里既不写也不读；攻击范围由 GetPlantAttackRect 即时计算 |
| 80 | `int` | `mTargetX` | 玉米加农炮为准心 X 坐标减 47，窝瓜为落点的 X 坐标；初值 -1 |
| 84 | `int` | `mTargetY` | 玉米加农炮准心的 Y 坐标，初值 -1；其他植物不用 |
| 88 | `int` | `mStartRow` | 种下时的行（从 0 开始），之后不变；窝瓜跳起时用它计算起跳位置 |
| 8C | `ParticleSystemID` | `mParticleID` | 附在植物上的粒子系统 ID：路灯花灯光、大喷菇和忧郁菇的喷雾、墓碑吞噬者、花园植物发光 |
| 90 | `int` | `mShootingCounter` | 射击动作的倒计时（帧），大于 0 表示正在射击；多数植物在它减到 1 时发射子弹 |
| 94 | `ReanimationID` | `mBodyReanimID` | 植物主体动画的 ID |
| 98 | `ReanimationID` | `mHeadReanimID` | 豌豆类植物和裂荚射手前方的头的动画 ID；三线射手为朝下一行发射的头 |
| 9C | `ReanimationID` | `mHeadReanimID2` | 裂荚射手后方的头，或三线射手朝本行发射的头的动画 ID |
| A0 | `ReanimationID` | `mHeadReanimID3` | 三线射手朝上一行发射的头的动画 ID |
| A4 | `ReanimationID` | `mBlinkReanimID` | 眨眼动画的 ID，眨完后清零 |
| A8 | `ReanimationID` | `mLightReanimID` | 土豆地雷出土后的闪灯动画 ID；僵尸越近闪得越快 |
| AC | `ReanimationID` | `mSleepingReanimID` | 睡觉时头顶“Zzz”动画的 ID |
| B0 | `int` | `mBlinkCountdown` | 距离下次眨眼的帧数，之后重设为 400～799（坚果类 1000～1999）；睡着时不减少 |
| B4 | `int` | `mRecentlyEatenCountdown` | 最近被啃的倒计时（帧），每次被啃设为 50；大于 0 时杨桃没有目标也会发射 |
| B8 | `int` | `mEatenFlashCountdown` | 白色闪光的倒计时（帧），越大越亮；被啃或中弹时至少设为 25，生产植物产出前也会升高 |
| BC | `int` | `mBeghouledFlashCountdown` | 宝石迷阵提示可消除植物的闪光倒计时（帧），提示时至少设为 300 |
| C0 | `float` | `mShakeOffsetX` | 图像抖动的 X 偏移（像素）；樱桃炸弹和火爆辣椒每帧随机取 -1～1，其余为 0 |
| C4 | `float` | `mShakeOffsetY` | 图像抖动的 Y 偏移（像素）；樱桃炸弹和火爆辣椒每帧随机取 -1～1，其余为 0 |
| C8 | `MagnetItem[5]` | `mMagnetItems` | 吸来的物品：磁力菇只用第 0 个，吸金磁最多同时吸 5 枚钱币 |
| 12C | `ZombieID` | `mTargetZombieID` | 窝瓜锁定的僵尸，或缠绕海藻抓住的僵尸的 ID |
| 130 | `int` | `mWakeUpCounter` | 咖啡豆唤醒的倒计时（帧），撒咖啡时设为 100，到 0 时醒来 |
| 134 | `PlantOnBungeeState` | `mOnBungeeState` | 被蹦极僵尸抓取的状态：0 没有，1 被抓住，2 正被带走 |
| 138 | `SeedType` | `mImitaterType` | 模仿者信息：普通植物为 -1，变身前为要变成的植物种类，变身后为 48 |
| 13C | `int` | `mPottedPlantIndex` | 禅境花园盆栽在存档 mPottedPlant 数组里的下标；-1 表示不是盆栽 |
| 140 | `bool` | `mAnimPing` | 旧式逐帧图片动画的方向：true 时计时递增，false 时递减；不影响画面 |
| 141 | `bool` | `mDead` | true 表示植物已消失，等待从列表删除 |
| 142 | `bool` | `mSquished` | true 表示被压扁（巨人砸、雪橇车碾等），约 500 帧后消失 |
| 143 | `bool` | `mIsAsleep` | true 表示睡着（白天的蘑菇），睡着时不会行动 |
| 144 | `bool` | `mIsOnBoard` | 是否在场地上；图鉴里展示的植物为 false，不攻击也不高亮 |
| 145 | `bool` | `mHighlighted` | 高亮标志：鼠标拿着铲子、花园工具、咖啡豆等指向该植物时为 true |

<a id="plantdefinition"></a>
#### PlantDefinition

一种植物的定义；大小 `24`（36 字节）；源码 `Lawn/Plant.h:306`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `SeedType` | `mSeedType` | 植物种类，等于该项在表中的下标 |
| 4 | `Sexy::Image**` | `mPlantImage` | 植物图片的指针；表中全为空，植物都改用动画绘制 |
| 8 | `ReanimationType` | `mReanimationType` | 植物主体动画的类型，头部、眨眼、闪灯动画也用它 |
| C | `int` | `mPacketIndex` | 没有使用，只在定义表里填了值，源码里没有读取 |
| 10 | `int` | `mSeedCost` | 阳光价格；模仿者卡片使用被模仿植物的价格 |
| 14 | `int` | `mRefreshTime` | 种子卡的冷却时间（帧），取值为 750、3000 或 5000 |
| 18 | `PlantSubClass` | `mSubClass` | 植物子类型：0 普通，1 射手类（会定时射击） |
| 1C | `int` | `mLaunchRate` | 射击或产出的基准间隔（帧），如豌豆射手 150、向日葵 2500；0 表示没有 |
| 20 | `const char*` | `mPlantName` | 植物名在文字表中的键名（如 PEASHOOTER），也用来拼出提示和图鉴文字的键名 |

<a id="plantsonlawn"></a>
#### PlantsOnLawn

一个格子上的各层植物；大小 `10`（16 字节）；源码 `Lawn/Board.h:98`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Plant*` | `mUnderPlant` | 格子最底层的植物：花盆或睡莲（禅境花园里睡莲记在 mNormalPlant），没有则为空 |
| 4 | `Plant*` | `mPumpkinPlant` | 格子里的南瓜头，没有则为空 |
| 8 | `Plant*` | `mFlyingPlant` | 格子里的飞行植物（只有咖啡豆），没有则为空 |
| C | `Plant*` | `mNormalPlant` | 格子里的普通植物（花盆、睡莲、南瓜头、咖啡豆以外的），没有则为空 |

<a id="projectile"></a>
#### Projectile

子弹；大小 `90`（144 字节）；在 `DataArray` 里每项占 `94`，`+90` 是 4 字节的编号；源码 `Lawn/Projectile.h:24`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址）（继承自 GameObject） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board（继承自 GameObject） |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0（继承自 GameObject） |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0（继承自 GameObject） |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围（继承自 GameObject） |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围（继承自 GameObject） |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假（继承自 GameObject） |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1（继承自 GameObject） |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移（继承自 GameObject） |
| 24 | `int` | `mFrame` | 贴图的列号（动画帧号）；子弹没有帧动画，始终为 0 |
| 28 | `int` | `mNumFrames` | 动画总帧数，固定为 1，实际没有作用 |
| 2C | `int` | `mAnimCounter` | 动画计数器，用来推算 mFrame；子弹没有帧动画，始终为 0 |
| 30 | `float` | `mPosX` | 子弹的 X 坐标（浮点，像素），mX 是它取整后的值 |
| 34 | `float` | `mPosY` | 子弹的 Y 坐标（浮点，像素），不含高度；画面上的 Y 为 mPosY+mPosZ |
| 38 | `float` | `mPosZ` | 高度偏移（像素），向上为负；只有抛物线子弹会变 |
| 3C | `float` | `mVelX` | X 方向速度（像素/帧）；抛物线、追踪（猫尾草的刺）和星星的运动使用它，其他运动方式每帧固定移动 3.33（向前或向后），MOTION_FLOAT_OVER 每帧向前 0.4 |
| 40 | `float` | `mVelY` | Y 方向速度（像素/帧），向下为正；星星、猫尾草刺和三线射手的侧路豌豆使用 |
| 44 | `float` | `mVelZ` | Z 方向速度（像素/帧），负为上升；抛物线子弹使用，隐藏小游戏“高重力”里直射子弹也靠它下坠 |
| 48 | `float` | `mAccZ` | Z 方向加速度，每帧加到 mVelZ；抛物线子弹为 0.115，玉米炮弹为 0 |
| 4C | `float` | `mShadowY` | 影子的 Y 坐标（像素）；与 mPosY 的差过小时，直射子弹算撞到地面 |
| 50 | `bool` | `mDead` | 为 true 时子弹已消失，等待从数组回收 |
| 54 | `int` | `mAnimTicksPerFrame` | 每个动画帧持续的更新次数，固定为 0，即不播放帧动画 |
| 58 | `ProjectileMotion` | `mMotionType` | 运动方式：0 直线、1 抛物线、2 三线侧路、5 孢子短程、6 向左、7 星星、9 追踪 |
| 5C | `ProjectileType` | `mProjectileType` | 子弹种类（ProjectileType）：0 豌豆、1 冰豌豆、6 火豌豆、11 玉米炮弹等 |
| 60 | `int` | `mProjectileAge` | 已存在的帧数，每帧加 1；孢子满 75 帧后消失 |
| 64 | `int` | `mClickBackoffCounter` | 点击间隔倒计时，每帧减 1；没有地方给它赋值，始终为 0，没有使用 |
| 68 | `float` | `mRotation` | 旋转角度（弧度），画子弹时使用 |
| 6C | `float` | `mRotationSpeed` | 旋转速度（弧度/帧），每帧加到 mRotation |
| 70 | `bool` | `mOnHighGround` | 创建时所在格是否高地；平地发射的豌豆类、星星、孢子打不到高地，碰到高地就消失 |
| 74 | `int` | `mDamageRangeFlags` | 能打哪些僵尸的位标志（DamageRangeFlags），由发射它的植物决定 |
| 78 | `int` | `mHitTorchwoodGridX` | 上一次穿过的火炬树桩的列号（从 0 起），-1 为没穿过，避免同一棵重复作用 |
| 7C | `AttachmentID` | `mAttachmentID` | 附在子弹上的动画或粒子（火豌豆、冰豌豆、孢子）的附件编号，0 为没有 |
| 80 | `float` | `mCobTargetX` | 玉米炮弹下落时的 X 坐标，爆炸中心在它右边 80 像素 |
| 84 | `int` | `mCobTargetRow` | 玉米炮弹的目标行（从 0 起） |
| 88 | `ZombieID` | `mTargetZombieID` | 猫尾草尖刺追踪的僵尸编号，其他子弹为 0 |
| 8C | `int` | `mLastPortalX` | 上一次穿出的传送门的列号（从 0 起），-1 为没穿过，避免立刻穿回去 |

<a id="projectiledefinition"></a>
#### ProjectileDefinition

一种子弹的定义；大小 `C`（12 字节）；源码 `Lawn/Projectile.h:15`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ProjectileType` | `mProjectileType` | 子弹种类，与它在表中的下标相同 |
| 4 | `int` | `mImageRow` | 子弹贴图使用的行号，表中全部为 0 |
| 8 | `int` | `mDamage` | 每发的伤害值，例如豌豆 20、卷心菜 40、篮球 75、西瓜 80 |

<a id="renderitem"></a>
#### RenderItem

一个要绘制的物体和它的图层；大小 `C`（12 字节）；源码 `Lawn/Board.h:63`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `RenderObjectType` | `mRenderObjectType` | 要绘制的东西的种类（RenderObjectType），决定共用体用哪个成员 |
| 4 | `int` | `mZPos` | 绘制次序，小的先画（在下层）；相同时按指针大小排 |
| 8 | `GameObject*` | `mGameObject` | 要绘制的游戏对象；与以下各项共用 0x8（共用体），界面类项目为空 |
| 8 | `Plant*` | `mPlant` | 要绘制的植物；用于植物本体、花园植物覆盖层、磁力菇吸住的物品 |
| 8 | `Zombie*` | `mZombie` | 要绘制的僵尸；用于僵尸本体、影子、蹦极僵尸的目标标记 |
| 8 | `Coin*` | `mCoin` | 要绘制的掉落物（阳光、钱币等） |
| 8 | `Projectile*` | `mProjectile` | 要绘制的子弹；用于子弹本体和影子 |
| 8 | `CursorPreview*` | `mCursorPreview` | 要绘制的种植预览（鼠标所在格的虚影） |
| 8 | `TodParticleSystem*` | `mParticleSytem` | 要绘制的粒子系统；附着在别的对象上的不列入 |
| 8 | `Reanimation*` | `mReanimation` | 要绘制的动画；附着在别的对象上的不列入 |
| 8 | `GridItem*` | `mGridItem` | 要绘制的场地物品（墓碑、弹坑等）；也用于花园蜗牛的覆盖层 |
| 8 | `LawnMower*` | `mMower` | 要绘制的小推车 |
| 8 | `BossPart` | `mBossPart` | 要绘制的僵王部位：0 后腿，1 前腿，2 主体，3 后臂，4 火球（冰球） |
| 8 | `int` | `mBoardGridY` | 要绘制的冰道所在的行（从 0 起） |

<a id="seedbank"></a>
#### SeedBank

卡槽；大小 `350`（848 字节）；源码 `Lawn/SeedPacket.h:46`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址）（继承自 GameObject） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board（继承自 GameObject） |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0（继承自 GameObject） |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0（继承自 GameObject） |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围（继承自 GameObject） |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围（继承自 GameObject） |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假（继承自 GameObject） |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1（继承自 GameObject） |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移（继承自 GameObject） |
| 24 | `int` | `mNumPackets` | 当前的卡槽格数（0~10）；没有卡槽的关卡为 0 |
| 28 | `SeedPacket[10]` | `mSeedPackets` | 10 个卡槽（SeedPacket），每个 0x50 字节；只有前 mNumPackets 个有效 |
| 348 | `int` | `mCutSceneDarken` | 过场时卡牌的亮度，255 为正常；卡槽右移时从 255 渐变到 128 |
| 34C | `int` | `mConveyorBeltCounter` | 传送带转动的计数，每帧加 1；每 4 帧卡牌左移 1 像素、传送带画面换一格 |

<a id="seedpacket"></a>
#### SeedPacket

卡槽里的一张卡片；大小 `50`（80 字节）；源码 `Lawn/SeedPacket.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址）（继承自 GameObject） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board（继承自 GameObject） |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0（继承自 GameObject） |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0（继承自 GameObject） |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围（继承自 GameObject） |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围（继承自 GameObject） |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假（继承自 GameObject） |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1（继承自 GameObject） |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移（继承自 GameObject） |
| 24 | `int` | `mRefreshCounter` | 已冷却的时间，单位为帧，冷却中每帧加 1；超过 mRefreshTime 就冷却完成并归零 |
| 28 | `int` | `mRefreshTime` | 本次冷却的总时长，单位为帧；种下时和开局冷却时写入，拿起卡牌时清零 |
| 2C | `int` | `mIndex` | 卡槽序号，从左起 0~9 |
| 30 | `int` | `mOffsetX` | 传送带上的卡牌离本格的水平距离，单位为像素；每 4 帧减 1，到 0 停住 |
| 34 | `SeedType` | `mPacketType` | 卡牌的植物（或僵尸）种类；-1 为空格，模仿者为 48 |
| 38 | `SeedType` | `mImitaterType` | 模仿者卡所模仿的植物种类；不是模仿者时为 -1 |
| 3C | `int` | `mSlotMachineCountDown` | 老虎机停下的倒计时，单位为帧，拉杆后从 400 开始；大于 0 时正在转 |
| 40 | `SeedType` | `mSlotMachiningNextSeed` | 老虎机正在转入的下一张卡；转满一格后写入 mPacketType |
| 44 | `float` | `mSlotMachiningPosition` | 老虎机当前这一格转过的比例（0~1），到 1 就换下一张卡 |
| 48 | `bool` | `mActive` | 卡牌是否可用；拿起后和冷却中为 false |
| 49 | `bool` | `mRefreshing` | 是否正在冷却 |
| 4C | `int` | `mTimesUsed` | 本关从这个卡槽种下的次数（传送带、老虎机不计）；正式版只写不读 |

<a id="specialgridplacement"></a>
#### SpecialGridPlacement

禅境花园特殊场地里一个盆位的坐标；大小 `10`（16 字节）；源码 `Lawn/ZenGarden.h:26`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mPixelX` | 禅境花园一个花盆位的左边 x 坐标（像素），点击范围宽 80 |
| 4 | `int` | `mPixelY` | 禅境花园一个花盆位的上边 y 坐标（像素），点击范围高 85 |
| 8 | `int` | `mGridX` | 花盆位的列号，从 0 开始（0～7） |
| C | `int` | `mGridY` | 花盆位的行号，从 0 开始；温室为 0～3，蘑菇园和水族馆只有 0 |

<a id="tooltipwidget"></a>
#### ToolTipWidget

悬停提示；大小 `78`（120 字节）；源码 `Lawn/ToolTipWidget.h:10`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `std::string` | `mTitle` | 标题文字（如选卡界面的植物名），粗体，画在最上面 |
| 1C | `std::string` | `mLabel` | 说明文字，按空格自动换行，画在最下面 |
| 38 | `std::string` | `mWarningText` | 警告文字（如阳光不足、正在冷却），红色，画在标题和说明之间 |
| 54 | `int` | `mX` | X 坐标；mCenter 为 true 时是提示框的中心，否则是左边 |
| 58 | `int` | `mY` | 提示框上边的 Y 坐标，超出下边界时绘制位置会上移 |
| 5C | `int` | `mWidth` | 提示框的宽度（像素），由最宽的一行文字加 10 算出 |
| 60 | `int` | `mHeight` | 提示框的高度（像素），由标题、警告和说明的行数算出 |
| 64 | `bool` | `mVisible` | 是否显示，false 时不绘制 |
| 65 | `bool` | `mCenter` | true 时以 mX 为水平中心，false 时以 mX 为左边 |
| 68 | `int` | `mMinLeft` | 左边界（屏幕坐标），默认 0；选卡时预览僵尸的提示为选卡栏的宽度 |
| 6C | `int` | `mMaxBottom` | 下边界（屏幕坐标），默认 600；选卡时为 570 或 503，避免盖住按钮 |
| 70 | `int` | `mGetsLinesWidth` | 说明文字的换行宽度（像素）：标题和警告中较宽的减 30，至少 100 |
| 74 | `int` | `mWarningFlashCounter` | 警告闪烁的倒计时（帧），点戴夫指定的卡时设为 70；期间红黑每 10 帧交替 |

<a id="zengarden"></a>
#### ZenGarden

禅境花园；大小 `C`（12 字节）；源码 `Lawn/ZenGarden.h:35`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象（LawnApp） |
| 4 | `Board*` | `mBoard` | 指向花园关卡的 Board；进入花园时设置，关卡结束时清空 |
| 8 | `GardenType` | `mGardenType` | 当前花园：0 主花园，1 蘑菇园，3 水族馆（2 是手推车，这里不用）；每次进入从 0 开始 |

<a id="zombie"></a>
#### Zombie

僵尸；大小 `158`（344 字节）；在 `DataArray` 里每项占 `15C`，`+158` 是 4 字节的编号；源码 `Lawn/Zombie.h:88`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp（即基址）（继承自 GameObject） |
| 4 | `Board*` | `mBoard` | 指向当前关卡对象 Board（继承自 GameObject） |
| 8 | `int` | `mX` | 左上角横坐标（像素）；僵尸、子弹由浮点坐标取整得来，掉落物恒为 0（继承自 GameObject） |
| C | `int` | `mY` | 左上角纵坐标（像素）；僵尸由浮点坐标取整，子弹为纵坐标加高度后取整，掉落物恒为 0（继承自 GameObject） |
| 10 | `int` | `mWidth` | 对象宽度（像素）：植物 80（南瓜 120）、僵尸 120（巨人 180）、子弹 40、卡牌 50，用来算判定范围（继承自 GameObject） |
| 14 | `int` | `mHeight` | 对象高度（像素）：植物 80、僵尸 120（巨人 180）、子弹 40、卡牌 70，用来算判定范围（继承自 GameObject） |
| 18 | `bool` | `mVisible` | 为真时可见；只有鼠标物件和种植预览会设为假（继承自 GameObject） |
| 1C | `int` | `mRow` | 所在行，从 0 开始；植物、僵尸、子弹使用，其他对象恒为 -1（继承自 GameObject） |
| 20 | `int` | `mRenderOrder` | 绘制次序，越大越后画、越靠上；一般为图层值＋行×10000＋偏移（继承自 GameObject） |
| 24 | `ZombieType` | `mZombieType` | 僵尸的种类（ZombieType）：0 普通～32 红眼巨人，创建时设置 |
| 28 | `ZombiePhase` | `mZombiePhase` | 行动阶段（ZombiePhase，0～95）：0 普通，1 死亡倒下，2 烧焦，3 被碾压，其余为各种僵尸专用 |
| 2C | `float` | `mPosX` | 横坐标（像素），每帧取整后写入 mX |
| 30 | `float` | `mPosY` | 纵坐标（像素），每帧取整后写入 mY；离地高度另存在 mAltitude |
| 34 | `float` | `mVelX` | 水平速度（像素/帧）；走路的僵尸靠动画位移前进，实际约为它的 0.47 倍；水族馆里为合速度 |
| 38 | `int` | `mAnimCounter` | 旧式逐帧图片动画的计数，每帧加 1，满一轮（mAnimFrames×mAnimTicksPerFrame）归 0；不影响画面 |
| 3C | `int` | `mGroanCounter` | 叫声倒计时（帧），初始 400～500；到 0 时随机决定叫不叫，叫了重设为 500～1499，没叫就不再叫 |
| 40 | `int` | `mAnimTicksPerFrame` | 旧式逐帧图片动画每格持续的帧数（6～18），不影响画面 |
| 44 | `int` | `mAnimFrames` | 旧式逐帧图片动画的总格数（普通 12，蹦极 4，巨人 24，雪橇车 2），不影响画面 |
| 48 | `int` | `mFrame` | 旧式逐帧图片动画的当前格（从 0 开始），由 mAnimCounter 算出；现在的画面用动画系统画，但 GetDrawPos 仍用它算头和手臂的位置 |
| 4C | `int` | `mPrevFrame` | 上一次更新时的 mFrame，只写不读 |
| 50 | `bool` | `mVariant` | 变体标志，普通类僵尸出生时五分之一为 true：嘴里露出舌头，叫声改喊「brains」 |
| 51 | `bool` | `mIsEating` | 正在啃食（植物、僵尸或脑子）时为 true |
| 54 | `int` | `mJustGotShotCounter` | 受击闪光的倒计时（帧），受击时设 25；到 0 后继续减成负数，表示多久没受击 |
| 58 | `int` | `mShieldJustGotShotCounter` | 二类防具（铁栅门、报纸、梯子）受击闪光的倒计时（帧），受击时设 25 |
| 5C | `int` | `mShieldRecoilCounter` | 二类防具受击晃动的倒计时（帧），受击时设 12，期间防具右移 3 像素逐渐归位 |
| 60 | `int` | `mZombieAge` | 已存在的帧数，每次更新加 1 |
| 64 | `ZombieHeight` | `mZombieHeight` | 高度状态：0 普通，1 入水，2 出水，3 被拖下水，4 上高地，5 下高地，6 爬梯，7 下落，8 进烟囱，9 蹦极空投，10 水族馆 |
| 68 | `int` | `mPhaseCounter` | 当前行动阶段的倒计时（帧），到 0 时进行下一步；被冻结或黄油定住时暂停 |
| 6C | `int` | `mFromWave` | 出生的波次（从 0 开始）；-1 调试放出，-2 开场展示，-3 图鉴，-4 正走进房子（玩家失败） |
| 70 | `bool` | `mDroppedLoot` | true 表示已经掉过战利品或关卡奖励，不再掉落 |
| 74 | `int` | `mZombieFade` | 尸体消失的倒计时（帧）：倒下动画放完后设 100（水中 10），最后 10 帧淡出；-1 为未开始 |
| 78 | `bool` | `mFlatTires` | 雪橇车轮胎被地刺扎破后为 true，从此停住、不再碾压植物；投石车僵尸不会设置 |
| 7C | `int` | `mUseLadderCol` | 最近一次爬的梯子所在列（从 0 开始），-1 为没有；避免重复爬同一架 |
| 80 | `int` | `mTargetCol` | 目标列（从 0 开始）：蹦极的目标列、僵王放蹦极的最左列或砸车区域的左列；-1 为没有 |
| 84 | `float` | `mAltitude` | 离地高度（像素），绘制的 Y 为 mPosY 减去它；负数表示在地下或水下 |
| 88 | `bool` | `mHitUmbrella` | 蹦极被叶子保护伞弹开时为 true |
| 8C | `Sexy::TRect<int>` | `mZombieRect` | 受击判定框（像素），相对僵尸坐标；普通僵尸为左 36、上 0、宽 42、高 115 |
| 9C | `Sexy::TRect<int>` | `mZombieAttackRect` | 攻击判定框（像素），相对僵尸坐标，与植物重叠时开始啃食或跳跃；普通僵尸为左 20、上 0、宽 50、高 115 |
| AC | `int` | `mChilledCounter` | 减速的倒计时（帧），寒冰子弹设 1000，寒冰菇设 2000（取较大值）；大于 0 时移动和啃食变慢 |
| B0 | `int` | `mButteredCounter` | 被黄油定住的倒计时（帧），命中时设 400 |
| B4 | `int` | `mIceTrapCounter` | 冻结（完全不动）的倒计时（帧）：寒冰菇设 400～600，已减速的 300～400，水中 300 |
| B8 | `bool` | `mMindControlled` | 被魅惑后为 true，掉头往右走并攻击其他僵尸 |
| B9 | `bool` | `mBlowingAway` | 被三叶草吹走时为 true，每帧右移 10 像素，出屏幕后消失 |
| BA | `bool` | `mHasHead` | 头还在时为 true；本体血量低于三分之一时掉头变 false，之后持续掉血直到死亡 |
| BB | `bool` | `mHasArm` | 手臂还在时为 true，本体血量低于三分之二时断臂 |
| BC | `bool` | `mHasObject` | 手持物还在时为 true（旗、撑杆、跳跳杆、镐、巨人背的小鬼）；雪人开始逃跑后为 false |
| BD | `bool` | `mInPool` | 在水中为 true |
| BE | `bool` | `mOnHighGround` | 站在高地格子上时为 true；正式版没有高地关卡，始终为 false |
| BF | `bool` | `mYuckyFace` | 吃到大蒜后为 true，做难受表情并换行，结束后变 false |
| C0 | `int` | `mYuckyFaceCounter` | 吃大蒜后的计时（帧），从 0 往上加：70 停下做表情，170 换行，超过 270 结束 |
| C4 | `HelmType` | `mHelmType` | 一类防具：0 没有，1 路障，2 铁桶，3 橄榄球帽，4 矿工帽，7 雪橇，8 坚果，9 高坚果（5、6 没有使用） |
| C8 | `int` | `mBodyHealth` | 本体当前血量，普通僵尸初始 270 |
| CC | `int` | `mBodyMaxHealth` | 本体血量上限，等于出生时的血量（水族馆为 300） |
| D0 | `int` | `mHelmHealth` | 一类防具当前血量（路障 370，铁桶 1100，橄榄球帽 1400） |
| D4 | `int` | `mHelmMaxHealth` | 一类防具血量上限，等于出生时的血量 |
| D8 | `ShieldType` | `mShieldType` | 二类防具：0 没有，1 铁栅门，2 报纸，3 梯子 |
| DC | `int` | `mShieldHealth` | 二类防具当前血量（铁栅门 1100，报纸 150，梯子 500） |
| E0 | `int` | `mShieldMaxHealth` | 二类防具血量上限，等于出生时的血量 |
| E4 | `int` | `mFlyingHealth` | 气球当前血量，初始 20，到 0 时落地 |
| E8 | `int` | `mFlyingMaxHealth` | 气球血量上限，等于出生时的血量，只写不读 |
| EC | `bool` | `mDead` | true 表示已消失，等待从列表删除 |
| F0 | `ZombieID` | `mRelatedZombieID` | 相关僵尸的 ID：雪橇队员存领队，伴舞存舞王，空投的蹦极存它带的僵尸；0 为没有 |
| F4 | `ZombieID[4]` | `mFollowerZombieID` | 跟随者的 ID：雪橇队的 3 名队员，舞王的 4 只伴舞（上、下、左、右），僵王放的 3 只蹦极 |
| 104 | `bool` | `mPlayingSong` | 是否正在播放持续的音效：小丑的音乐盒，或矿工挖地的声音 |
| 108 | `int` | `mParticleOffsetX` | 没有使用，全部源码都没有设置或读取 |
| 10C | `int` | `mParticleOffsetY` | 没有使用，全部源码都没有设置或读取 |
| 110 | `AttachmentID` | `mAttachmentID` | 跟随僵尸的特效附件的 ID（矿工的土、雪橇车的烟、读报僵尸的惊讶符号等），0 为没有 |
| 114 | `int` | `mSummonCounter` | 多用途：僵王放僵尸、舞王召唤、水族馆产阳光的倒计时（帧）；投石车僵尸剩余的篮球数（初始 20） |
| 118 | `ReanimationID` | `mBodyReanimID` | 本体动画的 ID |
| 11C | `float` | `mScaleZombie` | 大小倍率，默认 1，「小僵尸大麻烦」里为 0.5 |
| 120 | `float` | `mVelZ` | 被抛出的小鬼的竖直速度（像素/帧，每帧减 0.05）；水族馆里是游动方向（弧度） |
| 124 | `float` | `mOrginalAnimRate` | 本体动画原本的播放速率（格/秒），冻结或减速变化后用它恢复 |
| 128 | `PlantID` | `mTargetPlantID` | 蹦极抓住的植物的 ID，0 为没有 |
| 12C | `int` | `mBossMode` | 僵王的阶段：血量低于 4/5 为 1（开始放蹦极或砸车），低于一半为 2；越高放僵尸越快 |
| 130 | `int` | `mTargetRow` | 僵王动作的目标行（从 0 开始）：放僵尸的行，砸车或跺脚两行中靠上的一行；-1 为没有 |
| 134 | `int` | `mBossBungeeCounter` | 僵王放蹦极或砸车的倒计时（帧），之后重设为 4000～5000；-1 为未启用 |
| 138 | `int` | `mBossStompCounter` | 僵王跺脚的倒计时（帧），第一次砸车后启用，之后重设为 5500～6500；-1 为未启用 |
| 13C | `int` | `mBossHeadCounter` | 僵王低头吐球的倒计时（帧），初始 5000，之后重设为 4000～5000 |
| 140 | `ReanimationID` | `mBossFireBallReanimID` | 僵王火球或冰球动画的 ID，没有时为 0 |
| 144 | `ReanimationID` | `mSpecialHeadReanimID` | 附加动画的 ID：植物僵尸的植物头、旗帜僵尸的旗子、僵王头里的驾驶员；0 为没有 |
| 148 | `int` | `mFireballRow` | 僵王火球或冰球所在的行（从 0 开始），初始 -1 |
| 14C | `bool` | `mIsFireBall` | true 为火球，false 为冰球，吐球时各一半概率 |
| 150 | `ReanimationID` | `mMoweredReanimID` | 被小推车碾压时带动本体变形的动画 ID，0 为没有 |
| 154 | `int` | `mLastPortalX` | 上次从传送门出来的列（从 0 开始），-1 为没有；防止马上又被传回 |

<a id="zombieallowedlevels"></a>
#### ZombieAllowedLevels

一种僵尸在各关能否出现；大小 `CC`（204 字节）；源码 `Lawn/Challenge.h:245`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ZombieType` | `mZombieType` | 僵尸的种类，等于这一项在表里的下标 |
| 4 | `int[50]` | `mAllowedOnLevel` | 冒险模式各关是否会出这种僵尸（1 会，0 不会），下标为关卡数减 1（0 是 1-1） |

<a id="zombiedefinition"></a>
#### ZombieDefinition

一种僵尸的定义；大小 `1C`（28 字节）；源码 `Lawn/Zombie.h:404`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ZombieType` | `mZombieType` | 僵尸的种类，等于这一项在表里的下标 |
| 4 | `ReanimationType` | `mReanimationType` | 本体动画的种类（ReanimationType），创建僵尸时用它加载动画 |
| 8 | `int` | `mZombieValue` | 出怪点数（1～10）：生成波次时每只扣掉的点数，也是掉落战利品概率的倍数 |
| C | `int` | `mStartingLevel` | 冒险模式中首次出现的关卡（1 为 1-1，50 为 5-10），更早的关卡不会出；99 表示冒险模式不出 |
| 10 | `int` | `mFirstAllowedWave` | 最早可以随机出现的波次（从 1 数起）；无尽模式随旗数增加最多提前 15 波 |
| 14 | `int` | `mPickWeight` | 随机出怪时的权重，0 表示不会随机出现；生存模式里普通、路障、红眼巨人另有调整 |
| 18 | `const char*` | `mZombieName` | 名称的文字键名，如 ZOMBIE；显示时查 [ZOMBIE]，图鉴说明查 [ZOMBIE_DESCRIPTION] |

<a id="zombiedrawposition"></a>
#### ZombieDrawPosition

绘制僵尸时的位置和各部分偏移；大小 `1C`（28 字节）；源码 `Lawn/Zombie.h:73`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mHeadX` | 头部的 X 偏移（像素，47～50）；只作掉头、掉防具和黄油位置的初值，随后改用动画轨道的位置 |
| 4 | `int` | `mHeadY` | 头部的 Y 偏移（像素，1～5），用法与 mHeadX 相同 |
| 8 | `int` | `mArmY` | 手臂的 Y 偏移（像素），等于 mHeadY 的一半；只写不读 |
| C | `float` | `mBodyY` | 身体的 Y 偏移（像素），等于离地高度的负值，往上为负 |
| 10 | `float` | `mImageOffsetX` | 图片相对 mX 的 X 偏移（像素）：坐标的小数部分加上各种僵尸的固定修正 |
| 14 | `float` | `mImageOffsetY` | 图片相对 mY 的 Y 偏移（像素）：坐标的小数部分加上各种僵尸的固定修正 |
| 18 | `float` | `mClipHeight` | 从底部裁掉的高度（像素），用来藏住水中或地下的部分，判定框也跟着变矮；-200 表示不裁剪 |

<a id="zombiepicker"></a>
#### ZombiePicker

出怪选择器：本波还剩的点数和各种僵尸已选数；大小 `110`（272 字节）；源码 `Lawn/Board.h:86`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mZombieCount` | 本波已放进出怪列表的僵尸数，每波从 0 开始，最多 50 |
| 4 | `int` | `mZombiePoints` | 本波剩余的出怪点数，每放一只扣掉它的 mZombieValue，用完为止 |
| 8 | `int[33]` | `mZombieTypeCount` | 本波各种僵尸已放入的只数，下标为僵尸种类；生存模式用来限制巨人和雪橇车的数量 |
| 8C | `int[33]` | `mAllWavesZombieTypeCount` | 到目前为止各波合计已放入的只数，下标为僵尸种类；用来限制非旗帜波的红眼巨人 |

### 游戏系统的类

存档、玩家资料、音乐、缓存。

| 类 | 大小 | 说明 |
|---|---|---|
| [`DataReader`](#datareader) | 18 | 存档读取器 |
| [`DataSync`](#datasync) | 3C | 存档同步器：同一段代码既能读又能写 |
| [`DataWriter`](#datawriter) | 14 | 存档写入器 |
| [`Music`](#music) | 4C | 音乐系统 |
| [`MusicFileData`](#musicfiledata) | 4 | 已读入内存的音乐文件 |
| [`PlayerInfo`](#playerinfo) | 4818 | 用户存档 |
| [`PoolEffect`](#pooleffect) | 10 | 泳池水面效果 |
| [`PopDRMComm`](#popdrmcomm) | 60 | 和 PopCap 防拷贝程序通信的对象 |
| [`PottedPlant`](#pottedplant) | 58 | 禅境花园里的一盆植物 |
| [`ProfileMgr`](#profilemgr) | 18 | 用户存档管理器 |
| [`ReanimatorCache`](#reanimatorcache) | 184 | 植物、僵尸和小推车静态图的缓存 |
| [`ReanimCacheImageVariation`](#reanimcacheimagevariation) | C | 缓存的植物外观变体 |
| [`SaveFileHeader`](#savefileheader) | C | 关卡存档的文件头 |
| [`SaveGameContext`](#savegamecontext) | 24 | 读写关卡存档的上下文 |
| [`TypingCheck`](#typingcheck) | 38 | 检查玩家是否键入了某个词（秘籍） |

<a id="datareader"></a>
#### DataReader

存档读取器；大小 `18`（24 字节）；源码 `Lawn/System/DataSync.h:6`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `_iobuf*` | `mFile` | 读取用的文件句柄；游戏只从内存读取，始终为空指针 |
| 8 | `char*` | `mData` | 内存中下一个要读的字节的地址，每次读取后向后移 |
| C | `unsigned long` | `mDataLen` | 数据总长度（字节），读取超出时抛出异常 |
| 10 | `unsigned long` | `mDataPos` | 已读取的字节数 |
| 14 | `bool` | `mOwnData` | true 表示关闭时由它释放数据；游戏里始终为 false |

<a id="datasync"></a>
#### DataSync

存档同步器：同一段代码既能读又能写；大小 `3C`（60 字节）；源码 `Lawn/System/DataSync.h:80`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `DataReader*` | `mReader` | 读档用的读取器，不为空时各同步函数为读取；存档时为空指针 |
| 8 | `DataWriter*` | `mWriter` | 存档用的写入器，读档时为空指针 |
| C | `int` | `mVersion` | 文件的格式版本号（用户档案 12、用户列表 14），只写不读 |
| 10 | `std::map<void*,int>` | `mPointerToIntMap` | 指针换成编号的对照表；只在重置时放入空指针→0，没有使用 |
| 1C | `std::map<int,void*>` | `mIntToPointerMap` | 编号换成指针的对照表；只在重置时放入 0→空指针，没有使用 |
| 28 | `std::vector<void**>` | `mPointerSyncList` | 等待换成指针的位置列表；只会被清空，没有使用 |
| 38 | `int` | `mCurPointerIndex` | 下一个指针编号；重置为 1 后没有使用 |

<a id="datawriter"></a>
#### DataWriter

存档写入器；大小 `14`（20 字节）；源码 `Lawn/System/DataSync.h:42`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `_iobuf*` | `mFile` | 写入用的文件句柄；游戏只写到内存，始终为空指针 |
| 8 | `char*` | `mData` | 内存缓冲区的首地址，容量不够时换成更大的一块 |
| C | `unsigned long` | `mDataLen` | 已写入的字节数 |
| 10 | `unsigned long` | `mCapacity` | 缓冲区容量（字节），至少 32，不够时加倍 |

<a id="music"></a>
#### Music

音乐系统；大小 `4C`（76 字节）；源码 `Lawn/System/Music.h:75`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象（LawnApp） |
| 4 | `Sexy::MusicInterface*` | `mMusicInterface` | 底层音乐接口，取自 LawnApp，实际用 BASS 实现 |
| 8 | `MusicTune` | `mCurMusicTune` | 当前曲目：1 白天，2 黑夜，3 泳池，4 浓雾，5 屋顶，6 选卡，7 主菜单等；-1 没有 |
| C | `MusicFile` | `mCurMusicFileMain` | 主音轨的音乐文件编号：1 主音乐，4 片尾曲；-1 没有 |
| 10 | `MusicFile` | `mCurMusicFileDrums` | 鼓声音轨的音乐文件编号，有鼓声时为 2；-1 没有 |
| 14 | `MusicFile` | `mCurMusicFileHihats` | 踩镲音轨的音乐文件编号，有踩镲时为 3；-1 没有 |
| 18 | `int` | `mBurstOverride` | 激烈段落的调试开关：-1 按场上僵尸数自动，1 强制开始，2 强制结束 |
| 1C | `int` | `mBaseBPM` | 当前曲目的原始速度（每分钟节拍数），用来同步各音轨；初值 155 |
| 20 | `int` | `mBaseModSpeed` | 当前曲目的模块播放速度，恢复播放时写回；初值 3 |
| 24 | `MusicBurstState` | `mMusicBurstState` | 激烈段落的状态：0 关，1 淡入，2 进行中，3 淡出 |
| 28 | `int` | `mBurstStateCounter` | 激烈段落当前状态的倒计时（帧）：淡入 400，进行至少 800，淡出 800（黑夜 1100） |
| 2C | `MusicDrumsState` | `mMusicDrumsState` | 鼓声的状态：0 关，1 等待进入，2 开，3 等待结束，4 淡出 |
| 30 | `int` | `mQueuedDrumTrackPackedOrder` | 鼓声排队时主音轨的位置（低 16 位序号，高 16 位行），主音轨进入下一段才开关鼓声；-1 没有 |
| 34 | `int` | `mDrumsStateCounter` | 鼓声淡出的倒计时（帧），开始时为 50（黑夜 800），到 0 时鼓声关闭 |
| 38 | `int` | `mPauseOffset` | 暂停时主音轨的播放位置（低 16 位序号，高 16 位行），恢复时从这里继续 |
| 3C | `int` | `mPauseOffsetDrums` | 暂停时鼓声音轨的播放位置，只有黑夜曲目记录 |
| 40 | `bool` | `mPaused` | 音乐是否处于暂停状态 |
| 41 | `bool` | `mMusicDisabled` | 是否停用音乐；音乐文件载入失败时变为 true，之后不再播放 |
| 44 | `int` | `mFadeOutCounter` | 音乐淡出的倒计时（帧），到 0 时停止全部音乐；0 表示没有淡出 |
| 48 | `int` | `mFadeOutDuration` | 音乐淡出的总时长（帧） |

<a id="musicfiledata"></a>
#### MusicFileData

已读入内存的音乐文件；大小 `4`（4 字节）；源码 `Lawn/System/Music.h:68`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned char*` | `mFileData` | wav、ogg、mp3 音乐文件（片尾曲）载入内存后的数据指针；只写不读 |

<a id="playerinfo"></a>
#### PlayerInfo

用户存档；大小 `4818`（18456 字节）；源码 `Lawn/System/PlayerInfo.h:44`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `std::string` | `mName` | 玩家档案的名字 |
| 1C | `unsigned long` | `mUseSeq` | 使用次序号：每次载入档案取新的最大值；档案超过 200 个时删数值最小（最久没用）的 |
| 20 | `unsigned long` | `mId` | 玩家编号，从 1 起，存档文件名（user编号.dat 等）用它 |
| 24 | `int` | `mLevel` | 冒险模式当前关卡，1~50（11 即 2-1），打完 5-10 后回到 1 |
| 28 | `int` | `mCoins` | 金钱，数值是画面金额的十分之一，范围 0~99999 |
| 2C | `int` | `mFinishedAdventure` | 冒险模式通关次数，0 为未通关 |
| 30 | `int[100]` | `mChallengeRecords` | 各模式记录，下标为 GameMode-1：生存存最多旗数，小游戏和解谜存通关次数，无尽解谜存最长连胜，智慧树存高度 |
| 1C0 | `int[80]` | `mPurchases` | 购买记录，下标为 StoreItem：0 未买、1 已买；卡槽存次数，消耗品存 1000+剩余数，钉耙存剩余次数，蜗牛和金盏花存时间 |
| 300 | `int` | `mPlayTimeActivePlayer` | 累计游玩时间（秒）：窗口有焦点、没暂停且 10 秒内有输入时计入；只累计和存档，没有别的用途 |
| 304 | `int` | `mPlayTimeInactivePlayer` | 累计闲置时间（秒）：暂停、失去焦点或超过 10 秒没有输入时计入；只累计和存档，没有别的用途 |
| 308 | `int` | `mHasUsedCheatKeys` | 用过测试用作弊按键后为 1；正式版没有开启途径，正常为 0 |
| 30C | `int` | `mHasWokenStinky` | 是否叫醒过蜗牛；为 0 时蜗牛睡着会显示提示 |
| 310 | `int` | `mDidntPurchasePacketUpgrade` | 关前拒绝戴夫推销卡槽的次数，满 2 次后不再推销 |
| 314 | `long` | `mLastStinkyChocolateTime` | 上次喂蜗牛巧克力的系统时间（1970 年起的秒数），1 小时内蜗牛不睡且加速 |
| 318 | `int` | `mStinkyPosX` | 离开花园时保存的蜗牛 X 坐标（像素），0 表示还没有保存过 |
| 31C | `int` | `mStinkyPosY` | 离开花园时保存的蜗牛 Y 坐标（像素） |
| 320 | `int` | `mHasUnlockedMinigames` | 是否已解锁小游戏：捡到小游戏礼盒（一周目 3-2 掉落）后为 1 |
| 324 | `int` | `mHasUnlockedPuzzleMode` | 是否已解锁解谜模式：捡到解谜礼盒（一周目 4-6 掉落）后为 1 |
| 328 | `int` | `mHasNewMiniGame` | 刚解锁新的小游戏；进入小游戏页时播放开锁动画并清 0 |
| 32C | `int` | `mHasNewVasebreaker` | 刚解锁新的砸罐子关卡；进入解谜页时播放开锁动画并清 0 |
| 330 | `int` | `mHasNewIZombie` | 刚解锁新的“我是僵尸”关卡；进入解谜页时播放开锁动画并清 0 |
| 334 | `int` | `mHasNewSurvival` | 刚解锁新的生存关卡；进入生存页时播放开锁动画并清 0 |
| 338 | `int` | `mHasUnlockedSurvivalMode` | 捡到生存模式礼盒后为 1；但游戏从不掉落这种礼盒，正常为 0，生存模式靠通关冒险解锁 |
| 33C | `int` | `mNeedsMessageOnGameSelector` | 首次通关冒险后为 1，回主菜单弹出“冒险完成”提示后清 0 |
| 340 | `int` | `mNeedsMagicTacoReward` | 一周目打完 4-4 后为 1；继续冒险时先进商店领钻石，领后清 0 |
| 344 | `int` | `mHasSeenStinky` | 买下的蜗牛第一次出现在花园时置 1，并把它的醒来时间设为当时 |
| 348 | `int` | `mHasSeenUpsell` | 试用版看过推销完整版的画面后为 1，之后主菜单可进商店 |
| 34C | `int[1]` | `mPlaceHolderPlayerStats` | 预留的统计位，只清零和存档，没有使用 |
| 350 | `int` | `mNumPottedPlants` | 盆栽总数（各花园和手推车合计），上限 200 |
| 358 | `PottedPlant[200]` | `mPottedPlant` | 盆栽数组，每项 0x58 字节，前 mNumPottedPlants 项有效；卖掉一盆时后面的前移 |

<a id="pooleffect"></a>
#### PoolEffect

泳池水面效果；大小 `10`（16 字节）；源码 `Lawn/System/PoolEffect.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned char*` | `mCausticGrayscaleImage` | 256×256 字节的灰度图，初始化时取自焦散贴图，用来计算水面光纹 |
| 4 | `Sexy::MemoryImage*` | `mCausticImage` | 128×64 的水面光纹贴图，开启 3D 加速时每次绘制泳池都重算 |
| 8 | `LawnApp*` | `mApp` | 指向 LawnApp 主程序对象 |
| C | `int` | `mPoolCounter` | 水波动画计数，泳池关卡每帧加 1，寒冰菇冻结期间停止 |

<a id="popdrmcomm"></a>
#### PopDRMComm

和 PopCap 防拷贝程序通信的对象；大小 `60`（96 字节）；源码 `Lawn/System/PopDRMComm.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `HWND__*` | `mDrmGameWnd` | 本程序建立的隐藏窗口的句柄，用来接收 DRM 外壳程序的回应 |
| 4 | `HWND__*` | `mHWnd` | DRM 外壳程序的窗口句柄，收到它的回应时记下 |
| 8 | `void*` | `mUNKNOWN__FileMapping` | 与 DRM 外壳程序共用内存的文件映射句柄，点购买时才建立 |
| C | `void*` | `mUNKNOWN__MapViewPtr` | 共用内存的地址，购买时写入“长度＋参数字符串” |
| 10 | `bool` | `mIsWindow` | 是否已联系上 DRM 外壳程序；对方窗口失效时变为 false |
| 14 | `void*` | `mEventHwnd` | 事件句柄（不是窗口），等待线程就绪或等待回应时临时建立，用完清空 |
| 18 | `void*` | `mEventThreadHwnd` | 接收消息的线程的句柄（不是窗口），析构时等它结束并关闭 |
| 1C | `unsigned long` | `mEventThreadID` | 接收消息的线程的 ID，析构时用来向它发送退出消息 |
| 20 | `unsigned long` | `mCurrentThreadID` | 构造时所在线程的 ID，只写不读 |
| 24 | `unsigned int[9]` | `mWindowMessage` | 9 个注册窗口消息的编号，与 DRM 外壳程序通信用（下标 2 查询、3 联系、4 回应、6 购买等） |
| 48 | `_RTL_CRITICAL_SECTION` | `mCritSect` | 临界区，写共用内存时加锁 |

<a id="pottedplant"></a>
#### PottedPlant

禅境花园里的一盆植物；大小 `58`（88 字节）；源码 `Lawn/System/PlayerInfo.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `SeedType` | `mSeedType` | 盆栽的植物种类（幼苗阶段也记长大后的种类） |
| 4 | `GardenType` | `mWhichZenGarden` | 所在花园：0 温室、1 蘑菇园、2 手推车里、3 水族馆 |
| 8 | `int` | `mX` | 在花园里的列号（从 0 起的格子，不是像素），在手推车里为 0 |
| C | `int` | `mY` | 在花园里的行号（从 0 起的格子，不是像素），在手推车里为 0 |
| 10 | `int` | `mFacing` | 朝向：0 朝右、1 朝左，创建时随机 |
| 18 | `__int64` | `mLastWateredTime` | 上次浇水的系统时间（1970 年起的秒数，存入时减去 0~8 秒随机值） |
| 20 | `DrawVariation` | `mDrawVariation` | 外观变体：金盏花为 2~12（11 种花色），其他植物为 0 |
| 24 | `PottedPlantAge` | `mPlantAge` | 生长阶段：0 幼苗、1 小、2 中、3 成株，每施肥一次加 1 |
| 28 | `int` | `mTimesFed` | 已浇水的次数，施肥或满足需求后清零，成株隔天也清零 |
| 2C | `int` | `mFeedingsPerGrow` | 需要浇水的次数，3~5 随机（教程送的为 3），浇够后才会要施肥、杀虫剂或留声机 |
| 30 | `PottedPlantNeed` | `mPlantNeed` | 成株的额外需求：0 无、3 杀虫剂、4 留声机；浇水和施肥由函数现算，不存这里 |
| 38 | `__int64` | `mLastNeedFulfilledTime` | 上次满足杀虫剂或留声机需求的系统时间（1970 年起的秒数），当天内植物愉悦并产钱 |
| 40 | `__int64` | `mLastFertilizedTime` | 上次施肥的系统时间（1970 年起的秒数），之后 1 小时内没有需求 |
| 48 | `__int64` | `mLastChocolateTime` | 上次喂巧克力的系统时间（1970 年起的秒数），5 分钟内动作和产钱加快 |
| 50 | `int[1]` | `mFutureAttribute` | 预留字段，创建时清零，没有使用 |

<a id="profilemgr"></a>
#### ProfileMgr

用户存档管理器；大小 `18`（24 字节）；源码 `Lawn/System/ProfileMgr.h:13`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `std::map<std::string,PlayerInfo,Sexy::StringLessNoCase>` | `mProfileMap` | 玩家档案表：键为名字（不分大小写），值为 PlayerInfo，存在 users.dat |
| 10 | `unsigned long` | `mNextProfileId` | 下一个新档案的编号，读 users.dat 后为最大编号加 1 |
| 14 | `unsigned long` | `mNextProfileUseSeq` | 下一个使用次序号，每次载入或新建档案时取用并加 1 |

<a id="reanimatorcache"></a>
#### ReanimatorCache

植物、僵尸和小推车静态图的缓存；大小 `184`（388 字节）；源码 `Lawn/System/ReanimationLawn.h:24`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::MemoryImage*[53]` | `mPlantImages` | 各植物的静态缓存图（53 个指针，下标为 SeedType），首次绘制时生成，未生成为空 |
| D4 | `TodList<ReanimCacheImageVariation>` | `mImageVariationList` | 非普通外观的植物静态图缓存链表（花色、模仿者、花园外观等） |
| E4 | `Sexy::MemoryImage*[4]` | `mLawnMowers` | 四种小推车的静态缓存图（4 个指针，下标为 LawnMowerType），未生成为空 |
| F4 | `Sexy::MemoryImage*[35]` | `mZombieImages` | 各僵尸的静态缓存图（35 个指针，下标为 ZombieType，34 为持杆的撑杆僵尸），未生成为空 |
| 180 | `LawnApp*` | `mApp` | 指向 LawnApp 主程序对象 |

<a id="reanimcacheimagevariation"></a>
#### ReanimCacheImageVariation

缓存的植物外观变体；大小 `C`（12 字节）；源码 `Lawn/System/ReanimationLawn.h:14`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `SeedType` | `mSeedType` | 缓存图对应的植物种类 |
| 4 | `DrawVariation` | `mDrawVariation` | 缓存图对应的外观变体 |
| 8 | `Sexy::MemoryImage*` | `mImage` | 该植物和外观的静态缓存图，首次绘制时生成 |

<a id="savefileheader"></a>
#### SaveFileHeader

关卡存档的文件头；大小 `C`（12 字节）；源码 `Lawn/System/SaveGame.h:24`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned int` | `mMagicNumber` | 存档标识，固定为 0xFEEDDEAD；不符就不读档 |
| 4 | `unsigned int` | `mBuildVersion` | 存档格式版本，固定为 2；不符就不读档 |
| 8 | `unsigned int` | `mBuildDate` | 游戏编译时间字符串的 CRC32；不符（别的版本的存档）就不读档 |

<a id="savegamecontext"></a>
#### SaveGameContext

读写关卡存档的上下文；大小 `24`（36 字节）；源码 `Lawn/System/SaveGame.h:31`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Buffer` | `mBuffer` | 存档的全部内容：读档时从文件读入，存档时写满后写到文件 |
| 20 | `bool` | `mFailed` | 读档是否出错；变为 true 后读到的都是 0，最后读档失败 |
| 21 | `bool` | `mReading` | true 为读档，false 为存档 |

<a id="typingcheck"></a>
#### TypingCheck

检查玩家是否键入了某个词（秘籍）；大小 `38`（56 字节）；源码 `Lawn/System/TypingCheck.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `std::string` | `mPhrase` | 要匹配的按键序列（键码，字母为大写），如 mustache、future |
| 1C | `std::string` | `mRecentTyping` | 最近按下的键，只保留与 mPhrase 等长的一段；两者相同时触发并清空 |

### 游戏界面的类

选卡、商店、图鉴、对话。

| 类 | 大小 | 说明 |
|---|---|---|
| [`AlmanacDialog`](#almanacdialog) | 7E4 | 图鉴对话 |
| [`AwardScreen`](#awardscreen) | 9C | 奖励界面 |
| [`ChallengeDefinition`](#challengedefinition) | 18 | 一个小游戏、解谜或生存关卡在选择页上的定义 |
| [`ChallengeScreen`](#challengescreen) | 1E4 | 小游戏、解谜和生存模式的选择界面 |
| [`CheatDialog`](#cheatdialog) | 178 | 作弊对话（输入关卡号） |
| [`ChosenSeed`](#chosenseed) | 3C | 选卡界面里的一张卡片 |
| [`ContinueDialog`](#continuedialog) | 174 | 继续游戏对话 |
| [`CreditScreen`](#creditscreen) | F8 | 制作人员名单（僵尸 MV）界面 |
| [`CreditsTiming`](#creditstiming) | 10 | 制作人员名单里一句歌词或一个词的时间 |
| [`GameButton`](#gamebutton) | 130 | 游戏自己的按钮（不是控件） |
| [`GameOverDialog`](#gameoverdialog) | 170 | 游戏结束对话 |
| [`GameSelector`](#gameselector) | 130 | 主菜单 |
| [`ImitaterDialog`](#imitaterdialog) | 174 | 模仿者的选卡对话 |
| [`LawnDialog`](#lawndialog) | 16C | 游戏对话的基类 |
| [`NewLawnButton`](#newlawnbutton) | 170 | 游戏对话和菜单用的按钮控件 |
| [`NewOptionsDialog`](#newoptionsdialog) | 180 | 选项对话 |
| [`NewUserDialog`](#newuserdialog) | 178 | 新建或改名用户的对话 |
| [`ReanimationWidget`](#reanimationwidget) | 9C | 播放动画的控件 |
| [`SeedChooserScreen`](#seedchooserscreen) | D40 | 选卡界面 |
| [`StoreScreen`](#storescreen) | 230 | 戴夫的商店 |
| [`TitleScreen`](#titlescreen) | C8 | 载入界面 |
| [`UserDialog`](#userdialog) | 184 | 选择用户的对话 |

<a id="almanacdialog"></a>
#### AlmanacDialog

图鉴对话；大小 `7E4`（2020 字节）；源码 `Lawn/Widget/AlmanacDialog.h:25`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`16B` 继承自 [`LawnDialog`](#lawndialog) |
| 16C | `LawnApp*` | `mApp` | 指向 LawnApp 的指针 |
| 170 | `GameButton*` | `mCloseButton` | 关闭按钮，点击后关闭图鉴 |
| 174 | `GameButton*` | `mIndexButton` | 返回图鉴索引页的按钮，在索引页上不显示 |
| 178 | `GameButton*` | `mPlantButton` | “查看植物”按钮，只在索引页显示 |
| 17C | `GameButton*` | `mZombieButton` | “查看僵尸”按钮，只在索引页显示 |
| 180 | `AlmanacPage` | `mOpenPage` | 当前页面：0 索引，1 植物，2 僵尸 |
| 184 | `Reanimation*[4]` | `mReanim` | 没有使用，构造函数也不初始化 |
| 194 | `SeedType` | `mSelectedSeed` | 植物页当前选中的植物类型（SeedType），初值 0（豌豆射手） |
| 198 | `ZombieType` | `mSelectedZombie` | 僵尸页当前选中的僵尸类型（ZombieType），初值 0（普通僵尸） |
| 19C | `Plant*` | `mPlant` | 当前展示的植物对象：索引页为向日葵，植物页为选中的植物，僵尸页为空 |
| 1A0 | `Zombie*` | `mZombie` | 当前展示的僵尸对象：索引页为普通僵尸，僵尸页为选中的僵尸，植物页为空 |
| 1A4 | `Zombie*[400]` | `mZombiePerfTest` | 性能测试用的僵尸指针数组；没有代码往里放僵尸，始终为空 |

<a id="awardscreen"></a>
#### AwardScreen

奖励界面；大小 `9C`（156 字节）；源码 `Lawn/Widget/AwardScreen.h:10`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 | `GameButton*` | `mStartButton` | 主按钮，文字随情况为下一关、继续、查看图鉴、主菜单或播放制作名单 |
| 8C | `GameButton*` | `mMenuButton` | 返回主菜单的按钮；首次冒险刚过 1-1、1-2 时和非冒险模式下隐藏 |
| 90 | `LawnApp*` | `mApp` | 指向 LawnApp 的指针 |
| 94 | `int` | `mFadeInCounter` | 淡入倒计时（帧），初值 180，到 0 时遮罩完全消失 |
| 98 | `AwardType` | `mAwardType` | 0 过关奖励，1 制作名单前的僵尸来信，2 帮助里的僵尸来信；3、4 没有使用 |

<a id="challengedefinition"></a>
#### ChallengeDefinition

一个小游戏、解谜或生存关卡在选择页上的定义；大小 `18`（24 字节）；源码 `Lawn/Widget/ChallengeScreen.h:62`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `GameMode` | `mChallengeMode` | 该关卡的游戏模式编号，等于它在关卡表里的下标加 1 |
| 4 | `int` | `mChallengeIconIndex` | 关卡图标在缩略图里的序号（从 0 起），生存页和其他页各用一张图 |
| 8 | `ChallengePage` | `mPage` | 所属页面：0 生存、1 小游戏、2 隐藏页、3 解谜 |
| C | `int` | `mRow` | 在页面上的行（从 0 起）；行×5+列是页内序号，用来算解锁条件 |
| 10 | `int` | `mCol` | 在页面上的列（0～4） |
| 14 | `const char*` | `mChallengeName` | 关卡名称的文本键名，如 [WAR_AND_PEAS]，显示时换成对应文字 |

<a id="challengescreen"></a>
#### ChallengeScreen

小游戏、解谜和生存模式的选择界面；大小 `1E4`（484 字节）；源码 `Lawn/Widget/ChallengeScreen.h:16`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 |  |  | 继承自 [`Sexy::ButtonListener`](#sexy-buttonlistener)（只有虚表指针） |
| 8C | `NewLawnButton*` | `mBackButton` | 返回按钮，点击后关闭本界面并回到主菜单 |
| 90 | `Sexy::ButtonWidget*[4]` | `mPageButton` | 4 个分页按钮，下标为页面编号；只在开启作弊键时显示，平时隐藏 |
| A0 | `Sexy::ButtonWidget*[72]` | `mChallengeButton` | 72 个关卡入口按钮，下标为模式编号减 1，只显示当前页的 |
| 1C0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp |
| 1C4 | `ToolTipWidget*` | `mToolTip` | 提示框，鼠标停在未解锁的关卡按钮上时显示解锁条件 |
| 1C8 | `ChallengePage` | `mPageIndex` | 当前显示的页面：0 生存、1 小游戏、2 隐藏页、3 解谜 |
| 1CC | `bool` | `mCheatEnableChallenges` | 是否用作弊解锁全部关卡；正式版没有改它的代码，始终为 false |
| 1D0 | `UnlockingState` | `mUnlockState` | 新关卡解锁动画的阶段：0 没有、1 锁抖动、2 锁淡出 |
| 1D4 | `int` | `mUnlockStateCounter` | 解锁动画当前阶段的剩余帧数：抖动 100 帧、淡出 50 帧 |
| 1D8 | `int` | `mUnlockChallengeIndex` | 正在播放解锁动画的关卡下标（模式编号减 1），没有时为 -1 |
| 1DC | `float` | `mLockShakeX` | 锁图标的水平偏移（像素），抖动阶段每帧取 -2～2 的随机值 |
| 1E0 | `float` | `mLockShakeY` | 锁图标的垂直偏移（像素），抖动阶段每帧取 -2～2 的随机值 |

<a id="cheatdialog"></a>
#### CheatDialog

作弊对话（输入关卡号）；大小 `178`（376 字节）；源码 `Lawn/Widget/CheatDialog.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`16B` 继承自 [`LawnDialog`](#lawndialog) |
| 16C |  |  | 继承自 [`Sexy::EditListener`](#sexy-editlistener)（只有虚表指针） |
| 170 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp |
| 174 | `Sexy::EditWidget*` | `mLevelEditWidget` | 跳关输入框，最多 12 个字符，如 3-4、F3-4、C15；正式版打不开此对话框 |

<a id="chosenseed"></a>
#### ChosenSeed

选卡界面里的一张卡片；大小 `3C`（60 字节）；源码 `Lawn/Widget/SeedChooserScreen.h:17`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mX` | 卡片当前的 X 坐标（像素），飞行时每帧更新 |
| 4 | `int` | `mY` | 卡片当前的 Y 坐标（像素），飞行时每帧更新 |
| 8 | `int` | `mTimeStartMotion` | 开始飞行时选卡界面的帧计数（mSeedChooserAge），不在飞行时为 0 |
| C | `int` | `mTimeEndMotion` | 飞行结束的时刻：开始后 25 帧，卡槽内补位为 15 帧；落位后为 0 |
| 10 | `int` | `mStartX` | 飞行起点的 X 坐标 |
| 14 | `int` | `mStartY` | 飞行起点的 Y 坐标 |
| 18 | `int` | `mEndX` | 飞行终点的 X 坐标，落位时抄进 mX |
| 1C | `int` | `mEndY` | 飞行终点的 Y 坐标，落位时抄进 mY |
| 20 | `SeedType` | `mSeedType` | 卡片的植物编号，等于它在数组里的下标，48 为模仿者 |
| 24 | `ChosenSeedState` | `mSeedState` | 0 飞向卡槽、1 在卡槽、2 飞回选卡栏、3 在选卡栏、4 隐藏（未选用的模仿者） |
| 28 | `int` | `mSeedIndexInBank` | 在卡槽里的位置（从 0 起），只在飞向或位于卡槽时有效 |
| 2C | `bool` | `mRefreshing` | 生存模式重新选卡时记下该卡是否还在冷却，开战时带回卡槽 |
| 30 | `int` | `mRefreshCounter` | 重新选卡时保存的已冷却帧数，从 0 往上加，不是剩余时间 |
| 34 | `SeedType` | `mImitaterType` | 模仿者卡所模仿的植物编号，其他卡为 -1 |
| 38 | `bool` | `mCrazyDavePicked` | 是否由疯狂戴夫指定（冒险模式第二轮起选 3 张），为 true 时不能取下 |

<a id="continuedialog"></a>
#### ContinueDialog

继续游戏对话；大小 `174`（372 字节）；源码 `Lawn/Widget/ContinueDialog.h:6`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`16B` 继承自 [`LawnDialog`](#lawndialog) |
| 16C | `Sexy::DialogButton*` | `mContinueButton` | “继续”按钮，点击后接着玩载入的进度 |
| 170 | `Sexy::DialogButton*` | `mNewGameButton` | “重新开始”按钮：冒险模式重来本关，其他模式开始新游戏，都先弹确认框 |

<a id="creditscreen"></a>
#### CreditScreen

制作人员名单（僵尸 MV）界面；大小 `F8`（248 字节）；源码 `Lawn/Widget/CreditScreen.h:64`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 |  |  | 继承自 [`Sexy::ButtonListener`](#sexy-buttonlistener)（只有虚表指针） |
| 8C | `GameButton*` | `mCloseButton` | 没有使用，代码里没有任何读写 |
| 90 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp |
| 94 | `CreditsPhase` | `mCreditsPhase` | 播放阶段：0～2 为三段影片，3 为最后的制作名单 |
| 98 | `int` | `mCreditsPhaseCounter` | 名单阶段已过的帧数，其他阶段为 0；到 50 显示按钮，50～100 黑幕淡出 |
| 9C | `ReanimationID` | `mCreditsReanimID` | 正在播放的片尾动画的 ID，三段影片各用一个动画 |
| A0 | `ParticleSystemID` | `mFogParticleID` | 第二段影片里迷雾粒子的 ID，没有时为 0 |
| A4 | `int` | `mBlinkCountdown` | 向日葵眨眼的倒计时（帧），到 0 时眨一次并重设为 700 |
| A8 | `LawnStoneButton*` | `mMainMenuButton` | 返回主菜单的按钮，名单阶段第 50 帧才显示 |
| AC | `NewLawnButton*` | `mReplayButton` | 重播按钮，重新播放整个片尾，名单阶段第 50 帧才显示 |
| B0 | `Sexy::Widget*` | `mOverlayWidget` | 盖在最上层的部件，只在名单阶段画淡出的黑幕 |
| B4 | `bool` | `mDrawBrain` | 是否画出跟着歌词跳动的大脑图标，每帧重新决定 |
| B8 | `float` | `mBrainPosX` | 大脑图标的 X 坐标（像素），随歌词从一个字移到下一个字 |
| BC | `float` | `mBrainPosY` | 大脑图标的 Y 坐标（像素），跳动时在 485～505 之间 |
| C0 | `int` | `mUpdateCount` | 已更新的帧数，暂停时不增加；第 1 帧预加载资源并开始播放 |
| C4 | `int` | `mDrawCount` | 已绘制的次数；为 0 时画面还不更新，第 2 次绘制时先试画背景和动画 |
| C8 | `Sexy::PerfTimer` | `mTimerSinceStart` | 片尾开始播放后的计时器（毫秒），画面落后时据此多更新几帧 |
| E0 | `bool` | `mDontSync` | true 时每帧固定更新一次、不按计时器追赶；正式版始终为 false |
| E1 | `bool` | `mCreditsPaused` | 片尾是否暂停：按空格、回车或 Esc 弹出暂停框期间为 true |
| E8 | `double` | `mOriginalMusicVolume` | 进入片尾前的音乐音量（0～1），关闭时恢复；低于 0.1 时片尾改用 0.85 |
| F0 | `bool` | `mPreloaded` | 资源是否已预加载；为 false 时只画黑屏 |
| F4 | `int` | `mLastDrawCount` | 每次更新时抄下 mDrawCount，只写不读 |

<a id="creditstiming"></a>
#### CreditsTiming

制作人员名单里一句歌词或一个词的时间；大小 `10`（16 字节）；源码 `Lawn/Widget/CreditScreen.h:45`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `mFrame` | 这一项开始的动画帧号（每秒 7 帧），三段影片连续编号 |
| 4 | `CreditWordType` | `mWordType` | 从这一项起向日葵的口型：0 AA、1 EE、2 AW、3 OH、4 不唱 |
| 8 | `int` | `mWordX` | 这个字在歌词里的 X 坐标（像素），大脑图标跳到它左边 15 像素处 |
| C | `CreditBrainType` | `mBrainType` | 大脑图标的动作：0 飞入、1 快速进入、2 跳到下一字、3 快速离开、4 飞出、5 不显示 |

<a id="gamebutton"></a>
#### GameButton

游戏自己的按钮（不是控件）；大小 `130`（304 字节）；源码 `Lawn/Widget/GameButton.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp |
| 4 | `Sexy::Widget*` | `mParentWidget` | 父控件指针，用来换算鼠标坐标；有对话框时只有焦点在它上面按钮才响应 |
| 8 | `int` | `mX` | 按钮左上角横坐标（像素），相对父控件 |
| C | `int` | `mY` | 按钮左上角纵坐标（像素），相对父控件 |
| 10 | `int` | `mWidth` | 按钮宽度（像素） |
| 14 | `int` | `mHeight` | 按钮高度（像素） |
| 18 | `bool` | `mIsOver` | 鼠标是否在按钮矩形内，每帧更新；禁用时也会为真 |
| 19 | `bool` | `mIsDown` | 鼠标左键或中键是否按着，不管鼠标在不在按钮上 |
| 1A | `bool` | `mDisabled` | 是否禁用：为真时不响应鼠标，有禁用图时改画禁用图 |
| 1C | `Sexy::Color[6]` | `mColors` | 6 个颜色，只用到 [0] 文字颜色和 [1] 悬停或按下时的文字颜色 |
| 7C | `int` | `mId` | 创建时给的编号，只写不读 |
| 80 | `std::string` | `mLabel` | 按钮上显示的文字 |
| 9C | `int` | `mLabelJustify` | 文字对齐：-1 左、0 居中、1 右；没有改过，恒为 0 |
| A0 | `Sexy::Font*` | `mFont` | 文字的字体，是设置时复制的副本，随按钮释放 |
| A4 | `Sexy::Image*` | `mButtonImage` | 平常状态的图像 |
| A8 | `Sexy::Image*` | `mOverImage` | 鼠标悬停时的图像；没有按下图时按下也用它 |
| AC | `Sexy::Image*` | `mDownImage` | 按下时的图像 |
| B0 | `Sexy::Image*` | `mDisabledImage` | 禁用时的图像 |
| B4 | `Sexy::Image*` | `mOverOverlayImage` | 悬停时用加亮（叠加）模式再画一层的图像 |
| B8 | `Sexy::TRect<int>` | `mNormalRect` | 平常状态在图像上的取图矩形，宽为 0 时画整张图；没有设过，恒为 0 |
| C8 | `Sexy::TRect<int>` | `mOverRect` | 悬停状态在图像上的取图矩形，宽为 0 时画整张图；没有设过，恒为 0 |
| D8 | `Sexy::TRect<int>` | `mDownRect` | 按下状态在图像上的取图矩形，宽为 0 时画整张图；没有设过，恒为 0 |
| E8 | `Sexy::TRect<int>` | `mDisabledRect` | 禁用状态在图像上的取图矩形，宽为 0 时画整张图；没有设过，恒为 0 |
| F8 | `bool` | `mInverted` | 为真时把按下与未按下的画法对调；没有设过，恒为假 |
| F9 | `bool` | `mBtnNoDraw` | 为真时整个按钮（图和文字）不画，也不响应鼠标 |
| FA | `bool` | `mFrameNoDraw` | 没有使用：构造时清零，之后没有读取 |
| 100 | `double` | `mOverAlpha` | 悬停图的不透明度（0～1），淡入淡出用；速度没有设过，恒为 0 |
| 108 | `double` | `mOverAlphaSpeed` | 鼠标移开后每帧减少的不透明度（淡出速度）；没有设过，恒为 0 |
| 110 | `double` | `mOverAlphaFadeInSpeed` | 悬停时每帧增加的不透明度（淡入速度）；没有设过，恒为 0 |
| 118 | `bool` | `mDrawStoneButton` | 为真时画成石质按钮（石头底图加文字），忽略其他图像和字体 |
| 11C | `int` | `mTextOffsetX` | 按钮文字的水平偏移（像素） |
| 120 | `int` | `mTextOffsetY` | 按钮文字的垂直偏移（像素） |
| 124 | `int` | `mButtonOffsetX` | 按钮图像的水平偏移（像素），文字和点击范围不动 |
| 128 | `int` | `mButtonOffsetY` | 按钮图像的垂直偏移（像素），文字和点击范围不动 |

<a id="gameoverdialog"></a>
#### GameOverDialog

游戏结束对话；大小 `170`（368 字节）；源码 `Lawn/Widget/LawnDialog.h:84`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`16B` 继承自 [`LawnDialog`](#lawndialog) |
| 16C | `Sexy::DialogButton*` | `mMenuButton` | “主菜单”按钮：关闭关卡，回到主菜单或所属模式的选关页 |

<a id="gameselector"></a>
#### GameSelector

主菜单；大小 `130`（304 字节）；源码 `Lawn/Widget/GameSelector.h:28`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 |  |  | 继承自 [`Sexy::ButtonListener`](#sexy-buttonlistener)（只有虚表指针） |
| 8C | `LawnApp*` | `mApp` | 指向游戏主程序对象 LawnApp |
| 90 | `NewLawnButton*` | `mAdventureButton` | 冒险模式按钮，点击后播放过场再进入关卡 |
| 94 | `NewLawnButton*` | `mMinigameButton` | 小游戏按钮；未解锁时变灰，点击只弹出提示 |
| 98 | `NewLawnButton*` | `mPuzzleButton` | 解谜模式按钮；未解锁时变灰，点击只弹出提示 |
| 9C | `NewLawnButton*` | `mOptionsButton` | 选项按钮，打开游戏设置 |
| A0 | `NewLawnButton*` | `mQuitButton` | 退出按钮，弹出退出确认 |
| A4 | `NewLawnButton*` | `mHelpButton` | 帮助按钮，打开僵尸写的帮助便条 |
| A8 | `NewLawnButton*` | `mStoreButton` | 商店按钮（疯狂戴夫的商店）；尚未开放时隐藏并禁用 |
| AC | `NewLawnButton*` | `mAlmanacButton` | 图鉴按钮；尚未开放时隐藏并禁用 |
| B0 | `NewLawnButton*` | `mZenGardenButton` | 禅境花园按钮；尚未开放时隐藏并禁用 |
| B4 | `NewLawnButton*` | `mSurvivalButton` | 生存模式按钮；未解锁时变灰，点击只弹出提示 |
| B8 | `NewLawnButton*` | `mChangeUserButton` | 切换用户按钮，打开用户列表；本身不画，图样由木牌动画显示 |
| BC | `Sexy::Widget*` | `mOverlayWidget` | 盖在按钮上面的部件，画关卡数字、僵尸手、草叶、花朵和提示框 |
| C0 | `bool` | `mStartingGame` | 为真表示已点冒险模式，正在播放进入关卡前的过场 |
| C4 | `int` | `mStartingGameCounter` | 点冒险模式后经过的帧数，超过 450（4.5 秒）就进入关卡 |
| C8 | `bool` | `mMinigamesLocked` | 小游戏是否未解锁 |
| C9 | `bool` | `mPuzzleLocked` | 解谜模式是否未解锁 |
| CA | `bool` | `mSurvivalLocked` | 生存模式是否未解锁 |
| CB | `bool` | `mShowStartButton` | 为真时冒险按钮用“开始冒险”图样、不画关卡数字；还没打过第 1-1 关时为真 |
| CC | `ParticleSystemID` | `mTrophyParticleID` | 奖杯闪光的粒子系统 ID；没有时为空 |
| D0 | `ReanimationID` | `mSelectorReanimID` | 主菜单背景动画的 ID，包含开场和木牌落下 |
| D4 | `ReanimationID[6]` | `mCloudReanimID` | 6 朵云的动画 ID |
| EC | `int[6]` | `mCloudCounter` | 每朵云下次飘过之前的等待倒计时（帧），飘动时为 0，飘完重设为 2000～4000 |
| 104 | `ReanimationID[3]` | `mFlowerReanimID` | 3 朵花的动画 ID，点击花朵时播放 |
| 110 | `ReanimationID` | `mLeafReanimID` | 草叶摆动动画的 ID |
| 114 | `ReanimationID` | `mHandReanimID` | 点冒险模式后从土里伸出的僵尸手的动画 ID |
| 118 | `int` | `mLeafCounter` | 草叶改变摆动速度的倒计时（帧），到 0 时重设为 200～400 |
| 11C | `SelectorAnimState` | `mSelectorState` | 菜单动画状态：0 开场、1 等待新建用户、2 木牌落下、3 空闲 |
| 120 | `int` | `mLevel` | 当前用户冒险模式进行到的关卡（1～50），用来显示按钮上的数字；没有用户时为 1 |
| 124 | `bool` | `mLoading` | 切换用户、预先加载资源期间为真；只写不读 |
| 128 | `ToolTipWidget*` | `mToolTip` | 提示框，鼠标移到奖杯上时显示 |
| 12C | `bool` | `mHasTrophy` | 是否显示向日葵奖杯：通关过冒险模式且不是锁关试用版时为真 |
| 12D | `bool` | `mUnlockSelectorCheat` | 为真时强制显示图鉴、商店和花园按钮；只在构造时设为假，从不变真 |

<a id="imitaterdialog"></a>
#### ImitaterDialog

模仿者的选卡对话；大小 `174`（372 字节）；源码 `Lawn/Widget/ImitaterDialog.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`16B` 继承自 [`LawnDialog`](#lawndialog) |
| 16C | `ToolTipWidget*` | `mToolTip` | 鼠标移到卡牌上时显示的提示框 |
| 170 | `SeedType` | `mToolTipSeed` | 提示框正在说明的植物；没有显示时为 -1 |

<a id="lawndialog"></a>
#### LawnDialog

游戏对话的基类；大小 `16C`（364 字节）；源码 `Lawn/Widget/LawnDialog.h:48`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`14F` 继承自 [`Sexy::Dialog`](#sexy-dialog) |
| 150 | `LawnApp*` | `mApp` | 指向游戏主程序对象（LawnApp） |
| 154 | `int` | `mButtonDelay` | 按钮解禁的时刻：对话框更新到第几帧时两个按钮才可点；-1 表示不延迟 |
| 158 | `ReanimationWidget*` | `mReanimation` | 对话框内的动画控件，暂停对话框用它播放读报僵尸动画 |
| 15C | `bool` | `mDrawStandardBack` | 是否绘制标准背景、标题和正文；图鉴对话框设为 false |
| 160 | `LawnStoneButton*` | `mLawnYesButton` | 石质的“是／确定”按钮；对话框没有按钮时为空指针 |
| 164 | `LawnStoneButton*` | `mLawnNoButton` | 石质的“否／取消”按钮；只有一个按钮或没有按钮时为空指针 |
| 168 | `bool` | `mTallBottom` | 是否使用加高的底部（多放一排按钮）；继续游戏、用户对话框为 true |
| 169 | `bool` | `mVerticalCenterText` | 正文是否垂直居中，默认 true；输入姓名、选择用户等对话框为 false |

<a id="newlawnbutton"></a>
#### NewLawnButton

游戏对话和菜单用的按钮控件；大小 `170`（368 字节）；源码 `Lawn/Widget/GameButton.h:86`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`137` 继承自 [`Sexy::DialogButton`](#sexy-dialogbutton) |
| 138 | `Sexy::Font*` | `mHiliteFont` | 鼠标悬停或按下时用的字体；为空时用普通字体 |
| 13C | `int` | `mTextDownOffsetX` | 按下时文字额外的 X 偏移（像素） |
| 140 | `int` | `mTextDownOffsetY` | 按下时文字额外的 Y 偏移（像素） |
| 144 | `int` | `mButtonOffsetX` | 按钮图片的 X 绘制偏移（像素），不影响文字和点击范围 |
| 148 | `int` | `mButtonOffsetY` | 按钮图片的 Y 绘制偏移（像素），不影响文字和点击范围 |
| 14C | `bool` | `mUsePolygonShape` | 是否用 mPolygonShape 的四边形判断鼠标是否在按钮上 |
| 150 | `Sexy::SexyVector2[4]` | `mPolygonShape` | 点击范围四边形的四个顶点（相对按钮左上角），主菜单四个模式按钮使用 |

<a id="newoptionsdialog"></a>
#### NewOptionsDialog

选项对话；大小 `180`（384 字节）；源码 `Lawn/Widget/NewOptionsDialog.h:17`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`14F` 继承自 [`Sexy::Dialog`](#sexy-dialog) |
| 150 |  |  | 继承自 [`Sexy::SliderListener`](#sexy-sliderlistener)（只有虚表指针） |
| 154 |  |  | 继承自 [`Sexy::CheckboxListener`](#sexy-checkboxlistener)（只有虚表指针） |
| 158 | `LawnApp*` | `mApp` | 指向游戏主程序对象（LawnApp） |
| 15C | `Sexy::Slider*` | `mMusicVolumeSlider` | 音乐音量滑块 |
| 160 | `Sexy::Slider*` | `mSfxVolumeSlider` | 音效音量滑块 |
| 164 | `Sexy::Checkbox*` | `mFullscreenCheckbox` | 全屏复选框；关闭选项对话框时才切换 |
| 168 | `Sexy::Checkbox*` | `mHardwareAccelerationCheckbox` | 3D 加速复选框；关闭选项对话框时才生效 |
| 16C | `LawnStoneButton*` | `mAlmanacButton` | “查看图鉴”按钮；从主菜单打开、选卡阶段、禅境花园和智慧树里隐藏 |
| 170 | `LawnStoneButton*` | `mBackToMainButton` | “主菜单”按钮；从主菜单打开时变成“制作人员”按钮，未通关冒险模式则隐藏 |
| 174 | `LawnStoneButton*` | `mRestartButton` | “重新开始”按钮；从主菜单打开、禅境花园、智慧树等情况隐藏 |
| 178 | `NewLawnButton*` | `mBackToGameButton` | “返回游戏”按钮；从主菜单打开时显示为“确定” |
| 17C | `bool` | `mFromGameSelector` | true 表示从主菜单打开，false 表示从游戏内打开 |

<a id="newuserdialog"></a>
#### NewUserDialog

新建或改名用户的对话；大小 `178`（376 字节）；源码 `Lawn/Widget/NewUserDialog.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`16B` 继承自 [`LawnDialog`](#lawndialog) |
| 16C |  |  | 继承自 [`Sexy::EditListener`](#sexy-editlistener)（只有虚表指针） |
| 170 | `LawnApp*` | `mApp` | 指向游戏主程序对象（LawnApp），与基类 LawnDialog 的 mApp 相同 |
| 174 | `Sexy::EditWidget*` | `mNameEditWidget` | 用户名输入框，最多 12 个字符，只接受字母、数字和空格 |

<a id="reanimationwidget"></a>
#### ReanimationWidget

播放动画的控件；大小 `9C`（156 字节）；源码 `Lawn/Widget/LawnDialog.h:25`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 | `LawnApp*` | `mApp` | 指向 LawnApp 主程序对象 |
| 8C | `Reanimation*` | `mReanim` | 控件显示的动画（如暂停框里的读报僵尸），没有时为空；控件销毁时一起释放 |
| 90 | `LawnDialog*` | `mLawnDialog` | 所属的对话框，只写不读 |
| 94 | `float` | `mPosX` | 控件在对话框里的 X 坐标（像素），动画在控件内也偏移这么多；对话框改变大小时据此重新定位 |
| 98 | `float` | `mPosY` | 控件在对话框里的 Y 坐标（像素），动画在控件内也偏移这么多；重新定位时再加标题高度 45 |

<a id="seedchooserscreen"></a>
#### SeedChooserScreen

选卡界面；大小 `D40`（3392 字节）；源码 `Lawn/Widget/SeedChooserScreen.h:37`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 | `GameButton*` | `mStartButton` | 开始按钮；选满卡槽才能按，按下后开始关卡 |
| 8C | `GameButton*` | `mRandomButton` | 随机选卡按钮（调试用）：补满空格并直接开始；开启作弊键时才显示 |
| 90 | `GameButton*` | `mViewLawnButton` | 查看草坪按钮；只在生存模式中途重新选卡时显示 |
| 94 | `GameButton*` | `mStoreButton` | 商店按钮：打开商店；商店未开放时隐藏 |
| 98 | `GameButton*` | `mAlmanacButton` | 图鉴按钮：打开图鉴；图鉴未开放时隐藏 |
| 9C | `GameButton*` | `mMenuButton` | 菜单按钮：打开选项菜单 |
| A0 | `GameButton*` | `mImitaterButton` | 模仿者按钮：打开选择被模仿植物的窗口；没买时隐藏，已选模仿者时禁用 |
| A4 | `ChosenSeed[53]` | `mChosenSeeds` | 53 个 ChosenSeed，每个 0x3C 字节，下标是植物种类；只用前 49 个 |
| D10 | `LawnApp*` | `mApp` | 游戏主程序（LawnApp）指针 |
| D14 | `Board*` | `mBoard` | 当前关卡（Board）指针 |
| D18 | `int` | `mNumSeedsToChoose` | 没有使用，值是未初始化的内存；要选几张看 SeedBank 的 mNumPackets |
| D1C | `int` | `mSeedChooserAge` | 选卡界面的计时，每帧加 1，用来算卡牌飞行动画；起始值没有初始化 |
| D20 | `int` | `mSeedsInFlight` | 正在飞行的卡数（飞向卡槽或飞回选卡栏）；大于 0 时按钮不响应 |
| D24 | `int` | `mSeedsInBank` | 已选进卡槽的卡数（含正在飞去的）；等于卡槽格数时才能开始 |
| D28 | `ToolTipWidget*` | `mToolTip` | 鼠标停在卡上时显示的提示框 |
| D2C | `int` | `mToolTipSeed` | 提示框正在说明的植物种类；-1 表示没有显示 |
| D30 | `int` | `mLastMouseX` | 鼠标当前的 X 坐标，每帧从 WidgetManager 复制，用来判断停在哪张卡上；初值 -1 |
| D34 | `int` | `mLastMouseY` | 鼠标当前的 Y 坐标，每帧从 WidgetManager 复制，用来判断停在哪张卡上；初值 -1 |
| D38 | `SeedChooserState` | `mChooseState` | 选卡界面的状态：0 正常选卡，1 正在查看草坪 |
| D3C | `int` | `mViewLawnTime` | 查看草坪的计时（帧）：到 100 移到草坪，停在 250 等点击，到 350 移回后归零 |

<a id="storescreen"></a>
#### StoreScreen

戴夫的商店；大小 `230`（560 字节）；源码 `Lawn/Widget/StoreScreen.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`14F` 继承自 [`Sexy::Dialog`](#sexy-dialog) |
| 150 | `LawnApp*` | `mApp` | 指向 LawnApp（游戏主对象）的指针 |
| 154 | `NewLawnButton*` | `mBackButton` | 离开商店的按钮，文字随打开方式不同（主菜单、下一关、返回游戏） |
| 158 | `NewLawnButton*` | `mPrevButton` | 上一页按钮，只有第一页可看时被禁用 |
| 15C | `NewLawnButton*` | `mNextButton` | 下一页按钮，只有第一页可看时被禁用 |
| 160 | `Sexy::Widget*` | `mOverlayWidget` | 盖在商店最上层、不接收鼠标的控件，用来绘制钱币 |
| 164 | `int` | `mStoreTime` | 进入商店后经过的帧数，弹出对话框时暂停；到 120 才能选购商品 |
| 168 | `std::string` | `mBubbleText` | 没有使用；商店台词由 LawnApp 的疯狂戴夫对话显示 |
| 184 | `int` | `mBubbleCountDown` | 戴夫台词消失的倒计时（帧），到 0 且语音播完后台词消失 |
| 188 | `bool` | `mBubbleClickToContinue` | 台词是否要点击（或按空格、回车）才继续，此时不能买东西 |
| 18C | `int` | `mAmbientSpeechCountDown` | 戴夫下一句闲聊的倒计时（帧），没有台词时才走；归零后重设为 500～1000 |
| 190 | `int` | `mPreviousAmbientSpeechIndex` | 上一句闲聊的台词编号（2015～2018），用来避免重复；初值 -1 |
| 194 | `StorePage` | `mPage` | 商店当前页，从 0 开始：0 卡槽、工具和部分紫卡，1 其余紫卡等，2、3 花园用品 |
| 198 | `StoreItem` | `mMouseOverItem` | 鼠标指着的商品编号（StoreItem），没有时为 -1 |
| 19C | `int` | `mHatchTimer` | 后备箱再次打开前的倒计时（帧），翻页时设为 50，剧情开箱时设为 150；到 0 才显示商品 |
| 1A0 | `bool` | `mHatchOpen` | 后备箱是否打开，平时为 true；剧情进店时为 false，对话后打开 |
| 1A4 | `int` | `mShakeX` | 关后备箱时车子的水平抖动偏移（像素），恒为 0 |
| 1A8 | `int` | `mShakeY` | 关后备箱时车子和按钮的垂直抖动偏移（-1～1 像素） |
| 1AC | `int` | `mStartDialog` | 进店后戴夫要说的剧情台词编号，开始说后变回 -1；-1 表示没有 |
| 1B0 | `bool` | `mEasyBuyingCheat` | 作弊开关，取消商品和翻页的进度限制；发行版恒为 false |
| 1B1 | `bool` | `mWaitForDialog` | 是否正在等玩家关闭弹出的对话框，此时商店暂停更新 |
| 1B8 | `PottedPlant` | `mPottedPlantSpecs` | 商店出售的金盏花盆栽的数据，颜色随机，卖出后重新生成 |
| 210 | `DataArray<Coin>` | `mCoins` | 商店界面里的钱币物件数组，上限 1024；只用来放戴夫给的钻石 |
| 22C | `bool` | `mDrawnOnce` | 是否已经画过一次；画过后才预载资源并让戴夫入场 |
| 22D | `bool` | `mGoToTreeNow` | 买下智慧树后是否选择马上前往；为 true 时关店后进入智慧树 |
| 22E | `bool` | `mPurchasedFullVersion` | 在商店里由试玩版变为完整版时设为 true，同时关闭商店 |
| 22F | `bool` | `mTrialLockedWhenStoreOpened` | 打开商店时是否处于试玩版限制 |

<a id="titlescreen"></a>
#### TitleScreen

载入界面；大小 `C8`（200 字节）；源码 `Lawn/Widget/TitleScreen.h:24`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 |  |  | 继承自 [`Sexy::ButtonListener`](#sexy-buttonlistener)（只有虚表指针） |
| 8C | `Sexy::HyperlinkWidget*` | `mStartButton` | 加载条上的文字按钮，加载完显示“点击开始”，点击后进入主菜单 |
| 90 | `float` | `mCurBarWidth` | 加载条当前宽度（像素），加载没完成时最多到总宽度的 99% |
| 94 | `float` | `mTotalBarWidth` | 加载条总宽度（像素），固定为 314 |
| 98 | `float` | `mBarVel` | 加载条每帧增加的宽度（像素/帧），随加载进度调整 |
| 9C | `float` | `mBarStartProgress` | 加载条开始走时已完成的加载比例，最大 0.9；显示的进度从它算起 |
| A0 | `bool` | `mRegisterClicked` | 是否点过注册按钮；界面上没有这个按钮，只写不读 |
| A1 | `bool` | `mLoadingThreadComplete` | 资源加载是否已完成；完成后点击鼠标或按任意键进入主菜单 |
| A4 | `int` | `mTitleAge` | 标题界面第一次绘制后经过的帧数，用来估算加载时间 |
| A8 | `Sexy::KeyCode` | `mQuickLoadKey` | 开启作弊键时，加载中按下的键；加载完直接进入对应界面，0 为没按 |
| AC | `bool` | `mNeedRegister` | 是否需要注册；只在构造时设为 false，没有使用 |
| AD | `bool` | `mNeedShowRegisterBox` | 是否要弹出注册框；只在构造时设为 false，没有使用 |
| AE | `bool` | `mDrawnYet` | 是否已完成第一次绘制；之后才开始加载资源 |
| AF | `bool` | `mNeedToInit` | 加载条是否还没初始化；初始化前只画背景图，不画加载条 |
| B0 | `float` | `mPrevLoadingPercent` | 上次调整加载条速度时的进度（0～1），进度再增加超过 0.01 才重新调整 |
| B4 | `TitleState` | `mTitleState` | 标题界面的阶段：0 等首次绘制，1 宝开标志，2 合作方标志，3 加载界面 |
| B8 | `int` | `mTitleStateCounter` | 当前阶段剩余的帧数，每帧减 1，标志阶段到 0 时进入下一阶段 |
| BC | `int` | `mTitleStateDuration` | 当前阶段的总帧数：宝开标志 200（有合作方标志时 150），合作方标志 200，加载界面 100 |
| C0 | `bool` | `mDisplayPartnerLogo` | 是否显示合作方标志，取自配置项 DisplayPartnerLogo，默认 false |
| C1 | `bool` | `mLoaderScreenIsLoaded` | 加载界面的图片是否已载入；没载入时加载界面只画黑屏 |
| C4 | `LawnApp*` | `mApp` | 指向 LawnApp（游戏主对象）的指针 |

<a id="userdialog"></a>
#### UserDialog

选择用户的对话；大小 `184`（388 字节）；源码 `Lawn/Widget/UserDialog.h:13`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`16B` 继承自 [`LawnDialog`](#lawndialog) |
| 16C |  |  | 继承自 [`Sexy::ListListener`](#sexy-listlistener)（只有虚表指针） |
| 170 |  |  | 继承自 [`Sexy::EditListener`](#sexy-editlistener)（只有虚表指针） |
| 174 | `Sexy::ListWidget*` | `mUserList` | 玩家名单的列表控件，当前玩家在第一行；不足 8 人时末行是新建玩家 |
| 178 | `Sexy::DialogButton*` | `mRenameButton` | 改名按钮，点击后给选中的玩家改名 |
| 17C | `Sexy::DialogButton*` | `mDeleteButton` | 删除按钮，点击后先确认，再删除选中的玩家 |
| 180 | `int` | `mNumUsers` | 名单里的玩家数；下标等于它的那一行就是新建玩家 |

### TodLib 的类

动画、粒子、拖尾、附件、音效、定义文件。

| 类 | 大小 | 说明 |
|---|---|---|
| [`AttachEffect`](#attacheffect) | 30 | 挂接项：一个附件里挂着的一个特效（粒子、动画、拖尾或另一个附件） |
| [`AttacherInfo`](#attacherinfo) | 40 | 动画从属轨道的名字解析出来的信息 |
| [`Attachment`](#attachment) | 308 | 附件：最多 16 个挂接项 |
| [`AttachmentHolder`](#attachmentholder) | 1C | 全部附件的内存池 |
| [`CompressedDefinitionHeader`](#compresseddefinitionheader) | 8 | 编译后定义文件的文件头 |
| [`DefField`](#deffield) | 10 | 定义文件里一个字段的描述 |
| [`DefinitionArrayDef`](#definitionarraydef) | 8 | 定义文件里的数组（指针和项数） |
| [`DefLoadResPath`](#defloadrespath) | 8 | 按名字前缀找资源的目录 |
| [`DefMap`](#defmap) | C | 定义文件里一种结构的描述 |
| [`DefSymbol`](#defsymbol) | 8 | 定义文件里一个符号名和它的值 |
| [`EffectSystem`](#effectsystem) | 10 | 特效系统：粒子、拖尾、动画和附件的内存池 |
| [`FloatParameterTrack`](#floatparametertrack) | 8 | 浮点参数轨道：随时间变化的一个数 |
| [`FloatParameterTrackNode`](#floatparametertracknode) | 14 | 浮点参数轨道的一个节点 |
| [`FoleyInstance`](#foleyinstance) | 14 | 一种音效的一个播放实例 |
| [`FoleyParams`](#foleyparams) | 34 | 一种音效的参数 |
| [`FoleyTypeData`](#foleytypedata) | A4 | 一种音效的全部播放实例 |
| [`ParticleField`](#particlefield) | 14 | 粒子场：改变粒子运动的一种作用 |
| [`ParticleParams`](#particleparams) | 8 | 一种粒子效果的编号和文件名 |
| [`ParticleRenderParams`](#particlerenderparams) | 2C | 绘制一个粒子要用的参数 |
| [`Reanimation`](#reanimation) | 9C | 一个正在播放的动画 |
| [`ReanimationHolder`](#reanimationholder) | 1C | 全部动画的内存池 |
| [`ReanimationParams`](#reanimationparams) | C | 一种动画的编号、文件名和标志 |
| [`ReanimAtlas`](#reanimatlas) | 508 | 一个动画用到的贴图拼成的图集 |
| [`ReanimAtlasImage`](#reanimatlasimage) | 14 | 图集里的一张小图 |
| [`ReanimatorDefinition`](#reanimatordefinition) | 10 | 一种动画的定义 |
| [`ReanimatorFrameTime`](#reanimatorframetime) | C | 当前时刻落在哪两帧之间 |
| [`ReanimatorTrack`](#reanimatortrack) | C | 动画定义里的一条轨道 |
| [`ReanimatorTrackInstance`](#reanimatortrackinstance) | 60 | 一个动画里一条轨道的状态 |
| [`ReanimatorTransform`](#reanimatortransform) | 2C | 一条轨道在一帧里的变换 |
| [`TodAllocator`](#todallocator) | 14 | 定长内存块的分配器 |
| [`TodEmitterDefinition`](#todemitterdefinition) | 164 | 粒子发射器的定义 |
| [`TodFoley`](#todfoley) | 4678 | 音效系统 |
| [`TodHesitationBracket`](#todhesitationbracket) | 104 | 调试用：记录一段代码花了多久 |
| [`TodParticle`](#todparticle) | 9C | 一个粒子 |
| [`TodParticleDefinition`](#todparticledefinition) | 8 | 一种粒子效果的定义 |
| [`TodParticleEmitter`](#todparticleemitter) | AC | 一个粒子发射器 |
| [`TodParticleHolder`](#todparticleholder) | 7C | 全部粒子系统的内存池 |
| [`TodParticleSystem`](#todparticlesystem) | 28 | 一个正在播放的粒子效果 |
| [`TodSmoothArray`](#todsmootharray) | 10 | 平滑随机数组的一项（选行用） |
| [`TodStringListFormat`](#todstringlistformat) | 20 | 文字格式标记，例如 {SHORTCUT} |
| [`TodTriangleGroup`](#todtrianglegroup) | 3C0C | 攒成一批绘制的三角形 |
| [`TodTriVertex`](#todtrivertex) | 14 | 三角形的一个顶点 |
| [`TodWeightedArray`](#todweightedarray) | 8 | 带权重的随机表的一项 |
| [`TodWeightedGridArray`](#todweightedgridarray) | C | 带权重的随机格子表的一项 |
| [`Trail`](#trail) | E8 | 一条拖尾 |
| [`TrailDefinition`](#traildefinition) | 38 | 一种拖尾的定义 |
| [`TrailHolder`](#trailholder) | 1C | 全部拖尾的内存池 |
| [`TrailParams`](#trailparams) | 8 | 一种拖尾的编号和文件名 |
| [`TrailPoint`](#trailpoint) | 8 | 拖尾上的一个点 |

<a id="attacheffect"></a>
#### AttachEffect

挂接项：一个附件里挂着的一个特效（粒子、动画、拖尾或另一个附件）；大小 `30`（48 字节）；源码 `Sexy.TodLib/Attachment.h:20`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned int` | `mEffectID` | 附着对象在所属对象数组中的 ID，0 表示已解除 |
| 4 | `EffectType` | `mEffectType` | 附着对象的种类：0 粒子，1 拖尾，2 动画，3 另一个附件 |
| 8 | `Sexy::SexyTransform2D` | `mOffset` | 附着对象相对父对象的变换矩阵，m02、m12 为横、纵偏移 |
| 2C | `bool` | `mDontDrawIfParentHidden` | true 时父对象隐藏则它也不绘制，建立时默认为 false |
| 2D | `bool` | `mDontPropogateColor` | true 时不接收父对象传来的颜色；只有僵王冒烟粒子设为 true |

<a id="attacherinfo"></a>
#### AttacherInfo

动画从属轨道的名字解析出来的信息；大小 `40`（64 字节）；源码 `Sexy.TodLib/Attachment.h:30`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `std::string` | `mReanimName` | 附属动画的文件名（不含路径和扩展名），为空时没有附属动画 |
| 1C | `std::string` | `mTrackName` | 附属动画要播放的动作轨道名，为空时不切换动作 |
| 38 | `float` | `mAnimRate` | 附属动画的播放速率，默认 12，可由轨道标签里的数字指定 |
| 3C | `ReanimLoopType` | `mLoopType` | 附属动画的循环方式，默认循环；标签 hold 停在末帧，once 只播一次 |

<a id="attachment"></a>
#### Attachment

附件：最多 16 个挂接项；大小 `308`（776 字节）；在 `DataArray` 里每项占 `30C`，`+308` 是 4 字节的编号；源码 `Sexy.TodLib/Attachment.h:42`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `AttachEffect[16]` | `mEffectArray` | 附着的效果，最多 16 个，前 mNumEffects 个有效 |
| 300 | `int` | `mNumEffects` | 当前附着的效果数量 |
| 304 | `bool` | `mDead` | true 表示附件已失效（效果全部消失或已解除），等待回收 |

<a id="attachmentholder"></a>
#### AttachmentHolder

全部附件的内存池；大小 `1C`（28 字节）；源码 `Sexy.TodLib/Attachment.h:86`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Attachment>` | `mAttachments` | 全部附件对象的数组，容量 1024 |

<a id="compresseddefinitionheader"></a>
#### CompressedDefinitionHeader

编译后定义文件的文件头；大小 `8`（8 字节）；源码 `Sexy.TodLib/Definition.h:125`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned int` | `mCookie` | 校验用的固定值 0xDEADFED4，不符时不读取该文件 |
| 4 | `unsigned long` | `mUncompressedSize` | 解压后的数据长度（字节） |

<a id="deffield"></a>
#### DefField

定义文件里一个字段的描述；大小 `10`（16 字节）；源码 `Sexy.TodLib/Definition.h:50`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `const char*` | `mFieldName` | 字段名，与 XML 元素名比对（不分大小写）；空字符串表示字段表结束 |
| 4 | `int` | `mFieldOffset` | 该字段在定义结构里的偏移（字节） |
| 8 | `DefFieldType` | `mFieldType` | 字段类型：1 整数、2 浮点、3 字符串、4 枚举、5 向量、6 数组、7 浮点轨迹、8 标志、9 图片、10 字体 |
| C | `void*` | `mExtraData` | 枚举和标志指向名称对照表，数组指向元素的 DefMap，其他类型为空指针 |

<a id="definitionarraydef"></a>
#### DefinitionArrayDef

定义文件里的数组（指针和项数）；大小 `8`（8 字节）；源码 `Sexy.TodLib/Definition.h:110`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `void*` | `mArrayData` | 数组内容的首地址，每项大小由元素类型的 DefMap 决定 |
| 4 | `int` | `mArrayCount` | 数组的元素个数 |

<a id="defloadrespath"></a>
#### DefLoadResPath

按名字前缀找资源的目录；大小 `8`（8 字节）；源码 `Sexy.TodLib/Definition.h:137`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `const char*` | `mPrefix` | 图片名的前缀（如 IMAGE_REANIM_），找图片文件时从名称开头去掉这么长 |
| 4 | `const char*` | `mDirectory` | 图片所在的文件夹（particles、reanim、images），空字符串为根目录 |

<a id="defmap"></a>
#### DefMap

定义文件里一种结构的描述；大小 `C`（12 字节）；源码 `Sexy.TodLib/Definition.h:69`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DefField*` | `mMapFields` | 字段表（DefField 数组），以名称为空字符串的一项结尾 |
| 4 | `int` | `mDefSize` | 该定义结构每个对象的字节数 |
| 8 | `function*` | `mConstructorFunc` | 给定义对象填默认值的函数；为空指针时改为全部清零 |

<a id="defsymbol"></a>
#### DefSymbol

定义文件里一个符号名和它的值；大小 `8`（8 字节）；源码 `Sexy.TodLib/Definition.h:35`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mSymbolValue` | 该名称对应的数值；用于标志时是第几位（从 0 起） |
| 4 | `const char*` | `mSymbolName` | 枚举项或标志的名称，比对时不分大小写；空指针表示表结束 |

<a id="effectsystem"></a>
#### EffectSystem

特效系统：粒子、拖尾、动画和附件的内存池；大小 `10`（16 字节）；源码 `Sexy.TodLib/EffectSystem.h:135`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodParticleHolder*` | `mParticleHolder` | 粒子管理器，存放所有粒子系统、发射器和粒子（各最多 1024 个） |
| 4 | `TrailHolder*` | `mTrailHolder` | 拖尾管理器，最多 1024 个，每项 0xEC 字节；正式版没有生成拖尾的代码 |
| 8 | `ReanimationHolder*` | `mReanimationHolder` | 动画管理器，存放所有动画（最多 1024 个） |
| C | `AttachmentHolder*` | `mAttachmentHolder` | 附件管理器，存放所有附件（把动画、粒子绑到物件上的记录，最多 1024 个） |

<a id="floatparametertrack"></a>
#### FloatParameterTrack

浮点参数轨道：随时间变化的一个数；大小 `8`（8 字节）；源码 `Sexy.TodLib/TodParticle.h:86`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `FloatParameterTrackNode*` | `mNodes` | 节点数组的指针，按时间先后排列；没有节点时为空 |
| 4 | `int` | `mCountNodes` | 节点个数；为 0 表示没有设定，取值时恒为 0 |

<a id="floatparametertracknode"></a>
#### FloatParameterTrackNode

浮点参数轨道的一个节点；大小 `14`（20 字节）；源码 `Sexy.TodLib/TodParticle.h:71`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `mTime` | 节点所在的时刻，占总时长的比例（0～1） |
| 4 | `float` | `mLowValue` | 该节点取值范围的下限 |
| 8 | `float` | `mHighValue` | 该节点取值范围的上限；与下限相同时是固定值 |
| C | `TodCurves` | `mCurveType` | 过渡到下一节点所用的曲线；首节点为 0（常数）时整条轨道算作未设置 |
| 10 | `TodCurves` | `mDistribution` | 把随机数（0～1）换算成上下限之间数值的分布曲线 |

<a id="foleyinstance"></a>
#### FoleyInstance

一种音效的一个播放实例；大小 `14`（20 字节）；源码 `Sexy.TodLib/TodFoley.h:168`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::SoundInstance*` | `mInstance` | 正在播放的声音实例；此槽位空闲时为空 |
| 4 | `int` | `mRefCount` | 引用计数：0 为空闲；单实例音效重播时加 1、停止时减 1，到 0 释放 |
| 8 | `bool` | `mPaused` | 为真表示因游戏暂停而停播，恢复时从原处续播 |
| C | `int` | `mStartTime` | 最近一次播放时的程序更新计数（帧）；10 帧内不再播同种非循环音效 |
| 10 | `int` | `mPauseOffset` | 暂停时的播放位置（声音缓冲区内的字节偏移），恢复时用 |

<a id="foleyparams"></a>
#### FoleyParams

一种音效的参数；大小 `34`（52 字节）；源码 `Sexy.TodLib/TodFoley.h:135`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `FoleyType` | `mFoleyType` | 音效类型，与它在参数表里的下标相同 |
| 4 | `float` | `mPitchRange` | 随机变调的范围，单位为半音，每次取 0 到此值；0 为不变调 |
| 8 | `int*[10]` | `mSfxID` | 最多 10 个变体，各指向一个声音编号；播放时随机选，遇空指针结束 |
| 30 | `unsigned int` | `mFoleyFlags` | 标志位：第 0 位循环、1 单实例、2 暂停时停播、3 用音乐音量、4 不连播同一变体 |

<a id="foleytypedata"></a>
#### FoleyTypeData

一种音效的全部播放实例；大小 `A4`（164 字节）；源码 `Sexy.TodLib/TodFoley.h:181`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `FoleyInstance[8]` | `mFoleyInstances` | 该种音效的 8 个播放槽，同时最多播放 8 个 |
| A0 | `int` | `mLastVariationPlayed` | 上次播放的变体序号，初始为 -1；禁止连播的音效会避开它 |

<a id="particlefield"></a>
#### ParticleField

粒子场：改变粒子运动的一种作用；大小 `14`（20 字节）；源码 `Sexy.TodLib/TodParticle.h:98`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ParticleFieldType` | `mFieldType` | 粒子场类型：1 摩擦，2 加速，3 吸引，4 限速，5 匀速，6 定位，7 系统定位，8 地面，9 震动，10 圆周，11 远离 |
| 4 | `FloatParameterTrack` | `mX` | 场的第一个参数随寿命变化的轨道，多为 X 方向的量；圆周、远离场中是固定速度 |
| C | `FloatParameterTrack` | `mY` | 场的第二个参数随寿命变化的轨道，多为 Y 方向的量；圆周、远离场中是随半径增大的速度 |

<a id="particleparams"></a>
#### ParticleParams

一种粒子效果的编号和文件名；大小 `8`（8 字节）；源码 `Sexy.TodLib/TodParticle.h:194`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ParticleEffect` | `mParticleEffect` | 粒子效果的编号，等于它在表里的下标 |
| 4 | `const char*` | `mParticleFileName` | 粒子定义文件的路径，如 particles\Powie.xml |

<a id="particlerenderparams"></a>
#### ParticleRenderParams

绘制一个粒子要用的参数；大小 `2C`（44 字节）；源码 `Sexy.TodLib/TodParticle.h:254`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `bool` | `mRedIsSet` | 红色是否有设定，两个粒子交叉渐变时用；覆盖色默认 255 不等于 1，所以几乎总为 true |
| 1 | `bool` | `mGreenIsSet` | 绿色是否有设定，两个粒子交叉渐变时用；与红色同理，几乎总为 true |
| 2 | `bool` | `mBlueIsSet` | 蓝色是否有设定，两个粒子交叉渐变时用；与红色同理，几乎总为 true |
| 3 | `bool` | `mAlphaIsSet` | 不透明度是否有设定，两个粒子交叉渐变时用；与红色同理，几乎总为 true |
| 4 | `bool` | `mParticleScaleIsSet` | 缩放是否有设定：缩放轨道有定义，或发射器的缩放覆盖不为 1 |
| 5 | `bool` | `mParticleStretchIsSet` | 拉伸是否有设定：拉伸轨道有定义 |
| 6 | `bool` | `mSpinPositionIsSet` | 旋转是否有设定：旋转轨道有定义，或发射时随机旋转、对齐发射方向 |
| 7 | `bool` | `mPositionIsSet` | 位置是否有设定：有粒子场，或发射器的半径、偏移、范围轨道有定义 |
| 8 | `float` | `mRed` | 红色分量（0～255）= 粒子颜色 × 系统颜色 × 覆盖色 × 亮度，绘制时取整并限幅 |
| C | `float` | `mGreen` | 绿色分量（0～255）= 粒子颜色 × 系统颜色 × 覆盖色 × 亮度，绘制时取整并限幅 |
| 10 | `float` | `mBlue` | 蓝色分量（0～255）= 粒子颜色 × 系统颜色 × 覆盖色 × 亮度，绘制时取整并限幅 |
| 14 | `float` | `mAlpha` | 不透明度（0～255）= 粒子 × 系统 × 覆盖色，不乘亮度；为 0 时不绘制 |
| 18 | `float` | `mParticleScale` | 缩放倍率 = 粒子的缩放轨道 × 发射器的缩放覆盖 |
| 1C | `float` | `mParticleStretch` | 纵向拉伸倍率，绘制时 Y 方向的缩放为它乘以缩放倍率 |
| 20 | `float` | `mSpinPosition` | 旋转角度（弧度） |
| 24 | `float` | `mPosX` | 粒子的 X 坐标（像素），绘制前再加上画布的平移量 |
| 28 | `float` | `mPosY` | 粒子的 Y 坐标（像素），绘制前再加上画布的平移量 |

<a id="reanimation"></a>
#### Reanimation

一个正在播放的动画；大小 `9C`（156 字节）；在 `DataArray` 里每项占 `A0`，`+9C` 是 4 字节的编号；源码 `Sexy.TodLib/Reanimator.h:178`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ReanimationType` | `mReanimationType` | 动画种类（ReanimationType），对应一个 reanim 文件 |
| 4 | `float` | `mAnimTime` | 当前动作的播放进度，0~1（0 为开头，1 为结尾） |
| 8 | `float` | `mAnimRate` | 播放速度，单位为动画帧/秒；负值倒放，0 停住 |
| C | `ReanimatorDefinition*` | `mDefinition` | 动画定义的指针，包含各轨道和关键帧数据 |
| 10 | `ReanimLoopType` | `mLoopType` | 循环方式：0、1 循环，2、4 放一次后消失，3、5 放一次后停住；1、4、5 的末帧也占满一帧时间 |
| 14 | `bool` | `mDead` | 为 true 时动画已结束，不再更新和绘制，等待回收 |
| 18 | `int` | `mFrameStart` | 当前动作在整个动画里的起始帧号（从 0 起） |
| 1C | `int` | `mFrameCount` | 当前动作的帧数，为 0 时不更新 |
| 20 | `int` | `mFrameBasePose` | 附件定位用的基准帧号：-1 用 mFrameStart，-2 没有基准帧 |
| 24 | `Sexy::SexyTransform2D` | `mOverlayMatrix` | 整个动画的变换矩阵：m02、m12 为 X、Y 坐标，m00、m11 为横、纵缩放 |
| 48 | `Sexy::Color` | `mColorOverride` | 整个动画的着色，与各部件颜色相乘；默认白色，即不变 |
| 58 | `ReanimatorTrackInstance*` | `mTrackInstances` | 各轨道的运行状态数组（混合、抖动、附件、换图、颜色），项数为定义的 mTrackCount |
| 5C | `int` | `mLoopCount` | 已播完的次数：循环动画每轮加 1，放一次的播完后为 1，换动作时清零 |
| 60 | `ReanimationHolder*` | `mReanimationHolder` | 所属的动画容器（ReanimationHolder），只写不读 |
| 64 | `bool` | `mIsAttachment` | 为 true 时由拥有者（植物、僵尸或上级动画等）更新和绘制，特效系统不处理 |
| 68 | `int` | `mRenderOrder` | 图层，数值越大越后绘制，盖在上面 |
| 6C | `Sexy::Color` | `mExtraAdditiveColor` | 高亮叠加的颜色，启用高亮时以加色方式再画一次 |
| 7C | `bool` | `mEnableExtraAdditiveDraw` | 是否高亮：为 true 时用 mExtraAdditiveColor 以加色方式再画一次 |
| 80 | `Sexy::Color` | `mExtraOverlayColor` | 覆盖层颜色：把各部件的纯白剪影染成此色再盖画一层，用于宝石迷阵等的植物闪白 |
| 90 | `bool` | `mEnableExtraOverlayDraw` | 是否用 mExtraOverlayColor 在上面再盖画一层 |
| 94 | `float` | `mLastFrameTime` | 上一帧的 mAnimTime（0~1），-1 为刚开始；用来判断动作是否经过某时间点 |
| 98 | `FilterEffect` | `mFilterEffect` | 滤镜：-1 无、0 褪色（模仿者）、1 轻度褪色（部分模仿者）、2 纯白（“我是僵尸”里植物的厚边） |

<a id="reanimationholder"></a>
#### ReanimationHolder

全部动画的内存池；大小 `1C`（28 字节）；源码 `Sexy.TodLib/Reanimator.h:110`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Reanimation>` | `mReanimations` | 全部动画对象的数组，最多 1024 个 |

<a id="reanimationparams"></a>
#### ReanimationParams

一种动画的编号、文件名和标志；大小 `C`（12 字节）；源码 `Sexy.TodLib/Reanimator.h:78`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ReanimationType` | `mReanimationType` | 动画种类，与它在表中的下标相同 |
| 4 | `const char*` | `mReanimFileName` | 动画定义文件的路径，例如 reanim 文件夹里的 LoadBar_sprout.reanim |
| 8 | `int` | `mReanimParamFlags` | 位标志：1 不建图集，2 软件渲染时允许快速绘制 |

<a id="reanimatlas"></a>
#### ReanimAtlas

一个动画用到的贴图拼成的图集；大小 `508`（1288 字节）；源码 `Sexy.TodLib/ReanimAtlas.h:31`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ReanimAtlasImage[64]` | `mImageArray` | 图集里各张小图的位置和原贴图，最多 64 张，前 mImageCount 项有效 |
| 500 | `int` | `mImageCount` | 图集里小图的张数 |
| 504 | `Sexy::MemoryImage*` | `mMemoryImage` | 拼好的图集大图，绘制动画时从它取小图 |

<a id="reanimatlasimage"></a>
#### ReanimAtlasImage

图集里的一张小图；大小 `14`（20 字节）；源码 `Sexy.TodLib/ReanimAtlas.h:16`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mX` | 小图在图集中的左边 X 坐标（像素） |
| 4 | `int` | `mY` | 小图在图集中的上边 Y 坐标（像素） |
| 8 | `int` | `mWidth` | 小图的宽度（像素），不超过 254 |
| C | `int` | `mHeight` | 小图的高度（像素），不超过 254 |
| 10 | `Sexy::Image*` | `mOriginalImage` | 这张小图原来的贴图 |

<a id="reanimatordefinition"></a>
#### ReanimatorDefinition

一种动画的定义；大小 `10`（16 字节）；源码 `Sexy.TodLib/Reanimator.h:57`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ReanimatorTrack*` | `mTracks` | 轨道数组，每条轨道是一个部件或动作的逐帧数据；未载入时为空 |
| 4 | `int` | `mTrackCount` | 轨道数量 |
| 8 | `float` | `mFPS` | 默认播放速度（动画帧/秒），未指定时为 12，新建动画时作为 mAnimRate |
| C | `ReanimAtlas*` | `mReanimAtlas` | 动画的图集，把宽高不超过 254 像素的贴图拼成一张；不用图集的为空 |

<a id="reanimatorframetime"></a>
#### ReanimatorFrameTime

当前时刻落在哪两帧之间；大小 `C`（12 字节）；源码 `Sexy.TodLib/Reanimator.h:129`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `mFraction` | 前后两个关键帧之间的插值比例，0~1 |
| 4 | `int` | `mAnimFrameBeforeInt` | 当前时间之前的关键帧号 |
| 8 | `int` | `mAnimFrameAfterInt` | 当前时间之后的关键帧号，到末帧时与前一个相同 |

<a id="reanimatortrack"></a>
#### ReanimatorTrack

动画定义里的一条轨道；大小 `C`（12 字节）；源码 `Sexy.TodLib/Reanimator.h:41`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `char*` | `mName` | 轨道名称，例如 anim_idle、Marigold_petals |
| 4 | `ReanimatorTransform*` | `mTransforms` | 该轨道每一帧的变换数组（位置、倾斜、缩放、贴图等） |
| 8 | `int` | `mTransformCount` | 该轨道的帧数，同一动画的各轨道相同 |

<a id="reanimatortrackinstance"></a>
#### ReanimatorTrackInstance

一个动画里一条轨道的状态；大小 `60`（96 字节）；源码 `Sexy.TodLib/Reanimator.h:156`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mBlendCounter` | 动作过渡的剩余帧数，每帧减 1，到 0 结束过渡 |
| 4 | `int` | `mBlendTime` | 动作过渡的总帧数 |
| 8 | `ReanimatorTransform` | `mBlendTransform` | 过渡开始时的姿势，过渡期间由它渐变到新动作 |
| 34 | `float` | `mShakeOverride` | 抖动幅度（像素），0 为不抖动 |
| 38 | `float` | `mShakeX` | 当前帧的水平抖动偏移（像素），在 ±mShakeOverride 内随机 |
| 3C | `float` | `mShakeY` | 当前帧的垂直抖动偏移（像素），在 ±mShakeOverride 内随机 |
| 40 | `AttachmentID` | `mAttachmentID` | 附在该轨道上的附件（粒子、动画等）的编号，0 为没有 |
| 44 | `Sexy::Image*` | `mImageOverride` | 替换该轨道贴图的图像，为空时用动画自带的贴图 |
| 48 | `int` | `mRenderGroup` | 渲染组：-1 隐藏、0 普通，其他值由植物、僵尸等分次绘制 |
| 4C | `Sexy::Color` | `mTrackColor` | 该轨道的着色，与整体颜色相乘；默认白色，即不变 |
| 5C | `bool` | `mIgnoreClipRect` | 为 true 时不受裁剪区域限制，可画到整个 800×600 画面 |
| 5D | `bool` | `mTruncateDisappearingFrames` | 为 true（默认）时，下一帧为空白的部件立即隐藏；为 false 时留到空白帧才消失 |
| 5E | `bool` | `mIgnoreColorOverride` | 为 true 时不受动画整体着色 mColorOverride 影响 |
| 5F | `bool` | `mIgnoreExtraAdditiveColor` | 为 true 时不画高亮（只在使用图集的部件上有效） |

<a id="reanimatortransform"></a>
#### ReanimatorTransform

一条轨道在一帧里的变换；大小 `2C`（44 字节）；源码 `Sexy.TodLib/Reanimator.h:137`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `mTransX` | 水平位置，单位为像素，向右为正；两个关键帧之间按时间插值 |
| 4 | `float` | `mTransY` | 垂直位置，单位为像素，向下为正；两个关键帧之间按时间插值 |
| 8 | `float` | `mSkewX` | 图像横轴转过的角度，单位为度，顺时针为正；与 mSkewY 相等时就是整体旋转 |
| C | `float` | `mSkewY` | 图像纵轴转过的角度，单位为度，顺时针为正；与 mSkewX 相等时就是整体旋转 |
| 10 | `float` | `mScaleX` | 水平缩放倍数，1.0 为原大小 |
| 14 | `float` | `mScaleY` | 垂直缩放倍数，1.0 为原大小 |
| 18 | `float` | `mFrame` | 用图像条里的第几格（从 0 起）；-1 为空白帧，不绘制 |
| 1C | `float` | `mAlpha` | 不透明度：0.0 完全透明，1.0 完全不透明 |
| 20 | `Sexy::Image*` | `mImage` | 该帧的图像；小图并入图集后改存它在图集里的编号（从 1 起），不再是指针 |
| 24 | `Sexy::Font*` | `mFont` | 画文字用的字体；没有图像且 mText 不为空时才用 |
| 28 | `char*` | `mText` | 该帧显示的文字；attacher__ 轨道用它指定要挂上的动画 |

<a id="todallocator"></a>
#### TodAllocator

定长内存块的分配器；大小 `14`（20 字节）；源码 `Sexy.TodLib/TodList.h:8`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `void*` | `mFreeList` | 空闲项链表的开头，每个空闲项的前 4 字节指向下一个空闲项 |
| 4 | `void*` | `mBlockList` | 已申请的内存块链表的开头，每块前 4 字节指向下一块 |
| 8 | `int` | `mGrowCount` | 每次申请新内存块时增加的项数 |
| C | `int` | `mTotalItems` | 正在使用的项数，分配时加 1、释放时减 1；只写不读 |
| 10 | `int` | `mItemSize` | 每一项的字节数；全局分配器按它查找 |

<a id="todemitterdefinition"></a>
#### TodEmitterDefinition

粒子发射器的定义；大小 `164`（356 字节）；源码 `Sexy.TodLib/TodParticle.h:112`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Image*` | `mImage` | 粒子贴图；为 NULL 时借用淡变来源粒子的贴图，没有来源就不画 |
| 4 | `int` | `mImageCol` | 粒子在贴图里的起始列，从 0 开始，再加当前帧得到实际列 |
| 8 | `int` | `mImageRow` | 粒子使用贴图的第几行，从 0 开始 |
| C | `int` | `mImageFrames` | 动画帧数，默认 1；不播动画时从中随机选一帧 |
| 10 | `int` | `mAnimated` | 非 0 时按粒子寿命从头到尾播放一遍动画 |
| 14 | `int` | `mParticleFlags` | 标志位，第 n 位对应 ParticleFlags 的第 n 项（随机旋转、循环、叠加等） |
| 18 | `EmitterType` | `mEmitterType` | 发射形状：0 圆形，1 矩形（默认），2 沿矩形边，3 沿圆周，4 圆周均分 |
| 1C | `char*` | `mName` | 发射器名字，按名字覆盖颜色、贴图或查找淡变目标时使用 |
| 20 | `char*` | `mOnDuration` | 粒子寿命结束时淡变到的发射器名字，为空则直接消失 |
| 24 | `FloatParameterTrack` | `mSystemDuration` | 发射器持续时间（帧），没有设定时取粒子寿命的最大值 |
| 2C | `FloatParameterTrack` | `mCrossFadeDuration` | 淡变到本发射器所用的时间（帧）；设了它的发射器不会随系统启动 |
| 34 | `FloatParameterTrack` | `mSpawnRate` | 每秒发射的粒子数 |
| 3C | `FloatParameterTrack` | `mSpawnMinActive` | 存活粒子的最少个数，不足时立即补足；默认 -1 为不限 |
| 44 | `FloatParameterTrack` | `mSpawnMaxActive` | 存活粒子的最多个数，默认 -1 为不限 |
| 4C | `FloatParameterTrack` | `mSpawnMaxLaunched` | 发射粒子总数的上限，没有设定时不限 |
| 54 | `FloatParameterTrack` | `mEmitterRadius` | 圆形发射器的半径（像素），即生成点到中心的距离 |
| 5C | `FloatParameterTrack` | `mEmitterOffsetX` | 生成点的水平偏移（像素） |
| 64 | `FloatParameterTrack` | `mEmitterOffsetY` | 生成点的垂直偏移（像素） |
| 6C | `FloatParameterTrack` | `mEmitterBoxX` | 矩形发射器的水平范围（像素），相对中心 |
| 74 | `FloatParameterTrack` | `mEmitterBoxY` | 矩形发射器的垂直范围（像素），相对中心 |
| 7C | `FloatParameterTrack` | `mEmitterSkewX` | 水平倾斜系数，生成点的 x 另加 y 乘以它 |
| 84 | `FloatParameterTrack` | `mEmitterSkewY` | 垂直倾斜系数，生成点的 y 另加 x 乘以它 |
| 8C | `FloatParameterTrack` | `mEmitterPath` | 沿圆周或矩形边发射时的位置，0～1 为一圈 |
| 94 | `FloatParameterTrack` | `mParticleDuration` | 粒子寿命（帧），默认 100 |
| 9C | `FloatParameterTrack` | `mLaunchSpeed` | 粒子发射速度（像素/秒） |
| A4 | `FloatParameterTrack` | `mLaunchAngle` | 粒子发射角度（度），0 为正下方；恒为 0 时随机（类型 3、4 除外） |
| AC | `FloatParameterTrack` | `mSystemRed` | 发射器整体的红色倍率，随发射器时间变化，默认 1 |
| B4 | `FloatParameterTrack` | `mSystemGreen` | 发射器整体的绿色倍率，随发射器时间变化，默认 1 |
| BC | `FloatParameterTrack` | `mSystemBlue` | 发射器整体的蓝色倍率，随发射器时间变化，默认 1 |
| C4 | `FloatParameterTrack` | `mSystemAlpha` | 发射器整体的不透明度倍率，随发射器时间变化，默认 1 |
| CC | `FloatParameterTrack` | `mSystemBrightness` | 发射器整体的亮度倍率，乘到红绿蓝上，默认 1 |
| D4 | `ParticleField*` | `mParticleFields` | 作用于粒子的场数组（加速度、摩擦、吸引等），最多 4 个 |
| D8 | `int` | `mParticleFieldCount` | 作用于粒子的场的个数，最多 4 |
| DC | `ParticleField*` | `mSystemFields` | 作用于发射器的场数组，只有系统定位场有效，用来移动发射器 |
| E0 | `int` | `mSystemFieldCount` | 作用于发射器的场的个数，最多 4 |
| E4 | `FloatParameterTrack` | `mParticleRed` | 粒子的红色倍率，随粒子寿命变化，默认 1 |
| EC | `FloatParameterTrack` | `mParticleGreen` | 粒子的绿色倍率，随粒子寿命变化，默认 1 |
| F4 | `FloatParameterTrack` | `mParticleBlue` | 粒子的蓝色倍率，随粒子寿命变化，默认 1 |
| FC | `FloatParameterTrack` | `mParticleAlpha` | 粒子的不透明度倍率，随粒子寿命变化，默认 1 |
| 104 | `FloatParameterTrack` | `mParticleBrightness` | 粒子的亮度倍率，乘到红绿蓝上，默认 1 |
| 10C | `FloatParameterTrack` | `mParticleSpinAngle` | 粒子的旋转角度（度），随粒子寿命变化 |
| 114 | `FloatParameterTrack` | `mParticleSpinSpeed` | 粒子的旋转速度（度/秒） |
| 11C | `FloatParameterTrack` | `mParticleScale` | 粒子的缩放倍率，默认 1 |
| 124 | `FloatParameterTrack` | `mParticleStretch` | 粒子的纵向拉伸倍率，默认 1，与缩放倍率相乘 |
| 12C | `FloatParameterTrack` | `mCollisionReflect` | 粒子落地时的反弹系数，落地后两个方向的速度都乘以它，默认 0 |
| 134 | `FloatParameterTrack` | `mCollisionSpin` | 粒子落地时的旋转系数，落地速度乘以它的千分之一得旋转速度，默认 0 |
| 13C | `FloatParameterTrack` | `mClipTop` | 粒子图像上边裁掉的比例（0～1） |
| 144 | `FloatParameterTrack` | `mClipBottom` | 粒子图像下边裁掉的比例（0～1） |
| 14C | `FloatParameterTrack` | `mClipLeft` | 粒子图像左边裁掉的比例（0～1） |
| 154 | `FloatParameterTrack` | `mClipRight` | 粒子图像右边裁掉的比例（0～1） |
| 15C | `FloatParameterTrack` | `mAnimationRate` | 动画速率（每秒循环次数）；设定后循环播放，优先于 mAnimated |

<a id="todfoley"></a>
#### TodFoley

音效系统；大小 `4678`（18040 字节）；源码 `Sexy.TodLib/TodFoley.h:191`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `FoleyTypeData[110]` | `mFoleyTypeData` | 各类音效的播放状态，下标为 FoleyType，只用前 104 项，每类最多同时 8 个 |

<a id="todhesitationbracket"></a>
#### TodHesitationBracket

调试用：记录一段代码花了多久；大小 `104`（260 字节）；源码 `Sexy.TodLib/TodDebug.h:6`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `char[256]` | `mMessage` | 卡顿追踪用的说明文字。追踪在编译时关闭（`gTraceHesitationEnabled` 是 false），构造函数一开始就返回，不会写入 |
| 100 | `int` | `mBracketStartTime` | 卡顿追踪用的开始时刻。追踪在编译时关闭（`gTraceHesitationEnabled` 是 false），构造函数一开始就返回，不会写入 |

<a id="todparticle"></a>
#### TodParticle

一个粒子；大小 `9C`（156 字节）；在 `DataArray` 里每项占 `A0`，`+9C` 是 4 字节的编号；源码 `Sexy.TodLib/TodParticle.h:276`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodParticleEmitter*` | `mParticleEmitter` | 所属发射器的指针 |
| 4 | `int` | `mParticleDuration` | 粒子寿命（帧），至少为 1 |
| 8 | `int` | `mParticleAge` | 粒子已存活的帧数，每帧加 1；循环粒子到寿命后回到 0 |
| C | `float` | `mParticleTimeValue` | 粒子寿命的进度（0～1），各条粒子轨道按它取值 |
| 10 | `float` | `mParticleLastTimeValue` | 上一帧的寿命进度，用来算旋转角和定位场的变化量；初值 -1 |
| 14 | `float` | `mAnimationTimeValue` | 动画播放进度（0～1），按动画速率累加，满 1 后从头循环；没设速率时不用 |
| 18 | `Sexy::SexyVector2` | `mVelocity` | 粒子当前速度（像素/帧），每帧加到位置上 |
| 20 | `Sexy::SexyVector2` | `mPosition` | 粒子当前坐标（像素） |
| 28 | `int` | `mImageFrame` | 不播动画的粒子固定显示的帧，生成时随机选定；播动画时不用 |
| 2C | `float` | `mSpinPosition` | 粒子当前旋转角度（弧度） |
| 30 | `float` | `mSpinVelocity` | 落地反弹产生的旋转速度（弧度/帧），落地前为 0 |
| 34 | `ParticleID` | `mCrossFadeParticleID` | 交叉淡变的来源粒子编号，记在新粒子上；0 表示没有 |
| 38 | `int` | `mCrossFadeDuration` | 本粒子淡变到新粒子所用的帧数；大于 0 时不再单独绘制 |
| 3C | `float[16]` | `mParticleInterp` | 16 条粒子轨道各自的随机数（0～1），生成时选定，决定在最小、最大值间取哪个值 |
| 7C | `float[4][2]` | `mParticleFieldInterp` | 4 个粒子场的 x、y 随机数（0～1），生成时选定，决定场强取值 |

<a id="todparticledefinition"></a>
#### TodParticleDefinition

一种粒子效果的定义；大小 `8`（8 字节）；源码 `Sexy.TodLib/TodParticle.h:175`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodEmitterDefinition*` | `mEmitterDefs` | 粒子系统包含的发射器定义数组 |
| 4 | `int` | `mEmitterDefCount` | 发射器定义的个数 |

<a id="todparticleemitter"></a>
#### TodParticleEmitter

一个粒子发射器；大小 `AC`（172 字节）；在 `DataArray` 里每项占 `B0`，`+AC` 是 4 字节的编号；源码 `Sexy.TodLib/TodParticle.h:297`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodEmitterDefinition*` | `mEmitterDef` | 发射器定义的指针，包含贴图、发射速率、速度、颜色等参数 |
| 4 | `TodParticleSystem*` | `mParticleSystem` | 所属粒子系统的指针 |
| 8 | `TodList<ParticleID>` | `mParticleList` | 本发射器存活粒子的编号链表，新粒子加在开头 |
| 18 | `float` | `mSpawnAccum` | 累计的待发射粒子数，每帧加发射速率的百分之一，整数部分发射后扣除 |
| 1C | `Sexy::SexyVector2` | `mSystemCenter` | 发射器中心的坐标（像素） |
| 24 | `int` | `mParticlesSpawned` | 已发射的粒子总数，用来判断是否到发射上限 |
| 28 | `int` | `mSystemAge` | 发射器已运行的帧数；循环的发射器到时回到 0，否则停在最后一帧 |
| 2C | `int` | `mSystemDuration` | 发射器持续时间（帧），至少为 1 |
| 30 | `float` | `mSystemTimeValue` | 发射器时间的进度（0～1），各条系统轨道按它取值 |
| 34 | `float` | `mSystemLastTimeValue` | 上一帧的时间进度，用来算系统定位场的位移；初值 -1 |
| 38 | `bool` | `mDead` | 发射器是否已结束；全部结束后粒子系统消失 |
| 3C | `Sexy::Color` | `mColorOverride` | 与粒子颜色相乘的颜色（0～255），默认白色即不变色 |
| 4C | `bool` | `mExtraAdditiveDrawOverride` | 是否把每个粒子用叠加模式再多画一次，使其更亮 |
| 50 | `float` | `mScaleOverride` | 与粒子缩放相乘的倍率，默认 1 |
| 54 | `Sexy::Image*` | `mImageOverride` | 代替定义里贴图的图像，NULL 表示不替换 |
| 58 | `ParticleEmitterID` | `mCrossFadeEmitterID` | 淡变的目标发射器编号，0 表示没有；目标消失时本发射器也结束 |
| 5C | `int` | `mEmitterCrossFadeCountDown` | 发射器淡变的剩余时间（帧），到 0 时本发射器结束 |
| 60 | `int` | `mFrameOverride` | 强制显示的图像帧，从 0 开始，-1 表示不指定 |
| 64 | `float[10]` | `mTrackInterp` | 10 条系统轨道各自的随机数（0～1），初始化时选定，决定在最小、最大值间取哪个值 |
| 8C | `float[4][2]` | `mSystemFieldInterp` | 4 个系统场的 x、y 随机数（0～1），初始化时选定，决定场的取值 |

<a id="todparticleholder"></a>
#### TodParticleHolder

全部粒子系统的内存池；大小 `7C`（124 字节）；源码 `Sexy.TodLib/TodParticle.h:378`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<TodParticleSystem>` | `mParticleSystems` | 所有粒子系统（爆炸、火花等特效）的数组，上限 1024 |
| 1C | `DataArray<TodParticleEmitter>` | `mEmitters` | 所有粒子发射器的数组，上限 1024 |
| 38 | `DataArray<TodParticle>` | `mParticles` | 所有粒子的数组，上限 1024 |
| 54 | `TodAllocator` | `mParticleListNodeAllocator` | 粒子链表节点的内存分配器 |
| 68 | `TodAllocator` | `mEmitterListNodeAllocator` | 发射器链表节点的内存分配器 |

<a id="todparticlesystem"></a>
#### TodParticleSystem

一个正在播放的粒子效果；大小 `28`（40 字节）；在 `DataArray` 里每项占 `2C`，`+28` 是 4 字节的编号；源码 `Sexy.TodLib/TodParticle.h:346`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ParticleEffect` | `mEffectType` | 粒子效果的种类（ParticleEffect），创建时写入，之后用来辨认是哪种效果 |
| 4 | `TodParticleDefinition*` | `mParticleDef` | 该效果的定义数据（各发射器的参数），由 particles 文件夹的定义文件读入 |
| 8 | `TodParticleHolder*` | `mParticleHolder` | 指回所属的粒子管理器，由它取得发射器和粒子 |
| C | `TodList<ParticleEmitterID>` | `mEmitterList` | 本系统所有发射器的 ID 链表，创建时按定义加入，交叉渐变时再加 |
| 1C | `bool` | `mDead` | true 表示已结束（发射器全部结束或被清除），等待从列表删除 |
| 1D | `bool` | `mIsAttachment` | 是否附着在别的对象上；true 时由附件负责更新和绘制 |
| 20 | `int` | `mRenderOrder` | 绘制次序，小的先画（在下层） |
| 24 | `bool` | `mDontUpdate` | true 时停止更新、画面定格；用于过场，以及寒冰菇生效时的水面闪光 |

<a id="todsmootharray"></a>
#### TodSmoothArray

平滑随机数组的一项（选行用）；大小 `10`（16 字节）；源码 `Sexy.TodLib/TodCommon.h:40`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mItem` | 候选项的值；游戏只用来选僵尸出现的行，值为行号（从 0 开始） |
| 4 | `float` | `mWeight` | 基础权重，0 不会选中；选行时通常为 1，小推车刚开过的行为 0.01 或 0.5 |
| 8 | `float` | `mLastPicked` | 距上次选中已过的次数：每选一次加 1，选中时归 0，越大越容易选中 |
| C | `float` | `mSecondLastPicked` | 距上上次选中已过的次数：每选一次加 1，选中时改为 mLastPicked 的值 |

<a id="todstringlistformat"></a>
#### TodStringListFormat

文字格式标记，例如 {SHORTCUT}；大小 `20`（32 字节）；源码 `Sexy.TodLib/TodStringFile.h:14`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `const char*` | `mFormatName` | 格式代码的名称，如 KEYWORD；文字里写 {KEYWORD} 就切换到这种格式 |
| 4 | `Sexy::Font**` | `mNewFont` | 要换成的字体（字体指针的地址），空指针表示不换；游戏的格式表全为空 |
| 8 | `Sexy::Color` | `mNewColor` | 要换成的文字颜色；四个分量全为 0 时表示不换 |
| 18 | `int` | `mLineSpacingOffset` | 行距的增减量（像素），加在字体行距上，如 SHORTLINE 为 -9 |
| 1C | `unsigned int` | `mFormatFlags` | 标志位：1 把换行当作空格，2 得到磁力菇前隐藏这段文字（图鉴） |

<a id="todtrianglegroup"></a>
#### TodTriangleGroup

攒成一批绘制的三角形；大小 `3C0C`（15372 字节）；源码 `Sexy.TodLib/EffectSystem.h:22`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Image*` | `mImage` | 当前这批三角形用的图片；换图片或混合模式时先画出已积累的 |
| 4 | `Sexy::TriVertex[256][3]` | `mVertArray` | 已积累、尚未画出的三角形，最多 256 个，每个 3 个顶点 |
| 3C04 | `int` | `mTriangleCount` | 已积累的三角形个数，满 256 个时立即画出，画出后归 0 |
| 3C08 | `int` | `mDrawMode` | 混合模式：0 普通，1 叠加（变亮） |

<a id="todtrivertex"></a>
#### TodTriVertex

三角形的一个顶点；大小 `14`（20 字节）；源码 `Sexy.TodLib/EffectSystem.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `x` | 顶点的屏幕 X 坐标（像素） |
| 4 | `float` | `y` | 顶点的屏幕 Y 坐标（像素） |
| 8 | `float` | `u` | 贴图的水平坐标，0～1 对应图片左边到右边 |
| C | `float` | `v` | 贴图的垂直坐标，0～1 对应图片上边到下边 |
| 10 | `unsigned long` | `color` | 顶点颜色，格式为 0xAARRGGBB |

<a id="todweightedarray"></a>
#### TodWeightedArray

带权重的随机表的一项；大小 `8`（8 字节）；源码 `Sexy.TodLib/TodCommon.h:25`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mItem` | 候选项的值（植物种类、僵尸种类、行号等），选中时返回 |
| 4 | `int` | `mWeight` | 权重，选中的概率是它占总和的比例；0 表示不会选中 |

<a id="todweightedgridarray"></a>
#### TodWeightedGridArray

带权重的随机格子表的一项；大小 `C`（12 字节）；源码 `Sexy.TodLib/TodCommon.h:32`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mX` | 候选格子的列（从 0 开始）；花园里蜗牛选目的地时为像素 X 坐标 |
| 4 | `int` | `mY` | 候选格子的行（从 0 开始）；花园里蜗牛选目的地时为像素 Y 坐标 |
| 8 | `int` | `mWeight` | 权重，选中的概率是它占总和的比例；0 表示不会选中 |

<a id="trail"></a>
#### Trail

一条拖尾；大小 `E8`（232 字节）；在 `DataArray` 里每项占 `EC`，`+E8` 是 4 字节的编号；源码 `Sexy.TodLib/Trail.h:79`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TrailPoint[20]` | `mTrailPoints` | 记录的轨迹点，最多 20 个，旧的在前 |
| A0 | `int` | `mNumTrailPoints` | 已记录的轨迹点数，少于 2 个时不绘制 |
| A4 | `bool` | `mDead` | true 表示已结束（到了持续时间），等待从列表删除 |
| A8 | `int` | `mRenderOrder` | 没有使用，只在构造函数里清零，创建时传入的绘制次序没有写进来 |
| AC | `int` | `mTrailAge` | 已存在的帧数，每次更新加 1；循环的拖尾到时间后归 0 |
| B0 | `int` | `mTrailDuration` | 持续时间（帧），创建时按定义随机取值 |
| B4 | `TrailDefinition*` | `mDefinition` | 拖尾的定义数据（图片、宽度、不透明度等） |
| B8 | `TrailHolder*` | `mTrailHolder` | 指回拖尾管理器，只写不读 |
| BC | `float[4]` | `mTrailInterp` | 4 个 0～1 的随机数，决定宽度（随长度、随时间）和不透明度（随长度、随时间）在取值范围里的位置 |
| CC | `Sexy::SexyVector2` | `mTrailCenter` | 绘制时加到每个轨迹点上的偏移（像素），由附件的变换矩阵设置 |
| D4 | `bool` | `mIsAttachment` | 是否附着在别的对象上；true 时由附件负责更新 |
| D8 | `Sexy::Color` | `mColorOverride` | 覆盖色，默认白色；不透明度与轨道的值相乘 |

<a id="traildefinition"></a>
#### TrailDefinition

一种拖尾的定义；大小 `38`（56 字节）；源码 `Sexy.TodLib/Trail.h:42`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Image*` | `mImage` | 拖尾的贴图 |
| 4 | `int` | `mMaxPoints` | 最多保留的轨迹点数，限制在 2～20，默认 2；满了丢掉最早的 |
| 8 | `float` | `mMinPointDistance` | 新点与上一个点的最小距离（像素），更近时不记录，默认 1 |
| C | `int` | `mTrailFlags` | 标志位：1 为循环（到时间后重新计时，不消失） |
| 10 | `FloatParameterTrack` | `mTrailDuration` | 持续时间（帧）的取值范围，默认 100 |
| 18 | `FloatParameterTrack` | `mWidthOverLength` | 半宽（像素）沿长度的变化：0 为最新的点，1 为最早的点，默认 1 |
| 20 | `FloatParameterTrack` | `mWidthOverTime` | 宽度倍率随时间的变化：0 为开始，1 为结束，默认 1 |
| 28 | `FloatParameterTrack` | `mAlphaOverLength` | 不透明度沿长度的变化：0 为最新的点，1 为最早的点，默认 1 |
| 30 | `FloatParameterTrack` | `mAlphaOverTime` | 不透明度倍率随时间的变化：0 为开始，1 为结束，默认 1 |

<a id="trailholder"></a>
#### TrailHolder

全部拖尾的内存池；大小 `1C`（28 字节）；源码 `Sexy.TodLib/Trail.h:104`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Trail>` | `mTrails` | 所有拖尾的数组，最多 1024 个；正式版没有生成拖尾的代码，始终为空 |

<a id="trailparams"></a>
#### TrailParams

一种拖尾的编号和文件名；大小 `8`（8 字节）；源码 `Sexy.TodLib/Trail.h:30`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TrailType` | `mTrailType` | 拖尾的种类，等于它在表里的下标；只有 0（冰的拖尾） |
| 4 | `const char*` | `mTrailFileName` | 拖尾定义文件的路径，只有 particles\IceTrail.trail |

<a id="trailpoint"></a>
#### TrailPoint

拖尾上的一个点；大小 `8`（8 字节）；源码 `Sexy.TodLib/Trail.h:68`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::SexyVector2` | `aPos` | 轨迹点的坐标（像素） |

### 容器

`DataArray` 和 `TodList` 的各种实例。

| 类 | 大小 | 说明 |
|---|---|---|
| [`DataArray<Attachment>`](#dataarray-attachment) | 1C | 定长对象数组 |
| [`DataArray<Attachment>::DataArrayItem`](#dataarray-attachment-dataarrayitem) | 30C | 数组的一项：对象加上它的编号 |
| [`DataArray<Coin>`](#dataarray-coin) | 1C | 定长对象数组 |
| [`DataArray<Coin>::DataArrayItem`](#dataarray-coin-dataarrayitem) | D8 | 数组的一项：对象加上它的编号 |
| [`DataArray<GridItem>`](#dataarray-griditem) | 1C | 定长对象数组 |
| [`DataArray<GridItem>::DataArrayItem`](#dataarray-griditem-dataarrayitem) | EC | 数组的一项：对象加上它的编号 |
| [`DataArray<LawnMower>`](#dataarray-lawnmower) | 1C | 定长对象数组 |
| [`DataArray<LawnMower>::DataArrayItem`](#dataarray-lawnmower-dataarrayitem) | 48 | 数组的一项：对象加上它的编号 |
| [`DataArray<Plant>`](#dataarray-plant) | 1C | 定长对象数组 |
| [`DataArray<Plant>::DataArrayItem`](#dataarray-plant-dataarrayitem) | 14C | 数组的一项：对象加上它的编号 |
| [`DataArray<Projectile>`](#dataarray-projectile) | 1C | 定长对象数组 |
| [`DataArray<Projectile>::DataArrayItem`](#dataarray-projectile-dataarrayitem) | 94 | 数组的一项：对象加上它的编号 |
| [`DataArray<Reanimation>`](#dataarray-reanimation) | 1C | 定长对象数组 |
| [`DataArray<Reanimation>::DataArrayItem`](#dataarray-reanimation-dataarrayitem) | A0 | 数组的一项：对象加上它的编号 |
| [`DataArray<TodParticle>`](#dataarray-todparticle) | 1C | 定长对象数组 |
| [`DataArray<TodParticle>::DataArrayItem`](#dataarray-todparticle-dataarrayitem) | A0 | 数组的一项：对象加上它的编号 |
| [`DataArray<TodParticleEmitter>`](#dataarray-todparticleemitter) | 1C | 定长对象数组 |
| [`DataArray<TodParticleEmitter>::DataArrayItem`](#dataarray-todparticleemitter-dataarrayitem) | B0 | 数组的一项：对象加上它的编号 |
| [`DataArray<TodParticleSystem>`](#dataarray-todparticlesystem) | 1C | 定长对象数组 |
| [`DataArray<TodParticleSystem>::DataArrayItem`](#dataarray-todparticlesystem-dataarrayitem) | 2C | 数组的一项：对象加上它的编号 |
| [`DataArray<Trail>`](#dataarray-trail) | 1C | 定长对象数组 |
| [`DataArray<Trail>::DataArrayItem`](#dataarray-trail-dataarrayitem) | EC | 数组的一项：对象加上它的编号 |
| [`DataArray<Zombie>`](#dataarray-zombie) | 1C | 定长对象数组 |
| [`DataArray<Zombie>::DataArrayItem`](#dataarray-zombie-dataarrayitem) | 15C | 数组的一项：对象加上它的编号 |
| [`TodList<DefMap *>`](#todlist-defmap) | 10 | 双向链表 |
| [`TodList<enum ParticleEmitterID>`](#todlist-enum-particleemitterid) | 10 | 双向链表 |
| [`TodList<enum ParticleID>`](#todlist-enum-particleid) | 10 | 双向链表 |
| [`TodList<ReanimCacheImageVariation>`](#todlist-reanimcacheimagevariation) | 10 | 双向链表 |
| [`TodList<unsigned int>`](#todlist-unsigned-int) | 10 | 双向链表 |
| [`TodListNode<DefMap *>`](#todlistnode-defmap) | C | 链表的节点 |
| [`TodListNode<enum ParticleEmitterID>`](#todlistnode-enum-particleemitterid) | C | 链表的节点 |
| [`TodListNode<enum ParticleID>`](#todlistnode-enum-particleid) | C | 链表的节点 |
| [`TodListNode<ReanimCacheImageVariation>`](#todlistnode-reanimcacheimagevariation) | 14 | 链表的节点 |
| [`TodListNode<unsigned int>`](#todlistnode-unsigned-int) | C | 链表的节点 |

<a id="dataarray-attachment"></a>
#### DataArray\<Attachment>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Attachment>::DataArrayItem*` | `mBlock` | 指向 1024 项的连续内存，每项是一个 DataArrayItem（0x30C 字节） |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾用过的项数；遍历只看下标小于它的项，全部清空时归 0 |
| 8 | `unsigned int` | `mMaxSize` | 数组容量，固定为 1024 |
| C | `unsigned int` | `mFreeListHead` | 下一个要分配的下标；等于 mMaxUsedCount 时表示没有回收的空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的附件数，分配时加 1，释放时减 1 |
| 14 | `unsigned int` | `mNextKey` | 下一个 ID 的高 16 位，每次分配加 1，到 65536 时回到 1 |
| 18 | `const char*` | `mName` | 数组名称，固定为 attachments；正式版只写不读 |

<a id="dataarray-attachment-dataarrayitem"></a>
#### DataArray\<Attachment>::DataArrayItem

数组的一项：对象加上它的编号；大小 `30C`（780 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Attachment` | `mItem` | 附件对象（Attachment）本体 |
| 308 | `unsigned int` | `mID` | 使用中为 ID（高 16 位序号、低 16 位下标），空闲时为下一个空闲项的下标 |

<a id="dataarray-coin"></a>
#### DataArray\<Coin>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Coin>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 DF69，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-coin-dataarrayitem"></a>
#### DataArray\<Coin>::DataArrayItem

数组的一项：对象加上它的编号；大小 `D8`（216 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Coin` | `mItem` | 对象本身 |
| D0 | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-griditem"></a>
#### DataArray\<GridItem>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<GridItem>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 D269，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-griditem-dataarrayitem"></a>
#### DataArray\<GridItem>::DataArrayItem

数组的一项：对象加上它的编号；大小 `EC`（236 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `GridItem` | `mItem` | 对象本身 |
| E8 | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-lawnmower"></a>
#### DataArray\<LawnMower>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<LawnMower>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 D177，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-lawnmower-dataarrayitem"></a>
#### DataArray\<LawnMower>::DataArrayItem

数组的一项：对象加上它的编号；大小 `48`（72 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `LawnMower` | `mItem` | 对象本身 |
| 44 | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-plant"></a>
#### DataArray\<Plant>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Plant>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 DC61，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-plant-dataarrayitem"></a>
#### DataArray\<Plant>::DataArrayItem

数组的一项：对象加上它的编号；大小 `14C`（332 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Plant` | `mItem` | 对象本身 |
| 148 | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-projectile"></a>
#### DataArray\<Projectile>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Projectile>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 D26F，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-projectile-dataarrayitem"></a>
#### DataArray\<Projectile>::DataArrayItem

数组的一项：对象加上它的编号；大小 `94`（148 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Projectile` | `mItem` | 对象本身 |
| 90 | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-reanimation"></a>
#### DataArray\<Reanimation>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Reanimation>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 D561，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-reanimation-dataarrayitem"></a>
#### DataArray\<Reanimation>::DataArrayItem

数组的一项：对象加上它的编号；大小 `A0`（160 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Reanimation` | `mItem` | 对象本身 |
| 9C | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-todparticle"></a>
#### DataArray\<TodParticle>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<TodParticle>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 D172，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-todparticle-dataarrayitem"></a>
#### DataArray\<TodParticle>::DataArrayItem

数组的一项：对象加上它的编号；大小 `A0`（160 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodParticle` | `mItem` | 对象本身 |
| 9C | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-todparticleemitter"></a>
#### DataArray\<TodParticleEmitter>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<TodParticleEmitter>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 DD69，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-todparticleemitter-dataarrayitem"></a>
#### DataArray\<TodParticleEmitter>::DataArrayItem

数组的一项：对象加上它的编号；大小 `B0`（176 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodParticleEmitter` | `mItem` | 对象本身 |
| AC | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-todparticlesystem"></a>
#### DataArray\<TodParticleSystem>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<TodParticleSystem>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 D172，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-todparticlesystem-dataarrayitem"></a>
#### DataArray\<TodParticleSystem>::DataArrayItem

数组的一项：对象加上它的编号；大小 `2C`（44 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodParticleSystem` | `mItem` | 对象本身 |
| 28 | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-trail"></a>
#### DataArray\<Trail>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Trail>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 D261，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-trail-dataarrayitem"></a>
#### DataArray\<Trail>::DataArrayItem

数组的一项：对象加上它的编号；大小 `EC`（236 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Trail` | `mItem` | 对象本身 |
| E8 | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="dataarray-zombie"></a>
#### DataArray\<Zombie>

定长对象数组；大小 `1C`（28 字节）；源码 `Sexy.TodLib/DataArray.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DataArray<Zombie>::DataArrayItem*` | `mBlock` | 指向各项的内存块；第 i 项在 mBlock + i × 每项大小 |
| 4 | `unsigned int` | `mMaxUsedCount` | 曾经用到的最大项数，遍历时查到这里为止 |
| 8 | `unsigned int` | `mMaxSize` | 容量，也就是最多几项 |
| C | `unsigned int` | `mFreeListHead` | 回收链表的开头：下一次分配使用的位置。等于 mMaxUsedCount 时没有回收的空位，就使用一个新的位置；空位的 mID 存着再下一个空位 |
| 10 | `unsigned int` | `mSize` | 正在使用的项数 |
| 14 | `unsigned int` | `mNextKey` | 下一次分配用的序号，放在编号的高 16 位。DataArrayInitialize 按数组的名字把它设为 DF6D，每次分配后加 1，到 10000 时回到 1 |
| 18 | `const char*` | `mName` | 数组的名字，只用于调试消息 |

<a id="dataarray-zombie-dataarrayitem"></a>
#### DataArray\<Zombie>::DataArrayItem

数组的一项：对象加上它的编号；大小 `15C`（348 字节）；源码 `Sexy.TodLib/DataArray.h:21`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Zombie` | `mItem` | 对象本身 |
| 158 | `unsigned int` | `mID` | 编号：低 16 位是下标，高 16 位是分配时的序号；高 16 位为 0 表示空位 |

<a id="todlist-defmap"></a>
#### TodList\<DefMap *>

双向链表；大小 `10`（16 字节）；源码 `Sexy.TodLib/TodList.h:180`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodListNode<DefMap*>*` | `mHead` | 链表的第一个节点，空表时为 NULL |
| 4 | `TodListNode<DefMap*>*` | `mTail` | 链表的最后一个节点，空表时为 NULL |
| 8 | `int` | `mSize` | 链表的节点数 |
| C | `TodAllocator*` | `mpAllocator` | 分配节点用的 TodAllocator；为 NULL 时第一次添加前自动选用全局分配器 |

<a id="todlist-enum-particleemitterid"></a>
#### TodList\<enum ParticleEmitterID>

双向链表；大小 `10`（16 字节）；源码 `Sexy.TodLib/TodList.h:180`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodListNode<ParticleEmitterID>*` | `mHead` | 第一个节点 |
| 4 | `TodListNode<ParticleEmitterID>*` | `mTail` | 最后一个节点 |
| 8 | `int` | `mSize` | 节点数 |
| C | `TodAllocator*` | `mpAllocator` | 分配节点的内存池，为空时用 new |

<a id="todlist-enum-particleid"></a>
#### TodList\<enum ParticleID>

双向链表；大小 `10`（16 字节）；源码 `Sexy.TodLib/TodList.h:180`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodListNode<ParticleID>*` | `mHead` | 第一个节点 |
| 4 | `TodListNode<ParticleID>*` | `mTail` | 最后一个节点 |
| 8 | `int` | `mSize` | 节点数 |
| C | `TodAllocator*` | `mpAllocator` | 分配节点的内存池，为空时用 new |

<a id="todlist-reanimcacheimagevariation"></a>
#### TodList\<ReanimCacheImageVariation>

双向链表；大小 `10`（16 字节）；源码 `Sexy.TodLib/TodList.h:180`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodListNode<ReanimCacheImageVariation>*` | `mHead` | 第一个节点 |
| 4 | `TodListNode<ReanimCacheImageVariation>*` | `mTail` | 最后一个节点 |
| 8 | `int` | `mSize` | 节点数 |
| C | `TodAllocator*` | `mpAllocator` | 分配节点的内存池，为空时用 new |

<a id="todlist-unsigned-int"></a>
#### TodList\<unsigned int>

双向链表；大小 `10`（16 字节）；源码 `Sexy.TodLib/TodList.h:180`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `TodListNode<unsigned int>*` | `mHead` | 第一个节点 |
| 4 | `TodListNode<unsigned int>*` | `mTail` | 最后一个节点 |
| 8 | `int` | `mSize` | 节点数 |
| C | `TodAllocator*` | `mpAllocator` | 分配节点的内存池，为空时用 new |

<a id="todlistnode-defmap"></a>
#### TodListNode\<DefMap *>

链表的节点；大小 `C`（12 字节）；源码 `Sexy.TodLib/TodList.h:172`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `DefMap*` | `mValue` | 节点存放的值，这里是已算过校验值的 DefMap 指针 |
| 4 | `TodListNode<DefMap*>*` | `mNext` | 下一个节点，最后一个节点为 NULL |
| 8 | `TodListNode<DefMap*>*` | `mPrev` | 上一个节点，第一个节点为 NULL |

<a id="todlistnode-enum-particleemitterid"></a>
#### TodListNode\<enum ParticleEmitterID>

链表的节点；大小 `C`（12 字节）；源码 `Sexy.TodLib/TodList.h:172`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ParticleEmitterID` | `mValue` | 节点的值 |
| 4 | `TodListNode<ParticleEmitterID>*` | `mNext` | 下一个节点 |
| 8 | `TodListNode<ParticleEmitterID>*` | `mPrev` | 上一个节点 |

<a id="todlistnode-enum-particleid"></a>
#### TodListNode\<enum ParticleID>

链表的节点；大小 `C`（12 字节）；源码 `Sexy.TodLib/TodList.h:172`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ParticleID` | `mValue` | 节点的值 |
| 4 | `TodListNode<ParticleID>*` | `mNext` | 下一个节点 |
| 8 | `TodListNode<ParticleID>*` | `mPrev` | 上一个节点 |

<a id="todlistnode-reanimcacheimagevariation"></a>
#### TodListNode\<ReanimCacheImageVariation>

链表的节点；大小 `14`（20 字节）；源码 `Sexy.TodLib/TodList.h:172`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `ReanimCacheImageVariation` | `mValue` | 节点的值 |
| C | `TodListNode<ReanimCacheImageVariation>*` | `mNext` | 下一个节点 |
| 10 | `TodListNode<ReanimCacheImageVariation>*` | `mPrev` | 上一个节点 |

<a id="todlistnode-unsigned-int"></a>
#### TodListNode\<unsigned int>

链表的节点；大小 `C`（12 字节）；源码 `Sexy.TodLib/TodList.h:172`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned int` | `mValue` | 节点的值 |
| 4 | `TodListNode<unsigned int>*` | `mNext` | 下一个节点 |
| 8 | `TodListNode<unsigned int>*` | `mPrev` | 上一个节点 |

### 框架和其他库的类

PopCap 框架和它用到的库。

| 类 | 大小 | 说明 |
|---|---|---|
| [`_RTL_CRITICAL_SECTION`](#_rtl_critical_section) | 18 | Windows 的临界区结构 |
| [`_RTL_CRITICAL_SECTION_DEBUG`](#_rtl_critical_section_debug) | 20 | Windows 临界区的调试信息 |
| [`Sexy::ActiveFontLayer`](#sexy-activefontlayer) | 1C | 按当前缩放准备好的字体图层 |
| [`Sexy::AnimInfo`](#sexy-animinfo) | 30 | 贴图的动画信息（帧数、延迟） |
| [`Sexy::AutoModalFlags`](#sexy-automodalflags) | C | 作用域内自动恢复的模态标志 |
| [`BASS_3DVECTOR`](#bass_3dvector) | C | BASS 库的三维向量 |
| [`Sexy::BASS_INSTANCE`](#sexy-bass_instance) | D4 | bass.dll 的函数指针表 |
| [`Sexy::BassMusicInfo`](#sexy-bassmusicinfo) | 28 | BASS 的一首音乐 |
| [`Sexy::BassMusicInterface`](#sexy-bassmusicinterface) | 18 | 用 BASS 播放音乐的接口 |
| [`Sexy::BetaSupport`](#sexy-betasupport) | 250 | 测试版的提交结果和验证功能 |
| [`Sexy::Buffer`](#sexy-buffer) | 20 | 字节缓冲区 |
| [`Sexy::ButtonListener`](#sexy-buttonlistener) | 4 | 按钮事件的接收者（接口） |
| [`Sexy::ButtonWidget`](#sexy-buttonwidget) | 120 | 按钮控件 |
| [`Sexy::CharData`](#sexy-chardata) | 2C | 字体里一个字符的数据 |
| [`Sexy::Checkbox`](#sexy-checkbox) | EC | 复选框控件 |
| [`Sexy::CheckboxListener`](#sexy-checkboxlistener) | 4 | 复选框事件的接收者（接口） |
| [`Sexy::Color`](#sexy-color) | 10 | 颜色（红、绿、蓝、不透明度） |
| [`Sexy::CritSect`](#sexy-critsect) | 18 | 临界区 |
| [`Sexy::D3DInterface`](#sexy-d3dinterface) | 58 | Direct3D 绘图接口 |
| [`Sexy::DataElement`](#sexy-dataelement) | 8 | 描述文件里的一个元素 |
| [`Sexy::DDImage`](#sexy-ddimage) | EC | DirectDraw 贴图 |
| [`Sexy::DDInterface`](#sexy-ddinterface) | D50 | DirectDraw 接口 |
| [`Sexy::DescParser`](#sexy-descparser) | 6C | 描述文件的解析器 |
| [`Sexy::Dialog`](#sexy-dialog) | 150 | 对话控件 |
| [`Sexy::DialogButton`](#sexy-dialogbutton) | 138 | 对话上的按钮 |
| [`Sexy::DialogListener`](#sexy-dialoglistener) | 4 | 对话事件的接收者（接口） |
| [`Sexy::DSoundInstance`](#sexy-dsoundinstance) | 38 | DirectSound 音效的一个实例 |
| [`Sexy::Edge`](#sexy-edge) | 20 | 多边形填充用的一条边 |
| [`Sexy::EditListener`](#sexy-editlistener) | 4 | 输入框事件的接收者（接口） |
| [`Sexy::EditWidget`](#sexy-editwidget) | 124 | 输入框控件 |
| [`Sexy::EditWidget::WidthCheck`](#sexy-editwidget-widthcheck) | 8 | 输入框的宽度限制 |
| [`Sexy::EncodingParser`](#sexy-encodingparser) | 20 | 按编码读取字符的解析器 |
| [`Sexy::FlagsMod`](#sexy-flagsmod) | 8 | 控件标志的增减 |
| [`Sexy::Font`](#sexy-font) | 14 | 字体的基类 |
| [`Sexy::FontData`](#sexy-fontdata) | D8 | 图片字体的数据 |
| [`Sexy::FontLayer`](#sexy-fontlayer) | D8 | 图片字体的一个图层 |
| [`Sexy::Graphics`](#sexy-graphics) | 68 | 绘图对象 |
| [`Sexy::GraphicsAutoState`](#sexy-graphicsautostate) | 4 | 作用域内自动恢复的绘图状态 |
| [`Sexy::GraphicsState`](#sexy-graphicsstate) | 4C | 绘图状态（平移、裁剪、颜色等） |
| [`Sexy::HTTPTransfer`](#sexy-httptransfer) | 100 | HTTP 传输 |
| [`Sexy::HyperlinkWidget`](#sexy-hyperlinkwidget) | 148 | 超链接控件 |
| [`Sexy::Image`](#sexy-image) | 38 | 贴图的基类 |
| [`Sexy::ImageFont`](#sexy-imagefont) | 50 | 图片字体 |
| [`Sexy::Insets`](#sexy-insets) | 10 | 四边的边距 |
| [`Sexy::ListDataElement`](#sexy-listdataelement) | 18 | 描述文件里的列表 |
| [`Sexy::ListListener`](#sexy-listlistener) | 4 | 列表事件的接收者（接口） |
| [`Sexy::ListWidget`](#sexy-listwidget) | F8 | 列表控件 |
| [`Sexy::MemoryImage`](#sexy-memoryimage) | 6C | 内存贴图 |
| [`Sexy::ModalFlags`](#sexy-modalflags) | C | 控件遍历时的模态标志 |
| [`Sexy::MTRand`](#sexy-mtrand) | 9C4 | 梅森旋转随机数发生器 |
| [`Sexy::MusicInterface`](#sexy-musicinterface) | 4 | 音乐接口的基类 |
| [`Sexy::NativeDisplay`](#sexy-nativedisplay) | 2C | 屏幕像素格式 |
| [`Sexy::PerfTimer`](#sexy-perftimer) | 18 | 高精度计时器 |
| [`Sexy::PreModalInfo`](#sexy-premodalinfo) | 14 | 进入模态前的焦点信息 |
| [`Sexy::Ratio`](#sexy-ratio) | 8 | 分数 |
| [`Sexy::RenderCommand`](#sexy-rendercommand) | 38 | 文字绘制的一条命令 |
| [`Sexy::ResourceManager`](#sexy-resourcemanager) | CC | 资源管理器 |
| [`Sexy::ResourceManager::BaseRes`](#sexy-resourcemanager-baseres) | 6C | 资源条目的基类 |
| [`Sexy::ResourceManager::FontRes`](#sexy-resourcemanager-fontres) | B8 | 字体资源条目 |
| [`Sexy::ResourceManager::ImageRes`](#sexy-resourcemanager-imageres) | 110 | 图片资源条目 |
| [`Sexy::ResourceManager::SoundRes`](#sexy-resourcemanager-soundres) | 80 | 声音资源条目 |
| [`Sexy::ResourceManagerException`](#sexy-resourcemanagerexception) | 28 | 资源管理器的异常 |
| [`Sexy::ScrollListener`](#sexy-scrolllistener) | 4 | 滚动事件的接收者（接口） |
| [`Sexy::SexyApp`](#sexy-sexyapp) | 768 | PopCap 游戏的应用程序类（注册、统计） |
| [`Sexy::SexyAppBase`](#sexy-sexyappbase) | 640 | 框架的应用程序基类 |
| [`Sexy::SexyAutoPerf`](#sexy-sexyautoperf) | 8 | 作用域内自动计时 |
| [`Sexy::SexyCache`](#sexy-sexycache) | 38 | 和 SexyCache 服务通信的贴图缓存 |
| [`Sexy::SexyCacheData`](#sexy-sexycachedata) | 10 | SexyCache 的一块共享内存 |
| [`Sexy::SexyMatrix3`](#sexy-sexymatrix3) | 24 | 3×3 矩阵 |
| [`Sexy::SexyVector2`](#sexy-sexyvector2) | 8 | 二维向量 |
| [`Sexy::SexyVector3`](#sexy-sexyvector3) | C | 三维向量 |
| [`Sexy::SharedImage`](#sexy-sharedimage) | 8 | 共享贴图和引用计数 |
| [`Sexy::SharedImageRef`](#sexy-sharedimageref) | C | 对共享贴图的引用 |
| [`Sexy::Slider`](#sexy-slider) | B8 | 滑条控件 |
| [`Sexy::SliderListener`](#sexy-sliderlistener) | 4 | 滑条事件的接收者（接口） |
| [`Sexy::SoundInstance`](#sexy-soundinstance) | 4 | 音效实例的基类 |
| [`Sexy::SoundManager`](#sexy-soundmanager) | 4 | 音效管理器的基类 |
| [`Sexy::Span`](#sexy-span) | C | 水平线段（填充用） |
| [`Sexy::SWHelper::SWDiffuse`](#sexy-swhelper-swdiffuse) | 10 | 软件光栅化的漫反射颜色 |
| [`Sexy::SWHelper::SWTextureInfo`](#sexy-swhelper-swtextureinfo) | 1C | 软件光栅化的贴图信息 |
| [`Sexy::SWHelper::SWVertex`](#sexy-swhelper-swvertex) | 20 | 软件光栅化的顶点（定点数） |
| [`Sexy::SWHelper::XYZStruct`](#sexy-swhelper-xyzstruct) | 14 | 软件光栅化的输入顶点 |
| [`Sexy::SysFont`](#sexy-sysfont) | 20 | Windows 字体 |
| [`Sexy::TPoint<int>`](#sexy-tpoint-int) | 8 | 整数点 |
| [`Sexy::Transform`](#sexy-transform) | 44 | 平移、旋转和缩放的组合 |
| [`Sexy::TRect<int>`](#sexy-trect-int) | 10 | 整数矩形 |
| [`Sexy::TriVertex`](#sexy-trivertex) | 14 | 带贴图坐标的顶点 |
| [`Sexy::Widget`](#sexy-widget) | 88 | 控件的基类 |
| [`Sexy::WidgetContainer`](#sexy-widgetcontainer) | 54 | 控件容器 |
| [`Sexy::WidgetManager`](#sexy-widgetmanager) | 1FC | 控件管理器 |
| [`Sexy::WidgetSafeDeleteInfo`](#sexy-widgetsafedeleteinfo) | 8 | 等待安全删除的控件 |
| [`Sexy::WinInetHTTPTransfer`](#sexy-wininethttptransfer) | 1A4 | 用 WinInet 的 HTTP 传输 |
| [`Sexy::XMLElement`](#sexy-xmlelement) | A4 | XML 里的一个元素 |
| [`Sexy::XMLParser`](#sexy-xmlparser) | 7C | XML 解析器 |

<a id="_rtl_critical_section"></a>
#### _RTL_CRITICAL_SECTION

Windows 的临界区结构；大小 `18`（24 字节）。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `_RTL_CRITICAL_SECTION_DEBUG*` | `DebugInfo` | 指向系统的调试信息结构，初始化临界区时由系统填写，游戏不读 |
| 4 | `long` | `LockCount` | 锁的状态：-1 为未锁定；新版 Windows 里最低位为 0 表示已锁定，除最低两位外取反是等待的线程数 |
| 8 | `long` | `RecursionCount` | 拥有者线程重复进入的次数，未锁定时为 0 |
| C | `void*` | `OwningThread` | 拥有锁的线程的 ID（不是句柄），0 为没有 |
| 10 | `void*` | `LockSemaphore` | 等待用的内核事件句柄，抢不到锁的线程在它上面等待，由系统在需要时创建 |
| 14 | `unsigned long` | `SpinCount` | 进入内核等待之前循环尝试抢锁的次数 |

<a id="_rtl_critical_section_debug"></a>
#### _RTL_CRITICAL_SECTION_DEBUG

Windows 临界区的调试信息；大小 `20`（32 字节）。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned short` | `Type` | 结构的类型：0 为临界区，1 为资源；这里都是 0 |
| 2 | `unsigned short` | `CreatorBackTraceIndex` | 创建这个临界区时的调用栈记录编号，供系统调试用 |
| 4 | `_RTL_CRITICAL_SECTION*` | `CriticalSection` | 指回所属的 _RTL_CRITICAL_SECTION |
| 8 | `_LIST_ENTRY` | `ProcessLocksList` | 双向链表的节点，把进程里的所有临界区串在一起 |
| 10 | `unsigned long` | `EntryCount` | 因抢不到锁而进入等待的次数，只增不减，供调试统计 |
| 14 | `unsigned long` | `ContentionCount` | 因抢不到锁而进入等待的次数，与 EntryCount 同时增加 |
| 18 | `unsigned long[2]` | `Spare` | 保留未用 |

<a id="sexy-activefontlayer"></a>
#### Sexy::ActiveFontLayer

按当前缩放准备好的字体图层；大小 `1C`（28 字节）；源码 `SexyAppFramework/ImageFont.h:109`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `Sexy::FontLayer*` | `mBaseFontLayer` | 对应的原始字体层（FontLayer）；字宽、字距、颜色都从它取 |
| 8 | `Sexy::Image*` | `mScaledImage` | 按当前字号缩放好的字形图；不用缩放时直接指向原字体层的图 |
| C | `bool` | `mOwnsImage` | mScaledImage 是否归本层所有；为 true 时析构会删除它 |
| 10 | `std::map<char,Sexy::TRect<int>>` | `mScaledCharImageRects` | 每个字符在 mScaledImage 里的矩形 |

<a id="sexy-animinfo"></a>
#### Sexy::AnimInfo

贴图的动画信息（帧数、延迟）；大小 `30`（48 字节）；源码 `SexyAppFramework/Image.h:27`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::AnimType` | `mAnimType` | 动画方式：0 无，1 播放一次，2 往返，3 循环 |
| 4 | `int` | `mFrameDelay` | 每格默认显示的时间，单位为 0.01 秒 |
| 8 | `int` | `mNumCels` | 播放一遍的格数；有 mFrameMap 时等于它的长度 |
| C | `std::vector<int>` | `mPerFrameDelay` | 每格各自的显示时间；为空时每格都用 mFrameDelay |
| 1C | `std::vector<int>` | `mFrameMap` | 播放顺序：第几步显示第几格；为空时依次播放，往返动画会自动生成 |
| 2C | `int` | `mTotalAnimTime` | 播放一遍的总时间，单位为 0.01 秒 |

<a id="sexy-automodalflags"></a>
#### Sexy::AutoModalFlags

作用域内自动恢复的模态标志；大小 `C`（12 字节）；源码 `SexyAppFramework/Flags.h:51`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::ModalFlags*` | `mModalFlags` | 被临时修改的控件标志（ModalFlags）；本对象析构时把它还原 |
| 4 | `int` | `mOldOverFlags` | 修改前的 mOverFlags（模态窗口及其上层控件用的标志），析构时写回 |
| 8 | `int` | `mOldUnderFlags` | 修改前的 mUnderFlags（模态窗口下层控件用的标志），析构时写回 |

<a id="bass_3dvector"></a>
#### BASS_3DVECTOR

BASS 库的三维向量；大小 `C`（12 字节）；源码 `SexyAppFramework/bass.h:294`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `x` | BASS 三维向量的横向分量，向右为正；游戏没有使用 |
| 4 | `float` | `y` | BASS 三维向量的纵向分量，向上为正；游戏没有使用 |
| 8 | `float` | `z` | BASS 三维向量的前后分量，向前为正；游戏没有使用 |

<a id="sexy-bass_instance"></a>
#### Sexy::BASS_INSTANCE

bass.dll 的函数指针表；大小 `D4`（212 字节）；源码 `SexyAppFramework/BassLoader.h:15`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `HINSTANCE__*` | `mModule` | bass.dll 的模块句柄，即它在内存里的基址 |
| 8 | `bool` | `mVersion2` | bass.dll 是否为 2.x（能取得 BASS_SetConfig 就是）；决定调用哪组函数 |
| C | `function*` | `BASS_GetVersion` | 获取 BASS 版本号；游戏没有调用 |
| 10 | `function*` | `BASS_Init` | bass.dll 1.x 的初始化函数；是 2.x 时为空，改用 BASS_Init2 |
| 14 | `function*` | `BASS_Init2` | bass.dll 2.x 的 BASS_Init：初始化音频设备（44100 Hz），多一个参数 |
| 18 | `function*` | `BASS_Free` | 释放音频设备；游戏退出时调用 |
| 1C | `function*` | `BASS_Stop` | 停止音频设备的全部输出；游戏退出时调用 |
| 20 | `function*` | `BASS_Start` | 启动音频设备的输出；初始化后调用一次 |
| 24 | `function*` | `BASS_SetGlobalVolumes` | 设置音乐、采样、音频流的总音量；只用于 bass.dll 1.x，2.x 改用 BASS_SetConfig |
| 28 | `function*` | `BASS_SetVolume` | 设置全局音量；游戏只检查它是否存在，没有调用 |
| 2C | `function*` | `BASS_GetVolume` | 获取全局音量；游戏没有调用 |
| 30 | `function*` | `BASS_GetInfo` | 获取音频设备信息；游戏没有调用 |
| 34 | `function*` | `BASS_SetConfig` | 设置全局配置；游戏用来设缓冲长度（2 秒）和音乐、音频流的总音量 |
| 38 | `function*` | `BASS_GetConfig` | 获取全局配置；游戏没有调用 |
| 3C | `function*` | `BASS_ChannelStop` | 停止通道播放 |
| 40 | `function*` | `BASS_ChannelPlay` | 播放通道；第二个参数为真时从头播放，为假时从当前位置继续 |
| 44 | `function*` | `BASS_ChannelPause` | 暂停通道；只有框架的暂停函数会调用，游戏没有用到 |
| 48 | `function*` | `BASS_ChannelSetAttributes` | 设置通道的频率、音量、声像；游戏只用来改音量（0~100） |
| 4C | `function*` | `BASS_ChannelGetAttributes` | 获取通道的频率、音量、声像；游戏没有调用 |
| 50 | `function*` | `BASS_ChannelSetPosition` | 设置通道播放位置：模块音乐按乐章和行，音频流按字节 |
| 54 | `function*` | `BASS_ChannelGetPosition` | 获取通道播放位置；游戏在暂停片尾曲时用它记下位置 |
| 58 | `function*` | `BASS_ChannelSetFlags` | 设置通道标志；游戏用来设循环、音量平滑、跳转时停掉音符 |
| 5C | `function*` | `BASS_ChannelIsActive` | 查询通道状态：0 停止，1 播放，2 缓冲不足，3 暂停；游戏没有用到 |
| 60 | `function*` | `BASS_ChannelSlideAttributes` | 渐变调整通道属性；游戏没有调用 |
| 64 | `function*` | `BASS_ChannelIsSliding` | 查询通道是否正在渐变；游戏没有调用 |
| 68 | `function*` | `BASS_ChannelGetLevel` | 获取通道电平；游戏没有调用 |
| 6C | `function*` | `BASS_ChannelSetFX` | 给通道添加 DX8 音效（回声、混响等）；游戏没有调用 |
| 70 | `function*` | `BASS_ChannelRemoveFX` | 移除通道的 DX8 音效；游戏没有调用 |
| 74 | `function*` | `BASS_ChannelGetLength` | 获取通道长度；BASS 2.2 以上才有，游戏没有调用 |
| 78 | `function*` | `BASS_ChannelGetData` | 获取通道的采样数据或频谱；游戏没有调用 |
| 7C | `function*` | `BASS_ChannelPreBuf` | 预缓冲通道数据；BASS 2.1 以上才有，游戏没有调用 |
| 80 | `function*` | `BASS_ChannelSetSync` | 设置通道同步回调；游戏没有调用 |
| 84 | `function*` | `BASS_ChannelRemoveSync` | 移除通道同步回调；游戏没有调用 |
| 88 | `function*` | `BASS_MusicLoad` | bass.dll 1.x 的加载模块音乐函数；是 2.x 时为空，改用 BASS_MusicLoad2 |
| 8C | `function*` | `BASS_MusicLoad2` | bass.dll 2.x 的 BASS_MusicLoad：从内存加载模块音乐（mo3 等） |
| 90 | `function*` | `BASS_MusicFree` | 释放模块音乐；只有框架的卸载函数会调用，游戏没有用到 |
| 94 | `function*` | `BASS_StreamCreateFile` | 从文件或内存创建音频流；游戏只用来播片尾曲 ZombiesOnYourLawn.ogg |
| 98 | `function*` | `BASS_StreamFree` | 释放音频流；只有框架的卸载函数会调用，游戏没有用到 |
| 9C | `function*` | `BASS_FXSetParameters` | 设置音效参数；游戏没有调用 |
| A0 | `function*` | `BASS_FXGetParameters` | 获取音效参数；游戏没有调用 |
| A4 | `function*` | `BASS_MusicGetAttribute` | 获取模块音乐的属性；游戏用来记下原来的 BPM 和速度 |
| A8 | `function*` | `BASS_MusicSetAttribute` | 设置模块音乐的属性；游戏用来开关音轨、调 BPM 和速度、设定位精度 |
| AC | `function*` | `BASS_MusicGetOrders` | 获取模块音乐的乐章总数；游戏没有调用 |
| B0 | `function*` | `BASS_MusicGetOrderPosition` | 获取模块音乐的播放位置：低 16 位是乐章，高 16 位是行数×4 |
| B4 | `function*` | `BASS_PluginLoad` | 加载音频插件；BASS 2.2 以上才有，游戏没有调用 |
| B8 | `function*` | `BASS_SampleLoad` | 加载采样文件；游戏没有调用（音效走 DirectSound，不经过 BASS） |
| BC | `function*` | `BASS_SampleFree` | 释放采样；游戏没有调用 |
| C0 | `function*` | `BASS_SampleSetInfo` | 设置采样的默认参数（频率、音量等）；游戏没有调用 |
| C4 | `function*` | `BASS_SampleGetInfo` | 获取采样的默认参数（频率、音量等）；游戏没有调用 |
| C8 | `function*` | `BASS_SampleGetChannel` | 获取采样的播放通道；游戏没有调用 |
| CC | `function*` | `BASS_SampleStop` | 停止采样播放；游戏没有调用 |
| D0 | `function*` | `BASS_ErrorGetCode` | 获取最近一次错误代码；游戏没有调用 |

<a id="sexy-bassmusicinfo"></a>
#### Sexy::BassMusicInfo

BASS 的一首音乐；大小 `28`（40 字节）；源码 `SexyAppFramework/BassMusicInterface.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned long` | `mHMusic` | 模块音乐（mo3 等）的 BASS 句柄；是音频流时为 0 |
| 4 | `unsigned long` | `mHStream` | 音频流（wav、ogg、mp3）的 BASS 句柄；是模块音乐时为 0 |
| 8 | `double` | `mVolume` | 当前音量，0.0~1.0；停止播放时设为 0 |
| 10 | `double` | `mVolumeAdd` | 淡入淡出时每帧加到 mVolume 的量；游戏没有用框架的淡入淡出，始终为 0 |
| 18 | `double` | `mVolumeCap` | 音量上限，初值 1.0；游戏没有改过 |
| 20 | `bool` | `mStopOnFade` | 淡出到 0 时是否停止播放；游戏没有用框架的淡出，不起作用 |

<a id="sexy-bassmusicinterface"></a>
#### Sexy::BassMusicInterface

用 BASS 播放音乐的接口；大小 `18`（24 字节）；源码 `SexyAppFramework/BassMusicInterface.h:30`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | 继承自 [`Sexy::MusicInterface`](#sexy-musicinterface)（只有虚表指针） |
| 4 | `std::map<int,Sexy::BassMusicInfo>` | `mMusicMap` | 已加载的音乐：键是音乐文件编号（MusicFile），值是 BassMusicInfo |
| 10 | `int` | `mMaxMusicVolume` | 音乐总音量的上限，固定为 40；只在 bass.dll 1.x 时起作用 |
| 14 | `int` | `mMusicLoadFlags` | 加载模块音乐用的标志：0x4 循环，2.x 时再加 0x200 音量平滑 |

<a id="sexy-betasupport"></a>
#### Sexy::BetaSupport

测试版的提交结果和验证功能；大小 `250`（592 字节）；源码 `SexyAppFramework/BetaSupport.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `Sexy::SexyApp*` | `mApp` | 游戏主程序（SexyApp）指针 |
| 8 | `HFONT__*` | `mDialogFont` | 登录、验证窗口的标签、输入框、按钮用的字体（Tahoma 8 点） |
| C | `HFONT__*` | `mItalicsFont` | 登录窗口下方说明文字用的字体（Arial 8 点，实际不是斜体） |
| 10 | `HFONT__*` | `mBoldFont` | 验证窗口“Please Wait”文字用的粗体字体（Tahoma 10 点） |
| 14 | `int` | `mPeriodCount` | 验证窗口的计数，每秒加 1；“Please Wait”后面的点数是它除以 10 的余数 |
| 18 | `HWND__*` | `mHWnd` | 当前打开的登录窗口或验证窗口；没有打开时为空 |
| 1C | `HWND__*` | `mTextHWnd` | 验证窗口里显示“Please Wait”的文字框 |
| 20 | `HWND__*` | `mNameHWnd` | 登录窗口的 Email 输入框 |
| 24 | `HWND__*` | `mPasswordHWnd` | 登录窗口的密码输入框 |
| 28 | `Sexy::WinInetHTTPTransfer` | `mWinInetHTTPTransfer` | 向验证服务器（beta.popcap.com）发请求用的 HTTP 传输对象 |
| 1CC | `bool` | `mAborted` | 用户是否取消（按 Cancel、Abort 或关掉登录窗口） |
| 1CD | `bool` | `mDialogClosed` | 窗口是否已经结束；为 false 时一直等待并处理消息，初值 true |
| 1D0 | `std::string` | `mBetaCommentURL` | 服务器返回的意见反馈网址（:COMMENTURL 行）；正式版只写不读 |
| 1EC | `std::string` | `mDemoUploadFile` | 要上传的录像（demo）文件名；正式版没有使用 |
| 208 | `std::string` | `mName` | 登录用的 Email，存取注册表 Software\PopCap\Beta 的 Name；正式版不登录，为空 |
| 224 | `std::string` | `mPassword` | 登录密码，存取注册表 Software\PopCap\Beta 的 Password；正式版不登录，为空 |
| 240 | `bool` | `mValidated` | 验证通过时设为 true；正式版不做验证，也没有读取 |
| 244 | `std::map<std::string,Sexy::Buffer>` | `mDataLogs` | 准备上传的记录文件（文件名对应内容）；正式版没有使用 |

<a id="sexy-buffer"></a>
#### Sexy::Buffer

字节缓冲区；大小 `20`（32 字节）；源码 `SexyAppFramework/Buffer.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `std::vector<unsigned char>` | `mData` | 缓冲区的内容（字节数组），写入时自动变长 |
| 14 | `int` | `mDataBitSize` | 数据长度，单位为位；除以 8 向上取整就是字节数 |
| 18 | `int` | `mReadBitPos` | 下一次读取的位置，单位为位，从 0 起；读到末尾后不再前进 |
| 1C | `int` | `mWriteBitPos` | 下一次写入的位置，单位为位，从 0 起；用 SetData 填内容时不变 |

<a id="sexy-buttonlistener"></a>
#### Sexy::ButtonListener

按钮事件的接收者（接口）；大小 `4`（4 字节）；源码 `SexyAppFramework/ButtonListener.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-buttonwidget"></a>
#### Sexy::ButtonWidget

按钮控件；大小 `120`（288 字节）；源码 `SexyAppFramework/ButtonWidget.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 | `int` | `mId` | 按钮编号，按下、松开、悬停等事件回调时传给监听器，用来区分按钮 |
| 8C | `std::string` | `mLabel` | 按钮上显示的文字 |
| A8 | `int` | `mLabelJustify` | 按钮文字的对齐方式：-1 靠左，0 居中（默认），1 靠右 |
| AC | `Sexy::Font*` | `mFont` | 按钮文字的字体（按钮自己的副本）；为空而有文字时自动建 Arial Unicode MS |
| B0 | `Sexy::Image*` | `mButtonImage` | 正常状态的图像；它和按下图像都为空时改画纯色方框 |
| B4 | `Sexy::Image*` | `mOverImage` | 鼠标悬停时的图像；为空时仍画正常图像 |
| B8 | `Sexy::Image*` | `mDownImage` | 按下时的图像；为空时用悬停或正常图像并向右下偏移 1 像素 |
| BC | `Sexy::Image*` | `mDisabledImage` | 按钮禁用时的图像；为空时仍画正常图像 |
| C0 | `Sexy::TRect<int>` | `mNormalRect` | 正常状态的图像截取区域；宽为 0 时画整张图（游戏里未设置） |
| D0 | `Sexy::TRect<int>` | `mOverRect` | 悬停时的截取区域，优先从 mButtonImage 截取；宽为 0 时画整张 mOverImage |
| E0 | `Sexy::TRect<int>` | `mDownRect` | 按下时的截取区域，优先从 mButtonImage 截取；宽为 0 时画整张 mDownImage |
| F0 | `Sexy::TRect<int>` | `mDisabledRect` | 禁用时的截取区域，优先从 mButtonImage 截取；宽为 0 时画整张 mDisabledImage |
| 100 | `bool` | `mInverted` | 为真时按下与未按下的外观对调；游戏里没有设为真的地方 |
| 101 | `bool` | `mBtnNoDraw` | 为真时整个按钮（图像和文字）不绘制，但仍响应鼠标；0 为正常显示 |
| 102 | `bool` | `mFrameNoDraw` | 为真时纯色方框按钮不画底色和边框，只画文字；有图像的按钮不受影响 |
| 104 | `Sexy::ButtonListener*` | `mButtonListener` | 按钮监听器，接收按下、松开、悬停等事件的回调 |
| 108 | `double` | `mOverAlpha` | 悬停图像淡入淡出的当前不透明度（0～1）；游戏里没有启用淡变，恒为 0 |
| 110 | `double` | `mOverAlphaSpeed` | 鼠标移开后悬停图像每帧淡出的量；0 为立即消失（游戏里恒为 0） |
| 118 | `double` | `mOverAlphaFadeInSpeed` | 鼠标移入后悬停图像每帧淡入的量；0 为立即显示（游戏里恒为 0） |

<a id="sexy-chardata"></a>
#### Sexy::CharData

字体里一个字符的数据；大小 `2C`（44 字节）；源码 `SexyAppFramework/ImageFont.h:16`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::TRect<int>` | `mImageRect` | 该字符在字体图像中的矩形区域（像素） |
| 10 | `Sexy::TPoint<int>` | `mOffset` | 绘制该字符图像时相对笔位的偏移（像素） |
| 18 | `std::map<char,int>` | `mKerningOffsets` | 字距表：键为后一个字符，值为两字之间额外增减的像素数 |
| 24 | `int` | `mWidth` | 字符的步进宽度（像素），画完后笔位右移的距离 |
| 28 | `int` | `mOrder` | 绘制次序，与图层的 mBaseOrder 相加，数值小的先画 |

<a id="sexy-checkbox"></a>
#### Sexy::Checkbox

复选框控件；大小 `EC`（236 字节）；源码 `SexyAppFramework/Checkbox.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 | `Sexy::CheckboxListener*` | `mListener` | 复选框监听器，勾选状态改变时收到 CheckboxChecked 回调 |
| 8C | `int` | `mId` | 复选框编号，回调时传给监听器，用来区分复选框 |
| 90 | `bool` | `mChecked` | 是否已勾选；点击时取反 |
| 94 | `Sexy::Image*` | `mUncheckedImage` | 未勾选时的图像；设了 mCheckedRect 时两种状态都从它截取 |
| 98 | `Sexy::Image*` | `mCheckedImage` | 已勾选时的图像；设了 mCheckedRect 时不用它 |
| 9C | `Sexy::TRect<int>` | `mCheckedRect` | 已勾选状态在 mUncheckedImage 中的截取区域；宽为 0 时画整张 mCheckedImage |
| AC | `Sexy::TRect<int>` | `mUncheckedRect` | 未勾选状态在 mUncheckedImage 中的截取区域；仅 mCheckedRect 宽不为 0 时使用 |
| BC | `Sexy::Color` | `mOutlineColor` | 没有图像时的边框颜色，默认白色（游戏里都有图像，用不到） |
| CC | `Sexy::Color` | `mBkgColor` | 没有图像时的底色，默认 (80,80,80)（游戏里用不到） |
| DC | `Sexy::Color` | `mCheckColor` | 没有图像时勾选叉线的颜色，默认黄色（游戏里用不到） |

<a id="sexy-checkboxlistener"></a>
#### Sexy::CheckboxListener

复选框事件的接收者（接口）；大小 `4`（4 字节）；源码 `SexyAppFramework/CheckboxListener.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-color"></a>
#### Sexy::Color

颜色（红、绿、蓝、不透明度）；大小 `10`（16 字节）；源码 `SexyAppFramework/Color.h:13`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mRed` | 红色分量，0～255 |
| 4 | `int` | `mGreen` | 绿色分量，0～255 |
| 8 | `int` | `mBlue` | 蓝色分量，0～255 |
| C | `int` | `mAlpha` | 不透明度，0 为完全透明，255 为完全不透明（默认） |

<a id="sexy-critsect"></a>
#### Sexy::CritSect

临界区；大小 `18`（24 字节）；源码 `SexyAppFramework/CritSect.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `_RTL_CRITICAL_SECTION` | `mCriticalSection` | Windows 临界区对象（24 字节），用于多线程互斥 |

<a id="sexy-d3dinterface"></a>
#### Sexy::D3DInterface

Direct3D 绘图接口；大小 `58`（88 字节）；源码 `SexyAppFramework/D3DInterface.h:84`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `HWND__*` | `mHWnd` | 游戏主窗口句柄，初始化时从 DDInterface 复制 |
| 8 | `int` | `mWidth` | 绘制画面的宽度（像素），初始化时从 DDInterface 复制 |
| C | `int` | `mHeight` | 绘制画面的高度（像素），初始化时从 DDInterface 复制 |
| 10 | `IDirectDraw7*` | `mDD` | IDirectDraw7 接口，取自 DDInterface 的 mDD7，用于创建纹理 |
| 14 | `IDirectDrawSurface7*` | `mDDSDrawSurface` | 绘图表面的 IDirectDrawSurface7 接口，是 Direct3D 的渲染目标 |
| 18 | `IDirectDrawSurface7*` | `mZBuffer` | 深度缓冲表面；创建它的代码已停用，恒为空 |
| 1C | `IDirect3D7*` | `mD3D` | IDirect3D7 接口，用来创建渲染设备 |
| 20 | `IDirect3DDevice7*` | `mD3DDevice` | Direct3D 7 硬件渲染设备，所有 3D 绘制都经过它 |
| 24 | `_D3DVIEWPORT7` | `mD3DViewport` | 视口参数：起点 (0,0)，大小 mWidth×mHeight，深度 0～1 |
| 3C | `bool` | `mSceneBegun` | 是否已开始绘制场景（BeginScene）；Flush 结束场景时清除 |
| 3D | `bool` | `mIsWindowed` | 是否窗口模式，初始化时从 DDInterface 复制；只写不读 |
| 40 | `std::set<Sexy::MemoryImage*>` | `mImageSet` | 已建立 3D 纹理的图像集合，清理时逐个释放纹理 |
| 4C | `std::list<Sexy::SexyMatrix3>` | `mTransformStack` | 全局变换矩阵栈，绘制时套用栈顶；游戏里没有压入过，恒为空 |

<a id="sexy-dataelement"></a>
#### Sexy::DataElement

描述文件里的一个元素；大小 `8`（8 字节）；源码 `SexyAppFramework/DescParser.h:10`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `bool` | `mIsList` | 元素种类：真为列表（ListDataElement），假为单个值（SingleDataElement） |

<a id="sexy-ddimage"></a>
#### Sexy::DDImage

DirectDraw 贴图；大小 `EC`（236 字节）；源码 `SexyAppFramework/DDImage.h:13`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`6B` 继承自 [`Sexy::MemoryImage`](#sexy-memoryimage) |
| 6C | `Sexy::DDInterface*` | `mDDInterface` | 所属的 DDInterface 对象，用来建立表面和判断是否 3D 绘制 |
| 70 | `IDirectDrawSurface*` | `mSurface` | DirectDraw 表面，存放屏幕格式的像素；为空时在需要时才建立 |
| 74 | `bool` | `mSurfaceSet` | 为真表示表面由外部指定（如屏幕、光标图像），清理像素和表面时跳过 |
| 75 | `bool` | `mNoLock` | 为真时禁止锁定表面，要锁定的软件绘制直接跳过；游戏里恒为假 |
| 76 | `bool` | `mVideoMemory` | 表面是否建在显存中（假为系统内存）；游戏里恒为假 |
| 77 | `bool` | `mFirstPixelTrans` | 是否以图像第一个像素的颜色作为透明色；没有代码设为真，恒为假 |
| 78 | `bool` | `mWantDDSurface` | 是否需要 DirectDraw 表面；为真时重新初始化图像会重建表面 |
| 79 | `bool` | `mDrawToBits` | 为真时改用软件绘制直接画到像素数组；没有代码设为真，恒为假 |
| 7C | `int` | `mLockCount` | 表面的嵌套锁定次数，0 为未锁定 |
| 80 | `_DDSURFACEDESC` | `mLockedSurfaceDesc` | 锁定表面时取得的描述（108 字节），含像素地址、行距和像素格式 |

<a id="sexy-ddinterface"></a>
#### Sexy::DDInterface

DirectDraw 接口；大小 `D50`（3408 字节）；源码 `SexyAppFramework/DDInterface.h:24`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`2B` 继承自 [`Sexy::NativeDisplay`](#sexy-nativedisplay) |
| 2C | `Sexy::SexyAppBase*` | `mApp` | 指向游戏主程序对象 |
| 30 | `Sexy::D3DInterface*` | `mD3DInterface` | Direct3D 绘制接口对象，3D 加速时使用 |
| 34 | `Sexy::D3DTester*` | `mD3DTester` | 3D 显卡检测对象，用来判断能否启用 3D 加速；未检测时为空 |
| 38 | `bool` | `mIs3D` | 是否启用 3D 加速（用 Direct3D 绘制）；3D 出错时自动改为假 |
| 3C | `Sexy::CritSect` | `mCritSect` | 临界区，防止多个线程同时操作表面和图像集合 |
| 54 | `bool` | `mInRedraw` | 是否正在刷新画面；为真时移动光标只记下新位置 |
| 58 | `IDirectDraw*` | `mDD` | 旧版 IDirectDraw 接口，用于设置协作级别、显示模式和取刷新率 |
| 5C | `IDirectDraw7*` | `mDD7` | IDirectDraw7 接口，用于创建表面 |
| 60 | `IDirectDrawSurface*` | `mPrimarySurface` | 主表面，即屏幕上显示的画面 |
| 64 | `IDirectDrawSurface*` | `mSecondarySurface` | 后备表面：全屏时是主表面的翻转后台；窗口模式时另建在显存中但不使用 |
| 68 | `IDirectDrawSurface*` | `mDrawSurface` | 绘图表面，游戏画面先画到这里，刷新时再贴到屏幕 |
| 6C | `IDirectDrawSurface*[4]` | `mWindowScaleBuffers` | 窗口大小与画面不同时逐级缩放用的表面，最多 4 个，不用的为空 |
| 7C | `int` | `mWidth` | 绘图表面的宽度（像素），取自程序的画面宽度 |
| 80 | `int` | `mHeight` | 绘图表面的高度（像素），取自程序的画面高度 |
| 84 | `Sexy::Ratio` | `mAspect` | 绘图表面的宽高比（mWidth:mHeight） |
| 8C | `int` | `mDesktopWidth` | 桌面宽度（像素），初始化时取自系统 |
| 90 | `int` | `mDesktopHeight` | 桌面高度（像素），初始化时取自系统 |
| 94 | `Sexy::Ratio` | `mDesktopAspect` | 桌面分辨率的宽高比（mDesktopWidth:mDesktopHeight） |
| 9C | `bool` | `mIsWidescreen` | 全屏 3D 时画面比例与桌面不同（或画面大于桌面）则设为真；没有设为假的代码 |
| A0 | `int` | `mDisplayWidth` | 显示模式的宽度（像素）：全屏且 mIsWidescreen 时为桌面宽度，否则等于 mWidth |
| A4 | `int` | `mDisplayHeight` | 显示模式的高度（像素）：全屏且 mIsWidescreen 时为桌面高度，否则等于 mHeight |
| A8 | `Sexy::Ratio` | `mDisplayAspect` | 显示模式的宽高比：全屏且 mIsWidescreen 时为桌面比例，否则等于 mAspect |
| B0 | `Sexy::TRect<int>` | `mPresentationRect` | 画面在屏幕或窗口中的显示矩形（像素），鼠标坐标也按它换算 |
| C0 | `int` | `mFullscreenBits` | 全屏模式的颜色位数，本游戏为 32 |
| C4 | `unsigned long` | `mRefreshRate` | 显示器刷新率（Hz），限制在 60～100 |
| C8 | `unsigned long` | `mMillisecondsPerFrame` | 每次刷新的毫秒数，等于 1000÷mRefreshRate 取整（10～16） |
| CC | `int` | `mScanLineFailCount` | 等待扫描线失败的次数，满 3 次后改等垂直同步；游戏里用不到，恒为 0 |
| D0 | `int*` | `mRedAddTable` | 红色通道的加法饱和表：下标为两分量之和，值不超过通道最大值，软件叠加绘制用 |
| D4 | `int*` | `mGreenAddTable` | 绿色通道的加法饱和表：下标为两分量之和，值不超过通道最大值，软件叠加绘制用 |
| D8 | `int*` | `mBlueAddTable` | 蓝色通道的加法饱和表：下标为两分量之和，值不超过通道最大值，软件叠加绘制用 |
| DC | `unsigned long[256]` | `mRedConvTable` | 把 0～255 的红色分量换成屏幕像素格式中对应位的表；只写不读 |
| 4DC | `unsigned long[256]` | `mGreenConvTable` | 把 0～255 的绿色分量换成屏幕像素格式中对应位的表；只写不读 |
| 8DC | `unsigned long[256]` | `mBlueConvTable` | 把 0～255 的蓝色分量换成屏幕像素格式中对应位的表；只写不读 |
| CDC | `bool` | `mInitialized` | 是否已初始化完成；为假时不刷新画面 |
| CE0 | `HWND__*` | `mHWnd` | 游戏主窗口句柄 |
| CE4 | `bool` | `mIsWindowed` | 是否窗口模式；假为全屏 |
| CE8 | `Sexy::DDImage*` | `mScreenImage` | 包装绘图表面的图像对象，游戏画面都画在它上面 |
| CEC | `Sexy::DDImage*` | `mSecondarySurfaceImage` | 包装后备表面的图像对象，仅全屏时建立，用来涂 3D 宽屏左右的黑边 |
| CF0 | `std::set<Sexy::DDImage*>` | `mDDImageSet` | 所有 DDImage 图像对象的集合，建立时加入、销毁时移除，没有别处使用 |
| CFC | `bool` | `mVideoOnlyDraw` | 为真时画面改画在显存的后备表面且不锁定；游戏里没有启用，恒为假 |
| D00 | `unsigned long` | `mInitCount` | 初始化成功的次数；只写不读 |
| D04 | `int` | `mCursorWidth` | 自绘光标区域的宽度（像素），固定为 64 |
| D08 | `int` | `mCursorHeight` | 自绘光标区域的高度（像素），固定为 64 |
| D0C | `int` | `mNextCursorX` | 光标的最新 X 坐标（窗口内像素），刷新画面时写入 mCursorX |
| D10 | `int` | `mNextCursorY` | 光标的最新 Y 坐标（窗口内像素），刷新画面时写入 mCursorY |
| D14 | `int` | `mCursorX` | 当前光标的 X 坐标（窗口内像素），刷新画面时取自 mNextCursorX |
| D18 | `int` | `mCursorY` | 当前光标的 Y 坐标（窗口内像素），刷新画面时取自 mNextCursorY |
| D1C | `Sexy::Image*` | `mCursorImage` | 自绘光标的图像；游戏里没有设置自绘光标，恒为空 |
| D20 | `bool` | `mHasOldCursorArea` | 是否已保存光标处的原画面（光标已画上）；游戏不自绘光标，恒为假 |
| D24 | `IDirectDrawSurface*` | `mOldCursorArea` | 保存光标处原画面的 64×64 表面，光标移动时用来复原 |
| D28 | `IDirectDrawSurface*` | `mNewCursorArea` | 合成光标用的 64×64 表面：原画面加上光标图像，再贴到屏幕 |
| D2C | `Sexy::DDImage*` | `mOldCursorAreaImage` | 包装 mOldCursorArea 的图像对象 |
| D30 | `Sexy::DDImage*` | `mNewCursorAreaImage` | 包装 mNewCursorArea 的图像对象，光标图像画在它上面 |
| D34 | `std::string` | `mErrorString` | 最近一次 DirectX 错误的说明文字 |

<a id="sexy-descparser"></a>
#### Sexy::DescParser

描述文件的解析器；大小 `6C`（108 字节）；源码 `SexyAppFramework/DescParser.h:66`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`1F` 继承自 [`Sexy::EncodingParser`](#sexy-encodingparser) |
| 20 | `int` | `mCmdSep` | 命令分隔方式的位标志：1 以分号结束，2 以无缩进的新行分隔；游戏里恒为 1 |
| 24 | `std::string` | `mError` | 第一个解析错误的文字；字体解析（唯一的子类）改用弹窗报错，所以恒为空 |
| 40 | `int` | `mCurrentLineNum` | 正在解析的命令在文件中的起始行号（从 1 起），报错时显示；读完后清 0 |
| 44 | `std::wstring` | `mCurrentLine` | 正在解析的一条命令的文字（宽字符），报错时显示；处理后清空 |
| 60 | `std::map<std::string,Sexy::DataElement*>` | `mDefineMap` | 描述文件中定义的名字（大写）到数据的映射，供后面的命令引用 |

<a id="sexy-dialog"></a>
#### Sexy::Dialog

对话控件；大小 `150`（336 字节）；源码 `SexyAppFramework/Dialog.h:22`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 |  |  | 继承自 [`Sexy::ButtonListener`](#sexy-buttonlistener)（只有虚表指针） |
| 8C | `Sexy::DialogListener*` | `mDialogListener` | 对话框监听器，接收“是／否”按钮事件；固定为游戏主程序对象 |
| 90 | `Sexy::Image*` | `mComponentImage` | 对话框背景图像；游戏里的对话框都传空，由各自的 Draw 绘制 |
| 94 | `Sexy::DialogButton*` | `mYesButton` | “是／确定”按钮（编号 1000）；游戏改用 mLawnYesButton，此处恒为空 |
| 98 | `Sexy::DialogButton*` | `mNoButton` | “否／取消”按钮（编号 1001）；游戏改用 mLawnNoButton，此处恒为空 |
| 9C | `int` | `mNumButtons` | 没有使用：只在无按钮模式时写 0，没有读取 |
| A0 | `std::string` | `mDialogHeader` | 对话框标题文字 |
| BC | `std::string` | `mDialogFooter` | 页脚文字，画在正文下方；按钮模式 3 时作唯一按钮的文字；游戏里恒为空 |
| D8 | `std::string` | `mDialogLines` | 正文文字，自动换行 |
| F4 | `int` | `mButtonMode` | 按钮模式：0 无，1 是／否，2 确定／取消，3 单个按钮；游戏里恒为 0 |
| F8 | `Sexy::Font*` | `mHeaderFont` | 标题字体（对话框自己的副本） |
| FC | `Sexy::Font*` | `mLinesFont` | 正文字体（对话框自己的副本） |
| 100 | `int` | `mTextAlign` | 正文对齐方式：-1 靠左，0 居中，1 靠右；没有代码改动，恒为 0 |
| 104 | `int` | `mLineSpacingOffset` | 正文行距的额外增量（像素），没有代码改动，恒为 0 |
| 108 | `int` | `mButtonHeight` | 按钮区高度（像素）：没有按钮图像时为 24，游戏里都是 24 |
| 10C | `Sexy::Insets` | `mBackgroundInsets` | 背景到对话框边缘的留白（左上右下，像素）；没有代码设置，恒为 0 |
| 11C | `Sexy::Insets` | `mContentInsets` | 内容到背景边缘的留白（左上右下，像素），默认 24，LawnDialog 为 36、35、46、36 |
| 12C | `int` | `mSpaceAfterHeader` | 标题与正文的间距（像素），默认 10，LawnDialog 为 3，暂停窗口为 155 |
| 130 | `bool` | `mDragging` | 是否正在拖动对话框；按住对话框任意处时为真，松开时清除 |
| 134 | `int` | `mDragMouseX` | 拖动时鼠标相对对话框左边缘的 X 坐标（像素） |
| 138 | `int` | `mDragMouseY` | 拖动时鼠标相对对话框上边缘的 Y 坐标（像素） |
| 13C | `int` | `mId` | 对话框编号（Dialogs 枚举），如 2 菜单、3 图鉴、4 商店、19 暂停、29 用户管理 |
| 140 | `bool` | `mIsModal` | 是否模态对话框（打开时下层界面不能操作） |
| 144 | `int` | `mResult` | 对话框结果：未选时为 0x7FFFFFFF，“是”为 1000，“否”为 1001 |
| 148 | `int` | `mButtonHorzSpacing` | 两个按钮之间的水平间距（像素），默认 8；游戏里用不到 |
| 14C | `int` | `mButtonSidePadding` | 两个按钮左右两侧的留白（像素），默认 0；游戏里用不到 |

<a id="sexy-dialogbutton"></a>
#### Sexy::DialogButton

对话上的按钮；大小 `138`（312 字节）；源码 `SexyAppFramework/DialogButton.h:9`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`11F` 继承自 [`Sexy::ButtonWidget`](#sexy-buttonwidget) |
| 120 | `Sexy::Image*` | `mComponentImage` | 按钮底图，为空时改用 ButtonWidget 的画法；游戏里的按钮都传空 |
| 124 | `int` | `mTranslateX` | 按下时按钮图像右移的像素数，默认 1；NewLawnButton 的文字始终加上它 |
| 128 | `int` | `mTranslateY` | 按下时按钮图像下移的像素数，默认 1；NewLawnButton 的文字始终加上它 |
| 12C | `int` | `mTextOffsetX` | 按钮文字相对居中位置的 X 偏移（像素），默认 0 |
| 130 | `int` | `mTextOffsetY` | 按钮文字相对居中位置的 Y 偏移（像素），默认 0 |

<a id="sexy-dialoglistener"></a>
#### Sexy::DialogListener

对话事件的接收者（接口）；大小 `4`（4 字节）；源码 `SexyAppFramework/DialogListener.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-dsoundinstance"></a>
#### Sexy::DSoundInstance

DirectSound 音效的一个实例；大小 `38`（56 字节）；源码 `SexyAppFramework/DSoundInstance.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | 继承自 [`Sexy::SoundInstance`](#sexy-soundinstance)（只有虚表指针） |
| 4 | `Sexy::DSoundManager*` | `mSoundManagerP` | 所属的音效管理器，用来复制声音缓冲区和取得总音量 |
| 8 | `IDirectSoundBuffer*` | `mSourceSoundBuffer` | 音效原始数据的缓冲区，属于音效管理器，只用来复制出 mSoundBuffer |
| C | `IDirectSoundBuffer*` | `mSoundBuffer` | 实际播放的声音缓冲区，由 mSourceSoundBuffer 复制；没有声音设备时为空 |
| 10 | `bool` | `mAutoRelease` | 为真时播放结束后自动释放；停止播放时清除 |
| 11 | `bool` | `mHasPlayed` | 是否调用过 Play（开始播放过） |
| 12 | `bool` | `mReleased` | 是否已释放；为真时音效管理器会删除它，腾出声道 |
| 14 | `int` | `mBasePan` | 该音效的基础声像（百分之一分贝，负偏左、正偏右），来自资源文件，与 mPan 相加 |
| 18 | `double` | `mBaseVolume` | 该音效的基础音量（0～1，默认 1），来自资源文件 |
| 20 | `int` | `mPan` | 本次播放的声像（百分之一分贝，负偏左、正偏右）；游戏里没有设置，恒为 0 |
| 28 | `double` | `mVolume` | 本次播放的音量，默认 1；跟随音乐音量的音效设为音乐音量÷音效音量 |
| 30 | `unsigned long` | `mDefaultFrequency` | 声音的原始采样频率（Hz），调整音高时以它为基准 |

<a id="sexy-edge"></a>
#### Sexy::Edge

多边形填充用的一条边；大小 `20`（32 字节）；源码 `SexyAppFramework/Graphics.h:19`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `double` | `mX` | 当前扫描线（行中心）与这条边交点的 X 坐标，每扫完一行加上 mDX |
| 8 | `double` | `mDX` | 扫描线每下移一行时交点 X 的变化量（Δx/Δy，斜率的倒数） |
| 10 | `int` | `i` | 边的编号：从第 i 个顶点到下一个顶点的边，移除活动边时用它查找 |
| 18 | `double` | `b` | 边写成 y = x/mDX + b 时的截距，只用于抗锯齿填充计算边缘覆盖率 |

<a id="sexy-editlistener"></a>
#### Sexy::EditListener

输入框事件的接收者（接口）；大小 `4`（4 字节）；源码 `SexyAppFramework/EditListener.h:10`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-editwidget"></a>
#### Sexy::EditWidget

输入框控件；大小 `124`（292 字节）；源码 `SexyAppFramework/EditWidget.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 | `int` | `mId` | 控件编号，回调监听器时传出；游戏里的输入框都是 0 |
| 8C | `std::string` | `mString` | 编辑框当前的文本内容 |
| A8 | `std::string` | `mPasswordDisplayString` | 密码模式下显示的掩码文本，长度与 mString 相同；本游戏没有用到 |
| C4 | `Sexy::Font*` | `mFont` | 文本使用的字体（自己的副本，析构时删除） |
| C8 | `std::list<Sexy::EditWidget::WidthCheck>` | `mWidthCheckList` | 文本宽度限制列表（字体和最大像素宽），超宽时从末尾删字 |
| D4 | `Sexy::EditListener*` | `mEditListener` | 编辑监听器：按回车时通知它，并由它决定允许哪些按键、字符和文本 |
| D8 | `bool` | `mShowingCursor` | 光标此刻是否显示；有焦点时随闪烁翻转，失去焦点时为假 |
| D9 | `bool` | `mDrawSelOverride` | 为真时即使没有焦点也高亮显示选中的文本；本游戏没有设置 |
| DA | `bool` | `mHadDoubleClick` | 鼠标双击按下时置真，松开时重新选中单词后清除 |
| DC | `int` | `mCursorPos` | 光标位置，即光标左边的字符数（0 到文本长度） |
| E0 | `int` | `mHilitePos` | 选区另一端的字符位置，与 mCursorPos 构成选区；-1 为没有选区 |
| E4 | `int` | `mBlinkAcc` | 光标闪烁计时，有焦点时每帧加 1，超过 mBlinkDelay 时归零并翻转光标 |
| E8 | `int` | `mBlinkDelay` | 光标闪烁间隔，单位为帧；默认 40，游戏的输入框为 14 |
| EC | `int` | `mLeftPos` | 最左边显示的字符序号，文本超出宽度时增大 |
| F0 | `int` | `mMaxChars` | 最多可输入的字符数，-1 为不限；玩家名输入框为 12 |
| F4 | `int` | `mMaxPixels` | 文本最大宽度（像素），超出时从末尾删字；-1 为不限，本游戏没有设置 |
| F8 | `char` | `mPasswordChar` | 密码模式的掩码字符，0 为普通模式；本游戏始终为 0 |
| FC | `std::string` | `mUndoString` | 撤销（Ctrl+Z）时恢复的文本，撤销后与当前文本对调 |
| 118 | `int` | `mUndoCursor` | 撤销时恢复的光标位置 |
| 11C | `int` | `mUndoHilitePos` | 撤销时恢复的选区端点（mHilitePos） |
| 120 | `int` | `mLastModifyIdx` | 上次增删字符的位置，本次位置不与它相连时才记录新的撤销点 |

<a id="sexy-editwidget-widthcheck"></a>
#### Sexy::EditWidget::WidthCheck

输入框的宽度限制；大小 `8`（8 字节）；源码 `SexyAppFramework/EditWidget.h:30`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Font*` | `mFont` | 测量文本宽度用的字体（副本，由编辑框删除） |
| 4 | `int` | `mWidth` | 用这个字体测量时允许的最大宽度（像素）；不大于 0 时改用 mMaxPixels |

<a id="sexy-encodingparser"></a>
#### Sexy::EncodingParser

按编码读取字符的解析器；大小 `20`（32 字节）；源码 `SexyAppFramework/EncodingParser.h:16`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `PFILE*` | `mFile` | 正在读取的文件（资源包文件句柄），没有打开时为 NULL |
| 8 | `std::vector<wchar_t>` | `mBufferedText` | 待读取的字符，倒序存放、从末尾取出，不为空时先于文件读取 |
| 18 | `function*` | `mGetCharFunc` | 读取一个字符的成员函数指针，按文件编码（ASCII、UTF-8、UTF-16）选择 |
| 1C | `bool` | `mForcedEncodingType` | 是否已用 SetEncodingType 指定编码；为真时打开文件不再自动检测 |
| 1D | `bool` | `mFirstChar` | 打开文件时置真，读 UTF-8/UTF-16 开头时据此跳过字节顺序标记（BOM） |
| 1E | `bool` | `mByteSwap` | UTF-16 文件的字节顺序与本机相反时为真，读取时对调高低字节 |

<a id="sexy-flagsmod"></a>
#### Sexy::FlagsMod

控件标志的增减；大小 `8`（8 字节）；源码 `SexyAppFramework/Flags.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mAddFlags` | 要加上的标志位（按位或，先于移除执行） |
| 4 | `int` | `mRemoveFlags` | 要去掉的标志位（按位与反）；模态对话框下层的控件默认去掉鼠标和焦点 |

<a id="sexy-font"></a>
#### Sexy::Font

字体的基类；大小 `14`（20 字节）；源码 `SexyAppFramework/Font.h:13`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `int` | `mAscent` | 字体基线到顶端的距离（像素） |
| 8 | `int` | `mAscentPadding` | 大写字母上方的空白（像素），已包含在 mAscent 内，排首行时减去 |
| C | `int` | `mHeight` | 字体高度（像素），基线以下的部分为 mHeight - mAscent |
| 10 | `int` | `mLineSpacingOffset` | 行距修正（像素），行距 = mHeight + 此值，可为负 |

<a id="sexy-fontdata"></a>
#### Sexy::FontData

图片字体的数据；大小 `D8`（216 字节）；源码 `SexyAppFramework/ImageFont.h:74`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`6B` 继承自 [`Sexy::DescParser`](#sexy-descparser) |
| 6C | `bool` | `mInitialized` | 字体描述是否已载入成功；为假时不生成字体层、不画文字 |
| 70 | `int` | `mRefCount` | 引用计数，每个使用它的 ImageFont 算 1，减到 0 时删除自己 |
| 74 | `Sexy::SexyAppBase*` | `mApp` | 所属的程序对象，用来载入和建立字体图片 |
| 78 | `int` | `mDefaultPointSize` | 默认字号，由描述文件的 SetDefaultPointSize 设定 |
| 7C | `std::map<char,char>` | `mCharMap` | 字符替换表，画字前把字符换成表中对应的字符（如小写换大写） |
| 88 | `std::list<Sexy::FontLayer>` | `mFontLayerList` | 字体的所有层，按描述文件中建立的次序存放 |
| 94 | `std::map<std::string,Sexy::FontLayer*>` | `mFontLayerMap` | 层名（大写）到字体层的对照表 |
| A0 | `std::string` | `mSourceFile` | 字体描述文件的路径，字形图片的相对路径以它的文件夹为准 |
| BC | `std::string` | `mFontErrorHeader` | 描述文件出错时错误信息的开头，含文件名 |

<a id="sexy-fontlayer"></a>
#### Sexy::FontLayer

图片字体的一个图层；大小 `D8`（216 字节）；源码 `SexyAppFramework/ImageFont.h:32`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::FontData*` | `mFontData` | 所属的字体数据 |
| 4 | `std::map<std::string,std::string>` | `mExtendedInfo` | 描述文件 LayerSetExInfo 写入的附加键值，没有使用（只随层复制） |
| 10 | `std::string` | `mLayerName` | 层的名字（大写） |
| 2C | `std::vector<std::string>` | `mRequiredTags` | 必需标签：字体缺少其中任何一个时不启用此层 |
| 3C | `std::vector<std::string>` | `mExcludedTags` | 排除标签：字体带有其中任何一个时不启用此层 |
| 4C | `std::map<char,Sexy::CharData>` | `mCharDataMap` | 每个字符的图片区域、偏移、字宽、字距和绘制次序 |
| 58 | `Sexy::Color` | `mColorMult` | 颜色乘数（RGBA，255 为 1 倍，默认白色），与文字颜色相乘 |
| 68 | `Sexy::Color` | `mColorAdd` | 颜色加数（RGBA，默认全 0），乘完后加上，上限 255 |
| 78 | `Sexy::SharedImageRef` | `mImage` | 此层的字形图片 |
| 84 | `std::string` | `mImageFileName` | 字形图片的文件路径，只用于字体缓存的读写 |
| A0 | `int` | `mDrawMode` | 绘制模式：-1 沿用当前模式（默认），0 普通，1 叠加 |
| A4 | `Sexy::TPoint<int>` | `mOffset` | 整层字形的位置偏移（像素，随字号缩放） |
| AC | `int` | `mSpacing` | 相邻两字之间的额外间距（像素），不随字号缩放 |
| B0 | `int` | `mMinPointSize` | 启用此层的最小字号，-1 为不限（默认） |
| B4 | `int` | `mMaxPointSize` | 启用此层的最大字号，-1 为不限（默认） |
| B8 | `int` | `mPointSize` | 字形图片的原始字号，缩放比例 = 当前字号 / 此值；0 为不按字号缩放 |
| BC | `int` | `mAscent` | 此层基线到顶端的距离（像素，缩放前） |
| C0 | `int` | `mAscentPadding` | 此层大写字母上方的空白（像素，缩放前），字体取各启用层的最小值 |
| C4 | `int` | `mHeight` | 此层的高度（像素，缩放前），0 时改用 mDefaultHeight |
| C8 | `int` | `mDefaultHeight` | 各字形下缘的最大值（像素），mHeight 为 0 时作为高度 |
| CC | `int` | `mLineSpacingOffset` | 此层的行距修正（像素，缩放前），字体取各启用层的最大值 |
| D0 | `int` | `mBaseOrder` | 绘制次序基数，加上字符的 mOrder，值小的先画；默认为建立次序 |
| D4 | `bool` | `mUseAlphaCorrection` | 透明度校正开关，默认为真；只抄进绘制命令，之后没有读取，不起作用 |

<a id="sexy-graphics"></a>
#### Sexy::Graphics

绘图对象；大小 `68`（104 字节）；源码 `SexyAppFramework/Graphics.h:56`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 |  |  | `4`～`4F` 继承自 [`Sexy::GraphicsState`](#sexy-graphicsstate) |
| 50 | `Sexy::Edge*` | `mPFActiveEdgeList` | 多边形填充用的活动边数组，填充开始时分配、结束时释放，其余时间无效 |
| 54 | `int` | `mPFNumActiveEdges` | 活动边数组中的边数，只在多边形填充期间有意义 |
| 58 | `int` | `mPFNumVertices` | 正在填充的多边形的顶点数 |
| 5C | `std::list<Sexy::GraphicsState>` | `mStateStack` | 绘图状态栈，PushState 存入、PopState 取回 |

<a id="sexy-graphicsautostate"></a>
#### Sexy::GraphicsAutoState

作用域内自动恢复的绘图状态；大小 `4`（4 字节）；源码 `SexyAppFramework/Graphics.h:181`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Graphics*` | `mG` | 要保护的 Graphics，构造时 PushState、析构时 PopState |

<a id="sexy-graphicsstate"></a>
#### Sexy::GraphicsState

绘图状态（平移、裁剪、颜色等）；大小 `4C`（76 字节）；源码 `SexyAppFramework/Graphics.h:29`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Image*` | `mDestImage` | 绘制的目标图像，没有指定时指向静态空图像 mStaticImage |
| 4 | `float` | `mTransX` | 水平平移（像素），绘制坐标都先加上它 |
| 8 | `float` | `mTransY` | 垂直平移（像素），绘制坐标都先加上它 |
| C | `float` | `mScaleX` | 水平缩放倍数，1 为原大小，负数为左右翻转；画图片和卡片、植物小图时使用 |
| 10 | `float` | `mScaleY` | 垂直缩放倍数，1 为原大小；画图片和卡片、植物小图时使用 |
| 14 | `float` | `mScaleOrigX` | 缩放中心的 X 坐标（目标图像坐标，已含平移） |
| 18 | `float` | `mScaleOrigY` | 缩放中心的 Y 坐标（目标图像坐标，已含平移） |
| 1C | `Sexy::TRect<int>` | `mClipRect` | 裁剪矩形（目标图像坐标），只画矩形内的部分 |
| 2C | `Sexy::Color` | `mColor` | 当前颜色（RGBA，各 0～255）；画图片时仅在 mColorizeImages 为真时使用 |
| 3C | `Sexy::Font*` | `mFont` | 当前字体 |
| 40 | `int` | `mDrawMode` | 绘制模式：0 普通（按透明度混合），1 叠加（颜色相加） |
| 44 | `bool` | `mColorizeImages` | 画图片时是否乘上 mColor 着色，为假时用原色 |
| 45 | `bool` | `mFastStretch` | 拉伸图片时是否用快速取样（最近点），为假时平滑取样；3D 加速时画界面设为假 |
| 46 | `bool` | `mWriteColoredString` | 写文字时是否解析 ^RRGGBB^ 变色标记，默认为真 |
| 47 | `bool` | `mLinearBlend` | 按矩阵或三角形画图片时是否平滑取样（线性过滤）；3D 加速时画界面设为真 |
| 48 | `bool` | `mIs3D` | 目标图像是否由 Direct3D 绘制（开启 3D 加速且目标是屏幕画面），建立时判定 |

<a id="sexy-httptransfer"></a>
#### Sexy::HTTPTransfer

HTTP 传输；大小 `100`（256 字节）；源码 `SexyAppFramework/HTTPTransfer.h:9`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `int` | `mTransferId` | 传输编号，全局递增；构造、重置和开始传输时都取新号 |
| 8 | `int` | `mSocket` | 连接用的套接字，传输结束关闭后为 0 |
| C | `std::string` | `mSendStr` | 待发送的请求内容，每发出一部分就删去一部分 |
| 28 | `std::string` | `mSpecifiedBaseURL` | 调用 Get/Post 时给的基准网址，没有时为空；只写不读 |
| 44 | `std::string` | `mSpecifiedRelURL` | 调用 Get/Post 时给的相对网址或完整网址；广告文件下载后也用作保存路径 |
| 60 | `std::string` | `mURL` | 本次请求的完整网址 |
| 7C | `std::string` | `mProto` | 网址中的协议名（如 http），只写不读 |
| 98 | `std::string` | `mHost` | 服务器的主机名或 IP 地址 |
| B4 | `int` | `mPort` | 服务器端口，默认 80，网址里写了端口时用网址的 |
| B8 | `std::string` | `mPath` | 网址中主机之后的路径，没有时为 "/" |
| D4 | `int` | `mContentLength` | 响应头给出的正文长度（字节），没有时为 0；只写不读 |
| D8 | `std::string` | `mContent` | 已收到的响应正文 |
| F4 | `bool` | `mTransferPending` | 传输是否尚未完成；开始时置真，线程结束时清除 |
| F5 | `bool` | `mThreadRunning` | 传输线程是否正在运行，析构和重置时等它结束 |
| F6 | `bool` | `mExiting` | 要求传输线程退出的标志，出错或中止时置真 |
| F7 | `bool` | `mAborted` | 是否被主动中止，为真时结果记为 5（中止） |
| F8 | `int` | `mResult` | 传输结果：0 完成，1 未开始，2 进行中，3 找不到，4 HTTP 错误，5 中止，6～9 连接类错误 |
| FC | `int` | `mDemoLastKnownResult` | 录制或回放演示时上次记录的 mResult，变化时才写入演示 |

<a id="sexy-hyperlinkwidget"></a>
#### Sexy::HyperlinkWidget

超链接控件；大小 `148`（328 字节）；源码 `SexyAppFramework/HyperlinkWidget.h:9`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`11F` 继承自 [`Sexy::ButtonWidget`](#sexy-buttonwidget) |
| 120 | `Sexy::Color` | `mColor` | 文字和下划线的平时颜色，默认白色；标题画面的开始按钮为 (218,184,33) |
| 130 | `Sexy::Color` | `mOverColor` | 鼠标悬停时文字和下划线的颜色，默认白色；标题画面的开始按钮为 (250,90,15) |
| 140 | `int` | `mUnderlineSize` | 下划线粗细（像素），默认 1，0 为不画；标题画面的开始按钮为 0 |
| 144 | `int` | `mUnderlineOffset` | 下划线在文字基线下方的距离（像素），默认 3 |

<a id="sexy-image"></a>
#### Sexy::Image

贴图的基类；大小 `38`（56 字节）；源码 `SexyAppFramework/Image.h:49`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `bool` | `mDrawn` | 是否曾被画出过，绘制时置真；只写不读 |
| 8 | `std::string` | `mFilePath` | 从文件载入时给的路径，只用于日志和调试转储；程序新建的图像为空 |
| 24 | `int` | `mWidth` | 图像宽度（像素） |
| 28 | `int` | `mHeight` | 图像高度（像素） |
| 2C | `int` | `mNumRows` | 图像纵向分成的格数（行数），单格高 = mHeight / mNumRows，默认 1 |
| 30 | `int` | `mNumCols` | 图像横向分成的格数（列数），单格宽 = mWidth / mNumCols，默认 1 |
| 34 | `Sexy::AnimInfo*` | `mAnimInfo` | 动画信息（播放方式、每格时长、格序），没有动画时为 NULL |

<a id="sexy-imagefont"></a>
#### Sexy::ImageFont

图片字体；大小 `50`（80 字节）；源码 `SexyAppFramework/ImageFont.h:140`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`13` 继承自 [`Sexy::Font`](#sexy-font) |
| 14 | `Sexy::FontData*` | `mFontData` | 字体数据，由各副本共用（引用计数） |
| 18 | `int` | `mPointSize` | 当前字号，初值为默认字号，决定启用哪些层和缩放比例 |
| 1C | `std::vector<std::string>` | `mTagVector` | 已加上的标签（大写），载入字体时按资源清单加入，决定启用哪些字体层 |
| 2C | `bool` | `mActivateAllLayers` | 为真时不看标签、启用字号符合的所有层；游戏里始终为假 |
| 2D | `bool` | `mActiveListValid` | 启用层列表是否有效；改字号、缩放或标签后为假，下次使用时重建 |
| 30 | `std::list<Sexy::ActiveFontLayer>` | `mActiveLayerList` | 当前启用的字体层及其缩放后的图片 |
| 40 | `double` | `mScale` | 字体缩放倍数，默认 1.0；游戏没有改动 |
| 48 | `bool` | `mForceScaledImagesWhite` | 缩放字形图片时是否把颜色全改成白色（只留透明度）；游戏里始终为假 |

<a id="sexy-insets"></a>
#### Sexy::Insets

四边的边距；大小 `10`（16 字节）；源码 `SexyAppFramework/Insets.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mLeft` | 左边距（像素），正数为向内缩 |
| 4 | `int` | `mTop` | 上边距（像素），正数为向内缩 |
| 8 | `int` | `mRight` | 右边距（像素），正数为向内缩 |
| C | `int` | `mBottom` | 下边距（像素），正数为向内缩 |

<a id="sexy-listdataelement"></a>
#### Sexy::ListDataElement

描述文件里的列表；大小 `18`（24 字节）；源码 `SexyAppFramework/DescParser.h:40`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`7` 继承自 [`Sexy::DataElement`](#sexy-dataelement) |
| 8 | `std::vector<Sexy::DataElement*>` | `mElementVector` | 列表的元素指针（单个值或子列表），析构时逐个删除 |

<a id="sexy-listlistener"></a>
#### Sexy::ListListener

列表事件的接收者（接口）；大小 `4`（4 字节）；源码 `SexyAppFramework/ListListener.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-listwidget"></a>
#### Sexy::ListWidget

列表控件；大小 `F8`（248 字节）；源码 `SexyAppFramework/ListWidget.h:17`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 |  |  | 继承自 [`Sexy::ScrollListener`](#sexy-scrolllistener)（只有虚表指针） |
| 8C | `int` | `mId` | 控件编号，回调监听器时传出；游戏的玩家列表为 0 |
| 90 | `Sexy::Font*` | `mFont` | 列表文字的字体（不由列表删除） |
| 94 | `Sexy::ScrollbarWidget*` | `mScrollbar` | 关联的滚动条，没有时为 NULL；本游戏没有设置 |
| 98 | `int` | `mJustify` | 文字对齐：0 左，1 居中，2 右；玩家列表为居中 |
| 9C | `std::vector<std::string>` | `mLines` | 每一行的文字 |
| AC | `std::vector<Sexy::Color>` | `mLineColors` | 每一行的文字颜色（悬停和选中的行用别的颜色） |
| C0 | `double` | `mPosition` | 滚动位置，即顶端显示的行号（可为小数） |
| C8 | `double` | `mPageSize` | 一页能显示的行数（可为小数），由控件高度和行高算出 |
| D0 | `int` | `mHiliteIdx` | 鼠标悬停的行号，-1 为没有 |
| D4 | `int` | `mSelectIdx` | 选中的行号，-1 为没有 |
| D8 | `Sexy::ListListener*` | `mListListener` | 列表监听器，点击、悬停行改变和列表移除时通知它 |
| DC | `Sexy::ListWidget*` | `mParent` | 联动列表中的上一列，没有时为 NULL；本游戏没有设置 |
| E0 | `Sexy::ListWidget*` | `mChild` | 联动列表中的下一列，增删、排序、滚动时一起处理；本游戏没有设置 |
| E4 | `bool` | `mSortFromChild` | 排序时是否先比较下一列的文字，默认为假 |
| E5 | `bool` | `mDrawOutline` | 是否画外框，默认为真 |
| E8 | `int` | `mMaxNumericPlaces` | 排序时把文字前面补 0 到这个长度，使数字按大小排，默认 0 |
| EC | `int` | `mItemHeight` | 每行高度（像素），-1 时用字体高度；玩家列表为 24 |
| F0 | `bool` | `mDrawSelectWhenHilited` | 鼠标悬停的行是否也画选中底色，默认为假 |
| F1 | `bool` | `mDoFingerWhenHilited` | 鼠标悬停在行上时是否显示手形光标，默认为真 |

<a id="sexy-memoryimage"></a>
#### Sexy::MemoryImage

内存贴图；大小 `6C`（108 字节）；源码 `SexyAppFramework/MemoryImage.h:19`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`37` 继承自 [`Sexy::Image`](#sexy-image) |
| 38 | `unsigned long*` | `mBits` | 像素数据（32 位 ARGB，宽×高个，末尾多一个校验值）；已释放或转成调色板时为 NULL |
| 3C | `int` | `mBitsChangedCount` | 像素被修改的次数，与纹理记录的次数不同时重新上传纹理 |
| 40 | `void*` | `mD3DData` | Direct3D 纹理数据（TextureData 对象），第一次用 3D 绘制时建立，之前为 NULL |
| 44 | `unsigned long` | `mD3DFlags` | 纹理选项位标志：1 少分块，2 按 64×64 分块，4 用 16 位带透明，8 用 32 位，0x1000 待修透明边缘 |
| 48 | `unsigned long*` | `mColorTable` | 调色板，256 个 ARGB 颜色；不用调色板时为 NULL |
| 4C | `unsigned char*` | `mColorIndices` | 每个像素的调色板序号（1 字节）；不用调色板时为 NULL |
| 50 | `bool` | `mForcedMode` | 透明标志是否由 SetImageMode 指定；为真时不再分析像素 |
| 51 | `bool` | `mHasTrans` | 是否有完全透明（Alpha 为 0）的像素 |
| 52 | `bool` | `mHasAlpha` | 是否有半透明（Alpha 为 1～254）的像素 |
| 53 | `bool` | `mIsVolatile` | 标记内容经常改变的图像：软件绘制时直接读像素、不建预处理数据；只有帧率等调试小图设为真 |
| 54 | `bool` | `mPurgeBits` | 是否在建立纹理（软件绘制为本机格式数据）后释放像素数据以省内存 |
| 55 | `bool` | `mWantPal` | 是否保持 8 位调色板形式，重新初始化图像时据此再转成调色板 |
| 58 | `unsigned long*` | `mNativeAlphaData` | 软件绘制用：预乘透明度并转成屏幕像素格式的数据；有调色板时只存 256 色 |
| 5C | `unsigned char*` | `mRLAlphaData` | 软件绘制用：从每个像素起向右，透明类别（全透明、不透明、半透明）相同的连续像素数，最大 255 |
| 60 | `unsigned char*` | `mRLAdditiveData` | 软件叠加绘制用：从每个像素起向右，同为黑色或同为非黑色的连续像素数，最大 255 |
| 64 | `bool` | `mBitsChanged` | 像素改动后为真，CommitBits 重新分析透明标志后清除 |
| 68 | `Sexy::SexyAppBase*` | `mApp` | 所属的程序对象 |

<a id="sexy-modalflags"></a>
#### Sexy::ModalFlags

控件遍历时的模态标志；大小 `C`（12 字节）；源码 `SexyAppFramework/Flags.h:31`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mOverFlags` | 模态控件及其上层控件用的标志位：1 更新、2 标脏、4 绘制、8 裁剪、16 鼠标、32 焦点 |
| 4 | `int` | `mUnderFlags` | 模态控件下层控件用的标志位，默认比 mOverFlags 少鼠标和焦点两位 |
| 8 | `bool` | `mIsOver` | 遍历是否已到模态控件或其上层，决定用哪组标志；没有模态控件时为 true |

<a id="sexy-mtrand"></a>
#### Sexy::MTRand

梅森旋转随机数发生器；大小 `9C4`（2500 字节）；源码 `SexyAppFramework/MTRand.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned long[624]` | `mt` | 梅森旋转随机数算法的 624 个状态数 |
| 9C0 | `int` | `mti` | 下一个要取的状态序号，达到 624 时先重新生成整组状态 |

<a id="sexy-musicinterface"></a>
#### Sexy::MusicInterface

音乐接口的基类；大小 `4`（4 字节）；源码 `SexyAppFramework/MusicInterface.h:9`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-nativedisplay"></a>
#### Sexy::NativeDisplay

屏幕像素格式；大小 `2C`（44 字节）；源码 `SexyAppFramework/NativeDisplay.h:10`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `int` | `mRGBBits` | 主表面每像素的位数，16 或 32；只写不读 |
| 8 | `unsigned long` | `mRedMask` | 显示格式中红色分量的位掩码（32 位色为 0xFF0000） |
| C | `unsigned long` | `mGreenMask` | 显示格式中绿色分量的位掩码（32 位色为 0x00FF00） |
| 10 | `unsigned long` | `mBlueMask` | 显示格式中蓝色分量的位掩码（32 位色为 0x0000FF） |
| 14 | `int` | `mRedBits` | 红色分量占的位数（32 位色为 8，565 格式为 5） |
| 18 | `int` | `mGreenBits` | 绿色分量占的位数（32 位色为 8，565 格式为 6） |
| 1C | `int` | `mBlueBits` | 蓝色分量占的位数（32 位色为 8，565 格式为 5） |
| 20 | `int` | `mRedShift` | 红色分量最低位在像素值中的位置（32 位色为 16） |
| 24 | `int` | `mGreenShift` | 绿色分量最低位在像素值中的位置（32 位色为 8） |
| 28 | `int` | `mBlueShift` | 蓝色分量最低位在像素值中的位置（32 位色为 0） |

<a id="sexy-perftimer"></a>
#### Sexy::PerfTimer

高精度计时器；大小 `18`（24 字节）；源码 `SexyAppFramework/PerfTimer.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `_LARGE_INTEGER` | `mStart` | 计时起点：启动时的高精度计数器值（QueryPerformanceCounter） |
| 8 | `double` | `mDuration` | 从启动到停止（或查询时）经过的时间，单位为毫秒 |
| 10 | `bool` | `mRunning` | 是否正在计时：启动后为 true，停止后为 false |

<a id="sexy-premodalinfo"></a>
#### Sexy::PreModalInfo

进入模态前的焦点信息；大小 `14`（20 字节）；源码 `SexyAppFramework/WidgetManager.h:29`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Widget*` | `mBaseModalWidget` | 这次设为模态的控件（如弹出的对话框） |
| 4 | `Sexy::Widget*` | `mPrevBaseModalWidget` | 在它之前的模态控件，关闭后恢复；为空表示原来没有 |
| 8 | `Sexy::Widget*` | `mPrevFocusWidget` | 在它之前拥有键盘焦点的控件，关闭后若没有焦点控件就恢复它 |
| C | `Sexy::FlagsMod` | `mPrevBelowModalFlagsMod` | 在它之前的“模态下层标志增减”设置，关闭后恢复 |

<a id="sexy-ratio"></a>
#### Sexy::Ratio

分数；大小 `8`（8 字节）；源码 `SexyAppFramework/Ratio.h:6`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mNumerator` | 约分后的分子；用作宽高比时是宽（4:3 的 4） |
| 4 | `int` | `mDenominator` | 约分后的分母；用作宽高比时是高（4:3 的 3） |

<a id="sexy-rendercommand"></a>
#### Sexy::RenderCommand

文字绘制的一条命令；大小 `38`（56 字节）；源码 `SexyAppFramework/ImageFont.h:126`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::Image*` | `mImage` | 要画的字体图层图片，为空时不画 |
| 4 | `int[2]` | `mDest` | 字符左上角的目标坐标（像素）：[0] 为 x，[1] 为 y |
| C | `int[4]` | `mSrc` | 字符在字体图片中的矩形（像素）：[0] x、[1] y、[2] 宽、[3] 高 |
| 1C | `int` | `mMode` | 绘制模式：0 普通、1 叠加，-1 沿用当前模式 |
| 20 | `Sexy::Color` | `mColor` | 绘制颜色：文字颜色乘图层的 ColorMult 再加 ColorAdd，上限 255 |
| 30 | `bool` | `mUseAlphaCorrection` | 是否做透明度校正，从字体图层复制而来；只写不读 |
| 34 | `Sexy::RenderCommand*` | `mNext` | 同一绘制次序链表中的下一条命令，为空表示结尾 |

<a id="sexy-resourcemanager"></a>
#### Sexy::ResourceManager

资源管理器；大小 `CC`（204 字节）；源码 `SexyAppFramework/ResourceManager.h:30`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `std::set<std::string,Sexy::StringLessNoCase>` | `mLoadedGroups` | 已由 TodLoadResources 载入完的资源组名（不分大小写），避免重复载入；LoadingImages 等三组不在内 |
| 10 | `std::map<std::string,Sexy::ResourceManager::BaseRes*>` | `mImageMap` | 图片资源表：资源 ID → 图片资源；动画、粒子定义中另按文件载入的图片也以图片名加进来 |
| 1C | `std::map<std::string,Sexy::ResourceManager::BaseRes*>` | `mSoundMap` | 声音资源表：资源 ID → 声音资源 |
| 28 | `std::map<std::string,Sexy::ResourceManager::BaseRes*>` | `mFontMap` | 字体资源表：资源 ID → 字体资源 |
| 34 | `Sexy::XMLParser*` | `mXMLParser` | 解析 resources.xml 用的 XML 解析器；解析结束后删除并置空 |
| 38 | `std::string` | `mError` | 第一个错误的说明文字，之后的错误不会覆盖它；开始载入资源组时清空 |
| 54 | `bool` | `mHasFailed` | 解析或载入资源时是否出过错；开始载入资源组时清为 false |
| 58 | `Sexy::SexyAppBase*` | `mApp` | 指向主程序对象的指针 |
| 5C | `std::string` | `mCurResGroup` | 当前正在解析或载入的资源组名称 |
| 78 | `std::string` | `mDefaultPath` | SetDefaults 标签设定的默认路径（末尾带 /），加在资源文件路径前面 |
| 94 | `std::string` | `mDefaultIdPrefix` | SetDefaults 标签设定的 ID 前缀（如 IMAGE_），加在资源 ID 前面 |
| B0 | `bool` | `mAllowMissingProgramResources` | 是否允许“!program”资源缺失（取用时返回空而不报错）；游戏没有开启，恒为 false |
| B1 | `bool` | `mAllowAlreadyDefinedResources` | 是否允许资源 ID 重复（重复时更新旧项）；只在重新解析文件时为 true，游戏没有用到 |
| B2 | `bool` | `mHadAlreadyDefinedError` | 刚解析的这项资源的 ID 是否已存在；每解析一项先清为 false |
| B4 | `std::map<std::string,std::list<Sexy::ResourceManager::BaseRes*>,Sexy::StringLessNoCase>` | `mResGroupMap` | 资源组表：组名（不分大小写）→ 该组的资源链表 |
| C0 | `std::list<Sexy::ResourceManager::BaseRes*>*` | `mCurResGroupList` | 指向当前资源组的资源链表；还没解析时为空 |
| C4 | `std::list<Sexy::ResourceManager::BaseRes*>::_Iterator<1>` | `mCurResGroupListItr` | 遍历当前资源组的迭代器，指向下一个要载入的资源 |

<a id="sexy-resourcemanager-baseres"></a>
#### Sexy::ResourceManager::BaseRes

资源条目的基类；大小 `6C`（108 字节）；源码 `SexyAppFramework/ResourceManager.h:41`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `Sexy::ResourceManager::ResType` | `mType` | 资源类型：0 图片、1 声音、2 字体 |
| 8 | `std::string` | `mId` | 资源 ID（已加默认前缀），如 IMAGE_TITLESCREEN |
| 24 | `std::string` | `mResGroup` | 所属资源组的名称，如 LoadingImages |
| 40 | `std::string` | `mPath` | 资源文件路径（已加默认路径）；以 ! 开头的是特殊资源，不加默认路径 |
| 5C | `std::map<std::string,std::string>` | `mXMLAttributes` | 资源标签的全部 XML 属性（属性名 → 值）；读取它的函数游戏没有调用 |
| 68 | `bool` | `mFromProgram` | 路径为“!program”时为 true：由程序提供，载入时跳过 |

<a id="sexy-resourcemanager-fontres"></a>
#### Sexy::ResourceManager::FontRes

字体资源条目；大小 `B8`（184 字节）；源码 `SexyAppFramework/ResourceManager.h:86`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`6B` 继承自 [`Sexy::ResourceManager::BaseRes`](#sexy-resourcemanager-baseres) |
| 6C | `Sexy::Font*` | `mFont` | 载入后的字体对象，为空表示还没载入 |
| 70 | `Sexy::Image*` | `mImage` | 按 mImagePath 载入的字体图片；没有指定图片时为空 |
| 74 | `std::string` | `mImagePath` | 字体图片路径（image 属性）；不为空时用该图片加描述文件建立字体 |
| 90 | `std::string` | `mTags` | 字体标签（tags 属性），以逗号或空白分隔，载入后逐个加给字体 |
| AC | `bool` | `mSysFont` | 是否系统字体（路径以“!sys:”开头） |
| AD | `bool` | `mBold` | 系统字体是否粗体（bold 属性）；不是系统字体时没有设置 |
| AE | `bool` | `mItalic` | 系统字体是否斜体（italic 属性）；不是系统字体时没有设置 |
| AF | `bool` | `mUnderline` | 系统字体是否带下划线（underline 属性）；不是系统字体时没有设置 |
| B0 | `bool` | `mShadow` | 系统字体是否画阴影（shadow 属性）；不是系统字体时没有设置 |
| B4 | `int` | `mSize` | 系统字体的字号（size 属性），单位为磅，须大于 0；不是系统字体时没有设置 |

<a id="sexy-resourcemanager-imageres"></a>
#### Sexy::ResourceManager::ImageRes

图片资源条目；大小 `110`（272 字节）；源码 `SexyAppFramework/ResourceManager.h:54`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`6B` 继承自 [`Sexy::ResourceManager::BaseRes`](#sexy-resourcemanager-baseres) |
| 6C | `Sexy::SharedImageRef` | `mImage` | 载入后的图片引用，为空表示还没载入 |
| 78 | `std::string` | `mAlphaImage` | 单独的透明度图片路径（alphaimage 属性），尺寸须与原图相同 |
| 94 | `std::string` | `mAlphaGridImage` | 各格共用的透明度图片路径（alphagrid 属性），尺寸须等于一格 |
| B0 | `std::string` | `mVariant` | 同一图片文件的变体名（variant 属性），变体名不同就各载入一份 |
| CC | `bool` | `mAutoFindAlpha` | 没有 noalpha 属性时为 true，原意是自动找透明度图片；载入时没有实际使用 |
| CD | `bool` | `mPalletize` | 是否转成 256 色调色盘（有 nopal 属性时为 false）；按资源组载入前一律改为 false |
| CE | `bool` | `mA4R4G4B4` | 3D 加速时含透明度的图片是否用 16 位 A4R4G4B4 纹理（a4r4g4b4 属性） |
| CF | `bool` | `mA8R8G8B8` | 3D 加速时不透明图片是否也用 32 位纹理（a8r8g8b8 属性），否则用 R5G6B5 |
| D0 | `bool` | `mDDSurface` | 不透明图片是否改存为 DirectDraw 表面并释放像素数据（ddsurface 属性） |
| D1 | `bool` | `mPurgeBits` | 载入后是否释放内存中的像素数据（nobits 属性；nobits3d、nobits2d 分别只在有、无 3D 加速时有效） |
| D2 | `bool` | `mMinimizeSubdivisions` | 3D 纹理是否切成尽量少的块（minsubdivide 属性） |
| D4 | `int` | `mRows` | 图片分成几行小格（rows 属性），默认 1 |
| D8 | `int` | `mCols` | 图片分成几列小格（cols 属性），默认 1 |
| DC | `unsigned long` | `mAlphaColor` | 只有透明度图、没有颜色图时填的 RGB 颜色（alphacolor 属性，十六进制），默认 0xFFFFFF |
| E0 | `Sexy::AnimInfo` | `mAnimInfo` | 图片动画信息（anim 等属性）：播放方式和每格时间；播放方式不为 none 时复制给图片 |

<a id="sexy-resourcemanager-soundres"></a>
#### Sexy::ResourceManager::SoundRes

声音资源条目；大小 `80`（128 字节）；源码 `SexyAppFramework/ResourceManager.h:76`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`6B` 继承自 [`Sexy::ResourceManager::BaseRes`](#sexy-resourcemanager-baseres) |
| 6C | `int` | `mSoundId` | 载入后的音效编号，-1 表示还没载入 |
| 70 | `double` | `mVolume` | 基础音量（volume 属性，1 为原音量）；-1 表示没有指定 |
| 78 | `int` | `mPanning` | 基础声像（pan 属性）：负数偏左、正数偏右、0 居中，单位为 0.01 分贝 |

<a id="sexy-resourcemanagerexception"></a>
#### Sexy::ResourceManagerException

资源管理器的异常；大小 `28`（40 字节）；源码 `SexyAppFramework/ResourceManager.h:209`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | 继承自 `std::exception`（只有虚表指针） |
| C | `std::string` | `what` | 找不到资源时的错误说明；游戏捕捉异常后没有读取它 |

<a id="sexy-scrolllistener"></a>
#### Sexy::ScrollListener

滚动事件的接收者（接口）；大小 `4`（4 字节）；源码 `SexyAppFramework/ScrollListener.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-sexyapp"></a>
#### Sexy::SexyApp

PopCap 游戏的应用程序类（注册、统计）；大小 `768`（1896 字节）；源码 `SexyAppFramework/SexyApp.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`63F` 继承自 [`Sexy::SexyAppBase`](#sexy-sexyappbase) |
| 640 | `Sexy::InternetManager*` | `mInternetManager` | 联网管理对象（广告清单、更新网址），构造时建立，析构时删除 |
| 644 | `Sexy::BetaSupport*` | `mBetaSupport` | Beta 测试版的登录验证对象；启动时建立，析构时删除，正式版没有用到 |
| 648 | `std::string` | `mBetaSupportSiteOverride` | 命令行 -betasite 指定的 Beta 验证服务器，为空时用 beta.popcap.com；正式版没有用到 |
| 664 | `std::string` | `mBetaSupportProdNameOverride` | Beta 验证时代替 mProdName 的产品名；没有地方设置，恒为空 |
| 680 | `std::string` | `mReferId` | 推荐来源编号，取自注册表或 partner.xml；用于默认注册网址和崩溃报告 |
| 69C | `std::string` | `mVariation` | 发行变体名，取自注册表 Variation；只用于打开注册页的函数，游戏没有调用 |
| 6B8 | `unsigned long` | `mDownloadId` | 下载编号，取自注册表 DownloadId，默认 0；只用于打开注册页的函数，游戏没有调用 |
| 6BC | `std::string` | `mRegSource` | 注册页的来源标记，恒为 ingame；只用于打开注册页的函数，游戏没有调用 |
| 6D8 | `unsigned long` | `mLastVerCheckQueryTime` | 上次检查更新的时间（Unix 时间，秒），存在注册表；没有记录时取当前时间，之后不再改变 |
| 6DC | `bool` | `mSkipAd` | 退出时是否不弹广告；屏保模式、或打开网址后要退出时为 true |
| 6DD | `bool` | `mDontUpdate` | 是否不检查更新，取自注册表或 partner.xml；游戏没有调用检查更新的函数 |
| 6E0 | `int` | `mBuildNum` | 编译编号，取自 exe 内的编译信息；1051 里恒为 0 |
| 6E4 | `std::string` | `mBuildDate` | 编译日期；mBuildNum 为 0 时不设置，所以 1051 里恒为空 |
| 700 | `std::string` | `mUserName` | 注册用户名，启动时从 popcreg.dat 或注册表读出；用于崩溃报告 |
| 71C | `std::string` | `mRegUserName` | 验证注册码用的用户名；启动验证时是空的，退出写注册表时才改为 mUserName |
| 738 | `std::string` | `mRegCode` | 注册码，启动时从 popcreg.dat 或注册表读出，用来验证是否已注册 |
| 754 | `bool` | `mIsRegistered` | 是否已注册（注册码验证通过或 partner.xml 设了 NoReg）；只影响退出时是否弹广告 |
| 755 | `bool` | `mBuildUnlocked` | partner.xml 设了 NoReg（免注册版）时为 true；只写不读 |
| 758 | `int` | `mTimesPlayed` | 游玩次数，启动时从 popcreg.dat 或注册表读出，之后不变；用于崩溃报告 |
| 75C | `int` | `mTimesExecuted` | 启动次数，从 popcreg.dat 或注册表读出，启动时加 1；没有写回，也没有用到 |
| 760 | `bool` | `mTimedOut` | 试用是否到期，恒为 false；只用于打开注册页的函数，游戏没有调用 |

<a id="sexy-sexyappbase"></a>
#### Sexy::SexyAppBase

框架的应用程序基类；大小 `640`（1600 字节）；源码 `SexyAppFramework/SexyAppBase.h:122`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | 继承自 [`Sexy::ButtonListener`](#sexy-buttonlistener)（只有虚表指针） |
| 4 |  |  | 继承自 [`Sexy::DialogListener`](#sexy-dialoglistener)（只有虚表指针） |
| 8 | `unsigned long` | `mRandSeed` | 随机种子，启动时取系统毫秒数；播放演示时改用演示文件里的值 |
| C | `std::string` | `mCompanyName` | 公司名称“PopCap”，只用在硬件加速提示框的标题 |
| 28 | `std::string` | `mFullCompanyName` | 完整公司名称，默认“PopCap Games”，用于拼出 Vista 以后系统的数据目录 |
| 44 | `std::string` | `mProdName` | 产品名称“PlantsVsZombies”，用于数据目录、互斥体名和崩溃报告 |
| 60 | `std::string` | `mTitle` | 窗口标题，默认“Plants vs. Zombies” |
| 7C | `std::string` | `mRegKey` | 注册表子键“PopCap\PlantsVsZombies”，位于 SOFTWARE\ 之下 |
| 98 | `std::string` | `mChangeDirTo` | 启动时切换到的工作目录，本作为“.”或“..”，可用 -changedir 指定 |
| B4 | `int` | `mRelaxUpdateBacklogCount` | 不追赶更新的剩余毫秒数，大于 0 时丢弃积压时间；没有代码启用，恒为 0 |
| B8 | `int` | `mPreferredX` | 窗口左上角的首选横坐标（像素），-1 表示居中；移动窗口后更新 |
| BC | `int` | `mPreferredY` | 窗口左上角的首选纵坐标（像素），mPreferredX 为 -1 时不用 |
| C0 | `int` | `mWidth` | 游戏画面宽度，800 像素，不含窗口边框 |
| C4 | `int` | `mHeight` | 游戏画面高度，600 像素，不含窗口边框 |
| C8 | `int` | `mFullscreenBits` | 全屏时的颜色位数，本作为 32 |
| D0 | `double` | `mMusicVolume` | 音乐音量，0～1，初值 0.85；静音时数值不变 |
| D8 | `double` | `mSfxVolume` | 音效音量，0～1，初值约 0.5525（0.85×0.65）；静音时数值不变 |
| E0 | `double` | `mDemoMusicVolume` | 播放演示时按 S 键静音前的音乐音量，恢复时用 |
| E8 | `double` | `mDemoSfxVolume` | 播放演示时按 S 键静音前的音效音量，恢复时用 |
| F0 | `bool` | `mNoSoundNeeded` | 是否不需要声音（不创建声音设备），始终为 false |
| F1 | `bool` | `mWantFMod` | 是否用 FMOD 播放声音，始终为 false（本作用 BASS） |
| F2 | `bool` | `mCmdLineParsed` | 命令行是否已解析 |
| F3 | `bool` | `mSkipSignatureChecks` | 是否跳过属性文件的签名检查，始终为 false |
| F4 | `bool` | `mStandardWordWrap` | 没有使用：只在构造函数里设为 true，没有读取 |
| F5 | `bool` | `mbAllowExtendedChars` | 输入框是否允许输入扩展字符（编码 128～255），始终为 true |
| F8 | `void*` | `mMutex` | 防止重复启动的互斥体句柄，名字为产品名加“Mutex” |
| FC | `bool` | `mOnlyAllowOneCopyToRun` | 是否只允许运行一个实例；为 true 时后开的实例通知前一个后退出 |
| 100 | `unsigned int` | `mNotifyGameMessage` | 实例之间通信用的窗口消息编号，后开的实例用它唤出已有窗口 |
| 104 | `Sexy::CritSect` | `mCritSect` | 没有使用：图像加锁用的是 mDDInterface 里的临界区 |
| 11C | `bool` | `mBetaValidate` | 是否验证测试版用户；为 true 时主菜单左下角显示测试版警告，始终为 false |
| 11D | `unsigned char[512]` | `mAdd8BitMaxTable` | 加法混色的饱和表：前 256 项等于下标，后 256 项都是 255 |
| 320 | `Sexy::WidgetManager*` | `mWidgetManager` | 控件管理器，分发输入并更新、绘制所有控件 |
| 324 | `std::map<int,Sexy::Dialog*>` | `mDialogMap` | 当前打开的对话框，按对话框编号索引 |
| 330 | `std::list<Sexy::Dialog*>` | `mDialogList` | 当前打开的对话框，按打开次序排列 |
| 33C | `unsigned long` | `mPrimaryThreadId` | 主线程 ID，Init 时取得，之前为 0 |
| 340 | `bool` | `mSEHOccured` | 程序是否已崩溃（发生未处理异常），为 true 时不再响应鼠标和重画 |
| 341 | `bool` | `mShutdown` | 程序是否已进入关闭流程，为 true 时主循环结束 |
| 342 | `bool` | `mExitToTop` | 要求退回最外层主循环，关闭程序时设为 true，由主循环清除 |
| 343 | `bool` | `mIsWindowed` | 是否窗口模式（设定值），存在注册表 ScreenMode |
| 344 | `bool` | `mIsPhysWindowed` | 当前窗口实际是否为窗口模式，建立窗口时设置 |
| 345 | `bool` | `mFullScreenWindow` | 是否用改桌面分辨率的方式全屏，始终为 false |
| 346 | `bool` | `mForceFullscreen` | 是否只能全屏（桌面太小或色深不符时设为 true） |
| 347 | `bool` | `mForceWindowed` | 是否只能窗口化（切换独占全屏失败时设为 true） |
| 348 | `bool` | `mInitialized` | 初始化（Init）是否已完成 |
| 349 | `bool` | `mProcessInTimer` | 没有使用：只在构造函数里清零，没有读取 |
| 34C | `unsigned long` | `mTimeLoaded` | 程序启动的时刻（系统毫秒数），用来算已运行时间 |
| 350 | `HWND__*` | `mHWnd` | 主窗口句柄 |
| 354 | `HWND__*` | `mInvisHWnd` | 隐藏窗口的句柄，交给音乐接口使用 |
| 358 | `bool` | `mIsScreenSaver` | 是否以屏幕保护程序方式运行（命令行 -screensaver） |
| 359 | `bool` | `mAllowMonitorPowersave` | 是否允许显示器省电和系统待机，始终为 true |
| 35C | `std::list<tagMSG>` | `mDeferredMessages` | 窗口收到、等主循环处理的消息队列 |
| 368 | `bool` | `mNoDefer` | 为 true 时窗口消息不排进队列，全屏弹出系统对话框期间使用 |
| 369 | `bool` | `mFullScreenPageFlip` | 全屏时是否用翻页方式输出画面，平板电脑上为 false |
| 36A | `bool` | `mTabletPC` | 是否为平板电脑系统；为 true 时输入框显示系统光标，并停用全屏翻页 |
| 36C | `Sexy::DDInterface*` | `mDDInterface` | DirectDraw 显示接口 |
| 370 | `bool` | `mAlphaDisabled` | 是否禁用透明混合（改在显存里绘图），始终为 false |
| 374 | `Sexy::MusicInterface*` | `mMusicInterface` | 音乐接口，本作为 BassMusicInterface |
| 378 | `bool` | `mReadFromRegistry` | 是否已从注册表读过设置；Shutdown 时为 true 才写回注册表 |
| 37C | `std::string` | `mRegisterLink` | 注册（购买）网页的地址，取自注册表或 partner.xml |
| 398 | `std::string` | `mProductVersion` | 产品版本字符串，取自 exe 的版本资源 |
| 3B4 | `Sexy::Image*[13]` | `mCursorImages` | 13 种指针样式的自定义图像；本作没有设置，全部为空 |
| 3E8 | `HICON__*` | `mOverrideCursor` | 强制使用的鼠标指针句柄，优先于 mCursorNum；本作没有设置，始终为空 |
| 3EC | `bool` | `mIsOpeningURL` | 是否正在打开网址 |
| 3ED | `bool` | `mShutdownOnURLOpen` | 网址打开成功后是否关闭游戏 |
| 3F0 | `std::string` | `mOpeningURL` | 正在打开的网址 |
| 40C | `unsigned long` | `mOpeningURLTime` | 开始打开网址的时刻（系统毫秒数），用来判断成功或超时 |
| 410 | `unsigned long` | `mLastTimerTime` | 上次处理计时器消息的时刻（系统毫秒数） |
| 414 | `unsigned long` | `mLastBigDelayTime` | 最近一次计时器间隔超过 500 毫秒的时刻，只用于判断网址是否打开 |
| 418 | `double` | `mUnmutedMusicVolume` | 没有使用，也没有初始化 |
| 420 | `double` | `mUnmutedSfxVolume` | 没有使用，也没有初始化 |
| 428 | `int` | `mMuteCount` | 静音计数，大于 0 时静音 |
| 42C | `int` | `mAutoMuteCount` | 静音计数中由程序自动静音（失去焦点、最小化）的次数 |
| 430 | `bool` | `mDemoMute` | 播放演示快进期间是否已自动静音 |
| 431 | `bool` | `mMuteOnLostFocus` | 失去焦点或最小化时是否自动静音，始终为 true |
| 434 | `std::set<Sexy::MemoryImage*>` | `mMemoryImageSet` | 现存的全部内存图像，重建显示时逐个恢复 |
| 440 | `std::map<std::pair<std::string,std::string>,Sexy::SharedImage>` | `mSharedImageMap` | 共享图像表，按文件名和变体名索引，带引用计数 |
| 44C | `bool` | `mCleanupSharedImages` | 是否有引用计数归零的共享图像待删除，每帧更新时检查 |
| 450 | `int` | `mNonDrawCount` | 连续更新而没有绘制的次数，达到 10 时先绘制一次 |
| 454 | `int` | `mFrameTime` | 每帧更新的时长，单位为毫秒，正常为 10，改小会加快游戏 |
| 458 | `bool` | `mIsDrawing` | 是否正在绘制，防止重入 |
| 459 | `bool` | `mLastDrawWasEmpty` | 上次绘制时画面没有变化，没有输出 |
| 45A | `bool` | `mHasPendingDraw` | 更新后是否还有画面没绘制 |
| 460 | `double` | `mPendingUpdatesAcc` | 待补做的更新次数（带小数）；本作不按刷新率更新，恒为 0 |
| 468 | `double` | `mUpdateFTimeAcc` | 累计的待更新时间，单位为毫秒，上限 200，每更新一帧减 10 |
| 470 | `unsigned long` | `mLastTimeCheck` | 上次累计更新时间的时刻（系统毫秒数） |
| 474 | `unsigned long` | `mLastTime` | 只写不读：启动、切换画面模式等时刻的系统毫秒数 |
| 478 | `unsigned long` | `mLastUserInputTick` | 只写不读：上次键盘或鼠标输入的时刻（系统毫秒数） |
| 47C | `int` | `mSleepCount` | 主循环等下一帧而休眠的次数，只在退出时输出到调试信息 |
| 480 | `int` | `mDrawCount` | 累计绘制次数 |
| 484 | `int` | `mUpdateCount` | 累计更新帧数（1 帧 = 0.01 秒） |
| 488 | `int` | `mUpdateAppState` | 主循环阶段：0 处理消息，1 更新，2 更新后处理，3 本轮完成 |
| 48C | `int` | `mUpdateAppDepth` | UpdateAppStep 的嵌套层数，决定待删控件何时可删 |
| 490 | `double` | `mUpdateMultiplier` | 更新速度倍率，正常为 1，越大越快；只有播放演示时按键会改 |
| 498 | `bool` | `mPaused` | 程序主循环是否暂停，只有播放演示时按 P 会改；不是关卡暂停 |
| 49C | `int` | `mFastForwardToUpdateNum` | 播放演示时快进到的更新帧数 |
| 4A0 | `bool` | `mFastForwardToMarker` | 播放演示时是否快进到下一个标记（M 键） |
| 4A1 | `bool` | `mFastForwardStep` | 播放演示时是否只前进一帧（N 键） |
| 4A4 | `unsigned long` | `mLastDrawTick` | 上次绘制的时刻（系统毫秒数），满 1000 毫秒没画就强制绘制 |
| 4A8 | `unsigned long` | `mNextDrawTick` | 允许下次绘制的最早时刻（系统毫秒数） |
| 4AC | `int` | `mStepMode` | 单步模式：0 关闭，1 走一步，2 停住等下一步；正常为 0 |
| 4B0 | `int` | `mCursorNum` | 当前鼠标指针样式：0 箭头，1 手形，2 抓取，3 文字，11 隐藏 |
| 4B4 | `Sexy::SoundManager*` | `mSoundManager` | 音效管理器 |
| 4B8 | `HICON__*` | `mHandCursor` | 手形指针的句柄 |
| 4BC | `HICON__*` | `mDraggingCursor` | 抓取（拖动）指针的句柄 |
| 4C0 | `std::list<Sexy::WidgetSafeDeleteInfo>` | `mSafeDeleteList` | 等待删除的控件，主循环退到登记时的层数才删除 |
| 4CC | `bool` | `mMouseIn` | 鼠标是否在游戏画面内 |
| 4CD | `bool` | `mRunning` | 主循环是否正在运行 |
| 4CE | `bool` | `mActive` | 游戏窗口是否为前台活动窗口 |
| 4CF | `bool` | `mMinimized` | 是否最小化，为 true 时不更新控件 |
| 4D0 | `bool` | `mPhysMinimized` | 窗口实际是否最小化，收到消息时立即设置 |
| 4D1 | `bool` | `mIsDisabled` | 窗口是否被禁用（例如弹出系统对话框时），禁用时不能还原窗口 |
| 4D2 | `bool` | `mHasFocus` | 是否拥有焦点（活动且没有最小化）；失去时，若 mMuteOnLostFocus 为真（默认为真）就自动静音 |
| 4D4 | `int` | `mDrawTime` | 累计绘制耗时，单位为毫秒，只在退出时输出到调试信息 |
| 4D8 | `unsigned long` | `mFPSStartTick` | 只写不读：构造时记下的系统毫秒数 |
| 4DC | `int` | `mFPSFlipCount` | 只写不读：累计重画次数 |
| 4E0 | `int` | `mFPSDirtyCount` | 只写不读：累计有画面变化的更新次数 |
| 4E4 | `int` | `mFPSTime` | 只写不读：累计绘制耗时，单位为毫秒 |
| 4E8 | `int` | `mFPSCount` | 只写不读：累计绘制次数 |
| 4EC | `bool` | `mShowFPS` | 是否在右下角显示帧率，调试按键开启后按 F3 切换 |
| 4F0 | `int` | `mShowFPSMode` | 右下角显示的内容：0 帧率，1 鼠标坐标，按 Shift+F3 切换 |
| 4F4 | `int` | `mScreenBltTime` | 最近一次把画面输出到屏幕的耗时，单位为毫秒 |
| 4F8 | `bool` | `mAutoStartLoadingThread` | 启动时是否自动开始加载；本作为 false，由标题画面启动加载 |
| 4F9 | `bool` | `mLoadingThreadStarted` | 加载线程是否已启动 |
| 4FA | `bool` | `mLoadingThreadCompleted` | 加载线程是否已完成 |
| 4FB | `bool` | `mLoaded` | 加载是否已完成（主线程确认加载线程结束后设置） |
| 4FC | `bool` | `mYieldMainThread` | 加载期间主线程是否让出处理器时间 |
| 4FD | `bool` | `mLoadingFailed` | 加载是否失败或中途要求关闭，为 true 时关闭程序 |
| 4FE | `bool` | `mCursorThreadRunning` | 光标线程是否在运行 |
| 4FF | `bool` | `mSysCursor` | 是否使用系统指针；本作不更新它，始终为 true |
| 500 | `bool` | `mCustomCursorsEnabled` | 是否启用自定义指针图像（注册表 CustomCursors），本作不起作用 |
| 501 | `bool` | `mCustomCursorDirty` | 自定义指针是否需要重画，本作始终为 false |
| 502 | `bool` | `mLastShutdownWasGraceful` | 上次运行是否正常退出（注册表 InProgress 为 0） |
| 503 | `bool` | `mIsWideWindow` | 窗口是否用宽字符（Unicode）接口建立，本作为 false |
| 504 | `bool` | `mWriteToSexyCache` | 载入的图像是否写入 SexyCache（开发用缓存），平时为 true |
| 505 | `bool` | `mSexyCacheBuffers` | 普通文件是否也经 SexyCache 读写，始终为 false |
| 508 | `int` | `mNumLoadingThreadTasks` | 加载任务总量（按预计毫秒数加权），作为进度的分母 |
| 50C | `int` | `mCompletedLoadingThreadTasks` | 已完成的加载量（按预计毫秒数加权），除以总量为进度 |
| 510 | `bool` | `mRecordingDemoBuffer` | 是否正在录制演示（命令行 -record），退出时写入演示文件 |
| 511 | `bool` | `mPlayingDemoBuffer` | 是否正在播放演示（命令行 -play），为 true 时不处理真实的鼠标键盘 |
| 512 | `bool` | `mManualShutdown` | 是否因收到关闭消息而关闭，供演示读写跳过；本作始终为 false |
| 514 | `std::string` | `mDemoPrefix` | 演示文件名的前缀，本作为“popcap” |
| 530 | `std::string` | `mDemoFileName` | 演示文件的路径，默认“popcap.dmo” |
| 54C | `Sexy::Buffer` | `mDemoBuffer` | 演示数据，按位记录输入和事件 |
| 56C | `int` | `mDemoLength` | 演示的总更新帧数，从演示文件读入 |
| 570 | `int` | `mLastDemoMouseX` | 演示中最近一次的鼠标横坐标 |
| 574 | `int` | `mLastDemoMouseY` | 演示中最近一次的鼠标纵坐标 |
| 578 | `int` | `mLastDemoUpdateCnt` | 最近一条演示命令所在的更新帧数 |
| 57C | `bool` | `mDemoNeedsCommand` | 播放演示时是否要读取下一条命令 |
| 57D | `bool` | `mDemoIsShortCmd` | 当前演示命令是否为短命令（鼠标小幅移动或鼠标按键） |
| 580 | `int` | `mDemoCmdNum` | 当前演示命令的类型编号 |
| 584 | `int` | `mDemoCmdOrder` | 只写不读：演示命令的序号，-1 表示还没有命令 |
| 588 | `int` | `mDemoCmdBitPos` | 只写不读：当前演示命令在缓冲区里的起始比特位置 |
| 58C | `bool` | `mDemoLoadingComplete` | 播放演示时是否已读到“加载完成”命令 |
| 590 | `std::map<void*,int>` | `mHandleToIntMap` | 录制或播放演示时，系统句柄到编号的对照表 |
| 59C | `int` | `mCurHandleNum` | 下一个登记的句柄要用的编号，登记后加 1 |
| 5A0 | `std::list<std::pair<std::string,int>>` | `mDemoMarkerList` | 演示标记列表，每项是名称和所在更新帧数 |
| 5AC | `bool` | `mDebugKeysEnabled` | 调试按键是否开启，按 Ctrl+Alt+D 切换 |
| 5AD | `bool` | `mEnableMaximizeButton` | 窗口是否有最大化按钮，始终为 false |
| 5AE | `bool` | `mCtrlDown` | Ctrl 键是否按下 |
| 5AF | `bool` | `mAltDown` | Alt 键是否按下 |
| 5B0 | `bool` | `mAllowAltEnter` | 是否允许按 Alt+Enter 切换全屏，始终为 true |
| 5B4 | `int` | `mSyncRefreshRate` | 显示器刷新率，单位为赫兹，限定在 60～100；不影响本作速度 |
| 5B8 | `bool` | `mVSyncUpdates` | 是否按显示器刷新率更新游戏，始终为 false |
| 5B9 | `bool` | `mVSyncBroken` | 垂直同步是否失效（刷新率不在 60～100 赫兹或更新过快），本作中没有作用 |
| 5BC | `int` | `mVSyncBrokenCount` | 垂直同步检测连续不合格的次数，满 3 次判为失效 |
| 5C0 | `unsigned long` | `mVSyncBrokenTestStartTick` | 本轮垂直同步检测开始的时刻（系统毫秒数） |
| 5C4 | `unsigned long` | `mVSyncBrokenTestUpdates` | 本轮垂直同步检测已更新的次数，满 100 次判定一次 |
| 5C8 | `bool` | `mWaitForVSync` | 窗口模式输出画面前是否等待垂直同步，存在注册表 WaitForVSync |
| 5C9 | `bool` | `mSoftVSyncWait` | 等待垂直同步时是否用休眠代替硬件等待，始终为 true |
| 5CA | `bool` | `mUserChanged3DSetting` | 本次运行是否改过 3D 加速设置，为 true 时退出时存入注册表 |
| 5CB | `bool` | `mAutoEnable3D` | 注册表没有 3D 设置时，是否按检测结果自动启用 3D 加速 |
| 5CC | `bool` | `mTest3D` | 建立显示时是否检测显卡的 3D 能力（注册表存有 3D 设置时设为 true） |
| 5D0 | `unsigned long` | `mMinVidMemory3D` | 启用 3D 加速所需的最小显存，单位为 MB，固定为 6 |
| 5D4 | `unsigned long` | `mRecommendedVidMemory3D` | 建议启用 3D 加速的显存，单位为 MB，固定为 14 |
| 5D8 | `bool` | `mWidescreenAware` | 是否支持宽屏显示和按比例缩放窗口，始终为 false |
| 5D9 | `bool` | `mWidescreenTranslate` | 绘图区比画面大时是否把画面居中，始终为 true |
| 5DC | `Sexy::TRect<int>` | `mScreenBounds` | 交给控件管理器的画面范围：居中偏移和绘图区宽高，本作为 (0,0,800,600) |
| 5EC | `bool` | `mEnableWindowAspect` | 是否强制窗口使用 mWindowAspect 的宽高比，始终为 false |
| 5F0 | `Sexy::Ratio` | `mWindowAspect` | 窗口宽高比，固定为 4:3 |
| 5F8 | `std::map<std::string,std::wstring>` | `mStringProperties` | 字符串属性表，按名称索引，含 partner.xml 和 LawnStrings.txt 的文字 |
| 604 | `std::map<std::string,bool>` | `mBoolProperties` | 布尔属性表，按名称索引，取自 partner.xml |
| 610 | `std::map<std::string,int>` | `mIntProperties` | 整数属性表，按名称索引，取自 partner.xml |
| 61C | `std::map<std::string,double>` | `mDoubleProperties` | 双精度属性表，按名称索引，取自 partner.xml；没有代码读取 |
| 628 | `std::map<std::string,std::vector<std::string>>` | `mStringVectorProperties` | 字符串数组属性表，按名称索引，取自 partner.xml；没有代码读取 |
| 634 | `Sexy::ResourceManager*` | `mResourceManager` | 资源管理器，按 resources.xml 载入图片、声音、字体 |
| 638 | `long` | `mOldWndProc` | 没有使用：只在构造函数里清零，没有读取 |

<a id="sexy-sexyautoperf"></a>
#### Sexy::SexyAutoPerf

作用域内自动计时；大小 `8`（8 字节）；源码 `SexyAppFramework/PerfTimer.h:50`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `const char*` | `mName` | 性能计时项目的名称，开始和停止计时时用来对应；正式版没有建立这种对象 |
| 4 | `bool` | `mIsStarted` | 是否正在计时；析构时仍为 true 就自动停止计时 |

<a id="sexy-sexycache"></a>
#### Sexy::SexyCache

和 SexyCache 服务通信的贴图缓存；大小 `38`（56 字节）；源码 `SexyAppFramework/SexyCache.h:35`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::CritSect` | `mCritSect` | 保护 mAllocDataMap 的临界区 |
| 18 | `Sexy::SexyCacheData` | `mSexyCacheData` | 外部缓存工具 SexyCache.exe 的信息，构造时从共享内存复制一次 |
| 28 | `unsigned int` | `mSexyCacheMessage` | 向 SexyCache.exe 发请求用的窗口消息编号；0 表示没有连接，平时都是 0 |
| 2C | `std::map<void*,void*>` | `mAllocDataMap` | 共享内存数据的地址到文件映射句柄的对照表，释放时用来查找 |

<a id="sexy-sexycachedata"></a>
#### Sexy::SexyCacheData

SexyCache 的一块共享内存；大小 `10`（16 字节）；源码 `SexyAppFramework/SexyCache.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mVersion` | SexyCache.exe 提供的版本号；游戏只复制，没有读取 |
| 4 | `HWND__*` | `mHWnd` | SexyCache.exe 的窗口句柄，缓存请求都发给它 |
| 8 | `int` | `mCachedItemCount` | 缓存中的项目数，由 SexyCache.exe 提供；游戏没有读取 |
| C | `int` | `mCacheSize` | 缓存的大小，由 SexyCache.exe 提供；游戏没有读取 |

<a id="sexy-sexymatrix3"></a>
#### Sexy::SexyMatrix3

3×3 矩阵；大小 `24`（36 字节）；源码 `SexyAppFramework/SexyMatrix.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float[3][3]` | `m` | 3×3 变换矩阵 m[行][列]，与 m00～m22 是同一块内存 |
| 0 | `float` | `m00` | 原 x 对新 x 的系数：X 方向缩放，或旋转角的余弦 |
| 4 | `float` | `m01` | 原 y 对新 x 的系数：旋转或倾斜分量 |
| 8 | `float` | `m02` | X 方向的平移量，单位像素 |
| C | `float` | `m10` | 原 x 对新 y 的系数：旋转或倾斜分量 |
| 10 | `float` | `m11` | 原 y 对新 y 的系数：Y 方向缩放，或旋转角的余弦 |
| 14 | `float` | `m12` | Y 方向的平移量，单位像素 |
| 18 | `float` | `m20` | 齐次坐标行，二维变换时为 0 |
| 1C | `float` | `m21` | 齐次坐标行，二维变换时为 0 |
| 20 | `float` | `m22` | 齐次坐标行，二维变换时为 1 |

<a id="sexy-sexyvector2"></a>
#### Sexy::SexyVector2

二维向量；大小 `8`（8 字节）；源码 `SexyAppFramework/SexyVector.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `x` | X 分量 |
| 4 | `float` | `y` | Y 分量 |

<a id="sexy-sexyvector3"></a>
#### Sexy::SexyVector3

三维向量；大小 `C`（12 字节）；源码 `SexyAppFramework/SexyVector.h:51`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `x` | X 分量 |
| 4 | `float` | `y` | Y 分量 |
| 8 | `float` | `z` | Z 分量；做二维变换时填 1，使平移生效 |

<a id="sexy-sharedimage"></a>
#### Sexy::SharedImage

共享贴图和引用计数；大小 `8`（8 字节）；源码 `SexyAppFramework/SharedImage.h:13`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::DDImage*` | `mImage` | 被共享的图像；加载失败时为空 |
| 4 | `int` | `mRefCount` | 引用计数；变为 0 的图像之后由程序统一删除 |

<a id="sexy-sharedimageref"></a>
#### Sexy::SharedImageRef

对共享贴图的引用；大小 `C`（12 字节）；源码 `SexyAppFramework/SharedImage.h:24`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::SharedImage*` | `mSharedImage` | 引用的共享图像，持有期间计入它的引用计数；没有则为空 |
| 4 | `Sexy::MemoryImage*` | `mUnsharedImage` | 不共享的图像；不为空时优先使用它 |
| 8 | `bool` | `mOwnsUnshared` | 是否拥有 mUnsharedImage；为 true 时释放引用会一并删除它 |

<a id="sexy-slider"></a>
#### Sexy::Slider

滑条控件；大小 `B8`（184 字节）；源码 `SexyAppFramework/Slider.h:11`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`87` 继承自 [`Sexy::Widget`](#sexy-widget) |
| 88 | `Sexy::SliderListener*` | `mListener` | 监听者，拖动改变数值时和松开鼠标时调用它的 SliderVal |
| 90 | `double` | `mVal` | 当前值，范围 0.0～1.0，决定滑块头的位置 |
| 98 | `int` | `mId` | 滑块编号，通知监听者时一并传回 |
| 9C | `Sexy::Image*` | `mTrackImage` | 滑轨图像，分成三等份：两端各画一份，中间一份重复铺满 |
| A0 | `Sexy::Image*` | `mThumbImage` | 滑块头（可拖动部分）的图像 |
| A4 | `bool` | `mDragging` | 是否正在拖动滑块头 |
| A8 | `int` | `mRelX` | 按下时鼠标与滑块头左边缘的横向距离，横向滑块拖动时用 |
| AC | `int` | `mRelY` | 按下时鼠标与滑块头上边缘的纵向距离，纵向滑块拖动时用 |
| B0 | `bool` | `mHorizontal` | 是否为横向滑块，false 为纵向；默认 true |

<a id="sexy-sliderlistener"></a>
#### Sexy::SliderListener

滑条事件的接收者（接口）；大小 `4`（4 字节）；源码 `SexyAppFramework/SliderListener.h:7`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-soundinstance"></a>
#### Sexy::SoundInstance

音效实例的基类；大小 `4`（4 字节）；源码 `SexyAppFramework/SoundInstance.h:10`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-soundmanager"></a>
#### Sexy::SoundManager

音效管理器的基类；大小 `4`（4 字节）；源码 `SexyAppFramework/SoundManager.h:15`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |

<a id="sexy-span"></a>
#### Sexy::Span

水平线段（填充用）；大小 `C`（12 字节）；源码 `SexyAppFramework/Image.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mY` | 多边形填充时一段水平线所在的行（Y 坐标） |
| 4 | `int` | `mX` | 这段水平线最左边像素的 X 坐标 |
| 8 | `int` | `mWidth` | 这段水平线的长度，单位像素 |

<a id="sexy-swhelper-swdiffuse"></a>
#### Sexy::SWHelper::SWDiffuse

软件光栅化的漫反射颜色；大小 `10`（16 字节）；源码 `SexyAppFramework/SWTri.h:37`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `unsigned int` | `a` | 整体颜色的不透明度（0～255），取自绘制颜色 |
| 4 | `unsigned int` | `r` | 整体颜色的红色分量（0～255），取自绘制颜色 |
| 8 | `unsigned int` | `g` | 整体颜色的绿色分量（0～255），取自绘制颜色 |
| C | `unsigned int` | `b` | 整体颜色的蓝色分量（0～255），取自绘制颜色 |

<a id="sexy-swhelper-swtextureinfo"></a>
#### Sexy::SWHelper::SWTextureInfo

软件光栅化的贴图信息；大小 `1C`（28 字节）；源码 `SexyAppFramework/SWTri.h:29`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `const unsigned int*` | `pTexture` | 纹理像素数据的指针，每像素 32 位 ARGB |
| 4 | `unsigned int` | `vShift` | 16 减去纹理宽度的 log2（取整）；算出后没有使用 |
| 8 | `unsigned int` | `uMask` | （纹理宽度 - 1）左移 16 位；算出后没有使用 |
| C | `unsigned int` | `vMask` | （纹理高度 - 1）左移 16 位；算出后没有使用 |
| 10 | `int` | `pitch` | 纹理每行的像素数，等于图片宽度 |
| 14 | `unsigned int` | `endpos` | 纹理的像素总数（宽 × 高），取样位置超出时颜色取 0 |
| 18 | `int` | `height` | 纹理高度（像素），线性过滤时用来判断是否最后一行 |

<a id="sexy-swhelper-swvertex"></a>
#### Sexy::SWHelper::SWVertex

软件光栅化的顶点（定点数）；大小 `20`（32 字节）；源码 `SexyAppFramework/SWTri.h:23`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `x` | 顶点横坐标（像素），16.16 定点数 |
| 4 | `int` | `y` | 顶点纵坐标（像素），16.16 定点数 |
| 8 | `int` | `a` | 顶点颜色的不透明度（0～255），16.16 定点数；有顶点颜色时才设置 |
| C | `int` | `r` | 顶点颜色的红色分量（0～255），16.16 定点数；有顶点颜色时才设置 |
| 10 | `int` | `g` | 顶点颜色的绿色分量（0～255），16.16 定点数；有顶点颜色时才设置 |
| 14 | `int` | `b` | 顶点颜色的蓝色分量（0～255），16.16 定点数；有顶点颜色时才设置 |
| 18 | `int` | `u` | 纹理横坐标（像素），16.16 定点数；有纹理时才设置 |
| 1C | `int` | `v` | 纹理纵坐标（像素），16.16 定点数；有纹理时才设置 |

<a id="sexy-swhelper-xyzstruct"></a>
#### Sexy::SWHelper::XYZStruct

软件光栅化的输入顶点；大小 `14`（20 字节）；源码 `SexyAppFramework/SWTri.h:14`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `mX` | 顶点在目标图上的横坐标（像素） |
| 4 | `float` | `mY` | 顶点在目标图上的纵坐标（像素） |
| 8 | `float` | `mU` | 纹理横坐标，0～1 对应整张图片的宽 |
| C | `float` | `mV` | 纹理纵坐标，0～1 对应整张图片的高 |
| 10 | `long` | `mDiffuse` | 顶点颜色 0xAARRGGBB；三角形三个顶点都为 0 表示没有顶点颜色 |

<a id="sexy-sysfont"></a>
#### Sexy::SysFont

Windows 字体；大小 `20`（32 字节）；源码 `SexyAppFramework/SysFont.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`13` 继承自 [`Sexy::Font`](#sexy-font) |
| 14 | `HFONT__*` | `mHFont` | Windows 字体句柄，画字和量宽度时使用，析构时删除 |
| 18 | `Sexy::SexyAppBase*` | `mApp` | 主程序对象，用它的窗口取得绘图设备环境（DC） |
| 1C | `bool` | `mDrawShadow` | 是否在文字右下方 1 像素处加画黑色阴影 |
| 1D | `bool` | `mSimulateBold` | 是否右移 1 像素再画一次文字，模拟粗体 |

<a id="sexy-tpoint-int"></a>
#### Sexy::TPoint\<int>

整数点；大小 `8`（8 字节）；源码 `SexyAppFramework/Point.h:9`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mX` | X 坐标 |
| 4 | `int` | `mY` | Y 坐标 |

<a id="sexy-transform"></a>
#### Sexy::Transform

平移、旋转和缩放的组合；大小 `44`（68 字节）；源码 `SexyAppFramework/SexyMatrix.h:61`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `Sexy::SexyTransform2D` | `mMatrix` | 合成好的变换矩阵，由 GetMatrix 返回，需要时才计算 |
| 24 | `bool` | `mNeedCalcMatrix` | 参数改过、下次取矩阵时要重新计算 mMatrix |
| 25 | `bool` | `mComplex` | 变换不能只用平移加一次旋转或缩放表示时为 true，之后直接乘进 mMatrix |
| 26 | `bool` | `mHaveRot` | 是否做过旋转；为 true 时计算矩阵才用 mRot |
| 27 | `bool` | `mHaveScale` | 是否做过缩放；为 true 时计算矩阵才用 mScaleX、mScaleY |
| 28 | `float` | `mTransX1` | 旋转或缩放之前的 X 平移量，单位像素 |
| 2C | `float` | `mTransY1` | 旋转或缩放之前的 Y 平移量，单位像素 |
| 30 | `float` | `mTransX2` | 旋转或缩放之后的 X 平移量，单位像素 |
| 34 | `float` | `mTransY2` | 旋转或缩放之后的 Y 平移量，单位像素 |
| 38 | `float` | `mScaleX` | X 方向缩放倍数，1 为原大小，-1 为左右翻转 |
| 3C | `float` | `mScaleY` | Y 方向缩放倍数，1 为原大小 |
| 40 | `float` | `mRot` | 旋转角度，单位弧度，画面上逆时针为正 |

<a id="sexy-trect-int"></a>
#### Sexy::TRect\<int>

整数矩形；大小 `10`（16 字节）；源码 `SexyAppFramework/Rect.h:12`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mX` | 左边界的 X 坐标 |
| 4 | `int` | `mY` | 上边界的 Y 坐标 |
| 8 | `int` | `mWidth` | 宽度；右边界 mX + mWidth 不算在矩形内 |
| C | `int` | `mHeight` | 高度；下边界 mY + mHeight 不算在矩形内 |

<a id="sexy-trivertex"></a>
#### Sexy::TriVertex

带贴图坐标的顶点；大小 `14`（20 字节）；源码 `SexyAppFramework/TriVertex.h:9`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `float` | `x` | 顶点的 X 坐标，单位像素；绘制时再加上绘图的平移量 |
| 4 | `float` | `y` | 顶点的 Y 坐标，单位像素；绘制时再加上绘图的平移量 |
| 8 | `float` | `u` | 贴图的横向坐标，0～1 对应图像从左到右 |
| C | `float` | `v` | 贴图的纵向坐标，0～1 对应图像从上到下 |
| 10 | `unsigned long` | `color` | 顶点颜色（ARGB）；0 表示使用绘制函数传入的颜色 |

<a id="sexy-widget"></a>
#### Sexy::Widget

控件的基类；大小 `88`（136 字节）；源码 `SexyAppFramework/Widget.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`53` 继承自 [`Sexy::WidgetContainer`](#sexy-widgetcontainer) |
| 54 | `bool` | `mVisible` | 是否可见；false 时不绘制也不接收鼠标，但仍会更新 |
| 55 | `bool` | `mMouseVisible` | 是否接收鼠标；false 时鼠标穿过它落到下面的部件，子部件不受影响 |
| 56 | `bool` | `mDisabled` | 是否禁用；禁用后不响应鼠标，并失去键盘焦点 |
| 57 | `bool` | `mHasFocus` | 当前是否持有键盘焦点 |
| 58 | `bool` | `mIsDown` | 鼠标键是否在本部件上按下且还没松开 |
| 59 | `bool` | `mIsOver` | 鼠标是否停在本部件上 |
| 5A | `bool` | `mHasTransparencies` | 是否有透明部分；决定重绘时要不要连它下面的部件一起重绘 |
| 5C | `std::vector<Sexy::Color>` | `mColors` | 部件用的颜色表，各下标的含义由部件类型决定（如按钮的文字色、边框色、底色） |
| 6C | `Sexy::Insets` | `mMouseInsets` | 鼠标有效区域左、上、右、下各向内缩的像素数；游戏从不设置，全为 0 |
| 7C | `bool` | `mDoFinger` | 鼠标移到部件上时是否把光标变成手形 |
| 7D | `bool` | `mWantsFocus` | 被鼠标点击时是否取得键盘焦点；游戏从不设置，恒为 false |
| 80 | `Sexy::Widget*` | `mTabPrev` | 按 Shift+Tab 时焦点移到的部件；游戏从不设置，恒为空 |
| 84 | `Sexy::Widget*` | `mTabNext` | 按 Tab 时焦点移到的部件；游戏从不设置，恒为空 |

<a id="sexy-widgetcontainer"></a>
#### Sexy::WidgetContainer

控件容器；大小 `54`（84 字节）；源码 `SexyAppFramework/WidgetContainer.h:18`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `std::list<Sexy::Widget*>` | `mWidgets` | 子部件列表，按从底层到顶层的次序排列 |
| 10 | `Sexy::WidgetManager*` | `mWidgetManager` | 所属的部件管理器；没有加入管理器时为空 |
| 14 | `Sexy::WidgetContainer*` | `mParent` | 父容器；没有加入容器时为空，WidgetManager 自身也为空 |
| 18 | `bool` | `mUpdateIteratorModified` | 更新子部件途中当前项被移除或改变次序时为 true，避免跳过部件 |
| 1C | `std::list<Sexy::Widget*>::_Iterator<1>` | `mUpdateIterator` | 更新子部件时遍历到的位置 |
| 24 | `unsigned long` | `mLastWMUpdateCount` | 上次更新时管理器的 mUpdateCnt，保证一帧只更新一次 |
| 28 | `int` | `mUpdateCnt` | 已更新的次数，每次 WidgetContainer::Update 加 1，通常是每 0.01 秒一次；游戏暂停时，界面一般仍在更新 |
| 2C | `bool` | `mDirty` | 是否需要重绘，画完后变为 false |
| 30 | `int` | `mX` | 左上角相对父容器的 X 坐标，单位像素，向右为正；Board 的平时为 0，镜头移动和震动时改变 |
| 34 | `int` | `mY` | 左上角相对父容器的 Y 坐标，单位像素，向下为正；Board 的平时为 0，震动时改变 |
| 38 | `int` | `mWidth` | 部件宽度，单位像素 |
| 3C | `int` | `mHeight` | 部件高度，单位像素 |
| 40 | `bool` | `mHasAlpha` | 是否半透明；为 true 时重绘它要连同下面的部件一起重绘 |
| 41 | `bool` | `mClip` | 绘制时是否只画在自身矩形内，默认 true；战斗画面等设为 false |
| 44 | `Sexy::FlagsMod` | `mWidgetFlagsMod` | 对自身和子部件标志位的增删；游戏从不设置，全为 0 |
| 4C | `int` | `mPriority` | 绘制优先级，高于待画的叠加层时先画完叠加层；对话框为 1，其余为 0 |
| 50 | `int` | `mZOrder` | 在同一容器中的层次，大的在上；游戏从不设置，恒为 0 |

<a id="sexy-widgetmanager"></a>
#### Sexy::WidgetManager

控件管理器；大小 `1FC`（508 字节）；源码 `SexyAppFramework/WidgetManager.h:42`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`53` 继承自 [`Sexy::WidgetContainer`](#sexy-widgetcontainer) |
| 54 | `Sexy::Widget*` | `mDefaultTab` | 按 Ctrl+Tab 时接收这个按键的部件；游戏从不设置，恒为空 |
| 58 | `Sexy::Graphics*` | `mCurG` | 正在绘制时使用的 Graphics，画完设为空 |
| 5C | `Sexy::SexyAppBase*` | `mApp` | 指向主程序对象（LawnApp） |
| 60 | `Sexy::MemoryImage*` | `mImage` | 绘制目标，即显示接口的屏幕图像；重建显示设备期间为空 |
| 64 | `Sexy::MemoryImage*` | `mTransientImage` | 没有使用，构造函数也不初始化 |
| 68 | `bool` | `mLastHadTransients` | 只在构造函数里设为 false，没有读取 |
| 6C | `Sexy::Widget*` | `mPopupCommandWidget` | 弹出式部件，在它外面点击就移除；游戏从不设置，恒为空 |
| 70 | `std::vector<std::pair<Sexy::Widget*,int>>` | `mDeferredOverlayWidgets` | 等待延后绘制叠加层的部件和优先级；游戏没有部件使用，总是空的 |
| 80 | `int` | `mMinDeferredOverlayPriority` | 待画叠加层中最小的优先级；没有待画的为 0x7FFFFFFF |
| 84 | `bool` | `mHasFocus` | 游戏窗口是否有焦点（在前台且没有最小化） |
| 88 | `Sexy::Widget*` | `mFocusWidget` | 持有键盘焦点的部件，按键和滚轮消息发给它；没有则为空 |
| 8C | `Sexy::Widget*` | `mLastDownWidget` | 鼠标按住的部件，松开全部按键后为空 |
| 90 | `Sexy::Widget*` | `mOverWidget` | 鼠标当前所在的部件，没有则为空 |
| 94 | `Sexy::Widget*` | `mBaseModalWidget` | 当前的模态对话框，它下面的部件收不到鼠标；没有则为空 |
| 98 | `Sexy::FlagsMod` | `mLostFocusFlagsMod` | 游戏窗口失去焦点时对 mWidgetFlags 的增删；从不设置，全为 0 |
| A0 | `Sexy::FlagsMod` | `mBelowModalFlagsMod` | 对模态对话框下面的部件标志位的增删 |
| A8 | `Sexy::FlagsMod` | `mDefaultBelowModalFlagsMod` | 打开模态对话框时默认的增删：去掉接收鼠标和焦点的标志 |
| B0 | `std::list<Sexy::PreModalInfo>` | `mPreModalInfoList` | 各个模态对话框打开前的模态部件、焦点和标志，关闭时用来恢复 |
| BC | `Sexy::TRect<int>` | `mMouseDestRect` | 换算鼠标坐标的目标矩形，即游戏画面的坐标范围 |
| CC | `Sexy::TRect<int>` | `mMouseSourceRect` | 换算鼠标坐标的来源矩形，即游戏画面在窗口中的位置和大小 |
| DC | `bool` | `mMouseIn` | 鼠标是否在游戏窗口内，暂停时也更新 |
| E0 | `int` | `mLastMouseX` | 鼠标当前的 X 坐标（游戏坐标），暂停时也更新，离开窗口后不变 |
| E4 | `int` | `mLastMouseY` | 鼠标当前的 Y 坐标（游戏坐标），暂停时也更新，离开窗口后不变 |
| E8 | `int` | `mDownButtons` | 按住的鼠标键：1=左键，2=右键，4=中键，可相加；按住的部件失效时提前清零 |
| EC | `int` | `mActualDownButtons` | 实际按住的鼠标键，取值同 mDownButtons；只在松开按键或窗口失去焦点时清除 |
| F0 | `int` | `mLastInputUpdateCnt` | 最近一次鼠标或键盘输入时的 mUpdateCnt；只写不读 |
| F4 | `bool[255]` | `mKeyDown` | 各个按键是否按住，下标是虚拟键码 |
| 1F4 | `int` | `mLastDownButtonId` | 最后按下的鼠标键：1=左键，-1=右键，2=中键，0=还没按过；只写不读 |
| 1F8 | `int` | `mWidgetFlags` | 部件的基本标志：更新、绘制、裁剪、接收鼠标和焦点全部打开，恒为 61 |

<a id="sexy-widgetsafedeleteinfo"></a>
#### Sexy::WidgetSafeDeleteInfo

等待安全删除的控件；大小 `8`（8 字节）；源码 `SexyAppFramework/SexyAppBase.h:35`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mUpdateAppDepth` | 登记时主循环的嵌套层数，回到这一层或更外层时才删除 |
| 4 | `Sexy::Widget*` | `mWidget` | 等待安全删除的部件 |

<a id="sexy-wininethttptransfer"></a>
#### Sexy::WinInetHTTPTransfer

用 WinInet 的 HTTP 传输；大小 `1A4`（420 字节）；源码 `SexyAppFramework/WinInetHTTPTransfer.h:19`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `vftable*` | `vftable` | 虚表指针 |
| 4 | `std::string` | `mSpecifiedBaseURL` | 调用 Get 时设为空字符串，没有读取 |
| 20 | `std::string` | `mSpecifiedRelURL` | 调用 Get 时存入的网址，只写不读 |
| 3C | `std::string` | `mURL` | 正在下载的完整网址，下面几项由它拆出 |
| 58 | `std::string` | `mProto` | 网址中 :// 前的协议名；为 https 时使用加密连接 |
| 74 | `std::string` | `mUserName` | 网址中 @ 前的用户名，没有则为空 |
| 90 | `std::string` | `mUserPass` | 网址中 @ 前、冒号后的密码，没有则为空 |
| AC | `std::string` | `mHost` | 要连接的服务器主机名 |
| C8 | `int` | `mPort` | 端口号：https 为 443，其余为 80，网址中写明的优先 |
| CC | `std::string` | `mPath` | 网址中主机名之后从 / 开始的部分，含参数 |
| E8 | `std::string` | `mAction` | HTTP 请求方法；正式版只会设为 GET |
| 104 | `std::string` | `mUserAgent` | 请求的 User-Agent，固定为 Mozilla/4.0 (compatible; Opera 4.0) |
| 120 | `std::string` | `mPostContentType` | POST 请求的 Content-Type 头；GET 时为空，正式版不用 |
| 13C | `std::string` | `mPostData` | POST 请求的正文；GET 时为空，正式版不用 |
| 158 | `_iobuf*` | `mFP` | 接收内容要写入的文件；正式版没有代码打开它，始终为空 |
| 15C | `bool` | `mUsingFile` | 收到的内容是否写入 mFP 而不是 mContent；正式版始终为 false |
| 160 | `std::string` | `mContent` | 已收到的内容 |
| 17C | `int` | `mContentLength` | 只清零，没有读取 |
| 180 | `int` | `mCurContentLength` | 只清零，没有读取 |
| 184 | `bool` | `mTransferPending` | 传输是否进行中；WaitFor 等它变为 false |
| 185 | `bool` | `mThreadRunning` | 下载线程是否在运行；析构时等它结束 |
| 186 | `bool` | `mExiting` | 为 true 时下载线程退出循环：收完、出错或中止时设置 |
| 187 | `bool` | `mAborted` | 是否被中止或连接失败；为 true 时结果设为 6（中止） |
| 188 | `Sexy::WinInetHTTPTransfer::EResult` | `mResult` | 结果：0=完成，1=未开始，2=进行中，3=找不到（404），4=HTTP 错误，6=中止，8=网址无效，10=连接中断，11=内部错误 |
| 18C | `_RTL_CRITICAL_SECTION` | `mFileCritSection` | 读写 mFP 时使用的临界区 |

<a id="sexy-xmlelement"></a>
#### Sexy::XMLElement

XML 里的一个元素；大小 `A4`（164 字节）；源码 `SexyAppFramework/XMLParser.h:28`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 | `int` | `mType` | 元素类型：0=无，1=开始标签，2=结束标签，3=文字内容，4=\<? ?> 指令，5=注释 |
| 4 | `std::string` | `mSection` | 读到它之前所在的标签路径，各层用 / 分隔；只写不读 |
| 20 | `std::string` | `mValue` | 标签名、指令名或文字内容，已还原 `&amp;` 等转义 |
| 3C | `std::string` | `mValueEncoded` | mValue 还原转义之前的原文；只写不读 |
| 58 | `std::string` | `mInstruction` | \<? ?> 指令的参数或注释的文字；游戏没有使用 |
| 74 | `std::map<std::string,std::string>` | `mAttributes` | 开始标签的属性表（名称→值），已还原转义 |
| 80 | `std::map<std::string,std::string>` | `mAttributesEncoded` | 同 mAttributes，保存还原转义之前的原文；只有解析器自己用 |
| 8C | `std::list<std::_Tree<std::_Tmap_traits<std::string,std::string,0>>::iterator>` | `mAttributeIteratorList` | 指向 mAttributes 各项的迭代器，按属性在文件中的先后排列；没有读取 |
| 98 | `std::list<std::_Tree<std::_Tmap_traits<std::string,std::string,0>>::iterator>` | `mAttributeEncodedIteratorList` | 指向 mAttributesEncoded 各项的迭代器，按先后排列；没有读取 |

<a id="sexy-xmlparser"></a>
#### Sexy::XMLParser

XML 解析器；大小 `7C`（124 字节）；源码 `SexyAppFramework/XMLParser.h:57`。

| 偏移 | 类型 | 名字 | 说明 |
|---|---|---|---|
| 0 |  |  | `0`～`1F` 继承自 [`Sexy::EncodingParser`](#sexy-encodingparser) |
| 20 | `std::string` | `mFileName` | 正在解析的 XML 文件路径，用于报错信息；从字符串解析时不设置 |
| 3C | `std::string` | `mErrorText` | 解析出错时的错误信息，没有出错时为空 |
| 58 | `int` | `mLineNum` | 当前解析到的行号，从 1 开始，用于报错定位；文件打不开时为 0 |
| 5C | `bool` | `mHasFailed` | 解析是否已失败，出错时变为 true |
| 5D | `bool` | `mAllowComments` | 是否把注释（\<!-- -->）当作元素返回；恒为 false，注释直接跳过 |
| 60 | `std::string` | `mSection` | 当前所在的元素路径，各层元素名用 / 连接，元素结束时去掉最后一层 |

## 枚举

值取自一般版（ML4）的源码。编译以后只剩下数值，所以名字只能间接查证，见[数据说明](../../docs/address-tables/data/README.zh-CN.md#内存表的说明)。标明「位」的枚举可以相加。`CreditLayer` 例外：源码没有写它的数值，表里写的是测试版 0.9.9.1029 的记录。

### 游戏的枚举

| 枚举 | 值的个数 | 说明 |
|---|---|---|
| [`AdviceType`](#advicetype) | 68 | 提示的编号 |
| [`AlmanacPage`](#almanacpage) | 3 | 图鉴的页 |
| [`AttachmentID`](#attachmentid) | 1 | 附件的编号（只有空值，其余由 DataArray 分配） |
| [`AwardType`](#awardtype) | 5 | 奖励界面的种类 |
| [`BackgroundType`](#backgroundtype) | 10 | 场地背景 |
| [`BeghouledUpgrade`](#beghouledupgrade) | 4 | 宝石迷阵的升级 |
| [`BoardResult`](#boardresult) | 7 | 关卡结果 |
| [`BossPart`](#bosspart) | 5 | 僵王博士的绘制部分 |
| [`ChallengePage`](#challengepage) | 5 | 选择界面的页 |
| [`ChallengeState`](#challengestate) | 15 | 小游戏的状态 |
| [`ChosenSeedState`](#chosenseedstate) | 5 | 选卡界面里卡片的状态 |
| [`CoinID`](#coinid) | 1 | 掉落物的编号（只有空值） |
| [`CoinMotion`](#coinmotion) | 7 | 掉落物的运动方式 |
| [`CoinType`](#cointype) | 28 | 掉落物的种类 |
| [`CrazyDaveState`](#crazydavestate) | 7 | 戴夫的状态 |
| [`CreditBrainType`](#creditbraintype) | 6 | 制作人员名单里脑子的样式 |
| [`CreditLayer`](#creditlayer) | 3 | 制作人员名单的绘制图层 |
| [`CreditsPhase`](#creditsphase) | 4 | 制作人员名单的阶段 |
| [`CreditWordType`](#creditwordtype) | 5 | 制作人员名单里歌词的种类 |
| [`CursorType`](#cursortype) | 18 | 鼠标上拿的东西 |
| [`DamageFlags`](#damageflags) | 6 | 伤害标志（位） |
| [`DamageRangeFlags`](#damagerangeflags) | 8 | 能打到哪些目标（位） |
| [`DebugTextMode`](#debugtextmode) | 5 | 调试文字的种类 |
| [`Dialogs`](#dialogs) | 52 | 对话的编号 |
| [`DrawStringJustification`](#drawstringjustification) | 6 | 文字的对齐方式 |
| [`DrawVariation`](#drawvariation) | 19 | 植物的外观变体 |
| [`FogLayers`](#foglayers) | 4 | 雾的绘制图层 |
| [`GameMode`](#gamemode) | 74 | 游戏模式 |
| [`GameObjectType`](#gameobjecttype) | 22 | 鼠标点中的物体种类 |
| [`GameScenes`](#gamescenes) | 8 | 当前界面 |
| [`GardenType`](#gardentype) | 4 | 禅境花园的场地 |
| [`GraveStoneLayers`](#gravestonelayers) | 10 | 墓碑的绘制图层 |
| [`GridItemState`](#griditemstate) | 30 | 场地物品的状态 |
| [`GridItemType`](#griditemtype) | 13 | 场地物品的种类 |
| [`GridSquareType`](#gridsquaretype) | 5 | 格子的种类 |
| [`HelmType`](#helmtype) | 10 | 一类防具（头上） |
| [`InGameButtons`](#ingamebuttons) | 2 | 战场上按钮的编号 |
| [`LawnMowerState`](#lawnmowerstate) | 4 | 小推车的状态 |
| [`LawnMowerType`](#lawnmowertype) | 5 | 小推车的种类 |
| [`MagnetItemType`](#magnetitemtype) | 22 | 磁力菇吸到的物品 |
| [`MessageStyle`](#messagestyle) | 18 | 提示文字的样式 |
| [`MowerHeight`](#mowerheight) | 4 | 小推车的高度状态 |
| [`MusicBurstState`](#musicburststate) | 4 | 音乐高潮段的状态 |
| [`MusicDrumsState`](#musicdrumsstate) | 5 | 音乐鼓点的状态 |
| [`MusicFile`](#musicfile) | 6 | 音乐文件 |
| [`MusicTune`](#musictune) | 15 | 音乐曲目 |
| [`NotRecommend`](#notrecommend) | 8 | 不推荐某植物的理由（位） |
| [`PacketUpgrade`](#packetupgrade) | 5 | 可以购买的卡槽数 |
| [`ParticleEmitterID`](#particleemitterid) | 1 | 粒子发射器的编号（只有空值） |
| [`ParticleID`](#particleid) | 1 | 粒子的编号（只有空值） |
| [`ParticleSystemID`](#particlesystemid) | 1 | 粒子系统的编号（只有空值） |
| [`PLANT_LAYER`](#plant_layer) | 7 | 植物的绘制图层 |
| [`PLANT_ORDER`](#plant_order) | 5 | 绘制时格子里植物的先后 |
| [`PlantID`](#plantid) | 1 | 植物的编号（只有空值） |
| [`PlantingReason`](#plantingreason) | 14 | 能不能种，以及不能种的理由 |
| [`PlantOnBungeeState`](#plantonbungeestate) | 3 | 植物被蹦极僵尸抓取的状态 |
| [`PlantPriority`](#plantpriority) | 10 | 鼠标选中格子里植物的优先次序 |
| [`PlantRowType`](#plantrowtype) | 4 | 行的种类 |
| [`PlantState`](#plantstate) | 49 | 植物的状态 |
| [`PlantSubClass`](#plantsubclass) | 2 | 植物的类别 |
| [`PlantWeapon`](#plantweapon) | 2 | 植物的主副武器 |
| [`PottedPlant::FacingDirection`](#pottedplant-facingdirection) | 2 | 盆栽的朝向 |
| [`PottedPlantAge`](#pottedplantage) | 4 | 盆栽的生长阶段 |
| [`PottedPlantNeed`](#pottedplantneed) | 5 | 盆栽的需求 |
| [`ProjectileMotion`](#projectilemotion) | 10 | 子弹的运动方式 |
| [`ProjectileType`](#projectiletype) | 15 | 子弹的种类 |
| [`ReanimationID`](#reanimationid) | 1 | 动画的编号（只有空值） |
| [`RenderLayer`](#renderlayer) | 17 | 绘制图层 |
| [`RenderObjectType`](#renderobjecttype) | 25 | 绘制项的种类 |
| [`ScaryPotType`](#scarypottype) | 4 | 罐子里的东西 |
| [`SeedChooserState`](#seedchooserstate) | 2 | 选卡界面的状态 |
| [`SeedType`](#seedtype) | 77 | 植物和其他卡片的种类 |
| [`SelectorAnimState`](#selectoranimstate) | 4 | 主菜单动画的状态 |
| [`ShieldType`](#shieldtype) | 4 | 二类防具（手持） |
| [`StoreItem`](#storeitem) | 32 | 商店物品 |
| [`StorePage`](#storepage) | 5 | 商店的页 |
| [`TitleState`](#titlestate) | 4 | 载入界面的状态 |
| [`TrialType`](#trialtype) | 2 | 试玩版的阶段 |
| [`TutorialState`](#tutorialstate) | 31 | 教学的步骤 |
| [`UnlockingState`](#unlockingstate) | 3 | 主菜单解锁按钮的动画状态 |
| [`ZombieAttackType`](#zombieattacktype) | 4 | 僵尸攻击的种类 |
| [`ZombieHeight`](#zombieheight) | 11 | 僵尸的高度状态 |
| [`ZombieID`](#zombieid) | 1 | 僵尸的编号（只有空值） |
| [`ZombieParts`](#zombieparts) | 13 | 僵尸的身体部分 |
| [`ZombiePhase`](#zombiephase) | 96 | 僵尸的状态 |
| [`ZombieRenderLayerOffset`](#zombierenderlayeroffset) | 9 | 僵尸在同一行里的绘制先后 |
| [`ZombieType`](#zombietype) | 37 | 僵尸的种类 |

<a id="advicetype"></a>
#### AdviceType

提示的编号。源码 `ConstEnums.h:5`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `ADVICE_NONE` | 没有编号：用它显示的提示不记录、可重复出现，用它清除则清掉任何提示 |
| 0 | 0 | `ADVICE_CLICK_ON_SUN` | 1-1 教学：第一次出现阳光时提示点击收集 |
| 1 | 1 | `ADVICE_CLICKED_ON_SUN` | 1-1 教学：第一次点到阳光后的提示 |
| 2 | 2 | `ADVICE_CLICKED_ON_COIN` | 2-1 第一次收集银币或金币后的提示 |
| 3 | 3 | `ADVICE_SEED_REFRESH` | 1-1 教学：点击还在冷却的卡片时的提示 |
| 4 | 4 | `ADVICE_CANT_AFFORD_PLANT` | 1-1 教学：阳光不够还去点卡片时的提示 |
| 5 | 5 | `ADVICE_PLANT_GRAVEBUSTERS_ON_GRAVES` | 墓碑吞噬者没有种在墓碑上时的提示：只能种在墓碑上 |
| 6 | 6 | `ADVICE_PLANT_LILYPAD_ON_WATER` | 睡莲没有种在水面上时的提示：只能种在水面上 |
| 7 | 7 | `ADVICE_PLANT_TANGLEKELP_ON_WATER` | 缠绕海草没有种在水面上时的提示：只能种在水面上 |
| 8 | 8 | `ADVICE_PLANT_SEASHROOM_ON_WATER` | 海兵菇没有种在水面上时的提示：只能种在水面上 |
| 9 | 9 | `ADVICE_PLANT_POTATOE_MINE_ON_LILY` | 土豆地雷种在睡莲上时的提示：只能直接种在地面上 |
| 10 | A | `ADVICE_PLANT_WRONG_ART_TYPE` | 艺术挑战、看星星关：该格须种指定植物时的提示 |
| 11 | B | `ADVICE_PLANT_NEED_POT` | 屋顶关没有花盆时的提示：要先种花盆 |
| 12 | C | `ADVICE_PLANT_NOT_ON_GRAVE` | 种在墓碑上时的提示：该格有墓碑，不能种植 |
| 13 | D | `ADVICE_PLANT_NOT_ON_CRATER` | 种在陆地弹坑（毁灭菇留下）上时的提示 |
| 14 | E | `ADVICE_CANT_PLANT_THERE` | 该处不能种植：水面上的弹坑，或把土豆地雷放到水面上 |
| 15 | F | `ADVICE_PLANT_NOT_ON_WATER` | 陆地植物直接种在水面上时的提示：要先种睡莲 |
| 16 | 10 | `ADVICE_PLANTING_NEEDS_GROUND` | 地刺、地刺王只能直接种在地面上的提示（水面、屋顶、花盆、睡莲上不行） |
| 17 | 11 | `ADVICE_BEGHOULED_DRAG_TO_MATCH_3` | 宝石迷阵：还没得分时只点击没拖动，提示拖动植物凑成三个 |
| 18 | 12 | `ADVICE_BEGHOULED_MATCH_3` | 宝石迷阵：消除后提示过关所需的消除次数（75 次） |
| 19 | 13 | `ADVICE_BEGHOULED_MATCH_4` | 没有使用（名字是宝石迷阵四消的提示） |
| 20 | 14 | `ADVICE_BEGHOULED_SAVE_SUN` | 宝石迷阵：第一次消除、出现升级卡片后，提示攒阳光买升级 |
| 21 | 15 | `ADVICE_BEGHOULED_USE_CRATER_1` | 宝石迷阵：植物第一次被吃掉、出现填坑卡片时的提示 |
| 22 | 16 | `ADVICE_BEGHOULED_USE_CRATER_2` | 宝石迷阵：有空坑且阳光够时，提示购买填坑 |
| 23 | 17 | `ADVICE_PLANT_NOT_PASSED_LINE` | 坚果保龄球：坚果只能放在红线左侧（前 3 列）的提示 |
| 24 | 18 | `ADVICE_PLANT_ONLY_ON_REPEATERS` | 机枪射手种错位置时的提示：只能种在双发射手上 |
| 25 | 19 | `ADVICE_PLANT_ONLY_ON_MELONPULT` | 冰瓜种错位置时的提示：只能种在西瓜投手上 |
| 26 | 1A | `ADVICE_PLANT_ONLY_ON_SUNFLOWER` | 双子向日葵种错位置时的提示：只能种在向日葵上 |
| 27 | 1B | `ADVICE_PLANT_ONLY_ON_SPIKEWEED` | 地刺王种错位置时的提示：只能种在地刺上 |
| 28 | 1C | `ADVICE_PLANT_ONLY_ON_KERNELPULT` | 玉米加农炮种错位置时的提示：只能种在玉米投手上 |
| 29 | 1D | `ADVICE_PLANT_ONLY_ON_MAGNETSHROOM` | 吸金磁种错位置时的提示：只能种在磁力菇上 |
| 30 | 1E | `ADVICE_PLANT_ONLY_ON_FUMESHROOM` | 忧郁菇种错位置时的提示：只能种在大喷菇上 |
| 31 | 1F | `ADVICE_PLANT_ONLY_ON_LILYPAD` | 猫尾草种错位置时的提示：只能种在睡莲上 |
| 32 | 20 | `ADVICE_PLANT_NEEDS_REPEATER` | 点击机枪射手卡但场上没有双发射手时的提示 |
| 33 | 21 | `ADVICE_PLANT_NEEDS_MELONPULT` | 点击冰瓜卡但场上没有西瓜投手时的提示 |
| 34 | 22 | `ADVICE_PLANT_NEEDS_SUNFLOWER` | 点击双子向日葵卡但场上没有向日葵时的提示 |
| 35 | 23 | `ADVICE_PLANT_NEEDS_SPIKEWEED` | 点击地刺王卡但场上没有地刺时的提示 |
| 36 | 24 | `ADVICE_PLANT_NEEDS_KERNELPULT` | 点击玉米加农炮卡但场上没有玉米投手时的提示 |
| 37 | 25 | `ADVICE_PLANT_NEEDS_MAGNETSHROOM` | 点击吸金磁卡但场上没有磁力菇时的提示 |
| 38 | 26 | `ADVICE_PLANT_NEEDS_FUMESHROOM` | 点击忧郁菇卡但场上没有大喷菇时的提示 |
| 39 | 27 | `ADVICE_PLANT_NEEDS_LILYPAD` | 点击猫尾草卡但场上没有睡莲时的提示 |
| 40 | 28 | `ADVICE_SLOT_MACHINE_PULL` | 老虎机：开局提示拉摇杆 |
| 41 | 29 | `ADVICE_HUGE_WAVE` | 旗帜波前的“一大波僵尸正在接近”提示，750 帧后出怪 |
| 42 | 2A | `ADVICE_SHOVEL_REFRESH` | 没有使用（名字是铲子已冷却，但铲子没有冷却） |
| 43 | 2B | `ADVICE_PORTAL_RELOCATING` | 保护传送门：传送门转移前 500 帧的预告 |
| 44 | 2C | `ADVICE_SLOT_MACHINE_COLLECT_SUN` | 老虎机：提示收集 2000 阳光过关 |
| 45 | 2D | `ADVICE_DESTORY_POTS_TO_FINISIH_LEVEL` | 冒险模式砸罐子关：砸开第一个罐子后提示砸完全部才过关 |
| 46 | 2E | `ADVICE_USE_SHOVEL_ON_POTS` | 冒险模式砸罐子关（4-5）的开局提示：点击罐子砸开 |
| 47 | 2F | `ADVICE_ALMOST_THERE` | 宝石迷阵、老虎机、水族馆接近过关目标时的提示 |
| 48 | 30 | `ADVICE_ZOMBIQUARIUM_CLICK_TROPHY` | 水族馆：阳光攒够 1000 后提示点击奖杯卡过关 |
| 49 | 31 | `ADVICE_ZOMBIQUARIUM_COLLECT_SUN` | 水族馆：提示收集 1000 阳光过关 |
| 50 | 32 | `ADVICE_ZOMBIQUARIUM_CLICK_TO_FEED` | 水族馆：开局提示点击水中投放脑子喂僵尸 |
| 51 | 33 | `ADVICE_ZOMBIQUARIUM_BUY_SNORKEL` | 水族馆：阳光到 110 时提示再买一只潜水僵尸 |
| 52 | 34 | `ADVICE_I_ZOMBIE_PLANTS_NOT_REAL` | 没有使用（名字是“植物不是真的”，我是僵尸模式） |
| 53 | 35 | `ADVICE_I_ZOMBIE_NOT_PASSED_LINE` | 我是僵尸：把蹦极以外的僵尸放到红线左边时的提示 |
| 54 | 36 | `ADVICE_I_ZOMBIE_LEFT_OF_LINE` | 我是僵尸：把蹦极僵尸放到红线右边时的提示，它只能放左边 |
| 55 | 37 | `ADVICE_SLOT_MACHINE_SPIN_AGAIN` | 老虎机：转盘停下后提示再拉一次 |
| 56 | 38 | `ADVICE_I_ZOMBIE_EAT_ALL_BRAINS` | 我是僵尸：开局提示吃掉所有脑子 |
| 57 | 39 | `ADVICE_PEASHOOTER_DIED` | 首次冒险 1-2～1-4：第 6 列及以右的豌豆射手被吃掉时的提示 |
| 58 | 3A | `ADVICE_STINKY_SLEEPING` | 禅境花园：蜗牛睡着且玩家还没叫醒过它时的提示 |
| 59 | 3B | `ADVICE_BEGHOULED_NO_MOVES` | 宝石迷阵：没有可走的步数，500 帧后重新洗牌 |
| 60 | 3C | `ADVICE_PLANT_SUNFLOWER5` | “多种向日葵”教学的最后一句：教学 500 帧后或种到 3 棵时显示 |
| 61 | 3D | `ADVICE_PLANTING_NEED_SLEEPING` | 咖啡豆只能种在睡着的植物上的提示 |
| 62 | 3E | `ADVICE_CLICK_TO_CONTINUE` | 选卡界面点“查看草坪”后的“点击继续”提示 |
| 63 | 3F | `ADVICE_SURVIVE_FLAGS` | 生存模式和谁笑到最后的开局提示：要坚持几面旗 |
| 64 | 40 | `ADVICE_UNLOCKED_MODE` | 收集解锁礼盒后的提示：小游戏、解谜或生存模式已解锁 |
| 65 | 41 | `ADVICE_NEED_WHEELBARROW` | 禅境花园：换到蘑菇园或水族馆但没有手推车时的提示 |
| 66 | 42 | `NUM_ADVICE_TYPES` | 提示编号的数量，也是 mHelpDisplayed 数组的长度 |

<a id="almanacpage"></a>
#### AlmanacPage

图鉴的页。源码 `ConstEnums.h:76`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `ALMANAC_PAGE_INDEX` | 图鉴首页（选择看植物或僵尸） |
| 1 | 1 | `ALMANAC_PAGE_PLANTS` | 植物图鉴页 |
| 2 | 2 | `ALMANAC_PAGE_ZOMBIES` | 僵尸图鉴页 |

<a id="attachmentid"></a>
#### AttachmentID

附件的编号（只有空值，其余由 DataArray 分配）。源码 `ConstEnums.h:1403`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `ATTACHMENTID_NULL` | 空编号：没有附着物 |

<a id="awardtype"></a>
#### AwardType

奖励界面的种类。源码 `ConstEnums.h:82`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `AWARD_FOR_LEVEL` | 通关奖励画面：新植物、物品、僵尸来信或奖杯 |
| 1 | 1 | `AWARD_CREDITS_ZOMBIE_NOTE` | 5-10 通关后或在主菜单选项里打开的僵尸来信，点按钮播放片尾 |
| 2 | 2 | `AWARD_HELP_ZOMBIENOTE` | 主菜单点“帮助”显示的僵尸来信（帮助页） |
| 3 | 3 | `AWARD_ACHIEVEMENTONLY` | 没有使用（名字是只显示成就） |
| 4 | 4 | `AWARD_PRECREDITS_ZOMBIENOTE` | 没有使用（名字是片尾之前的僵尸来信） |

<a id="backgroundtype"></a>
#### BackgroundType

场地背景。源码 `ConstEnums.h:90`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `BACKGROUND_1_DAY` | 白天前院（1-1～1-10 等） |
| 1 | 1 | `BACKGROUND_2_NIGHT` | 黑夜前院（2-1～2-10、4-5 砸罐子、解谜模式等） |
| 2 | 2 | `BACKGROUND_3_POOL` | 白天泳池（3-1～3-10 等） |
| 3 | 3 | `BACKGROUND_4_FOG` | 迷雾泳池（4-1～4-10，4-5 除外） |
| 4 | 4 | `BACKGROUND_5_ROOF` | 白天屋顶（5-1～5-9 等） |
| 5 | 5 | `BACKGROUND_6_BOSS` | 夜晚屋顶（5-10 和僵王博士的复仇） |
| 6 | 6 | `BACKGROUND_MUSHROOM_GARDEN` | 禅境花园的蘑菇园 |
| 7 | 7 | `BACKGROUND_GREENHOUSE` | 禅境花园的温室（主花园） |
| 8 | 8 | `BACKGROUND_ZOMBIQUARIUM` | 水族馆：僵尸水族馆小游戏和禅境花园的水族馆 |
| 9 | 9 | `BACKGROUND_TREE_OF_WISDOM` | 智慧树（没有背景图，由动画画出） |

<a id="beghouledupgrade"></a>
#### BeghouledUpgrade

宝石迷阵的升级。源码 `Lawn/Challenge.h:38`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `BEGHOULED_UPGRADE_REPEATER` | 宝石迷阵升级：场上豌豆射手全换成双发射手 |
| 1 | 1 | `BEGHOULED_UPGRADE_FUMESHROOM` | 宝石迷阵升级：场上小喷菇全换成大喷菇 |
| 2 | 2 | `BEGHOULED_UPGRADE_TALLNUT` | 宝石迷阵升级：场上坚果全换成高坚果 |
| 3 | 3 | `NUM_BEGHOULED_UPGRADES` | 升级种类的数量，也是 mBeghouledPurcasedUpgrade 数组的长度 |

<a id="boardresult"></a>
#### BoardResult

关卡结果。源码 `ConstEnums.h:103`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `BOARDRESULT_NONE` | 无结果：进入关卡时的初值 |
| 1 | 1 | `BOARDRESULT_WON` | 胜利：过关奖励掉出时设定 |
| 2 | 2 | `BOARDRESULT_LOST` | 失败：僵尸突破防线 |
| 3 | 3 | `BOARDRESULT_RESTART` | 重新开始：在菜单里选重新开始当前关卡 |
| 4 | 4 | `BOARDRESULT_QUIT` | 退出当前关卡、返回主菜单 |
| 5 | 5 | `BOARDRESULT_QUIT_APP` | 关卡进行中关闭整个游戏程序 |
| 6 | 6 | `BOARDRESULT_CHEAT` | 作弊跳关；设定它的作弊键和跳关对话框在正式版里用不到 |

<a id="bosspart"></a>
#### BossPart

僵王博士的绘制部分。源码 `ConstEnums.h:113`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `BOSS_PART_BACK_LEG` | 分层绘制僵王博士时的部位：后腿 |
| 1 | 1 | `BOSS_PART_FRONT_LEG` | 分层绘制僵王博士时的部位：前腿 |
| 2 | 2 | `BOSS_PART_MAIN` | 分层绘制僵王博士时的部位：主体 |
| 3 | 3 | `BOSS_PART_BACK_ARM` | 分层绘制僵王博士时的部位：后臂 |
| 4 | 4 | `BOSS_PART_FIREBALL` | 分层绘制僵王博士时的部位：火球或冰球 |

<a id="challengepage"></a>
#### ChallengePage

选择界面的页。源码 `ConstEnums.h:121`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `CHALLENGE_PAGE_SURVIVAL` | 生存模式页：五种场景的普通、困难关和泳池无尽 |
| 1 | 1 | `CHALLENGE_PAGE_CHALLENGE` | 小游戏页：植物僵尸、坚果保龄球等 20 关 |
| 2 | 2 | `CHALLENGE_PAGE_LIMBO` | 隐藏页：未开放的小游戏和其他无尽关等；正式版看不到打开它的按钮 |
| 3 | 3 | `CHALLENGE_PAGE_PUZZLE` | 解谜模式页：破罐者和我是僵尸各 10 关 |
| 4 | 4 | `MAX_CHALLANGE_PAGES` | 页数，也是 mPageButton 数组的长度 |

<a id="challengestate"></a>
#### ChallengeState

小游戏的状态。源码 `ConstEnums.h:129`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `STATECHALLENGE_NORMAL` | 正常状态 |
| 1 | 1 | `STATECHALLENGE_BEGHOULED_MOVING` | 宝石迷阵：交换或旋转后，植物正移到新位置 |
| 2 | 2 | `STATECHALLENGE_BEGHOULED_FALLING` | 宝石迷阵：消除、填坑或洗牌后，植物正在下落补位 |
| 3 | 3 | `STATECHALLENGE_BEGHOULED_NO_MATCHES` | 宝石迷阵：没有可走的步数，500 帧后自动洗牌 |
| 4 | 4 | `STATECHALLENGE_SLOT_MACHINE_ROLLING` | 老虎机：转盘正在转动 |
| 5 | 5 | `STATECHALLENGE_STORM_FLASH_1` | 暴风雨夜闪电样式 1：连闪两次，先强后弱，各 150 帧 |
| 6 | 6 | `STATECHALLENGE_STORM_FLASH_2` | 暴风雨夜闪电样式 2：闪一次，300 帧内慢慢变暗 |
| 7 | 7 | `STATECHALLENGE_STORM_FLASH_3` | 暴风雨夜闪电样式 3：闪一次，150 帧内变暗 |
| 8 | 8 | `STATECHALLENGE_ZEN_FADING` | 禅境花园闲置 3000 帧后收起工具栏（50 帧），动鼠标即恢复 |
| 9 | 9 | `STATECHALLENGE_SCARY_POTTER_MALLETING` | 砸罐子：锤子砸向罐子的动画中，播完罐子才打开 |
| 10 | A | `STATECHALLENGE_LAST_STAND_ONSLAUGHT` | 谁笑到最后：按下开始按钮后僵尸进攻中，一轮打完回到 0 |
| 11 | B | `STATECHALLENGE_TREE_JUST_GREW` | 智慧树：施肥长高后的 120 帧，之后说出新提示 |
| 12 | C | `STATECHALLENGE_TREE_GIVE_WISDOM` | 智慧树：长高后说出一条新提示，显示 1000 帧 |
| 13 | D | `STATECHALLENGE_TREE_WAITING_TO_BABBLE` | 智慧树：安静等待，700～1500 帧后随机说话 |
| 14 | E | `STATECHALLENGE_TREE_BABBLING` | 智慧树：随机说一句闲话，显示 400 帧 |

<a id="chosenseedstate"></a>
#### ChosenSeedState

选卡界面里卡片的状态。源码 `ConstEnums.h:147`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `SEED_FLYING_TO_BANK` | 选卡界面：卡片正飞向卡槽 |
| 1 | 1 | `SEED_IN_BANK` | 选卡界面：卡片已在卡槽里 |
| 2 | 2 | `SEED_FLYING_TO_CHOOSER` | 选卡界面：卡片正飞回选卡栏 |
| 3 | 3 | `SEED_IN_CHOOSER` | 选卡界面：卡片在选卡栏里 |
| 4 | 4 | `SEED_PACKET_HIDDEN` | 选卡界面：隐藏，没有选用的模仿者卡片 |

<a id="coinid"></a>
#### CoinID

掉落物的编号（只有空值）。源码 `ConstEnums.h:1404`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `COINID_NULL` | 空编号：没有掉落物 |

<a id="coinmotion"></a>
#### CoinMotion

掉落物的运动方式。源码 `ConstEnums.h:155`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `COIN_MOTION_FROM_SKY` | 天降阳光：匀速下落，每帧 0.67 像素 |
| 1 | 1 | `COIN_MOTION_FROM_SKY_SLOW` | 雨中种植物：卡片从天上慢慢飘下，每帧 0.33 像素 |
| 2 | 2 | `COIN_MOTION_FROM_PLANT` | 从植物或罐子里弹出：先向上再落下，由小变大 |
| 3 | 3 | `COIN_MOTION_COIN` | 掉落物的通用方式：向上抛起再落地（钱币、奖励、礼盒等） |
| 4 | 4 | `COIN_MOTION_LAWNMOWER_COIN` | 过关时每台没用过的小推车换成的金币，出现后立即自动收集 |
| 5 | 5 | `COIN_MOTION_FROM_PRESENT` | 点开关卡奖励后向四周散出的钱币，80 帧后自动收集 |
| 6 | 6 | `COIN_MOTION_FROM_BOSS` | 僵王博士死后掉出的过关奖励，从 x=750 处出现 |

<a id="cointype"></a>
#### CoinType

掉落物的种类。源码 `ConstEnums.h:165`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `COIN_NONE` | 空类型：不掉落任何东西 |
| 1 | 1 | `COIN_SILVER` | 银币，10 元（内部记 1） |
| 2 | 2 | `COIN_GOLD` | 金币，50 元（内部记 5） |
| 3 | 3 | `COIN_DIAMOND` | 钻石，1000 元（内部记 100） |
| 4 | 4 | `COIN_SUN` | 普通阳光，25：向日葵、双子向日葵、长大的阳光菇产出或天降 |
| 5 | 5 | `COIN_SMALLSUN` | 小阳光，15：还没长大的阳光菇产出 |
| 6 | 6 | `COIN_LARGESUN` | 大阳光，50：只在隐藏小游戏“晴天”里从天而降 |
| 7 | 7 | `COIN_FINAL_SEED_PACKET` | 过关奖励的新植物卡片（首次通关冒险关卡） |
| 8 | 8 | `COIN_TROPHY` | 奖杯：首次通过小游戏、解谜、生存关卡的奖励 |
| 9 | 9 | `COIN_SHOVEL` | 铲子：首次通过 1-4 的奖励 |
| 10 | A | `COIN_ALMANAC` | 图鉴：首次通过 2-4 的奖励 |
| 11 | B | `COIN_CARKEYS` | 车钥匙：首次通过 3-4 的奖励 |
| 12 | C | `COIN_VASE` | 罐子：没有地方生成它，只留着画图等处理 |
| 13 | D | `COIN_WATERING_CAN` | 浇水壶：首次通过 5-4 的奖励 |
| 14 | E | `COIN_TACO` | 玉米卷：首次通过 4-4 的奖励 |
| 15 | F | `COIN_NOTE` | 僵尸来信：1-9、2-9、3-9、4-9、5-9 过关时掉出 |
| 16 | 10 | `COIN_USABLE_SEED_PACKET` | 可拾取的植物卡片，点一下拿在手上种下（雨中种植物、砸罐子、老虎机） |
| 17 | 11 | `COIN_PRESENT_PLANT` | 僵尸掉落的盆栽礼盒，点开得到禅境花园植物 |
| 18 | 12 | `COIN_AWARD_MONEY_BAG` | 钱袋：重复通关的奖励，点开得 5 枚金币（砸罐子关 2 枚） |
| 19 | 13 | `COIN_AWARD_PRESENT` | 解谜无尽的轮次奖励（我是僵尸每 3 轮、破罐者每 10 轮）：盆栽礼盒，15% |
| 20 | 14 | `COIN_AWARD_BAG_DIAMOND` | 解谜无尽的轮次奖励：钻石袋，70%，点开得 1 颗钻石 |
| 21 | 15 | `COIN_AWARD_SILVER_SUNFLOWER` | 银向日葵奖杯：首次打完 5-10 的奖励，点开得 3 颗钻石 |
| 22 | 16 | `COIN_AWARD_GOLD_SUNFLOWER` | 金向日葵奖杯：拿到最后一个奖杯时的奖励，点开得 5 颗钻石 |
| 23 | 17 | `COIN_CHOCOLATE` | 僵尸掉落的巧克力，用来喂蜗牛或禅境花园植物 |
| 24 | 18 | `COIN_AWARD_CHOCOLATE` | 解谜无尽的轮次奖励：巧克力，15% |
| 25 | 19 | `COIN_PRESENT_MINIGAMES` | 解锁小游戏的礼盒：首次冒险 3-2 第 6 波起由僵尸掉落 |
| 26 | 1A | `COIN_PRESENT_PUZZLE_MODE` | 解锁解谜模式的礼盒：首次冒险 4-6 第 6 波起由僵尸掉落 |
| 27 | 1B | `COIN_PRESENT_SURVIVAL_MODE` | 解锁生存模式的礼盒：有拾取和提示的处理，没有找到生成它的地方 |

<a id="crazydavestate"></a>
#### CrazyDaveState

戴夫的状态。源码 `ConstEnums.h:196`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `CRAZY_DAVE_OFF` | 不在场：疯狂戴夫没有出现 |
| 1 | 1 | `CRAZY_DAVE_ENTERING` | 正在进场：播放入场动画，播完转为待机 |
| 2 | 2 | `CRAZY_DAVE_LEAVING` | 正在离场：播放退场动画，播完消失 |
| 3 | 3 | `CRAZY_DAVE_IDLING` | 待机：入场或说话动画播完后站着不动，文字可以仍在显示 |
| 4 | 4 | `CRAZY_DAVE_TALKING` | 正在说话：播放说话动画，播完转为待机 |
| 5 | 5 | `CRAZY_DAVE_HANDING_TALKING` | 手上举着展示的物品（坚果、锤子、肥料、钱袋等）说话 |
| 6 | 6 | `CRAZY_DAVE_HANDING_IDLING` | 说话动画播完后，手上仍举着物品站着待机 |

<a id="creditbraintype"></a>
#### CreditBrainType

制作人员名单里脑子的样式。源码 `Lawn/Widget/CreditScreen.h:37`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `BRAIN_FLY_ON` | 片尾歌词上的脑子标记：从屏幕左边外飞入，落到第一个字 |
| 1 | 1 | `BRAIN_FAST_ON` | 片尾歌词上的脑子标记：在第一个字左边不远处快速出现，移到字上 |
| 2 | 2 | `BRAIN_NEXT_WORD` | 片尾歌词上的脑子标记：跳到歌词的下一个字 |
| 3 | 3 | `BRAIN_FAST_OFF` | 片尾歌词上的脑子标记：从最后一个字右移 40 像素后快速消失 |
| 4 | 4 | `BRAIN_FLY_OFF` | 片尾歌词上的脑子标记：从最后一个字飞出屏幕右边 |
| 5 | 5 | `BRAIN_OFF` | 片尾歌词上不显示脑子标记 |

<a id="creditlayer"></a>
#### CreditLayer

制作人员名单的绘制图层。源码 `Lawn/Widget/CreditScreen.h:21`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 1 | 1 | `CREDIT_LAYER_BACKGROUND` | 片尾动画的背景层。值 1 是测试版 0.9.9.1029 的调试信息记录的；1051 的代码给这一层用的也是这个数字，所以推定相同。`src/` 里这个枚举没有写数值（算出来是 0），也没有用到 |
| 2 | 2 | `CREDIT_LAYER_ZOMBIE` | 片尾动画的僵尸层。值 2 是测试版 0.9.9.1029 的调试信息记录的；1051 的代码给这一层用的也是这个数字，所以推定相同。`src/` 里这个枚举没有写数值（算出来是 1），也没有用到 |
| 3 | 3 | `CREDIT_LAYER_TOP` | 片尾动画的最上层（文字和前景）。值 3 是测试版 0.9.9.1029 的调试信息记录的；1051 的代码给这一层用的也是这个数字，所以推定相同。`src/` 里这个枚举没有写数值（算出来是 2），也没有用到 |

<a id="creditsphase"></a>
#### CreditsPhase

制作人员名单的阶段。源码 `Lawn/Widget/CreditScreen.h:13`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `CREDITS_MAIN1` | 片尾动画（向日葵和僵尸的 MV）第 1 段 |
| 1 | 1 | `CREDITS_MAIN2` | 片尾动画（向日葵和僵尸的 MV）第 2 段 |
| 2 | 2 | `CREDITS_MAIN3` | 片尾动画（向日葵和僵尸的 MV）第 3 段 |
| 3 | 3 | `CREDITS_END` | 动画播完后的画面：显示制作人员名单和“重播”“主菜单”按钮 |

<a id="creditwordtype"></a>
#### CreditWordType

制作人员名单里歌词的种类。源码 `Lawn/Widget/CreditScreen.h:28`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `WORD_AA` | 片尾向日葵唱歌的口型：“AA”音 |
| 1 | 1 | `WORD_EE` | 片尾向日葵唱歌的口型：“EE”音 |
| 2 | 2 | `WORD_AW` | 片尾向日葵唱歌的口型：“AW”音 |
| 3 | 3 | `WORD_OH` | 片尾向日葵唱歌的口型：“OH”音 |
| 4 | 4 | `WORD_OFF` | 片尾向日葵唱歌的口型：不唱，闭嘴 |

<a id="cursortype"></a>
#### CursorType

鼠标上拿的东西。源码 `ConstEnums.h:206`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `CURSOR_TYPE_NORMAL` | 普通光标，手上没有东西 |
| 1 | 1 | `CURSOR_TYPE_PLANT_FROM_BANK` | 拿着从卡槽点选的植物 |
| 2 | 2 | `CURSOR_TYPE_PLANT_FROM_USABLE_COIN` | 拿着场上捡起的植物卡片（雨中种植物、砸罐子、老虎机） |
| 3 | 3 | `CURSOR_TYPE_PLANT_FROM_GLOVE` | 禅境花园：用手套拿起的盆栽 |
| 4 | 4 | `CURSOR_TYPE_PLANT_FROM_DUPLICATOR` | 没有地方设定（名字是复制器给的植物），只在几处判断里出现 |
| 5 | 5 | `CURSOR_TYPE_PLANT_FROM_WHEEL_BARROW` | 禅境花园：用手套从手推车里拿起的盆栽 |
| 6 | 6 | `CURSOR_TYPE_SHOVEL` | 拿着铲子 |
| 7 | 7 | `CURSOR_TYPE_HAMMER` | 锤僵尸关卡的锤子 |
| 8 | 8 | `CURSOR_TYPE_COBCANNON_TARGET` | 玉米加农炮的瞄准准星，点击后开炮 |
| 9 | 9 | `CURSOR_TYPE_WATERING_CAN` | 禅境花园：拿着浇水壶 |
| 10 | A | `CURSOR_TYPE_FERTILIZER` | 禅境花园：拿着肥料 |
| 11 | B | `CURSOR_TYPE_BUG_SPRAY` | 禅境花园：拿着杀虫剂 |
| 12 | C | `CURSOR_TYPE_PHONOGRAPH` | 禅境花园：拿着留声机 |
| 13 | D | `CURSOR_TYPE_CHOCOLATE` | 禅境花园：拿着巧克力 |
| 14 | E | `CURSOR_TYPE_GLOVE` | 禅境花园：拿着园艺手套 |
| 15 | F | `CURSOR_TYPE_MONEY_SIGN` | 禅境花园：拿着出售牌，点盆栽出售 |
| 16 | 10 | `CURSOR_TYPE_WHEEELBARROW` | 禅境花园：拿着手推车 |
| 17 | 11 | `CURSOR_TYPE_TREE_FOOD` | 智慧树：拿着智慧树肥料 |

<a id="damageflags"></a>
#### DamageFlags

伤害标志（位）。源码 `ConstEnums.h:227`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `DAMAGE_BYPASSES_SHIELD` | 位 0：绕过铁栅门、报纸、梯子，直接伤到头盔和身体（投掷物、地刺、啃食等） |
| 1 | 1 | `DAMAGE_HITS_SHIELD_AND_BODY` | 位 1：防具和本体同时受到全额伤害（溅射、大喷菇、窝瓜） |
| 2 | 2 | `DAMAGE_FREEZE` | 位 2：附带减速（冰豌豆、冰瓜） |
| 3 | 3 | `DAMAGE_DOESNT_CAUSE_FLASH` | 位 3：受伤时不闪白，也不播放打中防具的声音 |
| 4 | 4 | `DAMAGE_DOESNT_LEAVE_BODY` | 位 4：死亡时直接消失，不留尸体、头、手臂和饰品碎片（巨人和僵王除外） |
| 5 | 5 | `DAMAGE_SPIKE` | 位 5：地刺类伤害，扎爆雪橇车和投石车的轮胎，直接摧毁 |

<a id="damagerangeflags"></a>
#### DamageRangeFlags

能打到哪些目标（位）。源码 `ConstEnums.h:236`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `DAMAGES_GROUND` | 位 0：能打到地面上的僵尸（不在空中、水下、地下） |
| 1 | 1 | `DAMAGES_FLYING` | 位 1：能打到飞行的气球僵尸（仙人掌、猫尾草等） |
| 2 | 2 | `DAMAGES_SUBMERGED` | 位 2：能打到潜在水下的潜水僵尸 |
| 3 | 3 | `DAMAGES_DOG` | 位 3：名字是“狗”；一些植物会设上它，但受击判断不检查它 |
| 4 | 4 | `DAMAGES_OFF_GROUND` | 位 4：能打到跳跃、被抛出、出土、入水等动作中的僵尸 |
| 5 | 5 | `DAMAGES_DYING` | 位 5：能打到已经濒死的僵尸 |
| 6 | 6 | `DAMAGES_UNDERGROUND` | 位 6：能打到在地下挖掘的矿工僵尸 |
| 7 | 7 | `DAMAGES_ONLY_MINDCONTROLLED` | 位 7：只打被魅惑的僵尸；不设则只打没被魅惑的 |

<a id="debugtextmode"></a>
#### DebugTextMode

调试文字的种类。源码 `ConstEnums.h:302`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `DEBUG_TEXT_NONE` | 不显示调试文字（默认；正式版没有按键可以切换） |
| 1 | 1 | `DEBUG_TEXT_ZOMBIE_SPAWN` | 显示出怪信息：波数、倒计时、刷新血量，有僵王时加上它的各项倒计时 |
| 2 | 2 | `DEBUG_TEXT_MUSIC` | 显示音乐信息：爆发和鼓点状态、乐谱位置和速度 |
| 3 | 3 | `DEBUG_TEXT_MEMORY` | 显示各类对象的数量：附件、粒子、动画、僵尸、植物、子弹等 |
| 4 | 4 | `DEBUG_TEXT_COLLISION` | 画出植物、僵尸等的受击框（绿）和攻击框（红） |

<a id="dialogs"></a>
#### Dialogs

对话的编号。源码 `ConstEnums.h:247`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `DIALOG_NEW_GAME` | 没有找到打开它的地方；还留着按钮的处理（回主菜单）和对话框列表的判断 |
| 1 | 1 | `DIALOG_OPTIONS` | 没有使用（旧的选项对话框） |
| 2 | 2 | `DIALOG_NEWOPTIONS` | 选项菜单，主菜单和关卡里的菜单按钮打开 |
| 3 | 3 | `DIALOG_ALMANAC` | 图鉴 |
| 4 | 4 | `DIALOG_STORE` | 疯狂戴夫的商店 |
| 5 | 5 | `DIALOG_PREGAME_NAG` | 从不打开，只留着按钮处理（开始前的注册提醒） |
| 6 | 6 | `DIALOG_LOAD_GAME` | 从不打开，只留着按钮处理（读取进度） |
| 7 | 7 | `DIALOG_CONFIRM_UPDATE_CHECK` | 从不打开，只留着按钮处理（确认检查更新） |
| 8 | 8 | `DIALOG_CHECKING_UPDATES` | 从不打开，只留着关闭它的代码（正在检查更新） |
| 9 | 9 | `DIALOG_REGISTER_ERROR` | 没有使用（注册出错） |
| 10 | A | `DIALOG_COLORDEPTH_EXP` | 桌面不是 16/32 位色、不能改成窗口模式时的提示 |
| 11 | B | `DIALOG_OPENURL_WAIT` | 正在打开浏览器的提示，打开失败时也用它显示网址 |
| 12 | C | `DIALOG_OPENURL_FAIL` | 没有使用（打开网址失败，实际用 11） |
| 13 | D | `DIALOG_QUIT` | 主菜单点退出时的确认 |
| 14 | E | `DIALOG_HIGH_SCORES` | 没有使用（高分榜） |
| 15 | F | `DIALOG_NAG` | 从不打开，只留着按钮处理（注册提醒） |
| 16 | 10 | `DIALOG_INFO` | 勾选 3D 加速但显卡不支持或不推荐时的提示 |
| 17 | 11 | `DIALOG_GAME_OVER` | 失败后的“游戏结束”，可重试或回主菜单 |
| 18 | 12 | `DIALOG_LEVEL_COMPLETE` | 从不打开，只在点菜单按钮时检查（关卡完成） |
| 19 | 13 | `DIALOG_PAUSED` | 按空格或窗口失去焦点时的“游戏暂停” |
| 20 | 14 | `DIALOG_NO_MORE_MONEY` | 从不打开，只留着按钮处理（加 100 阳光） |
| 21 | 15 | `DIALOG_BONUS` | 从不打开，只留着按钮处理（奖励） |
| 22 | 16 | `DIALOG_CONFIRM_BACK_TO_MAIN` | 离开关卡回主菜单的确认 |
| 23 | 17 | `DIALOG_CONFIRM_RESTART` | 在菜单里选重新开始时的确认 |
| 24 | 18 | `DIALOG_THANKS_FOR_REGISTERING` | 没有使用（感谢注册） |
| 25 | 19 | `DIALOG_NOT_ENOUGH_MONEY` | 在商店买东西但钱不够时的提示 |
| 26 | 1A | `DIALOG_UPGRADED` | 在商店买卡槽后，提示每关可带几张卡 |
| 27 | 1B | `DIALOG_NO_UPGRADE` | 没有使用（没有升级） |
| 28 | 1C | `DIALOG_CHOOSER_WARNING` | 选卡后开始前的提醒（如没带产阳光的植物），可继续或重选 |
| 29 | 1D | `DIALOG_USERDIALOG` | 用户列表：切换、改名、删除用户 |
| 30 | 1E | `DIALOG_CREATEUSER` | 创建新用户 |
| 31 | 1F | `DIALOG_CONFIRMDELETEUSER` | 删除用户的确认 |
| 32 | 20 | `DIALOG_RENAMEUSER` | 给用户改名 |
| 33 | 21 | `DIALOG_CREATEUSERERROR` | 创建用户时名字为空或重复的提示 |
| 34 | 22 | `DIALOG_RENAMEUSERERROR` | 改名时新名字和别的用户重复的提示 |
| 35 | 23 | `DIALOG_CHEAT` | 跳关对话框：由作弊键打开，正式版里作弊键无效，打不开 |
| 36 | 24 | `DIALOG_CHEATERROR` | 跳关输入无效时的提示（正式版里打不开跳关对话框） |
| 37 | 25 | `DIALOG_CONTINUE` | 有存档时进入关卡，选择继续或重新开始 |
| 38 | 26 | `DIALOG_GETREADY` | 没有使用（准备开始） |
| 39 | 27 | `DIALOG_RESTARTCONFIRM` | 在“继续游戏”里选重新开始时的确认 |
| 40 | 28 | `DIALOG_CONFIRMPURCHASE` | 没有使用（确认购买，实际用 46） |
| 41 | 29 | `DIALOG_CONFIRMSELL` | 没有使用（确认出售，实际用 47） |
| 42 | 2A | `DIALOG_TIMESUP` | 从不打开，只留着关闭它的代码（时间到） |
| 43 | 2B | `DIALOG_VIRTUALHELP` | 没有使用（虚拟帮助） |
| 44 | 2C | `DIALOG_JUMPAHEAD` | 没有使用（跳到后面） |
| 45 | 2D | `DIALOG_CRAZY_DAVE` | 没有使用（疯狂戴夫） |
| 46 | 2E | `DIALOG_STORE_PURCHASE` | 在商店买商品的确认，买智慧树后也用它问是否前往 |
| 47 | 2F | `DIALOG_ZEN_SELL` | 禅境花园里出售盆栽的确认 |
| 48 | 30 | `DIALOG_MESSAGE` | 通用消息：加载中、模式未解锁、试用版提示、片尾暂停等 |
| 49 | 31 | `DIALOG_IMITATER` | 选卡时点模仿者后，选择要模仿的植物 |
| 50 | 32 | `DIALOG_PURCHASE_PACKET_SLOT` | 选卡前戴夫推销卡槽时的购买确认 |
| 51 | 33 | `NUM_DIALOGS` | 对话框编号的数量，关闭游戏时逐个关掉 0～50 |

<a id="drawstringjustification"></a>
#### DrawStringJustification

文字的对齐方式。源码 `ConstEnums.h:310`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `DS_ALIGN_LEFT` | 文字左对齐，坐标是文字的左端 |
| 1 | 1 | `DS_ALIGN_RIGHT` | 文字右对齐，坐标是文字的右端 |
| 2 | 2 | `DS_ALIGN_CENTER` | 文字水平居中 |
| 3 | 3 | `DS_ALIGN_LEFT_VERTICAL_MIDDLE` | 左对齐、纵向居中；没有地方使用 |
| 4 | 4 | `DS_ALIGN_RIGHT_VERTICAL_MIDDLE` | 右对齐、纵向居中；没有地方使用 |
| 5 | 5 | `DS_ALIGN_CENTER_VERTICAL_MIDDLE` | 水平和纵向都居中（纵向只对自动换行的文字有效） |

<a id="drawvariation"></a>
#### DrawVariation

植物的外观变体。源码 `ConstEnums.h:319`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `VARIATION_NORMAL` | 正常外观：不做任何改变 |
| 1 | 1 | `VARIATION_IMITATER` | 模仿者选定的植物：画成褪色的灰白色 |
| 2 | 2 | `VARIATION_MARIGOLD_WHITE` | 金盏花：白色花朵 |
| 3 | 3 | `VARIATION_MARIGOLD_MAGENTA` | 金盏花：洋红色花朵 |
| 4 | 4 | `VARIATION_MARIGOLD_ORANGE` | 金盏花：橙色花朵 |
| 5 | 5 | `VARIATION_MARIGOLD_PINK` | 金盏花：粉红色花朵 |
| 6 | 6 | `VARIATION_MARIGOLD_LIGHT_BLUE` | 金盏花：浅蓝色花朵 |
| 7 | 7 | `VARIATION_MARIGOLD_RED` | 金盏花：红色花朵 |
| 8 | 8 | `VARIATION_MARIGOLD_BLUE` | 金盏花：蓝色花朵 |
| 9 | 9 | `VARIATION_MARIGOLD_VIOLET` | 金盏花：紫罗兰色花朵 |
| 10 | A | `VARIATION_MARIGOLD_LAVENDER` | 金盏花：薰衣草色花朵 |
| 11 | B | `VARIATION_MARIGOLD_YELLOW` | 金盏花：黄色花朵 |
| 12 | C | `VARIATION_MARIGOLD_LIGHT_GREEN` | 金盏花：浅绿色花朵 |
| 13 | D | `VARIATION_ZEN_GARDEN` | 一般盆栽底下的花盆（禅境花园样式） |
| 14 | E | `VARIATION_ZEN_GARDEN_WATER` | 水生植物盆栽用的花盆 |
| 15 | F | `VARIATION_SPROUT_NO_FLOWER` | 盆栽幼苗（金盏花以外）：不带花的幼苗 |
| 16 | 10 | `VARIATION_IMITATER_LESS` | 模仿者褪色较轻的外观：魅惑菇、窝瓜、土豆地雷、大蒜、睡莲用 |
| 17 | 11 | `VARIATION_AQUARIUM` | 水族馆样式：缠绕海草（卡片等处也用）和水族馆花园里的海兵菇 |
| 18 | 12 | `VARIATION_BIGIDLE` | 盆栽阳光菇：画成长大后的样子 |

<a id="foglayers"></a>
#### FogLayers

雾的绘制图层。源码 `ConstEnums.h:357`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `FOG_LAYER_FOG` | 没有使用（名字是雾的图层） |
| 1 | 1 | `FOG_LAYER_PLANTERN_SHINE` | 没有使用（名字是路灯花光的图层） |
| 2 | 2 | `FOG_LAYER_COIN` | 没有使用（名字是掉落物的图层） |
| 3 | 3 | `FOG_LAYER_RAIN` | 没有使用（名字是雨的图层） |

<a id="gamemode"></a>
#### GameMode

游戏模式。源码 `ConstEnums.h:364`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `GAMEMODE_ADVENTURE` | 冒险模式 |
| 1 | 1 | `GAMEMODE_SURVIVAL_NORMAL_STAGE_1` | 生存模式：白天（普通，5 面旗） |
| 2 | 2 | `GAMEMODE_SURVIVAL_NORMAL_STAGE_2` | 生存模式：黑夜（普通，5 面旗） |
| 3 | 3 | `GAMEMODE_SURVIVAL_NORMAL_STAGE_3` | 生存模式：泳池（普通，5 面旗） |
| 4 | 4 | `GAMEMODE_SURVIVAL_NORMAL_STAGE_4` | 生存模式：浓雾（普通，5 面旗） |
| 5 | 5 | `GAMEMODE_SURVIVAL_NORMAL_STAGE_5` | 生存模式：屋顶（普通，5 面旗） |
| 6 | 6 | `GAMEMODE_SURVIVAL_HARD_STAGE_1` | 生存模式：白天（困难，10 面旗） |
| 7 | 7 | `GAMEMODE_SURVIVAL_HARD_STAGE_2` | 生存模式：黑夜（困难，10 面旗） |
| 8 | 8 | `GAMEMODE_SURVIVAL_HARD_STAGE_3` | 生存模式：泳池（困难，10 面旗） |
| 9 | 9 | `GAMEMODE_SURVIVAL_HARD_STAGE_4` | 生存模式：浓雾（困难，10 面旗） |
| 10 | A | `GAMEMODE_SURVIVAL_HARD_STAGE_5` | 生存模式：屋顶（困难，10 面旗） |
| 11 | B | `GAMEMODE_SURVIVAL_ENDLESS_STAGE_1` | 生存模式：白天（无尽），隐藏关 |
| 12 | C | `GAMEMODE_SURVIVAL_ENDLESS_STAGE_2` | 生存模式：黑夜（无尽），隐藏关 |
| 13 | D | `GAMEMODE_SURVIVAL_ENDLESS_STAGE_3` | 生存模式：泳池（无尽） |
| 14 | E | `GAMEMODE_SURVIVAL_ENDLESS_STAGE_4` | 生存模式：浓雾（无尽），隐藏关 |
| 15 | F | `GAMEMODE_SURVIVAL_ENDLESS_STAGE_5` | 生存模式：屋顶（无尽），隐藏关 |
| 16 | 10 | `GAMEMODE_CHALLENGE_WAR_AND_PEAS` | 小游戏：植物僵尸 |
| 17 | 11 | `GAMEMODE_CHALLENGE_WALLNUT_BOWLING` | 小游戏：坚果保龄球 |
| 18 | 12 | `GAMEMODE_CHALLENGE_SLOT_MACHINE` | 小游戏：老虎机 |
| 19 | 13 | `GAMEMODE_CHALLENGE_RAINING_SEEDS` | 小游戏：雨中种植物 |
| 20 | 14 | `GAMEMODE_CHALLENGE_BEGHOULED` | 小游戏：宝石迷阵 |
| 21 | 15 | `GAMEMODE_CHALLENGE_INVISIGHOUL` | 小游戏：隐形食脑者 |
| 22 | 16 | `GAMEMODE_CHALLENGE_SEEING_STARS` | 小游戏：看星星 |
| 23 | 17 | `GAMEMODE_CHALLENGE_ZOMBIQUARIUM` | 小游戏：僵尸水族馆 |
| 24 | 18 | `GAMEMODE_CHALLENGE_BEGHOULED_TWIST` | 小游戏：宝石迷阵转转看 |
| 25 | 19 | `GAMEMODE_CHALLENGE_LITTLE_TROUBLE` | 小游戏：小僵尸大麻烦 |
| 26 | 1A | `GAMEMODE_CHALLENGE_PORTAL_COMBAT` | 小游戏：保护传送门 |
| 27 | 1B | `GAMEMODE_CHALLENGE_COLUMN` | 小游戏：你看，他们像柱子一样 |
| 28 | 1C | `GAMEMODE_CHALLENGE_BOBSLED_BONANZA` | 小游戏：雪橇区 |
| 29 | 1D | `GAMEMODE_CHALLENGE_SPEED` | 小游戏：僵尸快跑 |
| 30 | 1E | `GAMEMODE_CHALLENGE_WHACK_A_ZOMBIE` | 小游戏：锤僵尸 |
| 31 | 1F | `GAMEMODE_CHALLENGE_LAST_STAND` | 小游戏：谁笑到最后 |
| 32 | 20 | `GAMEMODE_CHALLENGE_WAR_AND_PEAS_2` | 小游戏：植物僵尸 2 |
| 33 | 21 | `GAMEMODE_CHALLENGE_WALLNUT_BOWLING_2` | 小游戏：坚果保龄球 2 |
| 34 | 22 | `GAMEMODE_CHALLENGE_POGO_PARTY` | 小游戏：跳跳舞会 |
| 35 | 23 | `GAMEMODE_CHALLENGE_FINAL_BOSS` | 小游戏：僵王博士的复仇 |
| 36 | 24 | `GAMEMODE_CHALLENGE_ART_CHALLENGE_1` | 隐藏小游戏：坚果艺术，按图案种坚果 |
| 37 | 25 | `GAMEMODE_CHALLENGE_SUNNY_DAY` | 隐藏小游戏：晴天，天上掉的都是大阳光 |
| 38 | 26 | `GAMEMODE_CHALLENGE_RESODDED` | 隐藏小游戏：无草皮之地，只有中间三行有草皮 |
| 39 | 27 | `GAMEMODE_CHALLENGE_BIG_TIME` | 隐藏小游戏：重要时间，坚果、向日葵、金盏花变大变强 |
| 40 | 28 | `GAMEMODE_CHALLENGE_ART_CHALLENGE_2` | 隐藏小游戏：太阳花艺术，按向日葵图案种植物 |
| 41 | 29 | `GAMEMODE_CHALLENGE_AIR_RAID` | 隐藏小游戏：空袭，只出气球僵尸 |
| 42 | 2A | `GAMEMODE_CHALLENGE_ICE` | 隐藏小游戏：冰冻关卡，固定 6 张卡、不出僵尸 |
| 43 | 2B | `GAMEMODE_CHALLENGE_ZEN_GARDEN` | 禅境花园（不是关卡） |
| 44 | 2C | `GAMEMODE_CHALLENGE_HIGH_GRAVITY` | 隐藏小游戏：超乎寻常的压力，子弹会下坠 |
| 45 | 2D | `GAMEMODE_CHALLENGE_GRAVE_DANGER` | 隐藏小游戏：坟墓模式，途中不断冒出新墓碑 |
| 46 | 2E | `GAMEMODE_CHALLENGE_SHOVEL` | 隐藏小游戏：你能把它挖出来吗？开场种满坚果 |
| 47 | 2F | `GAMEMODE_CHALLENGE_STORMY_NIGHT` | 隐藏小游戏：暴风雨之夜，闪电时才看得清 |
| 48 | 30 | `GAMEMODE_CHALLENGE_BUNGEE_BLITZ` | 隐藏小游戏：蹦极闪电战，僵尸由蹦极僵尸空投 |
| 49 | 31 | `GAMEMODE_CHALLENGE_SQUIRREL` | 隐藏小游戏：松鼠，在坚果底下找松鼠 |
| 50 | 32 | `GAMEMODE_TREE_OF_WISDOM` | 智慧树（不是关卡） |
| 51 | 33 | `GAMEMODE_SCARY_POTTER_1` | 解谜“破罐者”第 1 关：破罐者 |
| 52 | 34 | `GAMEMODE_SCARY_POTTER_2` | 解谜“破罐者”第 2 关：一路向左 |
| 53 | 35 | `GAMEMODE_SCARY_POTTER_3` | 解谜“破罐者”第 3 关：第三个罐子 |
| 54 | 36 | `GAMEMODE_SCARY_POTTER_4` | 解谜“破罐者”第 4 关：连锁反应 |
| 55 | 37 | `GAMEMODE_SCARY_POTTER_5` | 解谜“破罐者”第 5 关：M 的意思是金属 |
| 56 | 38 | `GAMEMODE_SCARY_POTTER_6` | 解谜“破罐者”第 6 关：胆怯的制陶工 |
| 57 | 39 | `GAMEMODE_SCARY_POTTER_7` | 解谜“破罐者”第 7 关：变戏法 |
| 58 | 3A | `GAMEMODE_SCARY_POTTER_8` | 解谜“破罐者”第 8 关：另一个连锁反应 |
| 59 | 3B | `GAMEMODE_SCARY_POTTER_9` | 解谜“破罐者”第 9 关：罐子王牌 |
| 60 | 3C | `GAMEMODE_SCARY_POTTER_ENDLESS` | 解谜“破罐者”无尽版：无尽的试炼 |
| 61 | 3D | `GAMEMODE_PUZZLE_I_ZOMBIE_1` | 解谜“我是僵尸”第 1 关：我是僵尸 |
| 62 | 3E | `GAMEMODE_PUZZLE_I_ZOMBIE_2` | 解谜“我是僵尸”第 2 关：我也是僵尸 |
| 63 | 3F | `GAMEMODE_PUZZLE_I_ZOMBIE_3` | 解谜“我是僵尸”第 3 关：你能把它挖出来吗？ |
| 64 | 40 | `GAMEMODE_PUZZLE_I_ZOMBIE_4` | 解谜“我是僵尸”第 4 关：完全傻了 |
| 65 | 41 | `GAMEMODE_PUZZLE_I_ZOMBIE_5` | 解谜“我是僵尸”第 5 关：死亡飞艇 |
| 66 | 42 | `GAMEMODE_PUZZLE_I_ZOMBIE_6` | 解谜“我是僵尸”第 6 关：我烂了！ |
| 67 | 43 | `GAMEMODE_PUZZLE_I_ZOMBIE_7` | 解谜“我是僵尸”第 7 关：僵尸摇摆 |
| 68 | 44 | `GAMEMODE_PUZZLE_I_ZOMBIE_8` | 解谜“我是僵尸”第 8 关：三连击 |
| 69 | 45 | `GAMEMODE_PUZZLE_I_ZOMBIE_9` | 解谜“我是僵尸”第 9 关：你所有大脑都是属于我的 |
| 70 | 46 | `GAMEMODE_PUZZLE_I_ZOMBIE_ENDLESS` | 解谜“我是僵尸”无尽版 |
| 71 | 47 | `GAMEMODE_UPSELL` | 试用版打完 3-5 后的推销演示：疯狂戴夫介绍完整版 |
| 72 | 48 | `GAMEMODE_INTRO` | 第一次开始冒险模式时的开场动画，播完进入冒险模式 |
| 73 | 49 | `NUM_GAME_MODES` | 游戏模式的数量（0～72） |

<a id="gameobjecttype"></a>
#### GameObjectType

鼠标点中的物体种类。源码 `ConstEnums.h:441`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `OBJECT_TYPE_NONE` | 鼠标没有点中任何东西 |
| 1 | 1 | `OBJECT_TYPE_PLANT` | 鼠标点中植物 |
| 2 | 2 | `OBJECT_TYPE_PROJECTILE` | 子弹；没有地方设定，只在光标判断里出现 |
| 3 | 3 | `OBJECT_TYPE_COIN` | 掉落物（阳光、钱币、卡片、奖励等） |
| 4 | 4 | `OBJECT_TYPE_SEEDPACKET` | 卡槽里的植物卡 |
| 5 | 5 | `OBJECT_TYPE_SHOVEL` | 铲子按钮 |
| 6 | 6 | `OBJECT_TYPE_WATERING_CAN` | 禅境花园的浇水壶按钮 |
| 7 | 7 | `OBJECT_TYPE_FERTILIZER` | 禅境花园的肥料按钮 |
| 8 | 8 | `OBJECT_TYPE_BUG_SPRAY` | 禅境花园的杀虫剂按钮 |
| 9 | 9 | `OBJECT_TYPE_PHONOGRAPH` | 禅境花园的留声机按钮 |
| 10 | A | `OBJECT_TYPE_CHOCOLATE` | 禅境花园的巧克力按钮 |
| 11 | B | `OBJECT_TYPE_GLOVE` | 禅境花园的园艺手套按钮 |
| 12 | C | `OBJECT_TYPE_MONEY_SIGN` | 禅境花园的出售牌按钮 |
| 13 | D | `OBJECT_TYPE_WHEELBARROW` | 禅境花园的手推车按钮 |
| 14 | E | `OBJECT_TYPE_TREE_FOOD` | 智慧树的肥料按钮 |
| 15 | F | `OBJECT_TYPE_NEXT_GARDEN` | 换到下一个花园的按钮（禅境花园、智慧树） |
| 16 | 10 | `OBJECT_TYPE_MENU_BUTTON` | 菜单按钮 |
| 17 | 11 | `OBJECT_TYPE_STORE_BUTTON` | 商店按钮；谁笑到最后是开战按钮，试用版推销是购买按钮 |
| 18 | 12 | `OBJECT_TYPE_SLOT_MACHINE_HANDLE` | 老虎机的摇杆 |
| 19 | 13 | `OBJECT_TYPE_SCARY_POT` | 破罐者的罐子 |
| 20 | 14 | `OBJECT_TYPE_STINKY` | 禅境花园的蜗牛（它睡着或手上拿着巧克力时） |
| 21 | 15 | `OBJECT_TYPE_TREE_OF_WISDOM` | 智慧树本身（手上拿着肥料时） |

<a id="gamescenes"></a>
#### GameScenes

当前界面。源码 `ConstEnums.h:466`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `SCENE_LOADING` | 载入画面，程序启动时的初值 |
| 1 | 1 | `SCENE_MENU` | 主菜单 |
| 2 | 2 | `SCENE_LEVEL_INTRO` | 进入关卡后的开场和选卡 |
| 3 | 3 | `SCENE_PLAYING` | 关卡进行中 |
| 4 | 4 | `SCENE_ZOMBIES_WON` | 僵尸进屋后的失败过场 |
| 5 | 5 | `SCENE_AWARD` | 过关后的奖励画面 |
| 6 | 6 | `SCENE_CREDIT` | 片尾制作名单 |
| 7 | 7 | `SCENE_CHALLENGE` | 小游戏、解谜、生存的选关页 |

<a id="gardentype"></a>
#### GardenType

禅境花园的场地。源码 `ConstEnums.h:477`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `GARDEN_MAIN` | 主花园：温室背景、白天，新得到的盆栽都先放在这里 |
| 1 | 1 | `GARDEN_MUSHROOM` | 蘑菇园：商店购买后开放，是夜间，蘑菇不会睡；任何盆栽都能放 |
| 2 | 2 | `GARDEN_WHEELBARROW` | 手推车：盆栽正放在手推车里，不在任何花园，也没有需求 |
| 3 | 3 | `GARDEN_AQUARIUM` | 水族馆：商店购买后开放，只能放水生植物 |

<a id="gravestonelayers"></a>
#### GraveStoneLayers

墓碑的绘制图层。源码 `ConstEnums.h:484`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `GRAVESTONE_LAYER_BRAIN` | 墓碑层内的次序：我是僵尸里被压扁的脑子，画在最底下 |
| 1 | 1 | `GRAVESTONE_LAYER_SQUIRREL` | 墓碑层内的次序：松鼠 |
| 2 | 2 | `GRAVESTONE_LAYER_DOOR2` | 墓碑层内的次序：非屋顶关失败画面的门框遮罩 |
| 3 | 3 | `GRAVESTONE_LAYER_STONES` | 墓碑层内的次序：墓碑 |
| 4 | 4 | `GRAVESTONE_LAYER_DOOR1` | 墓碑层内的次序：屋顶关失败画面的遮罩，盖住钻烟囱的僵尸 |
| 5 | 5 | `GRAVESTONE_LAYER_DAISIES` | 墓碑层内的次序：雏菊模式下僵尸倒地处长出的雏菊 |
| 6 | 6 | `GRAVESTONE_LAYER_BOSS_FIREBALL` | 墓碑层内的次序：僵王火球、冰球滚动时的拖尾粒子 |
| 7 | 7 | `GRAVESTONE_LAYER_BUNGEE` | 墓碑层内的次序：蹦极僵尸 |
| 8 | 8 | `GRAVESTONE_LAYER_SQUISHED_PLANT` | 墓碑层内的次序：被压扁的植物 |
| 9 | 9 | `GRAVESTONE_LAYER_RAKE` | 墓碑层内的次序：钉耙，画在本层最上面 |

<a id="griditemstate"></a>
#### GridItemState

场地物品的状态。源码 `ConstEnums.h:513`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `GRIDITEM_STATE_NORMAL` | 普通状态，新建时就是它，如墓碑、弹坑、梯子、开着的传送门 |
| 1 | 1 | `GRIDITEM_STATE_GRAVESTONE_SPECIAL` | 特殊图案的墓碑：开局随机挑一座，只影响外观 |
| 2 | 2 | `GRIDITEM_STATE_PORTAL_CLOSED` | 传送门正在关闭：不再传送，消失动画播完后删除 |
| 3 | 3 | `GRIDITEM_STATE_SCARY_POT_QUESTION` | 问号罐，砸罐子关卡里罐子的默认外观 |
| 4 | 4 | `GRIDITEM_STATE_SCARY_POT_LEAF` | 绿叶罐，里面一定是植物 |
| 5 | 5 | `GRIDITEM_STATE_SCARY_POT_ZOMBIE` | 僵尸图案的罐子；没有代码设成它，只在绘制和碎裂时判断 |
| 6 | 6 | `GRIDITEM_STATE_SQUIRREL_WAITING` | 松鼠躲在植物后等待，100～500 帧后探头或啃植物 |
| 7 | 7 | `GRIDITEM_STATE_SQUIRREL_PEEKING` | 松鼠探头，持续 50 帧 |
| 8 | 8 | `GRIDITEM_STATE_SQUIRREL_RUNNING_UP` | 藏身的植物没了，松鼠往上一格逃跑，持续 50 帧 |
| 9 | 9 | `GRIDITEM_STATE_SQUIRREL_RUNNING_DOWN` | 藏身的植物没了，松鼠往下一格逃跑，持续 50 帧 |
| 10 | A | `GRIDITEM_STATE_SQUIRREL_RUNNING_LEFT` | 藏身的植物没了，松鼠往左一格逃跑，持续 50 帧 |
| 11 | B | `GRIDITEM_STATE_SQUIRREL_RUNNING_RIGHT` | 藏身的植物没了，松鼠往右一格逃跑，持续 50 帧 |
| 12 | C | `GRIDITEM_STATE_SQUIRREL_CAUGHT` | 松鼠无处可逃被抓到，100 帧后消失 |
| 13 | D | `GRIDITEM_STATE_SQUIRREL_ZOMBIE` | 藏在植物后的是普通僵尸，植物没了就跳出来 |
| 14 | E | `GRIDITEM_STATE_ZEN_TOOL_WATERING_CAN` | 花园工具：普通水壶 |
| 15 | F | `GRIDITEM_STATE_ZEN_TOOL_FERTILIZER` | 花园工具：肥料；智慧树的树肥也用它 |
| 16 | 10 | `GRIDITEM_STATE_ZEN_TOOL_BUG_SPRAY` | 花园工具：杀虫剂 |
| 17 | 11 | `GRIDITEM_STATE_ZEN_TOOL_PHONOGRAPH` | 花园工具：留声机，动画播两遍后才生效 |
| 18 | 12 | `GRIDITEM_STATE_ZEN_TOOL_GOLD_WATERING_CAN` | 花园工具：金水壶，一次浇灌范围内所有缺水盆栽 |
| 19 | 13 | `GRIDITEM_STINKY_WALKING_LEFT` | 蜗牛向左爬 |
| 20 | 14 | `GRIDITEM_STINKY_TURNING_LEFT` | 蜗牛正在转身，转完向左爬 |
| 21 | 15 | `GRIDITEM_STINKY_WALKING_RIGHT` | 蜗牛向右爬 |
| 22 | 16 | `GRIDITEM_STINKY_TURNING_RIGHT` | 蜗牛正在转身，转完向右爬 |
| 23 | 17 | `GRIDITEM_STINKY_SLEEPING` | 蜗牛缩在壳里睡觉 |
| 24 | 18 | `GRIDITEM_STINKY_FALLING_ASLEEP` | 蜗牛正在缩进壳里入睡 |
| 25 | 19 | `GRIDITEM_STINKY_WAKING_UP` | 蜗牛正在醒来，动画播完后向左爬 |
| 26 | 1A | `GRIDITEM_STATE_RAKE_ATTRACTING` | 钉耙刚放好：让下一只能走这行的僵尸出现在本行 |
| 27 | 1B | `GRIDITEM_STATE_RAKE_WAITING` | 钉耙已引来僵尸，等它踩上 |
| 28 | 1C | `GRIDITEM_STATE_RAKE_TRIGGERED` | 钉耙被踩中弹起：造成 1800 伤害，200 帧后消失 |
| 29 | 1D | `GRIDITEM_STATE_BRAIN_SQUISHED` | 脑子被压扁（我是僵尸），500 帧后消失 |

<a id="griditemtype"></a>
#### GridItemType

场地物品的种类。源码 `ConstEnums.h:497`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `GRIDITEM_NONE` | 没有类型，新建时的初始值 |
| 1 | 1 | `GRIDITEM_GRAVESTONE` | 墓碑 |
| 2 | 2 | `GRIDITEM_CRATER` | 弹坑（毁灭菇炸出），倒计时到 0 后消失 |
| 3 | 3 | `GRIDITEM_LADDER` | 梯子，扶梯僵尸搭在植物上的 |
| 4 | 4 | `GRIDITEM_PORTAL_CIRCLE` | 圆形传送门，同形状的两个互通 |
| 5 | 5 | `GRIDITEM_PORTAL_SQUARE` | 方形传送门，同形状的两个互通 |
| 6 | 6 | `GRIDITEM_BRAIN` | 僵尸水族馆里投喂的脑子，同时最多 3 个 |
| 7 | 7 | `GRIDITEM_SCARY_POT` | 罐子（砸罐子） |
| 8 | 8 | `GRIDITEM_SQUIRREL` | 松鼠（松鼠小游戏） |
| 9 | 9 | `GRIDITEM_ZEN_TOOL` | 禅境花园里正在使用的工具，智慧树的树肥也用它 |
| 10 | A | `GRIDITEM_STINKY` | 蜗牛，只在主花园出现 |
| 11 | B | `GRIDITEM_RAKE` | 钉耙 |
| 12 | C | `GRIDITEM_IZOMBIE_BRAIN` | 我是僵尸每行左端的脑子 |

<a id="gridsquaretype"></a>
#### GridSquareType

格子的种类。源码 `ConstEnums.h:546`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `GRIDSQUARE_NONE` | 无效格，不能种植；没有代码设成它 |
| 1 | 1 | `GRIDSQUARE_GRASS` | 普通格（草地、屋顶都算），默认值 |
| 2 | 2 | `GRIDSQUARE_DIRT` | 裸露的泥土，不能种植 |
| 3 | 3 | `GRIDSQUARE_POOL` | 水池格 |
| 4 | 4 | `GRIDSQUARE_HIGH_GROUND` | 高地格；没有关卡用到，高地行从未被设定 |

<a id="helmtype"></a>
#### HelmType

一类防具（头上）。源码 `ConstEnums.h:554`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `HELMTYPE_NONE` | 没有头部防具 |
| 1 | 1 | `HELMTYPE_TRAFFIC_CONE` | 路障，370 血 |
| 2 | 2 | `HELMTYPE_PAIL` | 铁桶，1100 血 |
| 3 | 3 | `HELMTYPE_FOOTBALL` | 橄榄球头盔，1400 血 |
| 4 | 4 | `HELMTYPE_DIGGER` | 矿工安全帽，100 血 |
| 5 | 5 | `HELMTYPE_REDEYES` | 红眼；没有使用 |
| 6 | 6 | `HELMTYPE_HEADBAND` | 头带；没有使用 |
| 7 | 7 | `HELMTYPE_BOBSLED` | 雪橇，记在小队队长身上，300 血 |
| 8 | 8 | `HELMTYPE_WALLNUT` | 坚果僵尸的坚果头，1100 血 |
| 9 | 9 | `HELMTYPE_TALLNUT` | 高坚果僵尸的高坚果头，2200 血 |

<a id="ingamebuttons"></a>
#### InGameButtons

战场上按钮的编号。源码 `ConstEnums.h:567`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `GAME_MENU_BUTTON` | 关卡右上角的菜单按钮；花园和智慧树里标成主菜单 |
| 1 | 1 | `GAME_STORE_BUTTON` | 花园和智慧树的商店按钮；谁笑到最后、试玩版促销画面也用它 |

<a id="lawnmowerstate"></a>
#### LawnMowerState

小推车的状态。源码 `ConstEnums.h:572`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `MOWER_ROLLING_IN` | 补充的小推车正从左侧滑入，历时 100 帧 |
| 1 | 1 | `MOWER_READY` | 停在左端待命，默认状态 |
| 2 | 2 | `MOWER_TRIGGERED` | 已启动，正向右碾压 |
| 3 | 3 | `MOWER_SQUISHED` | 被僵王的火球或冰球压扁，500 帧后消失 |

<a id="lawnmowertype"></a>
#### LawnMowerType

小推车的种类。源码 `ConstEnums.h:579`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `LAWNMOWER_LAWN` | 小推车；没买泳池清洁车时水路行也用它，下水即报废 |
| 1 | 1 | `LAWNMOWER_POOL` | 泳池清洁车，水路行用，需在商店购买 |
| 2 | 2 | `LAWNMOWER_ROOF` | 屋顶清洁车，屋顶关用，需在商店购买 |
| 3 | 3 | `LAWNMOWER_SUPER_MOWER` | 加强版小推车外观（作弊码切换）；只作贴图缓存编号，不会是类型值 |
| 4 | 4 | `NUM_MOWER_TYPES` | 小推车种类数，贴图缓存数组的大小 |

<a id="magnetitemtype"></a>
#### MagnetItemType

磁力菇吸到的物品。源码 `Lawn/Plant.h:105`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `MAGNET_ITEM_NONE` | 空位，没有吸着物品 |
| 1 | 1 | `MAGNET_ITEM_PAIL_1` | 磁力菇吸来的铁桶，完好 |
| 2 | 2 | `MAGNET_ITEM_PAIL_2` | 磁力菇吸来的铁桶，轻度破损 |
| 3 | 3 | `MAGNET_ITEM_PAIL_3` | 磁力菇吸来的铁桶，重度破损 |
| 4 | 4 | `MAGNET_ITEM_FOOTBALL_HELMET_1` | 磁力菇吸来的橄榄球头盔，完好 |
| 5 | 5 | `MAGNET_ITEM_FOOTBALL_HELMET_2` | 磁力菇吸来的橄榄球头盔，轻度破损 |
| 6 | 6 | `MAGNET_ITEM_FOOTBALL_HELMET_3` | 磁力菇吸来的橄榄球头盔，重度破损 |
| 7 | 7 | `MAGNET_ITEM_DOOR_1` | 磁力菇吸来的铁栅门，完好 |
| 8 | 8 | `MAGNET_ITEM_DOOR_2` | 磁力菇吸来的铁栅门，轻度破损 |
| 9 | 9 | `MAGNET_ITEM_DOOR_3` | 磁力菇吸来的铁栅门，重度破损 |
| 10 | A | `MAGNET_ITEM_POGO_1` | 磁力菇吸来的跳跳杆，当时僵尸手臂还在 |
| 11 | B | `MAGNET_ITEM_POGO_2` | 跳跳杆的中间破损外观；没有代码设成它，只在绘制时读取 |
| 12 | C | `MAGNET_ITEM_POGO_3` | 磁力菇吸来的跳跳杆，当时僵尸已断臂 |
| 13 | D | `MAGNET_ITEM_JACK_IN_THE_BOX` | 磁力菇吸来的玩偶匣 |
| 14 | E | `MAGNET_ITEM_LADDER_1` | 磁力菇从扶梯僵尸手里吸来的扶梯，完好 |
| 15 | F | `MAGNET_ITEM_LADDER_2` | 磁力菇从扶梯僵尸手里吸来的扶梯，轻度破损 |
| 16 | 10 | `MAGNET_ITEM_LADDER_3` | 磁力菇从扶梯僵尸手里吸来的扶梯，重度破损 |
| 17 | 11 | `MAGNET_ITEM_LADDER_PLACED` | 磁力菇吸来的扶梯，原本已搭在植物上 |
| 18 | 12 | `MAGNET_ITEM_SILVER_COIN` | 吸金磁吸来的银币 |
| 19 | 13 | `MAGNET_ITEM_GOLD_COIN` | 吸金磁吸来的金币 |
| 20 | 14 | `MAGNET_ITEM_DIAMOND` | 吸金磁吸来的钻石 |
| 21 | 15 | `MAGNET_ITEM_PICK_AXE` | 磁力菇吸来的矿工僵尸的镐子 |

<a id="messagestyle"></a>
#### MessageStyle

提示文字的样式。源码 `ConstEnums.h:587`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `MESSAGE_STYLE_OFF` | 没有字幕 |
| 1 | 1 | `MESSAGE_STYLE_TUTORIAL_LEVEL1` | 第一关教程字幕，显示 500 帧；阳光不足、冷却未好的提示也用它 |
| 2 | 2 | `MESSAGE_STYLE_TUTORIAL_LEVEL1_STAY` | 第一关教程字幕，一直显示到被清除或替换 |
| 3 | 3 | `MESSAGE_STYLE_TUTORIAL_LEVEL2` | 第二关教程字幕，显示 500 帧 |
| 4 | 4 | `MESSAGE_STYLE_TUTORIAL_LATER` | 后续关卡教程字幕，显示 500 帧 |
| 5 | 5 | `MESSAGE_STYLE_TUTORIAL_LATER_STAY` | 后续关卡教程字幕，一直显示到被清除或替换 |
| 6 | 6 | `MESSAGE_STYLE_HINT_LONG` | 底部提示条，显示 1500 帧 |
| 7 | 7 | `MESSAGE_STYLE_HINT_FAST` | 底部提示条，显示 500 帧（种植失败等提示） |
| 8 | 8 | `MESSAGE_STYLE_HINT_STAY` | 底部提示条，一直显示到被清除或替换（铲子教程等） |
| 9 | 9 | `MESSAGE_STYLE_HINT_TALL_FAST` | 加高的底部提示条，显示 500 帧 |
| 10 | A | `MESSAGE_STYLE_HINT_TALL_UNLOCKMESSAGE` | 解锁小游戏、解谜、生存模式的提示，加高提示条，显示 500 帧；测试版 0.9.9.1029 里值 10 的名字是 `MESSAGE_STYLE_HINT_TALL_10SECONDS` |
| 11 | B | `MESSAGE_STYLE_HINT_TALL_LONG` | 加高的底部提示条，显示 1500 帧 |
| 12 | C | `MESSAGE_STYLE_BIG_MIDDLE` | 屏幕中央大字幕，显示 1500 帧（生存模式每轮提示） |
| 13 | D | `MESSAGE_STYLE_BIG_MIDDLE_FAST` | 屏幕中央大字幕，显示 500 帧 |
| 14 | E | `MESSAGE_STYLE_HOUSE_NAME` | 开场的房屋名或关卡名，白字，共显示 250 帧，最后 16 帧淡出；生存模式附已完成旗数 |
| 15 | F | `MESSAGE_STYLE_HUGE_WAVE` | “一大波僵尸即将来袭”的红色大字，逐字出现，显示 750 帧 |
| 16 | 10 | `MESSAGE_STYLE_SLOT_MACHINE` | 老虎机关卡上方的小字提示，显示 750 帧 |
| 17 | 11 | `MESSAGE_STYLE_ZEN_GARDEN_LONG` | 禅境花园教程的底部提示条，显示 1500 帧 |

<a id="mowerheight"></a>
#### MowerHeight

小推车的高度状态。源码 `ConstEnums.h:609`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `MOWER_HEIGHT_LAND` | 小推车在陆地上 |
| 1 | 1 | `MOWER_HEIGHT_DOWN_TO_POOL` | 泳池清洁车正在下水，下降 28 像素后入水 |
| 2 | 2 | `MOWER_HEIGHT_IN_POOL` | 泳池清洁车在水中行驶 |
| 3 | 3 | `MOWER_HEIGHT_UP_TO_LAND` | 泳池清洁车正在上岸 |

<a id="musicburststate"></a>
#### MusicBurstState

音乐高潮段的状态。源码 `Lawn/System/Music.h:53`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `MUSIC_BURST_OFF` | 平时状态，只放主旋律；屏上僵尸达到 10 只时开始加强 |
| 1 | 1 | `MUSIC_BURST_STARTING` | 正在加强：镲片在 400 帧内淡入，鼓点排队加入 |
| 2 | 2 | `MUSIC_BURST_ON` | 加强中：至少 800 帧，之后屏上僵尸少于 4 只才结束 |
| 3 | 3 | `MUSIC_BURST_FINISHING` | 正在恢复：加强声部在 800 帧内淡出（夜间曲 1100 帧） |

<a id="musicdrumsstate"></a>
#### MusicDrumsState

音乐鼓点的状态。源码 `Lawn/System/Music.h:61`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `MUSIC_DRUMS_OFF` | 鼓点声部照常同步播放，但音量为 0 |
| 1 | 1 | `MUSIC_DRUMS_ON_QUEUED` | 鼓点待开：等主旋律走到下一段边界才出声 |
| 2 | 2 | `MUSIC_DRUMS_ON` | 鼓点正以正常音量播放 |
| 3 | 3 | `MUSIC_DRUMS_OFF_QUEUED` | 鼓点待关：仍正常出声，主旋律到下一段边界才开始淡出 |
| 4 | 4 | `MUSIC_DRUMS_FADING` | 鼓点淡出中：50 帧内降到静音（夜间曲 800 帧） |

<a id="musicfile"></a>
#### MusicFile

音乐文件。源码 `Lawn/System/Music.h:43`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `MUSIC_FILE_NONE` | 没有音乐文件：这个声部当前不播放 |
| 1 | 1 | `MUSIC_FILE_MAIN_MUSIC` | 主旋律声部，文件 mainmusic.mo3 |
| 2 | 2 | `MUSIC_FILE_DRUMS` | 鼓点声部，同样读 mainmusic.mo3，只开鼓的音轨 |
| 3 | 3 | `MUSIC_FILE_HIHATS` | 镲片声部，文件 mainmusic_hihats.mo3 |
| 4 | 4 | `MUSIC_FILE_CREDITS_ZOMBIES_ON_YOUR_LAWN` | 片尾 MV 歌曲 ZombiesOnYourLawn.ogg，只播一遍不循环 |
| 5 | 5 | `NUM_MUSIC_FILES` | 编号上限（编号从 1 起，实有 4 个文件），只作数组大小 |

<a id="musictune"></a>
#### MusicTune

音乐曲目。源码 `Lawn/System/Music.h:24`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `MUSIC_TUNE_NONE` | 没有播放音乐 |
| 1 | 1 | `MUSIC_TUNE_DAY_GRASSWALK` | 白天草地关卡，也是默认曲目 |
| 2 | 2 | `MUSIC_TUNE_NIGHT_MOONGRAINS` | 夜晚关卡（浓雾以外） |
| 3 | 3 | `MUSIC_TUNE_POOL_WATERYGRAVES` | 白天泳池关卡 |
| 4 | 4 | `MUSIC_TUNE_FOG_RIGORMORMIST` | 浓雾关卡 |
| 5 | 5 | `MUSIC_TUNE_ROOF_GRAZETHEROOF` | 屋顶关卡 |
| 6 | 6 | `MUSIC_TUNE_CHOOSE_YOUR_SEEDS` | 选卡界面、图鉴、小游戏等模式的选关界面 |
| 7 | 7 | `MUSIC_TUNE_TITLE_CRAZY_DAVE_MAIN_THEME` | 载入画面、主菜单、商店，以及疯狂戴夫出场时 |
| 8 | 8 | `MUSIC_TUNE_ZEN_GARDEN` | 禅境花园、智慧树 |
| 9 | 9 | `MUSIC_TUNE_PUZZLE_CEREBRAWL` | 解谜模式（砸罐子、我是僵尸） |
| 10 | A | `MUSIC_TUNE_MINIGAME_LOONBOON` | 坚果保龄球、锤僵尸、小僵尸大麻烦、蹦极闪电战等关卡 |
| 11 | B | `MUSIC_TUNE_CONVEYER` | 冒险 1-10、2-10、3-10 和柱子关卡 |
| 12 | C | `MUSIC_TUNE_FINAL_BOSS_BRAINIAC_MANIAC` | 僵王博士关卡 |
| 13 | D | `MUSIC_TUNE_CREDITS_ZOMBIES_ON_YOUR_LAWN` | 片尾 MV |
| 14 | E | `NUM_MUSIC_TUNES` | 曲目编号上限；没有使用 |

<a id="notrecommend"></a>
#### NotRecommend

不推荐某植物的理由（位）。源码 `ConstEnums.h:616`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `NOT_RECOMMENDED_NOCTURNAL` | 选卡不推荐原因的位号：夜间植物不适合白天，已选咖啡豆时不算 |
| 1 | 1 | `NOT_RECOMMENDED_NEEDS_POOL` | 选卡不推荐原因的位号：水生植物需要水池 |
| 2 | 2 | `NOT_RECOMMENDED_NEEDS_GRAVES` | 选卡不推荐原因的位号：墓碑吞噬者需要有墓碑的场地 |
| 3 | 3 | `NOT_RECOMMENDED_NEEDS_FOG` | 选卡不推荐原因的位号：路灯花需要有雾的场地 |
| 4 | 4 | `NOT_RECOMMENDED_NEEDS_ROOF` | 选卡不推荐原因的位号：花盆只适合屋顶 |
| 5 | 5 | `NOT_RECOMMENDED_ON_ROOF` | 选卡不推荐原因的位号：地刺、地刺王不适合屋顶 |
| 6 | 6 | `NOT_RECOMMENDED_FOR_CHALLENGE` | 选卡不推荐原因的位号：不适合当前小游戏；没有使用 |
| 7 | 7 | `NOT_RECOMMENDED_AT_NIGHT` | 选卡不推荐原因的位号：咖啡豆不适合夜晚关卡 |

<a id="packetupgrade"></a>
#### PacketUpgrade

可以购买的卡槽数。源码 `ConstEnums.h:627`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PACKET_UPGRADE_6_MAX` | 没买过卡槽扩充，共 6 格 |
| 1 | 1 | `PACKET_UPGRADE_7_MAX` | 买过 1 次卡槽扩充，共 7 格 |
| 2 | 2 | `PACKET_UPGRADE_8_MAX` | 买过 2 次卡槽扩充，共 8 格 |
| 3 | 3 | `PACKET_UPGRADE_9_MAX` | 买过 3 次卡槽扩充，共 9 格 |
| 4 | 4 | `PACKET_UPGRADE_10_MAX` | 买过 4 次卡槽扩充，共 10 格，已到上限 |

<a id="particleemitterid"></a>
#### ParticleEmitterID

粒子发射器的编号（只有空值）。源码 `ConstEnums.h:1406`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PARTICLEEMITTERID_NULL` | 空编号，表示没有对应的粒子发射器 |

<a id="particleid"></a>
#### ParticleID

粒子的编号（只有空值）。源码 `ConstEnums.h:1405`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PARTICLEID_NULL` | 空编号，表示没有对应的粒子 |

<a id="particlesystemid"></a>
#### ParticleSystemID

粒子系统的编号（只有空值）。源码 `ConstEnums.h:1407`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PARTICLESYSTEMID_NULL` | 空编号，表示没有对应的粒子系统 |

<a id="plant_layer"></a>
#### PLANT_LAYER

植物的绘制图层。源码 `Lawn/Plant.h:85`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `PLANT_LAYER_BELOW` | 绘制次序减 1：画在植物后面，如刚射出的子弹、花盆的光 |
| 0 | 0 | `PLANT_LAYER_MAIN` | 植物自己的绘制次序 |
| 1 | 1 | `PLANT_LAYER_REANIM` | 绘制次序加 1：植物的身体动画 |
| 2 | 2 | `PLANT_LAYER_REANIM_HEAD` | 绘制次序加 2：植物的头部动画，睡觉的 Zzz 也用 |
| 3 | 3 | `PLANT_LAYER_REANIM_BLINK` | 绘制次序加 3：眨眼动画；没有使用，眨眼动画直接附在头上 |
| 4 | 4 | `PLANT_LAYER_ON_TOP` | 绘制次序加 4：盖在植物上的粒子，如坚果碎屑 |
| 5 | 5 | `NUM_PLANT_LAYERS` | 每级植物次序占的层数，计算绘制次序时乘以 5 |

<a id="plant_order"></a>
#### PLANT_ORDER

绘制时格子里植物的先后。源码 `Lawn/Plant.h:96`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PLANT_ORDER_LILYPAD` | 睡莲、花盆：同格里垫在最底下（花园里的睡莲除外） |
| 1 | 1 | `PLANT_ORDER_NORMAL` | 一般植物，默认值 |
| 2 | 2 | `PLANT_ORDER_PUMPKIN` | 南瓜头，画在所套植物之上 |
| 3 | 3 | `PLANT_ORDER_FLYER` | 咖啡豆，画在同格最上面 |
| 4 | 4 | `PLANT_ORDER_CHERRYBOMB` | 樱桃炸弹；没有使用 |

<a id="plantid"></a>
#### PlantID

植物的编号（只有空值）。源码 `ConstEnums.h:1408`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PLANTID_NULL` | 空编号，表示没有对应的植物 |

<a id="plantingreason"></a>
#### PlantingReason

能不能种，以及不能种的理由。源码 `ConstEnums.h:759`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PLANTING_OK` | 可以种 |
| 1 | 1 | `PLANTING_NOT_HERE` | 这里不能种：出界、已有植物、有罐子或冰道、泥土格等 |
| 2 | 2 | `PLANTING_ONLY_ON_GRAVES` | 墓碑吞噬者只能种在墓碑上 |
| 3 | 3 | `PLANTING_ONLY_IN_POOL` | 睡莲、缠绕海草、海兵菇只能种在水里 |
| 4 | 4 | `PLANTING_ONLY_ON_GROUND` | 土豆地雷不能种在睡莲上 |
| 5 | 5 | `PLANTING_NEEDS_POT` | 屋顶上要先有花盆 |
| 6 | 6 | `PLANTING_NOT_ON_ART` | 艺术关卡这一格指定了别的植物 |
| 7 | 7 | `PLANTING_NOT_PASSED_LINE` | 坚果保龄球只能放在左边 3 列 |
| 8 | 8 | `PLANTING_NEEDS_UPGRADE` | 紫卡要种在对应的低级植物上 |
| 9 | 9 | `PLANTING_NOT_ON_GRAVE` | 墓碑上不能种 |
| 10 | A | `PLANTING_NOT_ON_CRATER` | 弹坑上不能种 |
| 11 | B | `PLANTING_NOT_ON_WATER` | 非水生植物不能直接种在水面上，也不能放进水族馆 |
| 12 | C | `PLANTING_NEEDS_GROUND` | 地刺、地刺王只能直接种在陆地上 |
| 13 | D | `PLANTING_NEEDS_SLEEPING` | 咖啡豆只能用在睡着的植物上 |

<a id="plantonbungeestate"></a>
#### PlantOnBungeeState

植物被蹦极僵尸抓取的状态。源码 `Lawn/Plant.h:25`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `NOT_ON_BUNGEE` | 没有被蹦极僵尸抓住，默认值 |
| 1 | 1 | `GETTING_GRABBED_BY_BUNGEE` | 已被蹦极僵尸抓住，还没带上天；僵尸这时被打死就放下 |
| 2 | 2 | `RISING_WITH_BUNGEE` | 正被蹦极僵尸带上天，不再算在场上；僵尸被打死植物也消失 |

<a id="plantpriority"></a>
#### PlantPriority

鼠标选中格子里植物的优先次序。源码 `ConstEnums.h:746`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TOPPLANT_EATING_ORDER` | 取植物的次序：南瓜头、一般植物、睡莲花盆；僵尸啃食用 |
| 1 | 1 | `TOPPLANT_DIGGING_ORDER` | 取植物的次序：一般植物、睡莲花盆，不含南瓜头；铲子用 |
| 2 | 2 | `TOPPLANT_BUNGEE_ORDER` | 取植物的次序：咖啡豆、一般植物、南瓜头、睡莲花盆；蹦极僵尸用 |
| 3 | 3 | `TOPPLANT_CATAPULT_ORDER` | 取植物的次序同蹦极；投石车僵尸选目标和篮球命中时用 |
| 4 | 4 | `TOPPLANT_ZEN_TOOL_ORDER` | 取植物的次序：咖啡豆、南瓜头、一般植物、睡莲花盆；花园工具用 |
| 5 | 5 | `TOPPLANT_ANY` | 取植物的次序同投石车；宝石迷阵等只求取到任一植物时用 |
| 6 | 6 | `TOPPLANT_ONLY_NORMAL_POSITION` | 只取一般位置的植物 |
| 7 | 7 | `TOPPLANT_ONLY_FLYING` | 只取咖啡豆；没有地方用到 |
| 8 | 8 | `TOPPLANT_ONLY_PUMPKIN` | 只取南瓜头 |
| 9 | 9 | `TOPPLANT_ONLY_UNDER_PLANT` | 只取底下的睡莲或花盆 |

<a id="plantrowtype"></a>
#### PlantRowType

行的种类。源码 `ConstEnums.h:776`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PLANTROW_DIRT` | 泥土行（含五行场地的第 6 行），不能种植，一般不出僵尸 |
| 1 | 1 | `PLANTROW_NORMAL` | 普通陆地行（草地或屋顶） |
| 2 | 2 | `PLANTROW_POOL` | 水路 |
| 3 | 3 | `PLANTROW_HIGH_GROUND` | 高地行；没有代码设成它，只有判断 |

<a id="plantstate"></a>
#### PlantState

植物的状态。源码 `Lawn/Plant.h:32`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `STATE_NOTREADY` | 默认状态；土豆地雷未出土、窝瓜待命也是它 |
| 1 | 1 | `STATE_READY` | 待命可行动：大嘴花、胆小菇，及冷却完的磁力菇、吸金磁 |
| 2 | 2 | `STATE_DOINGSPECIAL` | 特殊能力发动中：毁灭菇、寒冰菇、三叶草、咖啡豆 |
| 3 | 3 | `STATE_SQUASH_LOOK` | 窝瓜发现目标，转头看，80 帧 |
| 4 | 4 | `STATE_SQUASH_PRE_LAUNCH` | 窝瓜起跳前的动作，45 帧 |
| 5 | 5 | `STATE_SQUASH_RISING` | 窝瓜跳起移到目标上方，50 帧 |
| 6 | 6 | `STATE_SQUASH_FALLING` | 窝瓜砸下，10 帧，第 5 帧造成伤害 |
| 7 | 7 | `STATE_SQUASH_DONE_FALLING` | 窝瓜已落地，100 帧后消失 |
| 8 | 8 | `STATE_GRAVEBUSTER_LANDING` | 墓碑吞噬者正落到墓碑上 |
| 9 | 9 | `STATE_GRAVEBUSTER_EATING` | 墓碑吞噬者正在啃墓碑，400 帧后啃完 |
| 10 | A | `STATE_CHOMPER_BITING` | 大嘴花张口咬，70 帧后判定咬没咬到 |
| 11 | B | `STATE_CHOMPER_BITING_GOT_ONE` | 大嘴花咬到并吃掉僵尸，等动画播完开始咀嚼 |
| 12 | C | `STATE_CHOMPER_BITING_MISSED` | 大嘴花咬空，或只咬伤巨人、僵王，动画播完恢复待命 |
| 13 | D | `STATE_CHOMPER_DIGESTING` | 大嘴花咀嚼中，4000 帧 |
| 14 | E | `STATE_CHOMPER_SWALLOWING` | 大嘴花正在吞咽，动画播完恢复待命 |
| 15 | F | `STATE_POTATO_RISING` | 土豆地雷正在出土 |
| 16 | 10 | `STATE_POTATO_ARMED` | 土豆地雷已出土，碰到僵尸就爆炸 |
| 17 | 11 | `STATE_POTATO_MASHED` | 土豆地雷被压扁；没有使用 |
| 18 | 12 | `STATE_SPIKEWEED_ATTACKING` | 地刺、地刺王正在攻击，100 帧 |
| 19 | 13 | `STATE_SPIKEWEED_ATTACKING_2` | 地刺的第二段攻击；没有使用 |
| 20 | 14 | `STATE_SCAREDYSHROOM_LOWERING` | 胆小菇正在缩头，不能攻击 |
| 21 | 15 | `STATE_SCAREDYSHROOM_SCARED` | 胆小菇缩着，附近僵尸离开才伸出来 |
| 22 | 16 | `STATE_SCAREDYSHROOM_RAISING` | 胆小菇正在伸出来，动画播完恢复待命 |
| 23 | 17 | `STATE_SUNSHROOM_SMALL` | 阳光菇未长大，产小阳光，12000 帧后长大 |
| 24 | 18 | `STATE_SUNSHROOM_GROWING` | 阳光菇正在长大，这段时间不产阳光 |
| 25 | 19 | `STATE_SUNSHROOM_BIG` | 阳光菇已长大，产普通阳光 |
| 26 | 1A | `STATE_MAGNETSHROOM_SUCKING` | 磁力菇、吸金磁正在吸东西 |
| 27 | 1B | `STATE_MAGNETSHROOM_CHARGING` | 磁力菇冷却中（从开吸算共 1500 帧）；吸金磁冷却 200～300 帧 |
| 28 | 1C | `STATE_BOWLING_UP` | 保龄球坚果正滚向上一行 |
| 29 | 1D | `STATE_BOWLING_DOWN` | 保龄球坚果正滚向下一行 |
| 30 | 1E | `STATE_CACTUS_LOW` | 仙人掌低姿态，攻击地面僵尸 |
| 31 | 1F | `STATE_CACTUS_RISING` | 仙人掌正在升高，准备打气球 |
| 32 | 20 | `STATE_CACTUS_HIGH` | 仙人掌已升高，攻击空中的气球僵尸 |
| 33 | 21 | `STATE_CACTUS_LOWERING` | 仙人掌正在降低 |
| 34 | 22 | `STATE_TANGLEKELP_GRABBING` | 缠绕海草正拖僵尸下水，100 帧后一起消失 |
| 35 | 23 | `STATE_COBCANNON_ARMING` | 玉米加农炮等待装填：新种 500 帧，发射后 3000 帧 |
| 36 | 24 | `STATE_COBCANNON_LOADING` | 玉米加农炮正在装弹，动画播完即可发射 |
| 37 | 25 | `STATE_COBCANNON_READY` | 玉米加农炮已装好，点击可瞄准发射 |
| 38 | 26 | `STATE_COBCANNON_FIRING` | 玉米加农炮正在发射 |
| 39 | 27 | `STATE_KERNELPULT_BUTTER` | 玉米投手这次要投黄油（四分之一概率） |
| 40 | 28 | `STATE_UMBRELLA_TRIGGERED` | 叶子保护伞刚被触发，5 帧后进入弹开状态 |
| 41 | 29 | `STATE_UMBRELLA_REFLECTING` | 叶子保护伞正张开，弹开打来的篮球 |
| 42 | 2A | `STATE_IMITATER_MORPHING` | 模仿者正在变身，动画播完换成所选植物 |
| 43 | 2B | `STATE_ZEN_GARDEN_WATERED` | 花园盆栽当前没有需求，但今天的需求还没满足 |
| 44 | 2C | `STATE_ZEN_GARDEN_NEEDY` | 花园盆栽需要肥料、杀虫剂或留声机 |
| 45 | 2D | `STATE_ZEN_GARDEN_HAPPY` | 花园盆栽今天的需求已满足，会发光，夜间植物醒着 |
| 46 | 2E | `STATE_MARIGOLD_ENDING` | 最后一波出现后，金盏花只再产钱 6000 帧 |
| 47 | 2F | `STATE_FLOWERPOT_INVULNERABLE` | 花盆刚种下的 100 帧，僵尸啃不动 |
| 48 | 30 | `STATE_LILYPAD_INVULNERABLE` | 睡莲刚种下的 100 帧，僵尸啃不动 |

<a id="plantsubclass"></a>
#### PlantSubClass

植物的类别。源码 `Lawn/Plant.h:13`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `SUBCLASS_NORMAL` | 不会自动开火的植物 |
| 1 | 1 | `SUBCLASS_SHOOTER` | 射手类：按攻击间隔自动寻找目标开火 |

<a id="plantweapon"></a>
#### PlantWeapon

植物的主副武器。源码 `Lawn/Plant.h:19`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `WEAPON_PRIMARY` | 主武器，默认：普通子弹；仙人掌打气球 |
| 1 | 1 | `WEAPON_SECONDARY` | 副武器：裂荚射手的后头、仙人掌打地面、玉米投手的黄油 |

<a id="pottedplant-facingdirection"></a>
#### PottedPlant::FacingDirection

盆栽的朝向。源码 `Lawn/System/PlayerInfo.h:16`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `FACING_RIGHT` | 朝右，原图方向 |
| 1 | 1 | `FACING_LEFT` | 朝左，绘制时左右翻转 |

<a id="pottedplantage"></a>
#### PottedPlantAge

盆栽的生长阶段。源码 `ConstEnums.h:783`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PLANTAGE_SPROUT` | 幼苗：一律画成小芽，除金盏花外看不出品种 |
| 1 | 1 | `PLANTAGE_SMALL` | 小株：按原大小的一半显示 |
| 2 | 2 | `PLANTAGE_MEDIUM` | 中株：按原大小的四分之三显示 |
| 3 | 3 | `PLANTAGE_FULL` | 长成：按原大小显示；每天满足一次需求后，当天会不时掉银币或金币 |

<a id="pottedplantneed"></a>
#### PottedPlantNeed

盆栽的需求。源码 `ConstEnums.h:790`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PLANTNEED_NONE` | 当前没有需求：今天已满足、刚施过肥、睡着或放在手推车里等 |
| 1 | 1 | `PLANTNEED_WATER` | 需要浇水：浇够次数后才会要肥料等；水生植物只有幼苗期要浇 |
| 2 | 2 | `PLANTNEED_FERTILIZER` | 需要施肥：还没长成的盆栽才有，每施一次肥长大一级 |
| 3 | 3 | `PLANTNEED_BUGSPRAY` | 需要杀虫剂：长成的盆栽每天随机要它或留声机，满足后掉金币 |
| 4 | 4 | `PLANTNEED_PHONOGRAPH` | 需要听留声机：长成的盆栽每天随机要它或杀虫剂，满足后掉金币 |

<a id="projectilemotion"></a>
#### ProjectileMotion

子弹的运动方式。源码 `ConstEnums.h:798`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `MOTION_STRAIGHT` | 直线向右，每帧 3.33 像素，默认值 |
| 1 | 1 | `MOTION_LOBBED` | 抛物线：投手类、玉米加农炮、投石车的篮球 |
| 2 | 2 | `MOTION_THREEPEATER` | 三线射手打上下行的豌豆：先偏到邻行再直飞 |
| 3 | 3 | `MOTION_BEE` | 向右飞，前 60 帧缓慢上升；没有代码设成它 |
| 4 | 4 | `MOTION_BEE_BACKWARDS` | 向左飞，前 60 帧缓慢上升；没有代码设成它 |
| 5 | 5 | `MOTION_PUFF` | 直线向右，75 帧后消失（小喷菇、海兵菇） |
| 6 | 6 | `MOTION_BACKWARDS` | 直线向左：裂荚射手后头、反向双发射手、僵尸的豌豆 |
| 7 | 7 | `MOTION_STAR` | 按设定的速度飞，杨桃的五个方向 |
| 8 | 8 | `MOTION_FLOAT_OVER` | 缓慢向右飘、不碰撞；没有代码设成它 |
| 9 | 9 | `MOTION_HOMING` | 追踪目标僵尸（猫尾草的尖刺） |

<a id="projectiletype"></a>
#### ProjectileType

子弹的种类。源码 `ConstEnums.h:811`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PROJECTILE_PEA` | 豌豆，伤害 20 |
| 1 | 1 | `PROJECTILE_SNOWPEA` | 冰豌豆，伤害 20，减速 |
| 2 | 2 | `PROJECTILE_CABBAGE` | 卷心菜，伤害 40 |
| 3 | 3 | `PROJECTILE_MELON` | 西瓜，伤害 80，溅射周围 |
| 4 | 4 | `PROJECTILE_PUFF` | 孢子（小喷菇、胆小菇、海兵菇），伤害 20 |
| 5 | 5 | `PROJECTILE_WINTERMELON` | 冰西瓜，伤害 80，溅射并减速 |
| 6 | 6 | `PROJECTILE_FIREBALL` | 火豌豆（豌豆穿过火炬树桩），伤害 40，溅射同行 |
| 7 | 7 | `PROJECTILE_STAR` | 星星（杨桃），伤害 20 |
| 8 | 8 | `PROJECTILE_SPIKE` | 尖刺（仙人掌、猫尾草），伤害 20 |
| 9 | 9 | `PROJECTILE_BASKETBALL` | 篮球（投石车僵尸），伤害 75 |
| 10 | A | `PROJECTILE_KERNEL` | 玉米粒，伤害 20 |
| 11 | B | `PROJECTILE_COBBIG` | 玉米炮弹：爆炸波及半径 115 内的僵尸；表里的 300 伤害用不到 |
| 12 | C | `PROJECTILE_BUTTER` | 黄油，伤害 40，定住僵尸 |
| 13 | D | `PROJECTILE_ZOMBIE_PEA` | 僵尸豌豆：豌豆射手、机枪射手僵尸打植物，伤害 20 |
| 14 | E | `NUM_PROJECTILES` | 子弹种类数，子弹定义表的大小 |

<a id="reanimationid"></a>
#### ReanimationID

动画的编号（只有空值）。源码 `ConstEnums.h:1409`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `REANIMATIONID_NULL` | 空编号，表示没有对应的动画 |

<a id="renderlayer"></a>
#### RenderLayer

绘制图层。源码 `ConstEnums.h:986`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 10000 | 2710 | `RENDER_LAYER_ROW_OFFSET` | 每行的层次增量：绘制层次 = 行×10000 + 基础层 + 偏移 |
| 100000 | 186A0 | `RENDER_LAYER_UI_BOTTOM` | 最底层：背景图；关卡进行时卡槽等底部界面也在此层 |
| 200000 | 30D40 | `RENDER_LAYER_GROUND` | 地面层：弹坑、冰道、僵尸和子弹的影子、雨滴、罐子碎片 |
| 300000 | 493E0 | `RENDER_LAYER_LAWN` | 选卡时右侧展示的僵尸所在的层 |
| 301000 | 497C8 | `RENDER_LAYER_GRAVE_STONE` | 墓碑、钉耙、松鼠等格子物件的层 |
| 302000 | 49BB0 | `RENDER_LAYER_PLANT` | 植物的层；梯子、罐子也在此层 |
| 303000 | 49F98 | `RENDER_LAYER_ZOMBIE` | 僵尸的层 |
| 304000 | 4A380 | `RENDER_LAYER_BOSS` | 没有使用；僵王各部件实际画在 PARTICLE 层 |
| 305000 | 4A768 | `RENDER_LAYER_PROJECTILE` | 子弹的层；蹦极僵尸的目标标记、保龄球关的坚果也在此层 |
| 306000 | 4AB50 | `RENDER_LAYER_LAWN_MOWER` | 小推车的层 |
| 307000 | 4AF38 | `RENDER_LAYER_PARTICLE` | 每行最上的层：火焰、水花、传送门、僵王各部件 |
| 400000 | 61A80 | `RENDER_LAYER_TOP` | 不分行、盖过所有行的层：爆炸、全屏闪光；游戏物件的默认层 |
| 500000 | 7A120 | `RENDER_LAYER_FOG` | 雾和暴风雨天气的层；路灯花的光在它上面一层 |
| 600000 | 927C0 | `RENDER_LAYER_COIN_BANK` | 钱袋的层；掉落的阳光、钱币也在此层 |
| 700000 | AAE60 | `RENDER_LAYER_UI_TOP` | 顶部界面的层 |
| 800000 | C3500 | `RENDER_LAYER_ABOVE_UI` | 界面之上的层：关卡奖励、“最后一波”字样、选卡时的卡槽 |
| 900000 | DBBA0 | `RENDER_LAYER_SCREEN_FADE` | 最上层：屏幕淡出、开场“准备”字样、失败画面 |

<a id="renderobjecttype"></a>
#### RenderObjectType

绘制项的种类。源码 `ConstEnums.h:1006`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `RENDER_ITEM_COIN` | 掉落物（阳光、钱币、奖励等） |
| 1 | 1 | `RENDER_ITEM_PROJECTILE` | 子弹 |
| 2 | 2 | `RENDER_ITEM_ZOMBIE` | 僵尸（僵王除外） |
| 3 | 3 | `RENDER_ITEM_ZOMBIE_SHADOW` | 僵尸的影子 |
| 4 | 4 | `RENDER_ITEM_ZOMBIE_BUNGEE_TARGET` | 蹦极僵尸落点的靶子标记 |
| 5 | 5 | `RENDER_ITEM_PLANT` | 植物（被蹦极僵尸抓起的除外） |
| 6 | 6 | `RENDER_ITEM_PLANT_OVERLAY` | 花园盆栽上的需求气泡（浇水、肥料、杀虫剂、留声机） |
| 7 | 7 | `RENDER_ITEM_PLANT_MAGNET_ITEMS` | 磁力菇、吸金磁正在吸过来的物品（画在最上层） |
| 8 | 8 | `RENDER_ITEM_CURSOR_PREVIEW` | 种植前格子上的半透明预览图 |
| 9 | 9 | `RENDER_ITEM_PARTICLE` | 粒子系统（附着在其他物件上的除外） |
| 10 | A | `RENDER_ITEM_REANIMATION` | 独立的动画（附着在其他物件上的除外） |
| 11 | B | `RENDER_ITEM_ICE` | 一行的冰道 |
| 12 | C | `RENDER_ITEM_TOP_UI` | 顶部界面（进度条、关卡名、字幕、光标、提示框等） |
| 13 | D | `RENDER_ITEM_FOG` | 雾 |
| 14 | E | `RENDER_ITEM_STORM` | 天气效果：雨（暴风雨夜、种子雨关），暴风雨夜的黑暗和闪电 |
| 15 | F | `RENDER_ITEM_BOTTOM_UI` | 底部界面（卡槽、铲子、菜单按钮） |
| 16 | 10 | `RENDER_ITEM_BACKDROP` | 场地背景 |
| 17 | 11 | `RENDER_ITEM_DOOR_MASK` | 失败画面里盖住进屋僵尸的房门或屋顶遮罩 |
| 18 | 12 | `RENDER_ITEM_COIN_BANK` | 钱袋（显示金钱数） |
| 19 | 13 | `RENDER_ITEM_PROJECTILE_SHADOW` | 子弹的影子 |
| 20 | 14 | `RENDER_ITEM_MOWER` | 小推车 |
| 21 | 15 | `RENDER_ITEM_SCREEN_FADE` | 屏幕淡出的遮罩（白色，每大关最后一关为黑色） |
| 22 | 16 | `RENDER_ITEM_BOSS_PART` | 僵王的一个部件（后腿、前腿、主体、后臂、火球分开画） |
| 23 | 17 | `RENDER_ITEM_GRID_ITEM` | 格子物件（墓碑、弹坑、梯子、罐子等） |
| 24 | 18 | `RENDER_ITEM_GRID_ITEM_OVERLAY` | 手拿巧克力时花园蜗牛头上的气泡 |

<a id="scarypottype"></a>
#### ScaryPotType

罐子里的东西。源码 `ConstEnums.h:1034`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `SCARYPOT_NONE` | 没有内容（初值，非罐子物件都是它） |
| 1 | 1 | `SCARYPOT_SEED` | 罐子里是植物卡片 |
| 2 | 2 | `SCARYPOT_ZOMBIE` | 罐子里是僵尸 |
| 3 | 3 | `SCARYPOT_SUN` | 罐子里是阳光 |

<a id="seedchooserstate"></a>
#### SeedChooserState

选卡界面的状态。源码 `ConstEnums.h:1041`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `CHOOSE_NORMAL` | 正常选卡 |
| 1 | 1 | `CHOOSE_VIEW_LAWN` | 点了“查看草坪”，画面移到草坪、再点击后移回 |

<a id="seedtype"></a>
#### SeedType

植物和其他卡片的种类。源码 `ConstEnums.h:1046`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `SEED_PEASHOOTER` | 豌豆射手 |
| 1 | 1 | `SEED_SUNFLOWER` | 向日葵 |
| 2 | 2 | `SEED_CHERRYBOMB` | 樱桃炸弹 |
| 3 | 3 | `SEED_WALLNUT` | 坚果 |
| 4 | 4 | `SEED_POTATOMINE` | 土豆地雷 |
| 5 | 5 | `SEED_SNOWPEA` | 寒冰射手 |
| 6 | 6 | `SEED_CHOMPER` | 大嘴花 |
| 7 | 7 | `SEED_REPEATER` | 双发射手 |
| 8 | 8 | `SEED_PUFFSHROOM` | 小喷菇 |
| 9 | 9 | `SEED_SUNSHROOM` | 阳光菇 |
| 10 | A | `SEED_FUMESHROOM` | 大喷菇 |
| 11 | B | `SEED_GRAVEBUSTER` | 墓碑吞噬者 |
| 12 | C | `SEED_HYPNOSHROOM` | 魅惑菇 |
| 13 | D | `SEED_SCAREDYSHROOM` | 胆小菇 |
| 14 | E | `SEED_ICESHROOM` | 寒冰菇 |
| 15 | F | `SEED_DOOMSHROOM` | 毁灭菇 |
| 16 | 10 | `SEED_LILYPAD` | 睡莲 |
| 17 | 11 | `SEED_SQUASH` | 窝瓜 |
| 18 | 12 | `SEED_THREEPEATER` | 三线射手 |
| 19 | 13 | `SEED_TANGLEKELP` | 缠绕海草 |
| 20 | 14 | `SEED_JALAPENO` | 火爆辣椒 |
| 21 | 15 | `SEED_SPIKEWEED` | 地刺 |
| 22 | 16 | `SEED_TORCHWOOD` | 火炬树桩 |
| 23 | 17 | `SEED_TALLNUT` | 高坚果 |
| 24 | 18 | `SEED_SEASHROOM` | 海兵菇 |
| 25 | 19 | `SEED_PLANTERN` | 路灯花 |
| 26 | 1A | `SEED_CACTUS` | 仙人掌 |
| 27 | 1B | `SEED_BLOVER` | 三叶草 |
| 28 | 1C | `SEED_SPLITPEA` | 裂荚射手 |
| 29 | 1D | `SEED_STARFRUIT` | 杨桃 |
| 30 | 1E | `SEED_PUMPKINSHELL` | 南瓜头 |
| 31 | 1F | `SEED_MAGNETSHROOM` | 磁力菇 |
| 32 | 20 | `SEED_CABBAGEPULT` | 卷心菜投手 |
| 33 | 21 | `SEED_FLOWERPOT` | 花盆 |
| 34 | 22 | `SEED_KERNELPULT` | 玉米投手 |
| 35 | 23 | `SEED_INSTANT_COFFEE` | 咖啡豆 |
| 36 | 24 | `SEED_GARLIC` | 大蒜 |
| 37 | 25 | `SEED_UMBRELLA` | 叶子保护伞 |
| 38 | 26 | `SEED_MARIGOLD` | 金盏花 |
| 39 | 27 | `SEED_MELONPULT` | 西瓜投手 |
| 40 | 28 | `SEED_GATLINGPEA` | 机枪射手 |
| 41 | 29 | `SEED_TWINSUNFLOWER` | 双子向日葵 |
| 42 | 2A | `SEED_GLOOMSHROOM` | 忧郁菇 |
| 43 | 2B | `SEED_CATTAIL` | 猫尾草 |
| 44 | 2C | `SEED_WINTERMELON` | 冰西瓜投手 |
| 45 | 2D | `SEED_GOLD_MAGNET` | 吸金磁 |
| 46 | 2E | `SEED_SPIKEROCK` | 地刺王 |
| 47 | 2F | `SEED_COBCANNON` | 玉米加农炮 |
| 48 | 30 | `SEED_IMITATER` | 模仿者 |
| 49 | 31 | `SEED_EXPLODE_O_NUT` | 爆炸坚果，坚果保龄球关使用 |
| 50 | 32 | `SEED_GIANT_WALLNUT` | 巨型坚果，只在坚果保龄球 2 出现 |
| 51 | 33 | `SEED_SPROUT` | 花园盆栽的幼苗 |
| 52 | 34 | `SEED_LEFTPEATER` | 反向（向左射击的）双发射手，砸罐子关使用 |
| 53 | 35 | `NUM_SEED_TYPES` | 植物种类的总数，不是植物 |
| 54 | 36 | `SEED_BEGHOULED_BUTTON_SHUFFLE` | 宝石迷阵的重排按钮，100 阳光：清掉全部植物重新落下 |
| 55 | 37 | `SEED_BEGHOULED_BUTTON_CRATER` | 宝石迷阵的填坑按钮，200 阳光：修复一个被僵尸吃掉的格子 |
| 56 | 38 | `SEED_SLOT_MACHINE_SUN` | 老虎机的阳光图案：两个相同出 4 个阳光，三个出 20 个 |
| 57 | 39 | `SEED_SLOT_MACHINE_DIAMOND` | 老虎机的钻石图案：两个相同出 1 颗钻石，三个出 5 颗 |
| 58 | 3A | `SEED_ZOMBIQUARIUM_SNORKLE` | 僵尸水族馆的潜水僵尸卡，100 阳光买一只 |
| 59 | 3B | `SEED_ZOMBIQUARIUM_TROPHY` | 僵尸水族馆的奖杯卡，1000 阳光买下即过关 |
| 60 | 3C | `SEED_ZOMBIE_NORMAL` | “我是僵尸”的普通僵尸卡，50 阳光 |
| 61 | 3D | `SEED_ZOMBIE_TRAFFIC_CONE` | “我是僵尸”的路障僵尸卡，75 阳光 |
| 62 | 3E | `SEED_ZOMBIE_POLEVAULTER` | “我是僵尸”的撑杆僵尸卡，75 阳光 |
| 63 | 3F | `SEED_ZOMBIE_PAIL` | “我是僵尸”的铁桶僵尸卡，125 阳光 |
| 64 | 40 | `SEED_ZOMBIE_LADDER` | “我是僵尸”的扶梯僵尸卡，150 阳光 |
| 65 | 41 | `SEED_ZOMBIE_DIGGER` | “我是僵尸”的矿工僵尸卡，125 阳光 |
| 66 | 42 | `SEED_ZOMBIE_BUNGEE` | “我是僵尸”的蹦极僵尸卡，125 阳光 |
| 67 | 43 | `SEED_ZOMBIE_FOOTBALL` | “我是僵尸”的橄榄球僵尸卡，175 阳光 |
| 68 | 44 | `SEED_ZOMBIE_BALLOON` | “我是僵尸”的气球僵尸卡，150 阳光 |
| 69 | 45 | `SEED_ZOMBIE_SCREEN_DOOR` | “我是僵尸”的铁栅门僵尸卡，100 阳光 |
| 70 | 46 | `SEED_ZOMBONI` | 雪橇车卡，175 阳光；没有关卡发这张卡 |
| 71 | 47 | `SEED_ZOMBIE_POGO` | 跳跳僵尸卡，200 阳光；没有关卡发这张卡 |
| 72 | 48 | `SEED_ZOMBIE_DANCER` | “我是僵尸”的舞王僵尸卡，350 阳光 |
| 73 | 49 | `SEED_ZOMBIE_GARGANTUAR` | “我是僵尸”的伽刚特尔卡，300 阳光 |
| 74 | 4A | `SEED_ZOMBIE_IMP` | “我是僵尸”的小鬼僵尸卡，50 阳光 |
| 49 | 31 | `NUM_SEEDS_IN_CHOOSER` | 选卡界面里的卡片种数（0～48），不是植物 |
| -1 | -1 | `SEED_NONE` | 没有卡片或植物 |

<a id="selectoranimstate"></a>
#### SelectorAnimState

主菜单动画的状态。源码 `Lawn/Widget/GameSelector.h:22`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `SELECTOR_OPEN` | 主菜单开场动画播放中，播完才显示并启用各按钮 |
| 1 | 1 | `SELECTOR_NEW_USER` | 还没有玩家用户，等“新建用户”对话框关闭 |
| 2 | 2 | `SELECTOR_SHOW_SIGN` | 写着玩家名字的木牌落下的动画 |
| 3 | 3 | `SELECTOR_IDLE` | 空闲：动画全部播完，等玩家操作 |

<a id="shieldtype"></a>
#### ShieldType

二类防具（手持）。源码 `ConstEnums.h:1126`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `SHIELDTYPE_NONE` | 没有二类防具 |
| 1 | 1 | `SHIELDTYPE_DOOR` | 铁栅门，血量 1100 |
| 2 | 2 | `SHIELDTYPE_NEWSPAPER` | 报纸，血量 150 |
| 3 | 3 | `SHIELDTYPE_LADDER` | 梯子，血量 500 |

<a id="storeitem"></a>
#### StoreItem

商店物品。源码 `ConstEnums.h:1133`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `STORE_ITEM_PLANT_GATLINGPEA` | 机枪射手卡，5000 金钱 |
| 1 | 1 | `STORE_ITEM_PLANT_TWINSUNFLOWER` | 双子向日葵卡，5000 金钱 |
| 2 | 2 | `STORE_ITEM_PLANT_GLOOMSHROOM` | 忧郁菇卡，7500 金钱；到 4-5 关才能买 |
| 3 | 3 | `STORE_ITEM_PLANT_CATTAIL` | 猫尾草卡，10000 金钱；到 4-5 关才能买 |
| 4 | 4 | `STORE_ITEM_PLANT_WINTERMELON` | 冰西瓜投手卡，10000 金钱；通关冒险模式后才能买 |
| 5 | 5 | `STORE_ITEM_PLANT_GOLD_MAGNET` | 吸金磁卡，3000 金钱；到 5-1 关才能买，所在的第 2 页到 5-2 关才出现 |
| 6 | 6 | `STORE_ITEM_PLANT_SPIKEROCK` | 地刺王卡，7500 金钱；到 5-1 关才能买，所在的第 2 页到 5-2 关才出现 |
| 7 | 7 | `STORE_ITEM_PLANT_COBCANNON` | 玉米加农炮卡，20000 金钱（程序里的值是 2000，显示时乘 10）；通关冒险模式后才能买 |
| 8 | 8 | `STORE_ITEM_PLANT_IMITATER` | 模仿者卡，30000 金钱；通关冒险模式后才能买 |
| 9 | 9 | `STORE_ITEM_BONUS_LAWN_MOWER` | 额外小推车，2000 金钱（再买 5000）；没有上架 |
| 10 | A | `STORE_ITEM_POTTED_MARIGOLD_1` | 第 1 格的盆栽金盏花，2500 金钱，通关后可买；每天一盆，购买数存购买日期 |
| 11 | B | `STORE_ITEM_POTTED_MARIGOLD_2` | 第 2 格的盆栽金盏花，规则与第 1 格相同 |
| 12 | C | `STORE_ITEM_POTTED_MARIGOLD_3` | 第 3 格的盆栽金盏花，规则与第 1 格相同 |
| 13 | D | `STORE_ITEM_GOLD_WATERINGCAN` | 金水壶，10000 金钱 |
| 14 | E | `STORE_ITEM_FERTILIZER` | 肥料，750 金钱 5 份；购买数 = 1000 + 份数，超过 15 份显示售罄 |
| 15 | F | `STORE_ITEM_BUG_SPRAY` | 杀虫剂，1000 金钱 5 份；购买数 = 1000 + 份数，超过 15 份显示售罄 |
| 16 | 10 | `STORE_ITEM_PHONOGRAPH` | 留声机，15000 金钱 |
| 17 | 11 | `STORE_ITEM_GARDENING_GLOVE` | 园艺手套，1000 金钱 |
| 18 | 12 | `STORE_ITEM_MUSHROOM_GARDEN` | 蘑菇园，30000 金钱 |
| 19 | 13 | `STORE_ITEM_WHEEL_BARROW` | 手推车，200 金钱；先有蘑菇园或水族馆花园才能买 |
| 20 | 14 | `STORE_ITEM_STINKY_THE_SNAIL` | 花园的蜗牛，3000 金钱；购买数存的是上次醒来的时间（秒） |
| 21 | 15 | `STORE_ITEM_PACKET_UPGRADE` | 卡槽升级，共 4 次：750、5000、20000、80000 金钱 |
| 22 | 16 | `STORE_ITEM_POOL_CLEANER` | 泳池清洁车，1000 金钱 |
| 23 | 17 | `STORE_ITEM_ROOF_CLEANER` | 屋顶清洁车，3000 金钱；到 5-2 关才能买 |
| 24 | 18 | `STORE_ITEM_RAKE` | 钉耙，200 金钱；买一次可用 3 次，购买数是剩余次数 |
| 25 | 19 | `STORE_ITEM_AQUARIUM_GARDEN` | 水族馆花园，30000 金钱 |
| 26 | 1A | `STORE_ITEM_CHOCOLATE` | 巧克力，不在商店卖；购买数 = 1000 + 持有数量 |
| 27 | 1B | `STORE_ITEM_TREE_OF_WISDOM` | 智慧树，10000 金钱 |
| 28 | 1C | `STORE_ITEM_TREE_FOOD` | 智慧树肥料，2500 金钱；首次去智慧树送 5 份后才能买，满 10 份售罄；购买数 = 1000 + 份数 |
| 29 | 1D | `STORE_ITEM_FIRSTAID` | 坚果包扎术，2000 金钱；受损的坚果、高坚果、南瓜头可原地重种修复 |
| 30 | 1E | `STORE_ITEM_PVZ` | 试用版里代替忧郁菇的“购买完整版”货位，点它打开购买页 |
| -1 | -1 | `STORE_ITEM_INVALID` | 没有商品（空货位，或没指着商品） |

<a id="storepage"></a>
#### StorePage

商店的页。源码 `ConstEnums.h:1168`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `STORE_PAGE_SLOT_UPGRADES` | 第 1 页：卡槽、清洁车、钉耙和四种升级植物 |
| 1 | 1 | `STORE_PAGE_PLANT_UPGRADES` | 第 2 页：其余升级植物、模仿者、坚果包扎术；到 5-2 关出现 |
| 2 | 2 | `STORE_PAGE_ZEN1` | 第 3 页：金盏花和花园工具；到 5-5 关出现 |
| 3 | 3 | `STORE_PAGE_ZEN2` | 第 4 页：蘑菇园、水族馆、手推车、蜗牛、智慧树；通关后出现 |
| 4 | 4 | `NUM_STORE_PAGES` | 商店页数总数 |

<a id="titlestate"></a>
#### TitleState

载入界面的状态。源码 `Lawn/Widget/TitleScreen.h:11`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TITLESTATE_WAITING_FOR_FIRST_DRAW` | 等第一次绘制，画面全黑 |
| 1 | 1 | `TITLESTATE_POPCAP_LOGO` | 显示宝开标志，200 帧（有合作商标志时 150 帧） |
| 2 | 2 | `TITLESTATE_PARTNER_LOGO` | 显示合作商标志，200 帧；注册表 DisplayPartnerLogo 打开时才有 |
| 3 | 3 | `TITLESTATE_SCREEN` | 标题画面和载入进度条 |

<a id="trialtype"></a>
#### TrialType

试玩版的阶段。源码 `ConstEnums.h:1193`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TRIALTYPE_NONE` | 不是限制关卡的试用版 |
| 1 | 1 | `TRIALTYPE_STAGELOCKED` | 限制关卡的试用版：没注册时不能玩 3-5 及之后的冒险关卡 |

<a id="tutorialstate"></a>
#### TutorialState

教学的步骤。源码 `ConstEnums.h:1198`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TUTORIAL_OFF` | 没有教程 |
| 1 | 1 | `TUTORIAL_LEVEL_1_PICK_UP_PEASHOOTER` | 1-1 关：引导点击豌豆射手卡片 |
| 2 | 2 | `TUTORIAL_LEVEL_1_PLANT_PEASHOOTER` | 1-1 关：已拿起豌豆射手，引导种到草地上 |
| 3 | 3 | `TUTORIAL_LEVEL_1_REFRESH_PEASHOOTER` | 1-1 关：种下第一株后等卡片又可用，之后回到状态 1 |
| 4 | 4 | `TUTORIAL_LEVEL_1_COMPLETED` | 1-1 关：种下 2 株豌豆射手，教程完成，100 帧后开始出僵尸 |
| 5 | 5 | `TUTORIAL_LEVEL_2_PICK_UP_SUNFLOWER` | 1-2 关：引导点击向日葵卡片 |
| 6 | 6 | `TUTORIAL_LEVEL_2_PLANT_SUNFLOWER` | 1-2 关：已拿起向日葵，引导种下 |
| 7 | 7 | `TUTORIAL_LEVEL_2_REFRESH_SUNFLOWER` | 1-2 关：等向日葵卡片又可用，之后回到状态 5 |
| 8 | 8 | `TUTORIAL_LEVEL_2_COMPLETED` | 1-2 关：向日葵达到 3 株，完成；第一波还没来时改成 1000 帧后来 |
| 9 | 9 | `TUTORIAL_MORESUN_PICK_UP_SUNFLOWER` | 向日葵提醒（1-3 到 1-7，1-5 除外，出过 5 波后不足 3 株时）：引导点击向日葵卡片 |
| 10 | A | `TUTORIAL_MORESUN_PLANT_SUNFLOWER` | 向日葵提醒：已拿起向日葵，引导种下 |
| 11 | B | `TUTORIAL_MORESUN_REFRESH_SUNFLOWER` | 向日葵提醒：等向日葵卡片又可用，之后回到状态 9 |
| 12 | C | `TUTORIAL_MORESUN_COMPLETED` | 向日葵提醒：向日葵达到 3 株，完成 |
| 13 | D | `TUTORIAL_SLOT_MACHINE_PULL` | 老虎机关卡：引导拉动老虎机的拉杆 |
| 14 | E | `TUTORIAL_SLOT_MACHINE_COMPLETED` | 老虎机关卡：已拉过拉杆，教程完成 |
| 15 | F | `TUTORIAL_SHOVEL_PICKUP` | 1-5 关的铲子教程：引导点击铲子 |
| 16 | 10 | `TUTORIAL_SHOVEL_DIG` | 铲子教程：已拿起铲子，引导铲掉植物 |
| 17 | 11 | `TUTORIAL_SHOVEL_KEEP_DIGGING` | 铲子教程：继续铲，直到豌豆射手全部铲掉 |
| 18 | 12 | `TUTORIAL_SHOVEL_COMPLETED` | 铲子教程：豌豆射手全部铲掉，完成，接着播戴夫的对话 |
| 19 | 13 | `TUTORIAL_ZOMBIQUARIUM_BUY_SNORKEL` | 僵尸水族馆：阳光到 110 时引导购买潜水僵尸 |
| 20 | 14 | `TUTORIAL_ZOMBIQUARIUM_BOUGHT_SNORKEL` | 僵尸水族馆：已买过潜水僵尸，等阳光攒到 1000 |
| 21 | 15 | `TUTORIAL_ZOMBIQUARIUM_CLICK_TROPHY` | 僵尸水族馆：阳光到 1000，引导点击奖杯卡片过关 |
| 22 | 16 | `TUTORIAL_ZEN_GARDEN_PICKUP_WATER` | 花园教程：引导点击水壶 |
| 23 | 17 | `TUTORIAL_ZEN_GARDEN_WATER_PLANT` | 花园教程：已拿起水壶，引导给植物浇水 |
| 24 | 18 | `TUTORIAL_ZEN_GARDEN_KEEP_WATERING` | 花园教程：继续浇水，直到有植物需要施肥 |
| 25 | 19 | `TUTORIAL_ZEN_GARDEN_VISIT_STORE` | 花园教程：引导去商店，商店按钮闪烁；进店时送 5 份肥料 |
| 26 | 1A | `TUTORIAL_ZEN_GARDEN_FERTILIZE_PLANTS` | 花园教程：从商店回来，引导给所有植物施肥 |
| 27 | 1B | `TUTORIAL_ZEN_GARDEN_COMPLETED` | 花园教程：全部施过肥，完成；“继续”按钮闪烁，点它回冒险模式 |
| 28 | 1C | `TUTORIAL_WHACK_A_ZOMBIE_BEFORE_PICK_SEED` | 锤僵尸：有了阳光后先等 1500 帧，不做提示 |
| 29 | 1D | `TUTORIAL_WHACK_A_ZOMBIE_PICK_SEED` | 锤僵尸：卡片闪烁 400 帧，提示可以选卡种植 |
| 30 | 1E | `TUTORIAL_WHACK_A_ZOMBIE_COMPLETED` | 锤僵尸：已拿起卡片，或提示时间结束，教程完成 |

<a id="unlockingstate"></a>
#### UnlockingState

主菜单解锁按钮的动画状态。源码 `ConstEnums.h:1232`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `UNLOCKING_OFF` | 没有解锁动画 |
| 1 | 1 | `UNLOCKING_SHAKING` | 新解锁的关卡按钮上的锁在抖动，100 帧 |
| 2 | 2 | `UNLOCKING_FADING` | 锁已打开并淡出，关卡图标变亮，50 帧 |

<a id="zombieattacktype"></a>
#### ZombieAttackType

僵尸攻击的种类。源码 `Lawn/Zombie.h:50`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `ATTACKTYPE_CHEW` | 啃食；巨人、窝瓜僵尸砸植物的判定也用它 |
| 1 | 1 | `ATTACKTYPE_DRIVE_OVER` | 碾压：雪橇车、投石车、僵王的火球冰球；地刺类不受碾压 |
| 2 | 2 | `ATTACKTYPE_VAULT` | 找可以跳过的植物：撑杆、跳跳、海豚骑士僵尸 |
| 3 | 3 | `ATTACKTYPE_LADDER` | 扶梯僵尸找可以架梯子的植物（坚果、高坚果、南瓜头） |

<a id="zombieheight"></a>
#### ZombieHeight

僵尸的高度状态。源码 `ConstEnums.h:1238`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `HEIGHT_ZOMBIE_NORMAL` | 正常高度 |
| 1 | 1 | `HEIGHT_IN_TO_POOL` | 正在下水，高度每帧降 1，到 -40 为止 |
| 2 | 2 | `HEIGHT_OUT_OF_POOL` | 正在上岸，高度每帧升 1（潜水僵尸 2），到 0 为止 |
| 3 | 3 | `HEIGHT_DRAGGED_UNDER` | 被缠绕海草拖下水，高度每帧降 1 |
| 4 | 4 | `HEIGHT_UP_TO_HIGH_GROUND` | 走上高地，高度每帧升 1 到 30；没有关卡有高地 |
| 5 | 5 | `HEIGHT_DOWN_OFF_HIGH_GROUND` | 走下高地，高度每帧降 1 到 0；没有关卡有高地 |
| 6 | 6 | `HEIGHT_UP_LADDER` | 爬梯子，高度每帧升 0.8，到 90 为止 |
| 7 | 7 | `HEIGHT_FALLING` | 下落，高度每帧降 1（没跳过的撑杆僵尸降 2），直到地面 |
| 8 | 8 | `HEIGHT_IN_TO_CHIMNEY` | 屋顶关失败时钻进烟囱，高度从 200 降到 0 |
| 9 | 9 | `HEIGHT_GETTING_BUNGEE_DROPPED` | 正被蹦极僵尸空投，期间不受攻击 |
| 10 | A | `HEIGHT_ZOMBIQUARIUM` | 僵尸水族馆小游戏里的僵尸专用 |

<a id="zombieid"></a>
#### ZombieID

僵尸的编号（只有空值）。源码 `ConstEnums.h:1410`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `ZOMBIEID_NULL` | 没有对应的僵尸（空编号） |

<a id="zombieparts"></a>
#### ZombieParts

僵尸的身体部分。源码 `Lawn/Zombie.h:58`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PART_BODY` | 身体；没有使用（旧的图块绘制方式） |
| 1 | 1 | `PART_HEAD` | 头；没有使用，只在注释掉的旧绘制代码里 |
| 2 | 2 | `PART_HEAD_EATING` | 啃食时的头；没有使用，只在注释掉的旧绘制代码里 |
| 3 | 3 | `PART_TONGUE` | 舌头；没有使用，只在注释掉的旧绘制代码里 |
| 4 | 4 | `PART_ARM` | 手臂；没有使用，只在注释掉的旧绘制代码里 |
| 5 | 5 | `PART_HAIR` | 头发；没有使用，只在注释掉的旧绘制代码里 |
| 6 | 6 | `PART_HEAD_YUCKY` | 吃到大蒜时的头；没有使用，只在注释掉的旧绘制代码里 |
| 7 | 7 | `PART_ARM_PICKAXE` | 拿镐的手臂；没有使用 |
| 8 | 8 | `PART_ARM_POLEVAULT` | 拿撑杆的手臂；没有使用 |
| 9 | 9 | `PART_ARM_LEASH` | 牵狗绳的手臂；没有使用，只在注释掉的旧绘制代码里 |
| 10 | A | `PART_ARM_FLAG` | 拿旗子的手臂；没有使用 |
| 11 | B | `PART_POGO` | 跳跳杆；没有使用 |
| 12 | C | `PART_DIGGER` | 矿工僵尸的部件；没有使用 |

<a id="zombiephase"></a>
#### ZombiePhase

僵尸的状态。源码 `ConstEnums.h:1252`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PHASE_ZOMBIE_NORMAL` | 普通状态，特殊动作结束后也回到这里 |
| 1 | 1 | `PHASE_ZOMBIE_DYING` | 死亡动画播放中；雪橇车、投石车被扎破轮胎后也是 |
| 2 | 2 | `PHASE_ZOMBIE_BURNED` | 烧焦停在原地，300 帧后消失（多数僵尸直接换成灰烬动画） |
| 3 | 3 | `PHASE_ZOMBIE_MOWERED` | 被小推车碾过 |
| 4 | 4 | `PHASE_BUNGEE_DIVING` | 从高空下降，每帧 8 像素 |
| 5 | 5 | `PHASE_BUNGEE_DIVING_SCREAMING` | 高度低于 1500 后尖叫着下降（僵王关除外） |
| 6 | 6 | `PHASE_BUNGEE_AT_BOTTOM` | 落地停留 300 帧后抓植物；停留和抓取时才受攻击 |
| 7 | 7 | `PHASE_BUNGEE_GRABBING` | 抓取植物的动作，结束后上升 |
| 8 | 8 | `PHASE_BUNGEE_RISING` | 上升离开，高度到 600 消失；被叶子保护伞弹开、空投完僵尸也是 |
| 9 | 9 | `PHASE_BUNGEE_HIT_OUCHY` | 没有地方设置它，只有判断 |
| 10 | A | `PHASE_BUNGEE_CUTSCENE` | 选卡展示时上下晃动，200 帧一循环 |
| 11 | B | `PHASE_POLEVAULTER_PRE_VAULT` | 拿着撑杆奔跑，还没跳 |
| 12 | C | `PHASE_POLEVAULTER_IN_VAULT` | 跳跃中 |
| 13 | D | `PHASE_POLEVAULTER_POST_VAULT` | 跳过后步行 |
| 14 | E | `PHASE_RISING_FROM_GRAVE` | 从地下钻出，150 帧；泳池关从水里冒出，50 帧 |
| 15 | F | `PHASE_JACK_IN_THE_BOX_RUNNING` | 带着玩偶匣奔跑，计时到 0 时打开 |
| 16 | 10 | `PHASE_JACK_IN_THE_BOX_POPPING` | 玩偶匣打开，110 帧后爆炸 |
| 17 | 11 | `PHASE_BOBSLED_SLIDING` | 推着雪橇跑，500 帧 |
| 18 | 12 | `PHASE_BOBSLED_BOARDING` | 跳上雪橇并乘着滑行，直到撞毁 |
| 19 | 13 | `PHASE_BOBSLED_CRASHING` | 雪橇撞毁，150 帧后变成普通步行 |
| 20 | 14 | `PHASE_POGO_BOUNCING` | 普通弹跳前进，每跳 80 帧、高 40 |
| 21 | 15 | `PHASE_POGO_HIGH_BOUNCE_1` | 遇到植物时原地高跳一次（高 50），之后越过 |
| 22 | 16 | `PHASE_POGO_HIGH_BOUNCE_2` | 没有使用，只在高度公式里判断 |
| 23 | 17 | `PHASE_POGO_HIGH_BOUNCE_3` | 没有使用，只在高度公式里判断 |
| 24 | 18 | `PHASE_POGO_HIGH_BOUNCE_4` | 没有使用，只在高度公式里判断 |
| 25 | 19 | `PHASE_POGO_HIGH_BOUNCE_5` | 没有使用，只在高度公式里判断 |
| 26 | 1A | `PHASE_POGO_HIGH_BOUNCE_6` | 没有使用，只在高度公式里判断 |
| 27 | 1B | `PHASE_POGO_FORWARD_BOUNCE_2` | 越过植物的跳跃，高 90；被高坚果挡住则丢掉跳跳杆 |
| 28 | 1C | `PHASE_POGO_FORWARD_BOUNCE_7` | 没有使用，只有判断 |
| 29 | 1D | `PHASE_NEWSPAPER_READING` | 拿着报纸走 |
| 30 | 1E | `PHASE_NEWSPAPER_MADDENING` | 报纸被打掉后停下发怒的动画 |
| 31 | 1F | `PHASE_NEWSPAPER_MAD` | 发怒后加速行走 |
| 32 | 20 | `PHASE_DIGGER_TUNNELING` | 在地下向左挖，X 小于 10 时钻出 |
| 33 | 21 | `PHASE_DIGGER_RISING` | 在左端钻出地面，130 帧 |
| 34 | 22 | `PHASE_DIGGER_TUNNELING_PAUSE_WITHOUT_AXE` | 镐被磁力菇吸走，在地下停 200 帧 |
| 35 | 23 | `PHASE_DIGGER_RISE_WITHOUT_AXE` | 没有镐，就地钻出，130 帧 |
| 36 | 24 | `PHASE_DIGGER_STUNNED` | 钻出后头晕，动画播两遍后开始走 |
| 37 | 25 | `PHASE_DIGGER_WALKING` | 左端钻出后向右走 |
| 38 | 26 | `PHASE_DIGGER_WALKING_WITHOUT_AXE` | 没有镐，钻出后照常向左走 |
| 39 | 27 | `PHASE_DIGGER_CUTSCENE` | 选卡展示用 |
| 40 | 28 | `PHASE_DANCER_DANCING_IN` | 滑步进场，300～311 帧，遇到植物提前结束 |
| 41 | 29 | `PHASE_DANCER_SNAPPING_FINGERS` | 第一次打响指，结束时召唤伴舞 |
| 42 | 2A | `PHASE_DANCER_SNAPPING_FINGERS_WITH_LIGHT` | 伴舞不足时再次打响指补召 |
| 43 | 2B | `PHASE_DANCER_SNAPPING_FINGERS_HOLD` | 召唤后保持动作 200 帧 |
| 44 | 2C | `PHASE_DANCER_DANCING_LEFT` | 向左走的舞步，每轮 23 拍（每拍 20 帧）的第 0～11 拍 |
| 45 | 2D | `PHASE_DANCER_WALK_TO_RAISE` | 舞步第 12 拍：由走步转为举手，不前进 |
| 46 | 2E | `PHASE_DANCER_RAISE_LEFT_1` | 舞步第 16～18 拍：面朝左举手，不前进 |
| 47 | 2F | `PHASE_DANCER_RAISE_RIGHT_1` | 舞步第 13～15 拍：面朝右举手，不前进 |
| 48 | 30 | `PHASE_DANCER_RAISE_LEFT_2` | 舞步第 22 拍：面朝左举手，不前进 |
| 49 | 31 | `PHASE_DANCER_RAISE_RIGHT_2` | 舞步第 19～21 拍：面朝右举手，不前进 |
| 50 | 32 | `PHASE_DANCER_RISING` | 伴舞僵尸从地下钻出，150 帧 |
| 51 | 33 | `PHASE_DOLPHIN_WALKING` | 带着海豚在陆地行走 |
| 52 | 34 | `PHASE_DOLPHIN_INTO_POOL` | 跳入水中并骑上海豚 |
| 53 | 35 | `PHASE_DOLPHIN_RIDING` | 骑着海豚前进 |
| 54 | 36 | `PHASE_DOLPHIN_IN_JUMP` | 跃过植物 |
| 55 | 37 | `PHASE_DOLPHIN_WALKING_IN_POOL` | 跳过后失去海豚，在水中走 |
| 56 | 38 | `PHASE_DOLPHIN_WALKING_WITHOUT_DOLPHIN` | 失去海豚后上岸步行 |
| 57 | 39 | `PHASE_SNORKEL_WALKING` | 陆地行走 |
| 58 | 3A | `PHASE_SNORKEL_INTO_POOL` | 跳入水中 |
| 59 | 3B | `PHASE_SNORKEL_WALKING_IN_POOL` | 水下潜游；刚下水时速度 0.2，啃食后潜回时变成 0.3 |
| 60 | 3C | `PHASE_SNORKEL_UP_TO_EAT` | 浮出水面准备啃食 |
| 61 | 3D | `PHASE_SNORKEL_EATING_IN_POOL` | 浮在水面啃植物 |
| 62 | 3E | `PHASE_SNORKEL_DOWN_FROM_EAT` | 停止啃食后潜回水下 |
| 63 | 3F | `PHASE_ZOMBIQUARIUM_ACCEL` | 加速游向随机方向或脑子，最高速度 0.5 |
| 64 | 40 | `PHASE_ZOMBIQUARIUM_DRIFT` | 缓慢漂动，速度 0.05；刚出现时和吃完脑子后的状态 |
| 65 | 41 | `PHASE_ZOMBIQUARIUM_BACK_AND_FORTH` | 左右来回游，最高速度 0.3 |
| 66 | 42 | `PHASE_ZOMBIQUARIUM_BITE` | 吃脑子的咬合动作，吃下时血量加 200 |
| 67 | 43 | `PHASE_CATAPULT_LAUNCHING` | 投篮球的动作 |
| 68 | 44 | `PHASE_CATAPULT_RELOADING` | 等待下次投篮，两次投篮间隔 300 帧 |
| 69 | 45 | `PHASE_GARGANTUAR_THROWING` | 投出小鬼的动作：血量低于一半且 X 大于 400 时 |
| 70 | 46 | `PHASE_GARGANTUAR_SMASHING` | 砸植物的动作 |
| 71 | 47 | `PHASE_IMP_GETTING_THROWN` | 被巨人扔出，飞在空中 |
| 72 | 48 | `PHASE_IMP_LANDING` | 落地动作，结束后开始行走 |
| 73 | 49 | `PHASE_BALLOON_FLYING` | 飞行 |
| 74 | 4A | `PHASE_BALLOON_POPPING` | 气球破裂 |
| 75 | 4B | `PHASE_BALLOON_WALKING` | 落地后步行 |
| 76 | 4C | `PHASE_LADDER_CARRYING` | 拿着梯子行走 |
| 77 | 4D | `PHASE_LADDER_PLACING` | 把梯子架到植物上的动作 |
| 78 | 4E | `PHASE_BOSS_ENTER` | 僵王进场，关卡开始后马上转为待机 |
| 79 | 4F | `PHASE_BOSS_IDLE` | 待机 100～200 帧，之后决定下一个动作 |
| 80 | 50 | `PHASE_BOSS_SPAWNING` | 放僵尸的动作 |
| 81 | 51 | `PHASE_BOSS_STOMPING` | 跺脚，踩扁相邻两行第 6 列及以右的植物 |
| 82 | 52 | `PHASE_BOSS_BUNGEES_ENTER` | 准备放蹦极僵尸的动作 |
| 83 | 53 | `PHASE_BOSS_BUNGEES_DROP` | 已放出蹦极僵尸，等它们抓植物 |
| 84 | 54 | `PHASE_BOSS_BUNGEES_LEAVE` | 蹦极僵尸开始上升或全部消失后，僵王收手的动作 |
| 85 | 55 | `PHASE_BOSS_DROP_RV` | 扔下房车，压扁 2 行 3 列的植物 |
| 86 | 56 | `PHASE_BOSS_HEAD_ENTER` | 低头的动作，此时还不受攻击 |
| 87 | 57 | `PHASE_BOSS_HEAD_IDLE_BEFORE_SPIT` | 低头后等 500 帧再吐球，会受攻击 |
| 88 | 58 | `PHASE_BOSS_HEAD_IDLE_AFTER_SPIT` | 吐球后再等 300 帧，会受攻击 |
| 89 | 59 | `PHASE_BOSS_HEAD_SPIT` | 吐火球或冰球，会受攻击 |
| 90 | 5A | `PHASE_BOSS_HEAD_LEAVE` | 抬头起身，不受攻击；死亡时也用这个动作 |
| 91 | 5B | `PHASE_YETI_RUNNING` | 出场 1500～2000 帧后转身逃跑 |
| 92 | 5C | `PHASE_SQUASH_PRE_LAUNCH` | 窝瓜僵尸起跳前的行走，开始啃食时起跳 |
| 93 | 5D | `PHASE_SQUASH_RISING` | 窝瓜头升起，95 帧 |
| 94 | 5E | `PHASE_SQUASH_FALLING` | 窝瓜头下砸，10 帧 |
| 95 | 5F | `PHASE_SQUASH_DONE_FALLING` | 窝瓜落地，100 帧后消失、僵尸死亡 |

<a id="zombierenderlayeroffset"></a>
#### ZombieRenderLayerOffset

僵尸在同一行里的绘制先后。源码 `ConstEnums.h:1351`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `ZOMBIE_LAYER_OFFSET_BOBSLED_4` | 雪橇小队最后一名队员，最先画，被其他队员盖住 |
| 1 | 1 | `ZOMBIE_LAYER_OFFSET_BOBSLED_3` | 雪橇小队第 2 名队员，紧跟在队长后面 |
| 2 | 2 | `ZOMBIE_LAYER_OFFSET_BOBSLED_2` | 雪橇小队第 3 名队员 |
| 3 | 3 | `ZOMBIE_LAYER_OFFSET_BOBSLED_1` | 雪橇小队队长，在最前面，最后画，盖住队友 |
| 4 | 4 | `ZOMBIE_LAYER_OFFSET_NORMAL` | 默认次序，大多数僵尸都用它 |
| 5 | 5 | `ZOMBIE_LAYER_OFFSET_DOG_WALKER` | 遛狗僵尸；没有使用 |
| 6 | 6 | `ZOMBIE_LAYER_OFFSET_DOG` | 遛狗僵尸牵的狗；没有使用 |
| 7 | 7 | `ZOMBIE_LAYER_OFFSET_DIGGER` | 矿工僵尸；在场上生成时设定，画在同行普通僵尸之上 |
| 8 | 8 | `ZOMBIE_LAYER_OFFSET_ZAMBONI` | 雪橇车僵尸和伽刚特尔（巨人），画在同行其他僵尸之上 |

<a id="zombietype"></a>
#### ZombieType

僵尸的种类。源码 `ConstEnums.h:1363`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `ZOMBIE_INVALID` | 无效值：出怪表里表示这一波到此结束，其他地方表示没有僵尸 |
| 0 | 0 | `ZOMBIE_NORMAL` | 普通僵尸，270 血 |
| 1 | 1 | `ZOMBIE_FLAG` | 旗帜僵尸，举着旗子，270 血 |
| 2 | 2 | `ZOMBIE_TRAFFIC_CONE` | 路障僵尸，本体 270 血，路障 370 血 |
| 3 | 3 | `ZOMBIE_POLEVAULTER` | 撑杆僵尸，500 血，会撑杆跳过第一株挡路的植物 |
| 4 | 4 | `ZOMBIE_PAIL` | 铁桶僵尸，本体 270 血，铁桶 1100 血 |
| 5 | 5 | `ZOMBIE_NEWSPAPER` | 读报僵尸，本体 270 血，报纸 150 血 |
| 6 | 6 | `ZOMBIE_DOOR` | 铁栅门僵尸，本体 270 血，铁栅门 1100 血 |
| 7 | 7 | `ZOMBIE_FOOTBALL` | 橄榄球僵尸，本体 270 血，头盔 1400 血 |
| 8 | 8 | `ZOMBIE_DANCER` | 舞王僵尸，500 血，会召唤伴舞僵尸 |
| 9 | 9 | `ZOMBIE_BACKUP_DANCER` | 伴舞僵尸，由舞王僵尸召唤，270 血 |
| 10 | A | `ZOMBIE_DUCKY_TUBE` | 鸭子救生圈僵尸：只用于图鉴和开场预览，出怪时不会选到 |
| 11 | B | `ZOMBIE_SNORKEL` | 潜水僵尸，只在水路出现，270 血 |
| 12 | C | `ZOMBIE_ZAMBONI` | 雪橇车僵尸（雪橇车），1350 血，走过留下冰道 |
| 13 | D | `ZOMBIE_BOBSLED` | 雪橇僵尸小队，4 只一队，各 270 血，共用的雪橇 300 血 |
| 14 | E | `ZOMBIE_DOLPHIN_RIDER` | 海豚骑士僵尸，只在水路出现，500 血 |
| 15 | F | `ZOMBIE_JACK_IN_THE_BOX` | 玩偶匣僵尸（小丑），500 血，到时间会爆炸 |
| 16 | 10 | `ZOMBIE_BALLOON` | 气球僵尸，本体 270 血，气球 20 血 |
| 17 | 11 | `ZOMBIE_DIGGER` | 矿工僵尸，本体 270 血，安全帽 100 血，从地下挖过草坪 |
| 18 | 12 | `ZOMBIE_POGO` | 跳跳僵尸，500 血，踩着跳跳杆越过植物 |
| 19 | 13 | `ZOMBIE_YETI` | 雪人僵尸，1350 血，出现 1500～2000 帧后会逃跑 |
| 20 | 14 | `ZOMBIE_BUNGEE` | 蹦极僵尸，450 血，从天而降抓走植物 |
| 21 | 15 | `ZOMBIE_LADDER` | 扶梯僵尸，本体 500 血，扶梯 500 血 |
| 22 | 16 | `ZOMBIE_CATAPULT` | 投石车僵尸，850 血，带 20 个篮球 |
| 23 | 17 | `ZOMBIE_GARGANTUAR` | 伽刚特尔（伽刚特尔），3000 血 |
| 24 | 18 | `ZOMBIE_IMP` | 小鬼僵尸，270 血，我是僵尸关卡里 70 血 |
| 25 | 19 | `ZOMBIE_BOSS` | 僵王博士，冒险模式 40000 血，其他模式 60000 血 |
| 26 | 1A | `ZOMBIE_PEA_HEAD` | 豌豆射手僵尸，270 血，每 150 帧发射一颗豌豆 |
| 27 | 1B | `ZOMBIE_WALLNUT_HEAD` | 坚果僵尸，本体 270 血，坚果头 1100 血 |
| 28 | 1C | `ZOMBIE_JALAPENO_HEAD` | 火爆辣椒僵尸，500 血，到时间就爆炸，毁掉整行植物 |
| 29 | 1D | `ZOMBIE_GATLING_HEAD` | 机枪射手僵尸，270 血，每 150 帧连发四颗豌豆 |
| 30 | 1E | `ZOMBIE_SQUASH_HEAD` | 窝瓜僵尸，270 血，开始啃植物时改为跳起砸扁它 |
| 31 | 1F | `ZOMBIE_TALLNUT_HEAD` | 高坚果僵尸，本体 270 血，高坚果头 2200 血 |
| 32 | 20 | `ZOMBIE_REDEYE_GARGANTUAR` | 暴走伽刚特尔（红眼巨人），6000 血 |
| 33 | 21 | `NUM_ZOMBIE_TYPES` | 僵尸种类数（33 种），用作数组大小和循环上限 |
| 34 | 22 | `ZOMBIE_CACHED_POLEVAULTER_WITH_POLE` | 不是僵尸种类：图鉴里拿着撑杆的撑杆僵尸贴图的缓存编号 |
| 35 | 23 | `NUM_CACHED_ZOMBIE_TYPES` | 僵尸贴图缓存的格数 |

### 特效和音效的枚举

| 枚举 | 值的个数 | 说明 |
|---|---|---|
| [`DefFieldType`](#deffieldtype) | 11 | 定义文件的字段类型 |
| [`EffectType`](#effecttype) | 5 | 特效的种类 |
| [`EmitterType`](#emittertype) | 5 | 粒子发射器的形状 |
| [`FilterEffect`](#filtereffect) | 5 | 贴图滤镜 |
| [`FoleyFlags`](#foleyflags) | 5 | 音效标志（位） |
| [`FoleyType`](#foleytype) | 105 | 音效的种类 |
| [`ParticleEffect`](#particleeffect) | 108 | 粒子效果的种类 |
| [`ParticleFieldType`](#particlefieldtype) | 13 | 粒子场的种类 |
| [`ParticleFlags`](#particleflags) | 12 | 粒子标志（位） |
| [`ParticleSystemTracks`](#particlesystemtracks) | 11 | 粒子系统的参数轨道 |
| [`ParticleTracks`](#particletracks) | 17 | 单个粒子的参数轨道 |
| [`ReanimationType`](#reanimationtype) | 145 | 动画的种类 |
| [`ReanimFlags`](#reanimflags) | 2 | 动画标志（位） |
| [`ReanimLoopType`](#reanimlooptype) | 6 | 动画的循环方式 |
| [`TodCurves`](#todcurves) | 14 | 缓动曲线 |
| [`TodStringFormatFlag`](#todstringformatflag) | 2 | 文字格式标志（位） |
| [`TrailFlags`](#trailflags) | 1 | 拖尾标志（位） |
| [`TrailTracks`](#trailtracks) | 5 | 拖尾的参数轨道 |
| [`TrailType`](#trailtype) | 3 | 拖尾的种类 |

<a id="deffieldtype"></a>
#### DefFieldType

定义文件的字段类型。源码 `Sexy.TodLib/Definition.h:11`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `DT_INVALID` | 粒子、动画、拖尾定义文件的字段类型：字段表的结尾标记 |
| 1 | 1 | `DT_INT` | 定义文件的字段类型：整数 |
| 2 | 2 | `DT_FLOAT` | 定义文件的字段类型：浮点数 |
| 3 | 3 | `DT_STRING` | 定义文件的字段类型：字符串，默认为空字符串 |
| 4 | 4 | `DT_ENUM` | 定义文件的字段类型：枚举，按符号表把名字换成数值 |
| 5 | 5 | `DT_VECTOR2` | 定义文件的字段类型：二维向量；没有字段表用到它 |
| 6 | 6 | `DT_ARRAY` | 定义文件的字段类型：数组，元素是另一种定义结构 |
| 7 | 7 | `DT_TRACK_FLOAT` | 定义文件的字段类型：随时间变化的浮点参数（关键点列表） |
| 8 | 8 | `DT_FLAGS` | 定义文件的字段类型：位标记，按名字设定某一位 |
| 9 | 9 | `DT_IMAGE` | 定义文件的字段类型：图片，按资源名查找 |
| 10 | A | `DT_FONT` | 定义文件的字段类型：字体，按资源名查找 |

<a id="effecttype"></a>
#### EffectType

特效的种类。源码 `ConstEnums.h:341`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `EFFECT_PARTICLE` | 附件里挂的是粒子系统 |
| 1 | 1 | `EFFECT_TRAIL` | 附件里挂的是拖尾 |
| 2 | 2 | `EFFECT_REANIM` | 附件里挂的是动画 |
| 3 | 3 | `EFFECT_ATTACHMENT` | 附件里再挂另一个附件；有处理代码，但没有地方建立 |
| 4 | 4 | `EFFECT_OTHER` | 没有使用 |

<a id="emittertype"></a>
#### EmitterType

粒子发射器的形状。源码 `ConstEnums.h:349`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `EMITTER_CIRCLE` | 圆形：以发射器为中心，按发射角度和半径决定粒子出现的位置 |
| 1 | 1 | `EMITTER_BOX` | 矩形：粒子在矩形范围内随机出现（默认类型） |
| 2 | 2 | `EMITTER_BOX_PATH` | 矩形边线：粒子出现点沿矩形的四条边移动 |
| 3 | 3 | `EMITTER_CIRCLE_PATH` | 圆周路径：粒子出现点沿圆周移动 |
| 4 | 4 | `EMITTER_CIRCLE_EVEN_SPACING` | 圆周均分：同一批粒子平均分布在圆周上 |

<a id="filtereffect"></a>
#### FilterEffect

贴图滤镜。源码 `Sexy.TodLib/FilterEffect.h:15`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `FILTER_EFFECT_NONE` | 没有滤镜 |
| 0 | 0 | `FILTER_EFFECT_WASHED_OUT` | 褪成灰白色：模仿者的植物和卡片 |
| 1 | 1 | `FILTER_EFFECT_LESS_WASHED_OUT` | 褪色较轻：模仿者的魅惑菇、窝瓜、土豆地雷、大蒜、睡莲 |
| 2 | 2 | `FILTER_EFFECT_WHITE` | 全白：动画的叠加色和我是僵尸关的植物用 |
| 3 | 3 | `NUM_FILTER_EFFECTS` | 滤镜种类的数量，也是滤镜图片缓存数组的长度 |

<a id="foleyflags"></a>
#### FoleyFlags

音效标志（位）。源码 `Sexy.TodLib/TodFoley.h:19`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `FOLEYFLAGS_LOOP` | 位 0：循环播放（雨声、玩偶匣音乐、矿工挖地） |
| 1 | 1 | `FOLEYFLAGS_ONE_AT_A_TIME` | 位 1：同时只有一个，再次播放只增加引用计数 |
| 2 | 2 | `FOLEYFLAGS_MUTE_ON_PAUSE` | 位 2：游戏暂停时停下，恢复后从原处接着播 |
| 3 | 3 | `FOLEYFLAGS_USES_MUSIC_VOLUME` | 位 3：音量跟着音乐音量走（只有一般关卡的过关音乐用） |
| 4 | 4 | `FOLEYFLAGS_DONT_REPEAT` | 位 4：有多个录音时不连续播同一个（疯狂戴夫说话用） |

<a id="foleytype"></a>
#### FoleyType

音效的种类。源码 `Sexy.TodLib/TodFoley.h:28`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `FOLEY_SUN` | 收集阳光 |
| 1 | 1 | `FOLEY_SPLAT` | 子弹打中僵尸或植物、地刺伤害、大嘴花咬中、小推车碾过 |
| 2 | 2 | `FOLEY_LAWNMOWER` | 小推车启动（泳池清洁车除外） |
| 3 | 3 | `FOLEY_THROW` | 植物和豌豆、机枪射手僵尸发射子弹；冰豌豆经火炬变普通豌豆 |
| 4 | 4 | `FOLEY_SPAWN_SUN` | 产出阳光、掉落物和过关奖励出现、花园照料植物 |
| 5 | 5 | `FOLEY_CHOMP` | 僵尸啃食植物；失败时啃食脑子 |
| 6 | 6 | `FOLEY_CHOMP_SOFT` | 啃坚果、高坚果、南瓜头，或被魅惑的僵尸互啃 |
| 7 | 7 | `FOLEY_PLANT` | 种下植物（陆地）、我是僵尸放僵尸、盆栽放进手推车 |
| 8 | 8 | `FOLEY_USE_SHOVEL` | 铲掉植物；移除或卖掉盆栽 |
| 9 | 9 | `FOLEY_DROP` | 放回手上的东西、点错位置、拿起花园工具 |
| 10 | A | `FOLEY_BLEEP` | 主菜单里鼠标移到按钮上 |
| 11 | B | `FOLEY_GROAN` | 普通僵尸呻吟 |
| 12 | C | `FOLEY_BRAINS` | 部分僵尸的呻吟，夹有喊“脑子”的录音 |
| 13 | D | `FOLEY_SUKHBIR` | 开启 sukhbir 作弊后的僵尸呻吟 |
| 14 | E | `FOLEY_JACKINTHEBOX` | 玩偶匣僵尸的音乐，循环播放 |
| 15 | F | `FOLEY_ART_CHALLENGE` | 拼图种对、宝石迷阵消除、老虎机中奖 |
| 16 | 10 | `FOLEY_ZAMBONI` | 雪橇车出场；开关超级小推车作弊 |
| 17 | 11 | `FOLEY_THUNDER` | 暴风雨夜的雷声 |
| 18 | 12 | `FOLEY_FROZEN` | 寒冰菇爆发、僵尸刚被减速 |
| 19 | 13 | `FOLEY_ZOMBIESPLASH` | 僵尸或泳池清洁车入水、水族馆买潜水僵尸 |
| 20 | 14 | `FOLEY_BOWLINGIMPACT` | 坚果保龄球撞到僵尸 |
| 21 | 15 | `FOLEY_SQUISH` | 植物、小推车、我是僵尸的脑子被压扁，地刺王被碾坏 |
| 22 | 16 | `FOLEY_TIRE_POP` | 雪橇车、投石车被地刺扎爆胎 |
| 23 | 17 | `FOLEY_EXPLOSION` | 玩偶匣爆炸，雪橇车、投石车爆炸 |
| 24 | 18 | `FOLEY_SLURP` | 水族馆的潜水僵尸吃掉脑子 |
| 25 | 19 | `FOLEY_LIMBS_POP` | 僵尸掉头、掉手臂；主菜单点花 |
| 26 | 1A | `FOLEY_POGO_ZOMBIE` | 跳跳僵尸弹跳 |
| 27 | 1B | `FOLEY_SNOW_PEA_SPARKLES` | 寒冰射手、冰瓜开火 |
| 28 | 1C | `FOLEY_ZOMBIE_FALLING` | 僵尸死亡倒地 |
| 29 | 1D | `FOLEY_PUFF` | 小喷菇、胆小菇、海兵菇开火 |
| 30 | 1E | `FOLEY_FUME` | 大喷菇喷射 |
| 31 | 1F | `FOLEY_COIN` | 收集银币、金币；吸金磁收钱、打开钱袋等奖励 |
| 32 | 20 | `FOLEY_KERNEL_SPLAT` | 玉米粒打中僵尸 |
| 33 | 21 | `FOLEY_DIGGER` | 矿工僵尸挖地，循环播放；开场铺草皮也用 |
| 34 | 22 | `FOLEY_JACK_SURPRISE` | 玩偶匣弹开后、爆炸前 80 帧 |
| 35 | 23 | `FOLEY_VASE_BREAKING` | 罐子被砸开 |
| 36 | 24 | `FOLEY_POOL_CLEANER` | 泳池清洁车启动 |
| 37 | 25 | `FOLEY_BASKETBALL` | 投石车僵尸投出篮球 |
| 38 | 26 | `FOLEY_IGNITE` | 火豌豆打中僵尸并溅射 |
| 39 | 27 | `FOLEY_FIREPEA` | 豌豆穿过火炬树桩变成火豌豆 |
| 40 | 28 | `FOLEY_THUMP` | 窝瓜落地、巨人砸地和倒地、僵王博士踩踏和倒下 |
| 41 | 29 | `FOLEY_SQUASH_HMM` | 窝瓜发现目标 |
| 42 | 2A | `FOLEY_MAGNETSHROOM` | 磁力菇、吸金磁吸取物品 |
| 43 | 2B | `FOLEY_BUTTER` | 黄油打中僵尸 |
| 44 | 2C | `FOLEY_BUNGEE_SCREAM` | 蹦极僵尸落下时尖叫；僵王博士放蹦极僵尸 |
| 45 | 2D | `FOLEY_BOSS_EXPLOSION_SMALL` | 僵王博士血量降到一定比例和死亡时的小爆炸 |
| 46 | 2E | `FOLEY_SHIELD_HIT` | 打中铁桶、铁栅门、梯子、雪橇车、僵王博士的金属声 |
| 47 | 2F | `FOLEY_SWING` | 挥锤、巨人扔小鬼、钉耙弹起 |
| 48 | 30 | `FOLEY_BONK` | 锤死僵尸、钉耙打中僵尸、僵尸撞上高坚果 |
| 49 | 31 | `FOLEY_RAIN` | 雨声，循环播放：雨中种植物和暴风雨夜 |
| 50 | 32 | `FOLEY_DOLPHIN_BEFORE_JUMPING` | 海豚骑士僵尸起跳前 |
| 51 | 33 | `FOLEY_DOLPHIN_APPEARS` | 海豚骑士僵尸出场；片尾也用 |
| 52 | 34 | `FOLEY_PLANT_WATER` | 种在水面或水族馆、僵尸和清洁车出水 |
| 53 | 35 | `FOLEY_ZOMBIE_ENTERING_WATER` | 海豚骑士、潜水僵尸跳入水；缠绕海草把僵尸拖下水 |
| 54 | 36 | `FOLEY_GRAVEBUSTERCHOMP` | 墓碑吞噬者吃墓碑 |
| 55 | 37 | `FOLEY_CHERRYBOMB` | 樱桃炸弹、爆炸坚果爆炸 |
| 56 | 38 | `FOLEY_JALAPENO_IGNITE` | 火爆辣椒（含辣椒僵尸）爆发 |
| 57 | 39 | `FOLEY_REVERSE_EXPLOSION` | 樱桃炸弹、火爆辣椒、毁灭菇爆炸前的膨胀 |
| 58 | 3A | `FOLEY_PLASTIC_HIT` | 打中路障、矿工头盔或橄榄球头盔 |
| 59 | 3B | `FOLEY_WINMUSIC` | 一般关卡的过关音乐 |
| 60 | 3C | `FOLEY_BALLOONINFLATE` | 气球僵尸出场 |
| 61 | 3D | `FOLEY_BIGCHOMP` | 大嘴花咬下 |
| 62 | 3E | `FOLEY_MELONIMPACT` | 西瓜、冰瓜打中 |
| 63 | 3F | `FOLEY_PLANTGROW` | 阳光菇长大、仙人掌升高、盆栽和智慧树长大 |
| 64 | 40 | `FOLEY_SHOOP` | 玉米加农炮装填；泳池清洁车吸入僵尸 |
| 65 | 41 | `FOLEY_JUICY` | 樱桃炸弹、火爆辣椒爆发的附加音；开关 pinata 作弊 |
| 66 | 42 | `FOLEY_NEWSPAPER_RARRGH` | 读报僵尸失去报纸后发怒 |
| 67 | 43 | `FOLEY_NEWSPAPER_RIP` | 报纸被打掉 |
| 68 | 44 | `FOLEY_FLOOP` | 缠绕海草抓僵尸、蹦极抓走植物、啃到魅惑菇、宝石迷阵无效移动 |
| 69 | 45 | `FOLEY_COFFEE` | 咖啡豆生效 |
| 70 | 46 | `FOLEY_LOWGROAN` | 伽刚特尔呻吟和举起武器砸下 |
| 71 | 47 | `FOLEY_PRIZE` | 收集巧克力、盆栽或解锁礼盒；满足花园植物的需求 |
| 72 | 48 | `FOLEY_YUCK` | 僵尸啃到大蒜 |
| 73 | 49 | `FOLEY_UMBRELLA` | 叶子保护伞弹开篮球或蹦极僵尸 |
| 74 | 4A | `FOLEY_GRASSSTEP` | 蹦极靶子落地；撑杆僵尸起跳 |
| 75 | 4B | `FOLEY_SHOVEL` | 拿起铲子 |
| 76 | 4C | `FOLEY_COBLAUNCH` | 玉米加农炮开炮 |
| 77 | 4D | `FOLEY_WATERING` | 禅境花园浇水 |
| 78 | 4E | `FOLEY_POLEVAULT` | 撑杆僵尸跳跃；开关胡子作弊 |
| 79 | 4F | `FOLEY_GRAVESTONE_RUMBLE` | 舞王召唤伴舞僵尸、僵尸从墓碑钻出 |
| 80 | 50 | `FOLEY_DIRT_RISE` | 土豆地雷、矿工、墓碑出土；主菜单伸出僵尸手 |
| 81 | 51 | `FOLEY_FERTILIZER` | 禅境花园和智慧树施肥 |
| 82 | 52 | `FOLEY_PORTAL` | 传送门出现 |
| 83 | 53 | `FOLEY_WAKEUP` | 咖啡豆叫醒植物、喂蜗牛或盆栽巧克力、矿工出土 |
| 84 | 54 | `FOLEY_BUGSPRAY` | 禅境花园喷杀虫剂 |
| 85 | 55 | `FOLEY_SCREAM` | 失败画面的尖叫；片尾也用 |
| 86 | 56 | `FOLEY_PAPER` | 打开僵尸来信；小游戏页解锁关卡 |
| 87 | 57 | `FOLEY_MONEYFALLS` | 金币落地 |
| 88 | 58 | `FOLEY_IMP` | 小鬼僵尸被扔出 |
| 89 | 59 | `FOLEY_HYDRAULIC_SHORT` | 僵王博士丢房车、放僵尸、踩踏、放蹦极、低头、吐球的机械声 |
| 90 | 5A | `FOLEY_HYDRAULIC` | 僵王博士低下头时的机械声 |
| 91 | 5B | `FOLEY_GARGANTUDEATH` | 伽刚特尔死亡；僵王博士被打败 |
| 92 | 5C | `FOLEY_CERAMIC` | 在禅境花园温室放下盆栽 |
| 93 | 5D | `FOLEY_BOSSBOULDERATTACK` | 僵王博士吐出火球或冰球 |
| 94 | 5E | `FOLEY_CHIME` | 钻石、巧克力、礼盒出现 |
| 95 | 5F | `FOLEY_CRAZYDAVESHORT` | 疯狂戴夫说短句（少于 23 个字符） |
| 96 | 60 | `FOLEY_CRAZYDAVELONG` | 疯狂戴夫说中等长度的话（23～51 个字符）或举着物品说话 |
| 97 | 61 | `FOLEY_CRAZYDAVEEXTRALONG` | 疯狂戴夫说长句（52 个字符以上） |
| 98 | 62 | `FOLEY_CRAZYDAVECRAZY` | 疯狂戴夫发疯摇晃（文字带 {SHAKE}） |
| 99 | 63 | `FOLEY_PHONOGRAPH` | 禅境花园播放留声机 |
| 100 | 64 | `FOLEY_DANCER` | 舞王僵尸跳舞的音乐；开关跳舞作弊 |
| 101 | 65 | `FOLEY_FINALFANFARE` | 打完 5-10 或拿到最后一个奖杯的过关音乐 |
| 102 | 66 | `FOLEY_CRAZYDAVESCREAM` | 疯狂戴夫尖叫（文字带 {SCREAM}） |
| 103 | 67 | `FOLEY_CRAZYDAVESCREAM2` | 疯狂戴夫另一种尖叫（{SCREAM2}）和展示坚果时 |
| 104 | 68 | `NUM_FOLEY` | 音效编号的数量，也是音效参数表的长度 |

<a id="particleeffect"></a>
#### ParticleEffect

粒子效果的种类。源码 `ConstEnums.h:635`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `PARTICLE_NONE` | 没有粒子特效 |
| 0 | 0 | `PARTICLE_MELONSPLASH` | 西瓜命中时炸开；片尾 MV 也用 |
| 1 | 1 | `PARTICLE_WINTERMELON` | 冰西瓜命中时炸开 |
| 2 | 2 | `PARTICLE_FUMECLOUD` | 大喷菇喷出的烟雾 |
| 3 | 3 | `PARTICLE_POPCORNSPLASH` | 玉米加农炮的炮弹爆炸 |
| 4 | 4 | `PARTICLE_POWIE` | 樱桃炸弹、保龄球关卡的爆炸坚果爆炸 |
| 5 | 5 | `PARTICLE_JACKEXPLODE` | 玩偶匣僵尸爆炸 |
| 6 | 6 | `PARTICLE_ZOMBIE_HEAD` | 僵尸掉头 |
| 7 | 7 | `PARTICLE_ZOMBIE_ARM` | 僵尸掉手臂 |
| 8 | 8 | `PARTICLE_ZOMBIE_TRAFFIC_CONE` | 路障被打掉 |
| 9 | 9 | `PARTICLE_ZOMBIE_PAIL` | 铁桶被打掉 |
| 10 | A | `PARTICLE_ZOMBIE_HELMET` | 橄榄球头盔被打掉 |
| 11 | B | `PARTICLE_ZOMBIE_FLAG` | 旗帜僵尸的旗帜掉落 |
| 12 | C | `PARTICLE_ZOMBIE_DOOR` | 铁栅门被打掉 |
| 13 | D | `PARTICLE_ZOMBIE_NEWSPAPER` | 读报僵尸的报纸被打掉 |
| 14 | E | `PARTICLE_ZOMBIE_HEADLIGHT` | 矿工僵尸的头灯帽被打掉 |
| 15 | F | `PARTICLE_POW` | 锤僵尸关卡：锤子砸中没有头部防具的僵尸 |
| 16 | 10 | `PARTICLE_ZOMBIE_POGO` | 跳跳僵尸失去跳跳杆 |
| 17 | 11 | `PARTICLE_ZOMBIE_NEWSPAPER_HEAD` | 读报僵尸掉头 |
| 18 | 12 | `PARTICLE_ZOMBIE_BALLOON_HEAD` | 气球僵尸掉头 |
| 19 | 13 | `PARTICLE_SOD_ROLL` | 开场铺草皮时扬起的土 |
| 20 | 14 | `PARTICLE_GRAVE_STONE_RISE` | 墓碑从地里冒出 |
| 21 | 15 | `PARTICLE_PLANTING` | 在陆地种下植物时扬起的土 |
| 22 | 16 | `PARTICLE_PLANTING_POOL` | 水花：水路种植、小推车和僵尸出入水 |
| 23 | 17 | `PARTICLE_ZOMBIE_RISE` | 僵尸从地下钻出 |
| 24 | 18 | `PARTICLE_GRAVE_BUSTER` | 墓碑吞噬者正在啃墓碑 |
| 25 | 19 | `PARTICLE_GRAVE_BUSTER_DIE` | 墓碑被吃完 |
| 26 | 1A | `PARTICLE_POOL_SPLASH` | 泳池水花；没有使用 |
| 27 | 1B | `PARTICLE_ICE_SPARKLE` | 冰道前端的闪光 |
| 28 | 1C | `PARTICLE_SEED_PACKET` | 过关掉落的种子卡片落地后，附在上面的提示特效 |
| 29 | 1D | `PARTICLE_TALL_NUT_BLOCK` | 高坚果挡下撑杆、跳跳、海豚骑士僵尸的跳跃 |
| 30 | 1E | `PARTICLE_DOOM` | 毁灭菇爆炸 |
| 31 | 1F | `PARTICLE_DIGGER_RISE` | 矿工僵尸钻出地面 |
| 32 | 20 | `PARTICLE_DIGGER_TUNNEL` | 矿工僵尸在地下挖掘 |
| 33 | 21 | `PARTICLE_DANCER_RISE` | 伴舞僵尸从地下冒出 |
| 34 | 22 | `PARTICLE_POOL_SPARKLY` | 白天泳池的水面波光 |
| 35 | 23 | `PARTICLE_WALLNUT_EAT_SMALL` | 坚果类被啃时的碎屑，松鼠啃植物也用 |
| 36 | 24 | `PARTICLE_WALLNUT_EAT_LARGE` | 坚果、高坚果破损换外观时掉的大块碎屑 |
| 37 | 25 | `PARTICLE_PEA_SPLAT` | 豌豆命中，僵尸豌豆打中植物也用 |
| 38 | 26 | `PARTICLE_BUTTER_SPLAT` | 黄油命中 |
| 39 | 27 | `PARTICLE_CABBAGE_SPLAT` | 卷心菜命中 |
| 40 | 28 | `PARTICLE_PUFF_SPLAT` | 孢子命中 |
| 41 | 29 | `PARTICLE_STAR_SPLAT` | 星星命中 |
| 42 | 2A | `PARTICLE_ICE_TRAP` | 寒冰菇发动 |
| 43 | 2B | `PARTICLE_SNOWPEA_SPLAT` | 冰豌豆命中 |
| 44 | 2C | `PARTICLE_SNOWPEA_PUFF` | 寒冰射手开火时嘴边的寒气 |
| 45 | 2D | `PARTICLE_SNOWPEA_TRAIL` | 冰豌豆飞行时的拖尾 |
| 46 | 2E | `PARTICLE_LANTERN_SHINE` | 路灯花的光 |
| 47 | 2F | `PARTICLE_SEED_PACKET_PICKUP` | 点开过关奖品后的光芒，开启 3D 加速才有 |
| 48 | 30 | `PARTICLE_POTATO_MINE` | 土豆地雷爆炸 |
| 49 | 31 | `PARTICLE_POTATO_MINE_RISE` | 土豆地雷出土 |
| 50 | 32 | `PARTICLE_PUFFSHROOM_TRAIL` | 孢子飞行时的拖尾 |
| 51 | 33 | `PARTICLE_PUFFSHROOM_MUZZLE` | 小喷菇、胆小菇开火 |
| 52 | 34 | `PARTICLE_SEED_PACKET_FLASH` | 卡片冷却完成时的闪光 |
| 53 | 35 | `PARTICLE_WHACK_A_ZOMBIE_RISE` | 锤僵尸关卡里僵尸钻出 |
| 54 | 36 | `PARTICLE_ZOMBIE_LADDER` | 扶梯僵尸的扶梯被打掉 |
| 55 | 37 | `PARTICLE_UMBRELLA_REFLECT` | 叶子保护伞弹开篮球 |
| 56 | 38 | `PARTICLE_SEED_PACKET_PICK` | 教程里的指示箭头 |
| 57 | 39 | `PARTICLE_ICE_TRAP_ZOMBIE` | 僵尸被冰冻；没有使用 |
| 58 | 3A | `PARTICLE_ICE_TRAP_RELEASE` | 僵尸解冻 |
| 59 | 3B | `PARTICLE_ZAMBONI_SMOKE` | 雪橇车、投石车和僵王受损后冒烟 |
| 60 | 3C | `PARTICLE_GLOOMCLOUD` | 忧郁菇喷出的烟雾 |
| 61 | 3D | `PARTICLE_ZOMBIE_POGO_HEAD` | 跳跳僵尸掉头 |
| 62 | 3E | `PARTICLE_ZAMBONI_TIRE` | 雪橇车、投石车爆胎 |
| 63 | 3F | `PARTICLE_ZAMBONI_EXPLOSION` | 雪橇车爆炸 |
| 64 | 40 | `PARTICLE_ZAMBONI_EXPLOSION2` | 雪橇车翘起车头翻车时的爆炸 |
| 65 | 41 | `PARTICLE_CATAPULT_EXPLOSION` | 投石车爆炸 |
| 66 | 42 | `PARTICLE_MOWER_CLOUD` | 小推车直接撞死巨人、蹦极等僵尸时的烟尘 |
| 67 | 43 | `PARTICLE_BOSS_ICE_BALL` | 僵王的冰球；没有使用 |
| 68 | 44 | `PARTICLE_BLASTMARK` | 玉米炮弹在地上留下的焦痕 |
| 69 | 45 | `PARTICLE_COIN_PICKUP_ARROW` | 钱币落地后提示捡取的箭头 |
| 70 | 46 | `PARTICLE_PRESENT_PICKUP` | 捡到礼物、巧克力，喂巧克力，艺术关卡种对植物 |
| 71 | 47 | `PARTICLE_IMITATER_MORPH` | 模仿者变身 |
| 72 | 48 | `PARTICLE_MOWERED_ZOMBIE_HEAD` | 被小推车碾过的僵尸掉头 |
| 73 | 49 | `PARTICLE_MOWERED_ZOMBIE_ARM` | 被小推车碾过的僵尸掉手臂 |
| 74 | 4A | `PARTICLE_ZOMBIE_HEAD_POOL` | 僵尸在水中掉头 |
| 75 | 4B | `PARTICLE_ZOMBIE_BOSS_FIREBALL` | 僵王火球上的火焰 |
| 76 | 4C | `PARTICLE_FIREBALL_DEATH` | 僵王火球被毁；没有使用 |
| 77 | 4D | `PARTICLE_ICEBALL_DEATH` | 僵王冰球被毁 |
| 78 | 4E | `PARTICLE_ICEBALL_TRAIL` | 僵王冰球滚动的拖尾 |
| 79 | 4F | `PARTICLE_FIREBALL_TRAIL` | 僵王火球滚动的拖尾 |
| 80 | 50 | `PARTICLE_BOSS_EXPLOSION` | 僵王受损、死亡时的爆炸 |
| 81 | 51 | `PARTICLE_SCREEN_FLASH` | 全屏闪白：宝石迷阵重排、特殊关过关、解谜换轮 |
| 82 | 52 | `PARTICLE_TROPHY_SPARKLE` | 主菜单奖杯的闪光 |
| 83 | 53 | `PARTICLE_PORTAL_CIRCLE` | 圆形传送门 |
| 84 | 54 | `PARTICLE_PORTAL_SQUARE` | 方形传送门 |
| 85 | 55 | `PARTICLE_POTTED_PLANT_GLOW` | 花园盆栽高兴时花盆的光（陆生） |
| 86 | 56 | `PARTICLE_POTTED_WATER_PLANT_GLOW` | 花园盆栽高兴时花盆的光（水生） |
| 87 | 57 | `PARTICLE_POTTED_ZEN_GLOW` | 花园里没有花盆的盆栽高兴时的光 |
| 88 | 58 | `PARTICLE_MIND_CONTROL` | 僵尸被魅惑 |
| 89 | 59 | `PARTICLE_VASE_SHATTER` | 问号罐碎裂 |
| 90 | 5A | `PARTICLE_VASE_SHATTER_LEAF` | 绿叶罐碎裂 |
| 91 | 5B | `PARTICLE_VASE_SHATTER_ZOMBIE` | 僵尸图案罐碎裂；没有代码设成该外观，不会出现 |
| 92 | 5C | `PARTICLE_AWARD_PICKUP_ARROW` | 过关奖品落地后提示捡取的箭头 |
| 93 | 5D | `PARTICLE_ZOMBIE_SEAWEED` | 从水里冒出的僵尸身上的海草 |
| 94 | 5E | `PARTICLE_ZOMBIE_MUSTACHE` | 胡子模式下僵尸掉头时掉胡子 |
| 95 | 5F | `PARTICLE_ZOMBIE_FUTURE_GLASSES` | 未来模式下僵尸掉头时掉墨镜 |
| 96 | 60 | `PARTICLE_PINATA` | 糖果模式下僵尸死亡时喷出糖果 |
| 97 | 61 | `PARTICLE_DUST_SQUASH` | 窝瓜砸到地面扬起的尘土 |
| 98 | 62 | `PARTICLE_DUST_FOOT` | 橄榄球僵尸、助跑的撑杆僵尸脚下的尘土 |
| 99 | 63 | `PARTICLE_DAISY` | 雏菊模式下僵尸倒地处长出的雏菊 |
| 100 | 64 | `PARTICLE_CREDIT_STROBE` | 片尾 MV 的闪光 |
| 101 | 65 | `PARTICLE_CREDITS_RAYSWIPE` | 片尾 MV 的射线转场 |
| 102 | 66 | `PARTICLE_CREDITS_ZOMBIEHEADWIPE` | 片尾 MV 的僵尸头转场 |
| 103 | 67 | `PARTICLE_STARBURST` | 点开过关奖品时的星芒 |
| 104 | 68 | `PARTICLE_CREDITS_FOG` | 片尾 MV 的雾 |
| 105 | 69 | `PARTICLE_PERSENT_PICK_UP_ARROW` | 试玩版促销画面的箭头 |
| 106 | 6A | `NUM_PARTICLES` | 粒子特效的种类数，粒子文件表的大小 |

<a id="particlefieldtype"></a>
#### ParticleFieldType

粒子场的种类。源码 `Sexy.TodLib/TodParticle.h:40`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `FIELD_INVALID` | 无效类型，不起作用 |
| 1 | 1 | `FIELD_FRICTION` | 摩擦：每帧按设定比例减慢粒子速度 |
| 2 | 2 | `FIELD_ACCELERATION` | 加速度：每帧按设定值增减粒子速度 |
| 3 | 3 | `FIELD_ATTRACTOR` | 吸引：把粒子拉向发射器旁的设定点，离得越远拉力越大 |
| 4 | 4 | `FIELD_MAX_VELOCITY` | 限速：粒子的横、纵速度都不超过设定值 |
| 5 | 5 | `FIELD_VELOCITY` | 匀速：每帧按设定速度移动粒子，不改变粒子自身的速度 |
| 6 | 6 | `FIELD_POSITION` | 位移：粒子位置跟着设定曲线变化 |
| 7 | 7 | `FIELD_SYSTEM_POSITION` | 发射器位移：发射器中心跟着设定曲线变化，只用于发射器 |
| 8 | 8 | `FIELD_GROUND_CONSTRAINT` | 地面：粒子不低于设定高度，触地时反弹 |
| 9 | 9 | `FIELD_SHAKE` | 震动：每帧随机偏移粒子位置，幅度不超过设定值 |
| 10 | A | `FIELD_CIRCLE` | 环绕：粒子绕发射器中心转圈 |
| 11 | B | `FIELD_AWAY` | 远离：粒子沿直线离开发射器中心 |
| 12 | C | `PARTICLE_FIELD_COUNT` | 粒子场的种类数；没有使用 |

<a id="particleflags"></a>
#### ParticleFlags

粒子标志（位）。源码 `Sexy.TodLib/TodParticle.h:24`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PARTICLE_RANDOM_LAUNCH_SPIN` | 标志位号：粒子发射时取 0～360 度的随机旋转角 |
| 1 | 1 | `PARTICLE_ALIGN_LAUNCH_SPIN` | 标志位号：初始旋转角对齐发射方向；有随机旋转时不生效 |
| 2 | 2 | `PARTICLE_ALIGN_TO_PIXELS` | 标志位号：绘制时坐标取整，对齐像素 |
| 3 | 3 | `PARTICLE_SYSTEM_LOOPS` | 标志位号：发射器寿命到了就从头循环 |
| 4 | 4 | `PARTICLE_PARTICLE_LOOPS` | 标志位号：粒子寿命到了就从头循环 |
| 5 | 5 | `PARTICLE_PARTICLES_DONT_FOLLOW` | 标志位号：发射器移动时，已发射的粒子不跟着动 |
| 6 | 6 | `PARTICLE_RANDOM_START_TIME` | 标志位号：粒子的初始年龄取随机值 |
| 7 | 7 | `PARTICLE_DIE_IF_OVERLOADED` | 标志位号：场上粒子过多时不创建这个粒子系统 |
| 8 | 8 | `PARTICLE_ADDITIVE` | 标志位号：用叠加模式绘制 |
| 9 | 9 | `PARTICLE_FULLSCREEN` | 标志位号：不画贴图，改为用粒子颜色填满整个屏幕 |
| 10 | A | `PARTICLE_SOFTWARE_ONLY` | 标志位号：只在没开 3D 加速时绘制 |
| 11 | B | `PARTICLE_HARDWARE_ONLY` | 标志位号：只在开启 3D 加速时绘制 |

<a id="particlesystemtracks"></a>
#### ParticleSystemTracks

粒子系统的参数轨道。源码 `Sexy.TodLib/TodParticle.h:215`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TRACK_SPAWN_RATE` | 发射器曲线编号：每秒发射多少个粒子 |
| 1 | 1 | `TRACK_SPAWN_MIN_ACTIVE` | 发射器曲线编号：现存粒子少于此数时立刻补足 |
| 2 | 2 | `TRACK_SPAWN_MAX_ACTIVE` | 发射器曲线编号：现存粒子数的上限 |
| 3 | 3 | `TRACK_SPAWN_MAX_LAUNCHED` | 发射器曲线编号：一共最多发射多少个粒子 |
| 4 | 4 | `TRACK_EMITTER_PATH` | 发射器曲线编号：发射点在圆周或矩形边上的位置 |
| 5 | 5 | `TRACK_SYSTEM_RED` | 发射器曲线编号：红色，与粒子自己的红色相乘 |
| 6 | 6 | `TRACK_SYSTEM_GREEN` | 发射器曲线编号：绿色，与粒子自己的绿色相乘 |
| 7 | 7 | `TRACK_SYSTEM_BLUE` | 发射器曲线编号：蓝色，与粒子自己的蓝色相乘 |
| 8 | 8 | `TRACK_SYSTEM_ALPHA` | 发射器曲线编号：不透明度，与粒子自己的不透明度相乘 |
| 9 | 9 | `TRACK_SYSTEM_BRIGHTNESS` | 发射器曲线编号：亮度，与粒子自己的亮度相乘，不影响不透明度 |
| 10 | A | `NUM_SYSTEM_TRACKS` | 发射器曲线的条数，随机插值数组的大小 |

<a id="particletracks"></a>
#### ParticleTracks

单个粒子的参数轨道。源码 `Sexy.TodLib/TodParticle.h:230`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TRACK_PARTICLE_RED` | 粒子曲线编号：红色 |
| 1 | 1 | `TRACK_PARTICLE_GREEN` | 粒子曲线编号：绿色 |
| 2 | 2 | `TRACK_PARTICLE_BLUE` | 粒子曲线编号：蓝色 |
| 3 | 3 | `TRACK_PARTICLE_ALPHA` | 粒子曲线编号：不透明度 |
| 4 | 4 | `TRACK_PARTICLE_BRIGHTNESS` | 粒子曲线编号：亮度，乘在红绿蓝上，不影响不透明度 |
| 5 | 5 | `TRACK_PARTICLE_SPIN_SPEED` | 粒子曲线编号：自转速度，每秒多少度 |
| 6 | 6 | `TRACK_PARTICLE_SPIN_ANGLE` | 粒子曲线编号：旋转角度，单位是度 |
| 7 | 7 | `TRACK_PARTICLE_SCALE` | 粒子曲线编号：缩放倍率 |
| 8 | 8 | `TRACK_PARTICLE_STRETCH` | 粒子曲线编号：纵向拉伸倍率，再乘上缩放倍率 |
| 9 | 9 | `TRACK_PARTICLE_COLLISION_REFLECT` | 粒子曲线编号：触地反弹后保留多少速度 |
| 10 | A | `TRACK_PARTICLE_COLLISION_SPIN` | 粒子曲线编号：触地后的自转；自转速度 = 触地前的纵向速度 × 曲线的值 ÷ 1000 |
| 11 | B | `TRACK_PARTICLE_CLIP_TOP` | 粒子曲线编号：贴图上边裁掉的比例 |
| 12 | C | `TRACK_PARTICLE_CLIP_BOTTOM` | 粒子曲线编号：贴图下边裁掉的比例 |
| 13 | D | `TRACK_PARTICLE_CLIP_LEFT` | 粒子曲线编号：贴图左边裁掉的比例 |
| 14 | E | `TRACK_PARTICLE_CLIP_RIGHT` | 粒子曲线编号：贴图右边裁掉的比例 |
| 15 | F | `TRACK_PARTICLE_ANIMATION_RATE` | 粒子曲线编号：贴图换帧速度，每秒循环多少遍 |
| 16 | 10 | `NUM_PARTICLE_TRACKS` | 粒子曲线的条数，随机插值数组的大小 |

<a id="reanimationtype"></a>
#### ReanimationType

动画的种类。源码 `ConstEnums.h:829`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `REANIM_NONE` | 没有动画 |
| 0 | 0 | `REANIM_LOADBAR_SPROUT` | 载入进度条上依次长出的草芽 |
| 1 | 1 | `REANIM_LOADBAR_ZOMBIEHEAD` | 载入进度条快满时冒出的僵尸头 |
| 2 | 2 | `REANIM_SODROLL` | 开场铺草皮时滚动的草皮卷 |
| 3 | 3 | `REANIM_FINAL_WAVE` | “最后一波”字样 |
| 4 | 4 | `REANIM_PEASHOOTER` | 豌豆射手；豌豆射手僵尸的头也用它 |
| 5 | 5 | `REANIM_WALLNUT` | 坚果、爆炸坚果和巨型坚果；坚果僵尸的头也用它 |
| 6 | 6 | `REANIM_LILYPAD` | 睡莲 |
| 7 | 7 | `REANIM_SUNFLOWER` | 向日葵；片尾唱歌的向日葵也用它 |
| 8 | 8 | `REANIM_LAWNMOWER` | 草坪小推车 |
| 9 | 9 | `REANIM_READYSETPLANT` | 开场的“准备、安放、植物”字样 |
| 10 | A | `REANIM_CHERRYBOMB` | 樱桃炸弹 |
| 11 | B | `REANIM_SQUASH` | 窝瓜；窝瓜僵尸的头也用它 |
| 12 | C | `REANIM_DOOMSHROOM` | 毁灭菇 |
| 13 | D | `REANIM_SNOWPEA` | 寒冰射手 |
| 14 | E | `REANIM_REPEATER` | 双发射手和反向双发射手 |
| 15 | F | `REANIM_SUNSHROOM` | 阳光菇 |
| 16 | 10 | `REANIM_TALLNUT` | 高坚果；高坚果僵尸的头也用它 |
| 17 | 11 | `REANIM_FUMESHROOM` | 大喷菇 |
| 18 | 12 | `REANIM_PUFFSHROOM` | 小喷菇 |
| 19 | 13 | `REANIM_HYPNOSHROOM` | 魅惑菇 |
| 20 | 14 | `REANIM_CHOMPER` | 大嘴花 |
| 21 | 15 | `REANIM_ZOMBIE` | 普通、旗帜、路障、铁桶、铁栅门、鸭子救生圈和植物头僵尸的身体 |
| 22 | 16 | `REANIM_SUN` | 阳光；罐子变透明时看到的阳光也用它 |
| 23 | 17 | `REANIM_POTATOMINE` | 土豆地雷 |
| 24 | 18 | `REANIM_SPIKEWEED` | 地刺 |
| 25 | 19 | `REANIM_SPIKEROCK` | 地刺王 |
| 26 | 1A | `REANIM_THREEPEATER` | 三线射手 |
| 27 | 1B | `REANIM_MARIGOLD` | 金盏花 |
| 28 | 1C | `REANIM_ICESHROOM` | 寒冰菇 |
| 29 | 1D | `REANIM_ZOMBIE_FOOTBALL` | 橄榄球僵尸 |
| 30 | 1E | `REANIM_ZOMBIE_NEWSPAPER` | 读报僵尸；暂停对话框里也用它 |
| 31 | 1F | `REANIM_ZOMBIE_ZAMBONI` | 雪橇车 |
| 32 | 20 | `REANIM_SPLASH` | 僵尸、清洁车、植物出入水时的水花 |
| 33 | 21 | `REANIM_JALAPENO` | 火爆辣椒；火爆辣椒僵尸的头也用它 |
| 34 | 22 | `REANIM_JALAPENO_FIRE` | 火爆辣椒烧整行的火焰；火豌豆命中、僵王火球被消灭时也用 |
| 35 | 23 | `REANIM_COIN_SILVER` | 银币 |
| 36 | 24 | `REANIM_ZOMBIE_CHARRED` | 一般僵尸被烧成灰 |
| 37 | 25 | `REANIM_ZOMBIE_CHARRED_IMP` | 小鬼僵尸被烧成灰 |
| 38 | 26 | `REANIM_ZOMBIE_CHARRED_DIGGER` | 矿工僵尸被烧成灰 |
| 39 | 27 | `REANIM_ZOMBIE_CHARRED_ZAMBONI` | 雪橇车被烧成灰 |
| 40 | 28 | `REANIM_ZOMBIE_CHARRED_CATAPULT` | 投石车僵尸被烧成灰 |
| 41 | 29 | `REANIM_ZOMBIE_CHARRED_GARGANTUAR` | 伽刚特尔被烧成灰 |
| 42 | 2A | `REANIM_SCRAREYSHROOM` | 胆小菇 |
| 43 | 2B | `REANIM_PUMPKIN` | 南瓜头 |
| 44 | 2C | `REANIM_PLANTERN` | 路灯花 |
| 45 | 2D | `REANIM_TORCHWOOD` | 火炬树桩 |
| 46 | 2E | `REANIM_SPLITPEA` | 裂荚射手 |
| 47 | 2F | `REANIM_SEASHROOM` | 海兵菇 |
| 48 | 30 | `REANIM_BLOVER` | 三叶草 |
| 49 | 31 | `REANIM_FLOWER_POT` | 花盆 |
| 50 | 32 | `REANIM_CACTUS` | 仙人掌 |
| 51 | 33 | `REANIM_DANCER` | 舞王僵尸 |
| 52 | 34 | `REANIM_TANGLEKELP` | 缠绕海草；抓住僵尸的藤蔓也用它 |
| 53 | 35 | `REANIM_STARFRUIT` | 杨桃 |
| 54 | 36 | `REANIM_POLEVAULTER` | 撑杆僵尸 |
| 55 | 37 | `REANIM_BALLOON` | 气球僵尸；头上的螺旋桨也用它 |
| 56 | 38 | `REANIM_GARGANTUAR` | 伽刚特尔和红眼伽刚特尔 |
| 57 | 39 | `REANIM_IMP` | 小鬼僵尸 |
| 58 | 3A | `REANIM_DIGGER` | 矿工僵尸 |
| 59 | 3B | `REANIM_DIGGER_DIRT` | 矿工僵尸钻出地面时的泥土 |
| 60 | 3C | `REANIM_ZOMBIE_DOLPHINRIDER` | 海豚骑士僵尸 |
| 61 | 3D | `REANIM_POGO` | 跳跳僵尸 |
| 62 | 3E | `REANIM_BACKUP_DANCER` | 伴舞僵尸 |
| 63 | 3F | `REANIM_BOBSLED` | 雪橇僵尸小队的僵尸 |
| 64 | 40 | `REANIM_JACKINTHEBOX` | 玩偶匣僵尸 |
| 65 | 41 | `REANIM_SNORKEL` | 潜水僵尸 |
| 66 | 42 | `REANIM_BUNGEE` | 蹦极僵尸 |
| 67 | 43 | `REANIM_CATAPULT` | 投石车僵尸 |
| 68 | 44 | `REANIM_LADDER` | 扶梯僵尸 |
| 69 | 45 | `REANIM_PUFF` | 小推车碾到巨人、矿工、水中等僵尸时冒出的烟团 |
| 70 | 46 | `REANIM_SLEEPING` | 睡着的植物和蜗牛头上的“Z”字 |
| 71 | 47 | `REANIM_GRAVE_BUSTER` | 墓碑吞噬者 |
| 72 | 48 | `REANIM_ZOMBIES_WON` | 失败时“僵尸吃掉了你的脑子”画面 |
| 73 | 49 | `REANIM_MAGNETSHROOM` | 磁力菇 |
| 74 | 4A | `REANIM_BOSS` | 僵王博士的机器人 |
| 75 | 4B | `REANIM_CABBAGEPULT` | 卷心菜投手 |
| 76 | 4C | `REANIM_KERNELPULT` | 玉米投手 |
| 77 | 4D | `REANIM_MELONPULT` | 西瓜投手 |
| 78 | 4E | `REANIM_COFFEEBEAN` | 咖啡豆 |
| 79 | 4F | `REANIM_UMBRELLALEAF` | 叶子保护伞 |
| 80 | 50 | `REANIM_GATLINGPEA` | 机枪射手；机枪射手僵尸的头也用它 |
| 81 | 51 | `REANIM_CATTAIL` | 猫尾草 |
| 82 | 52 | `REANIM_GLOOMSHROOM` | 忧郁菇 |
| 83 | 53 | `REANIM_BOSS_ICEBALL` | 僵王博士吐出的冰球 |
| 84 | 54 | `REANIM_BOSS_FIREBALL` | 僵王博士吐出的火球 |
| 85 | 55 | `REANIM_COBCANNON` | 玉米加农炮 |
| 86 | 56 | `REANIM_GARLIC` | 大蒜 |
| 87 | 57 | `REANIM_GOLD_MAGNET` | 吸金磁 |
| 88 | 58 | `REANIM_WINTER_MELON` | 冰西瓜投手 |
| 89 | 59 | `REANIM_TWIN_SUNFLOWER` | 双子向日葵 |
| 90 | 5A | `REANIM_POOL_CLEANER` | 泳池清洁车 |
| 91 | 5B | `REANIM_ROOF_CLEANER` | 屋顶清洁车 |
| 92 | 5C | `REANIM_FIRE_PEA` | 火豌豆子弹 |
| 93 | 5D | `REANIM_IMITATER` | 模仿者 |
| 94 | 5E | `REANIM_YETI` | 雪人僵尸 |
| 95 | 5F | `REANIM_BOSS_DRIVER` | 机器人头部驾驶舱里的僵王博士 |
| 96 | 60 | `REANIM_LAWN_MOWERED_ZOMBIE` | 僵尸被小推车碾过时压扁的动画 |
| 97 | 61 | `REANIM_CRAZY_DAVE` | 疯狂戴夫 |
| 98 | 62 | `REANIM_TEXT_FADE_ON` | “一大波僵尸正在接近”字幕逐字出现的动画 |
| 99 | 63 | `REANIM_HAMMER` | 锤子：打地鼠关的光标、敲罐子时、戴夫手里 |
| 100 | 64 | `REANIM_SLOT_MACHINE_HANDLE` | 老虎机的拉杆 |
| 101 | 65 | `REANIM_CREDITS_FOOTBALL` | 片尾用的橄榄球动画；除了动画资源表，没有找到直接用它的地方 |
| 102 | 66 | `REANIM_CREDITS_JACKBOX` | 片尾用的玩偶匣动画，代码里没有直接引用 |
| 103 | 67 | `REANIM_SELECTOR_SCREEN` | 主菜单画面，包括云、花和草 |
| 104 | 68 | `REANIM_PORTAL_CIRCLE` | 圆形传送门 |
| 105 | 69 | `REANIM_PORTAL_SQUARE` | 方形传送门 |
| 106 | 6A | `REANIM_ZENGARDEN_SPROUT` | 花园里的盆栽幼苗 |
| 107 | 6B | `REANIM_ZENGARDEN_WATERINGCAN` | 花园的浇水壶 |
| 108 | 6C | `REANIM_ZENGARDEN_FERTILIZER` | 花园的肥料袋；戴夫手里的肥料和钱袋也用它 |
| 109 | 6D | `REANIM_ZENGARDEN_BUGSPRAY` | 花园的杀虫剂 |
| 110 | 6E | `REANIM_ZENGARDEN_PHONOGRAPH` | 花园的留声机 |
| 111 | 6F | `REANIM_DIAMOND` | 钻石 |
| 112 | 70 | `REANIM_ZOMBIE_HAND` | 主菜单点冒险模式后伸出的僵尸手 |
| 113 | 71 | `REANIM_STINKY` | 花园的蜗牛 |
| 114 | 72 | `REANIM_RAKE` | 钉耙 |
| 115 | 73 | `REANIM_RAIN_CIRCLE` | 雨滴落在水面的涟漪 |
| 116 | 74 | `REANIM_RAIN_SPLASH` | 雨滴溅起的水花 |
| 117 | 75 | `REANIM_ZOMBIE_SURPRISE` | 僵尸头上的惊讶符号：报纸被打掉、矿工丢镐时 |
| 118 | 76 | `REANIM_COIN_GOLD` | 金币 |
| 119 | 77 | `REANIM_TREE_OF_WISDOM` | 智慧树 |
| 120 | 78 | `REANIM_TREE_OF_WISDOM_CLOUDS` | 智慧树背景里的云 |
| 121 | 79 | `REANIM_TREE_FOOD` | 智慧树肥料；戴夫手里拿的也用它 |
| 122 | 7A | `REANIM_CREDITS_MAIN` | 片尾 MV 第一段的主动画 |
| 123 | 7B | `REANIM_CREDITS_MAIN2` | 片尾 MV 第二段的主动画 |
| 124 | 7C | `REANIM_CREDITS_MAIN3` | 片尾 MV 第三段的主动画 |
| 125 | 7D | `REANIM_ZOMBIE_CREDITS_DANCE` | 片尾跳舞的僵尸 |
| 126 | 7E | `REANIM_CREDITS_STAGE` | 片尾的舞台 |
| 127 | 7F | `REANIM_CREDITS_BIGBRAIN` | 片尾的大脑子 |
| 128 | 80 | `REANIM_CREDITS_FLOWER_PETALS` | 片尾的花瓣 |
| 129 | 81 | `REANIM_CREDITS_INFANTRY` | 片尾的步兵（Infantry）动画 |
| 130 | 82 | `REANIM_CREDITS_THROAT` | 片尾的喉咙（Throat）动画 |
| 131 | 83 | `REANIM_CREDITS_CRAZYDAVE` | 片尾的疯狂戴夫 |
| 132 | 84 | `REANIM_CREDITS_BOSSDANCE` | 片尾跳舞的僵王博士 |
| 133 | 85 | `REANIM_ZOMBIE_CREDITS_SCREEN_DOOR` | 片尾的铁栅门僵尸 |
| 134 | 86 | `REANIM_ZOMBIE_CREDITS_CONEHEAD` | 片尾的路障僵尸 |
| 135 | 87 | `REANIM_CREDITS_ZOMBIEARMY1` | 片尾的僵尸大军（第一组） |
| 136 | 88 | `REANIM_CREDITS_ZOMBIEARMY2` | 片尾的僵尸大军（第二组） |
| 137 | 89 | `REANIM_CREDITS_TOMBSTONES` | 片尾的墓碑 |
| 138 | 8A | `REANIM_CREDITS_SOLARPOWER` | 片尾的“太阳能”（Solar Power）动画 |
| 139 | 8B | `REANIM_CREDITS_ANYHOUR` | 片尾的“任何时刻”（Any Hour）动画 |
| 140 | 8C | `REANIM_CREDITS_WEARETHEUNDEAD` | 片尾“We Are The Undead”的对话气泡字幕 |
| 141 | 8D | `REANIM_CREDITS_DISCOLIGHTS` | 片尾的迪斯科灯光 |
| 142 | 8E | `REANIM_FLAG` | 旗帜僵尸手里的旗杆 |
| 143 | 8F | `NUM_REANIMS` | 动画种类的总数，不是动画 |

<a id="reanimflags"></a>
#### ReanimFlags

动画标志（位）。源码 `Sexy.TodLib/Reanimator.h:37`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PARAMREANIMFLAG_NO_ATLAS` | 标志位号：不把这个动画用到的贴图拼成一张大图 |
| 1 | 1 | `PARAMREANIMFLAG_FAST_DRAW_IN_SW_MODE` | 标志位号：没开 3D 加速时，未旋转变色的图直接贴；主菜单、片尾用 |

<a id="reanimlooptype"></a>
#### ReanimLoopType

动画的循环方式。源码 `ConstEnums.h:977`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `REANIM_LOOP` | 循环播放：播到最后一帧立刻回到第一帧，最后一帧不停留 |
| 1 | 1 | `REANIM_LOOP_FULL_LAST_FRAME` | 循环播放：最后一帧也显示满一帧的时间，再回到第一帧 |
| 2 | 2 | `REANIM_PLAY_ONCE` | 只播一次：播完动画就被删除，最后一帧不停留 |
| 3 | 3 | `REANIM_PLAY_ONCE_AND_HOLD` | 只播一次：播完停在最后一帧，动画不删除 |
| 4 | 4 | `REANIM_PLAY_ONCE_FULL_LAST_FRAME` | 只播一次：最后一帧显示满一帧的时间后，动画被删除 |
| 5 | 5 | `REANIM_PLAY_ONCE_FULL_LAST_FRAME_AND_HOLD` | 只播一次：最后一帧显示满一帧后才算播完，然后停在最后一帧 |

<a id="todcurves"></a>
#### TodCurves

缓动曲线。源码 `ConstEnums.h:1176`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `CURVE_CONSTANT` | 常数：途中一直是起点值；参数轨道没设置时的默认节点也用它 |
| 1 | 1 | `CURVE_LINEAR` | 线性：匀速从起点到终点 |
| 2 | 2 | `CURVE_EASE_IN` | 缓入：先慢后快（t²） |
| 3 | 3 | `CURVE_EASE_OUT` | 缓出：先快后慢（2t−t²） |
| 4 | 4 | `CURVE_EASE_IN_OUT` | 两头慢、中间快：3t²−2t³ 连用两次，效果更强 |
| 5 | 5 | `CURVE_EASE_IN_OUT_WEAK` | 两头慢、中间快：3t²−2t³ 只用一次 |
| 6 | 6 | `CURVE_FAST_IN_OUT` | 两头快、中间慢，连用两次，效果更强 |
| 7 | 7 | `CURVE_FAST_IN_OUT_WEAK` | 两头快、中间慢，只用一次 |
| 8 | 8 | `CURVE_WEAK_FAST_IN_OUT` | 没有使用：曲线函数里没有这一支，定义文件里也没有对应的名字 |
| 9 | 9 | `CURVE_BOUNCE` | 来回：匀速到终点，再匀速回到起点 |
| 10 | A | `CURVE_BOUNCE_FAST_MIDDLE` | 来回：到终点再回起点，在终点附近快（尖峰形） |
| 11 | B | `CURVE_BOUNCE_SLOW_MIDDLE` | 来回：到终点再回起点，在终点附近慢（抛物线形），如跳跳僵尸的弹跳高度 |
| 12 | C | `CURVE_SIN_WAVE` | 正弦波：以起点为中心摆动一个周期，幅度为终点与起点之差 |
| 13 | D | `CURVE_EASE_SIN_WAVE` | 同正弦波，但时间先做缓入缓出，两头慢；蘑菇醒来时的缩放用它 |

<a id="todstringformatflag"></a>
#### TodStringFormatFlag

文字格式标志（位）。源码 `Sexy.TodLib/TodStringFile.h:10`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TOD_FORMAT_IGNORE_NEWLINES` | 标志位序号（第 0 位）：换行当作空格，连续空白只留一个 |
| 1 | 1 | `TOD_FORMAT_HIDE_UNTIL_MAGNETSHROOM` | 标志位序号（第 1 位）：还没有磁力菇时，图鉴里不显示这段字 |

<a id="trailflags"></a>
#### TrailFlags

拖尾标志（位）。源码 `Sexy.TodLib/Trail.h:27`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TRAIL_FLAG_LOOPS` | 标志位序号（第 0 位）：拖尾寿命到了从头循环，不消失 |

<a id="trailtracks"></a>
#### TrailTracks

拖尾的参数轨道。源码 `Sexy.TodLib/Trail.h:18`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `TRACK_WIDTH_OVER_LENGTH` | 宽度随拖尾位置变化的轨道（mTrailInterp 的下标） |
| 1 | 1 | `TRACK_WIDTH_OVER_TIME` | 宽度随时间变化的轨道 |
| 2 | 2 | `TRACK_ALPHA_OVER_LENGTH` | 透明度随拖尾位置变化的轨道 |
| 3 | 3 | `TRACK_ALPHA_OVER_TIME` | 透明度随时间变化的轨道 |
| 4 | 4 | `NUM_TRAIL_TRACKS` | 轨道总数 |

<a id="trailtype"></a>
#### TrailType

拖尾的种类。源码 `Sexy.TodLib/Trail.h:11`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| -1 | -1 | `TRAIL_NONE` | 没有拖尾；存档里表示空 |
| 0 | 0 | `TRAIL_ICE` | 冰拖尾，唯一的一种；只载入定义，没有地方生成它 |
| 1 | 1 | `NUM_TRAILS` | 拖尾种类总数 |

### 资源编号

| 枚举 | 值的个数 | 说明 |
|---|---|---|
| [`Sexy::ResourceId`](#sexy-resourceid) | 627 | 资源的编号 |

<a id="sexy-resourceid"></a>
#### Sexy::ResourceId

资源的编号。源码 `Resources.h:14`。

| 值 | 十六进制 | 名字 |
|---|---|---|
| 0 | 0 | `IMAGE_BLANK_ID` |
| 1 | 1 | `IMAGE_POPCAP_LOGO_ID` |
| 2 | 2 | `IMAGE_PARTNER_LOGO_ID` |
| 3 | 3 | `IMAGE_TITLESCREEN_ID` |
| 4 | 4 | `IMAGE_LOADBAR_DIRT_ID` |
| 5 | 5 | `IMAGE_LOADBAR_GRASS_ID` |
| 6 | 6 | `IMAGE_PVZ_LOGO_ID` |
| 7 | 7 | `IMAGE_REANIM_SODROLLCAP_ID` |
| 8 | 8 | `FONT_BRIANNETOD16_ID` |
| 9 | 9 | `SOUND_BUTTONCLICK_ID` |
| 10 | A | `SOUND_LOADINGBAR_FLOWER_ID` |
| 11 | B | `SOUND_LOADINGBAR_ZOMBIE_ID` |
| 12 | C | `FONT_IMAGE_HOUSEOFTERROR28_ID` |
| 13 | D | `FONT_HOUSEOFTERROR28_ID` |
| 14 | E | `FONT_HOUSEOFTERROR20_ID` |
| 15 | F | `FONT_HOUSEOFTERROR16_ID` |
| 16 | 10 | `FONT_TINYBOLD_ID` |
| 17 | 11 | `FONT_CONTINUUMBOLD14_ID` |
| 18 | 12 | `FONT_CONTINUUMBOLD14OUTLINE_ID` |
| 19 | 13 | `FONT_DWARVENTODCRAFT12_ID` |
| 20 | 14 | `FONT_DWARVENTODCRAFT15_ID` |
| 21 | 15 | `FONT_DWARVENTODCRAFT18_ID` |
| 22 | 16 | `FONT_DWARVENTODCRAFT18BRIGHTGREENINSET_ID` |
| 23 | 17 | `FONT_DWARVENTODCRAFT18GREENINSET_ID` |
| 24 | 18 | `FONT_DWARVENTODCRAFT18YELLOW_ID` |
| 25 | 19 | `FONT_DWARVENTODCRAFT24_ID` |
| 26 | 1A | `FONT_DWARVENTODCRAFT36BRIGHTGREENINSET_ID` |
| 27 | 1B | `FONT_DWARVENTODCRAFT36GREENINSET_ID` |
| 28 | 1C | `FONT_PICO129_ID` |
| 29 | 1D | `FONT_BRIANNETOD12_ID` |
| 30 | 1E | `IMAGE_EDITBOX_ID` |
| 31 | 1F | `IMAGE_DIALOG_TOPLEFT_ID` |
| 32 | 20 | `IMAGE_DIALOG_TOPMIDDLE_ID` |
| 33 | 21 | `IMAGE_DIALOG_TOPRIGHT_ID` |
| 34 | 22 | `IMAGE_DIALOG_CENTERLEFT_ID` |
| 35 | 23 | `IMAGE_DIALOG_CENTERMIDDLE_ID` |
| 36 | 24 | `IMAGE_DIALOG_CENTERRIGHT_ID` |
| 37 | 25 | `IMAGE_DIALOG_BOTTOMLEFT_ID` |
| 38 | 26 | `IMAGE_DIALOG_BOTTOMMIDDLE_ID` |
| 39 | 27 | `IMAGE_DIALOG_BOTTOMRIGHT_ID` |
| 40 | 28 | `IMAGE_DIALOG_BIGBOTTOMLEFT_ID` |
| 41 | 29 | `IMAGE_DIALOG_BIGBOTTOMMIDDLE_ID` |
| 42 | 2A | `IMAGE_DIALOG_BIGBOTTOMRIGHT_ID` |
| 43 | 2B | `IMAGE_DIALOG_HEADER_ID` |
| 44 | 2C | `IMAGE_BUTTON_LEFT_ID` |
| 45 | 2D | `IMAGE_BUTTON_MIDDLE_ID` |
| 46 | 2E | `IMAGE_BUTTON_RIGHT_ID` |
| 47 | 2F | `IMAGE_BUTTON_DOWN_LEFT_ID` |
| 48 | 30 | `IMAGE_BUTTON_DOWN_MIDDLE_ID` |
| 49 | 31 | `IMAGE_BUTTON_DOWN_RIGHT_ID` |
| 50 | 32 | `IMAGE_SEEDCHOOSER_BACKGROUND_ID` |
| 51 | 33 | `IMAGE_SEEDCHOOSER_BUTTON_ID` |
| 52 | 34 | `IMAGE_SEEDCHOOSER_BUTTON_DISABLED_ID` |
| 53 | 35 | `IMAGE_SEEDCHOOSER_BUTTON_GLOW_ID` |
| 54 | 36 | `IMAGE_SEEDCHOOSER_BUTTON2_ID` |
| 55 | 37 | `IMAGE_SEEDCHOOSER_BUTTON2_GLOW_ID` |
| 56 | 38 | `IMAGE_SEEDCHOOSER_IMITATERADDON_ID` |
| 57 | 39 | `IMAGE_SEEDS_ID` |
| 58 | 3A | `IMAGE_SEEDPACKET_LARGER_ID` |
| 59 | 3B | `IMAGE_SEEDPACKETSILHOUETTE_ID` |
| 60 | 3C | `IMAGE_FLAGMETER_ID` |
| 61 | 3D | `IMAGE_FLAGMETERLEVELPROGRESS_ID` |
| 62 | 3E | `IMAGE_FLAGMETERPARTS_ID` |
| 63 | 3F | `IMAGE_TROPHY_ID` |
| 64 | 40 | `IMAGE_TROPHY_HI_RES_ID` |
| 65 | 41 | `IMAGE_MINIGAME_TROPHY_ID` |
| 66 | 42 | `IMAGE_ZOMBIE_NOTE_SMALL_ID` |
| 67 | 43 | `IMAGE_TACO_ID` |
| 68 | 44 | `IMAGE_CARKEYS_ID` |
| 69 | 45 | `IMAGE_ALMANAC_ID` |
| 70 | 46 | `IMAGE_ICON_POOLCLEANER_ID` |
| 71 | 47 | `IMAGE_ICON_ROOFCLEANER_ID` |
| 72 | 48 | `IMAGE_ICON_RAKE_ID` |
| 73 | 49 | `IMAGE_BRAIN_ID` |
| 74 | 4A | `IMAGE_MONEYBAG_ID` |
| 75 | 4B | `IMAGE_MONEYBAG_HI_RES_ID` |
| 76 | 4C | `IMAGE_CHOCOLATE_ID` |
| 77 | 4D | `IMAGE_OPTIONS_BACKTOGAMEBUTTON0_ID` |
| 78 | 4E | `IMAGE_OPTIONS_BACKTOGAMEBUTTON2_ID` |
| 79 | 4F | `IMAGE_OPTIONS_CHECKBOX0_ID` |
| 80 | 50 | `IMAGE_OPTIONS_CHECKBOX1_ID` |
| 81 | 51 | `IMAGE_OPTIONS_MENUBACK_ID` |
| 82 | 52 | `IMAGE_OPTIONS_SLIDERKNOB2_ID` |
| 83 | 53 | `IMAGE_OPTIONS_SLIDERSLOT_ID` |
| 84 | 54 | `IMAGE_SELECTORSCREEN_HELP1_ID` |
| 85 | 55 | `IMAGE_SELECTORSCREEN_HELP2_ID` |
| 86 | 56 | `IMAGE_SELECTORSCREEN_OPTIONS1_ID` |
| 87 | 57 | `IMAGE_SELECTORSCREEN_OPTIONS2_ID` |
| 88 | 58 | `IMAGE_SELECTORSCREEN_QUIT1_ID` |
| 89 | 59 | `IMAGE_SELECTORSCREEN_QUIT2_ID` |
| 90 | 5A | `IMAGE_SELECTORSCREEN_ALMANAC_ID` |
| 91 | 5B | `IMAGE_SELECTORSCREEN_ALMANACHIGHLIGHT_ID` |
| 92 | 5C | `IMAGE_SELECTORSCREEN_STORE_ID` |
| 93 | 5D | `IMAGE_SELECTORSCREEN_STOREHIGHLIGHT_ID` |
| 94 | 5E | `IMAGE_SELECTORSCREEN_LEVELNUMBERS_ID` |
| 95 | 5F | `IMAGE_SELECTORSCREEN_ZENGARDEN_ID` |
| 96 | 60 | `IMAGE_SELECTORSCREEN_ZENGARDENHIGHLIGHT_ID` |
| 97 | 61 | `IMAGE_STORE_SPEECHBUBBLE_ID` |
| 98 | 62 | `IMAGE_STORE_SPEECHBUBBLE2_ID` |
| 99 | 63 | `IMAGE_SHOVEL_ID` |
| 100 | 64 | `IMAGE_SHOVEL_HI_RES_ID` |
| 101 | 65 | `IMAGE_TOMBSTONES_ID` |
| 102 | 66 | `IMAGE_TOMBSTONE_MOUNDS_ID` |
| 103 | 67 | `IMAGE_NIGHT_GRAVE_GRAPHIC_ID` |
| 104 | 68 | `IMAGE_CRATER_ID` |
| 105 | 69 | `IMAGE_CRATER_FADING_ID` |
| 106 | 6A | `IMAGE_CRATER_ROOF_CENTER_ID` |
| 107 | 6B | `IMAGE_CRATER_ROOF_LEFT_ID` |
| 108 | 6C | `IMAGE_CRATER_WATER_DAY_ID` |
| 109 | 6D | `IMAGE_CRATER_WATER_NIGHT_ID` |
| 110 | 6E | `IMAGE_COBCANNON_TARGET_ID` |
| 111 | 6F | `IMAGE_COBCANNON_POPCORN_ID` |
| 112 | 70 | `IMAGE_FERTILIZER_ID` |
| 113 | 71 | `IMAGE_WATERINGCAN_ID` |
| 114 | 72 | `IMAGE_WATERINGCANGOLD_ID` |
| 115 | 73 | `IMAGE_PHONOGRAPH_ID` |
| 116 | 74 | `IMAGE_BEGHOULED_TWIST_OVERLAY_ID` |
| 117 | 75 | `IMAGE_ZEN_GOLDTOOLRETICLE_ID` |
| 118 | 76 | `IMAGE_ZEN_GARDENGLOVE_ID` |
| 119 | 77 | `IMAGE_ZEN_MONEYSIGN_ID` |
| 120 | 78 | `IMAGE_ZEN_NEXTGARDEN_ID` |
| 121 | 79 | `IMAGE_ZEN_WHEELBARROW_ID` |
| 122 | 7A | `IMAGE_ZENSHOPBUTTON_ID` |
| 123 | 7B | `IMAGE_ZENSHOPBUTTON_HIGHLIGHT_ID` |
| 124 | 7C | `IMAGE_PRESENT_ID` |
| 125 | 7D | `IMAGE_PRESENTOPEN_ID` |
| 126 | 7E | `IMAGE_SUNFLOWER_TROPHY_ID` |
| 127 | 7F | `IMAGE_SLOTMACHINE_OVERLAY_ID` |
| 128 | 80 | `IMAGE_SCARY_POT_ID` |
| 129 | 81 | `IMAGE_BUG_SPRAY_ID` |
| 130 | 82 | `IMAGE_PLANTSPEECHBUBBLE_ID` |
| 131 | 83 | `IMAGE_WATERDROP_ID` |
| 132 | 84 | `IMAGE_TREEFOOD_ID` |
| 133 | 85 | `IMAGE_PACKET_PLANTS_ID` |
| 134 | 86 | `IMAGE_ZEN_NEED_ICONS_ID` |
| 135 | 87 | `IMAGE_PROJECTILEPEA_ID` |
| 136 | 88 | `IMAGE_PROJECTILESNOWPEA_ID` |
| 137 | 89 | `IMAGE_PROJECTILECACTUS_ID` |
| 138 | 8A | `IMAGE_DIRTSMALL_ID` |
| 139 | 8B | `IMAGE_DIRTBIG_ID` |
| 140 | 8C | `IMAGE_ROCKSMALL_ID` |
| 141 | 8D | `IMAGE_WATERPARTICLE_ID` |
| 142 | 8E | `IMAGE_WHITEWATER_ID` |
| 143 | 8F | `IMAGE_WHITEWATER_SHADOW_ID` |
| 144 | 90 | `IMAGE_MELONPULT_PARTICLES_ID` |
| 145 | 91 | `IMAGE_WINTERMELON_PARTICLES_ID` |
| 146 | 92 | `IMAGE_PROJECTILE_STAR_ID` |
| 147 | 93 | `IMAGE_SEEDBANK_ID` |
| 148 | 94 | `IMAGE_CONVEYORBELT_BACKDROP_ID` |
| 149 | 95 | `IMAGE_CONVEYORBELT_ID` |
| 150 | 96 | `IMAGE_SHOVELBANK_ID` |
| 151 | 97 | `IMAGE_SUNBANK_ID` |
| 152 | 98 | `IMAGE_COINBANK_ID` |
| 153 | 99 | `IMAGE_POOL_ID` |
| 154 | 9A | `IMAGE_POOL_NIGHT_ID` |
| 155 | 9B | `IMAGE_POOL_BASE_ID` |
| 156 | 9C | `IMAGE_POOL_BASE_NIGHT_ID` |
| 157 | 9D | `IMAGE_POOL_SHADING_ID` |
| 158 | 9E | `IMAGE_POOL_SHADING_NIGHT_ID` |
| 159 | 9F | `IMAGE_POOL_CAUSTIC_EFFECT_ID` |
| 160 | A0 | `IMAGE_PLANTSHADOW_ID` |
| 161 | A1 | `IMAGE_PLANTSHADOW2_ID` |
| 162 | A2 | `IMAGE_PEA_SHADOWS_ID` |
| 163 | A3 | `IMAGE_WALLNUT_BOWLINGSTRIPE_ID` |
| 164 | A4 | `IMAGE_ICE_ID` |
| 165 | A5 | `IMAGE_ICE_CAP_ID` |
| 166 | A6 | `IMAGE_ICE_SPARKLES_ID` |
| 167 | A7 | `IMAGE_IMITATERSEED_ID` |
| 168 | A8 | `IMAGE_ALMANAC_IMITATER_ID` |
| 169 | A9 | `IMAGE_IMITATERSEEDDISABLED_ID` |
| 170 | AA | `IMAGE_ICETRAP_ID` |
| 171 | AB | `IMAGE_ICETRAP2_ID` |
| 172 | AC | `IMAGE_ICETRAP_PARTICLES_ID` |
| 173 | AD | `IMAGE_ZOMBIE_BOBSLED1_ID` |
| 174 | AE | `IMAGE_ZOMBIE_BOBSLED2_ID` |
| 175 | AF | `IMAGE_ZOMBIE_BOBSLED3_ID` |
| 176 | B0 | `IMAGE_ZOMBIE_BOBSLED4_ID` |
| 177 | B1 | `IMAGE_ZOMBIE_BOBSLED_INSIDE_ID` |
| 178 | B2 | `IMAGE_BUNGEECORD_ID` |
| 179 | B3 | `IMAGE_BUNGEETARGET_ID` |
| 180 | B4 | `IMAGE_SPOTLIGHT_ID` |
| 181 | B5 | `IMAGE_SPOTLIGHT2_ID` |
| 182 | B6 | `IMAGE_WHITEPIXEL_ID` |
| 183 | B7 | `IMAGE_ZOMBIEPOLEVAULTERHEAD_ID` |
| 184 | B8 | `IMAGE_ZOMBIEFOOTBALLHEAD_ID` |
| 185 | B9 | `IMAGE_POOLSPARKLY_ID` |
| 186 | BA | `IMAGE_WALLNUTPARTICLESSMALL_ID` |
| 187 | BB | `IMAGE_WALLNUTPARTICLESLARGE_ID` |
| 188 | BC | `IMAGE_PEA_SPLATS_ID` |
| 189 | BD | `IMAGE_STAR_PARTICLES_ID` |
| 190 | BE | `IMAGE_STAR_SPLATS_ID` |
| 191 | BF | `IMAGE_PEA_PARTICLES_ID` |
| 192 | C0 | `IMAGE_SNOWPEA_SPLATS_ID` |
| 193 | C1 | `IMAGE_SNOWPEA_PARTICLES_ID` |
| 194 | C2 | `IMAGE_SNOWPEA_PUFF_ID` |
| 195 | C3 | `IMAGE_SNOWFLAKES_ID` |
| 196 | C4 | `IMAGE_POTATOMINE_PARTICLES_ID` |
| 197 | C5 | `IMAGE_PUFFSHROOM_PUFF1_ID` |
| 198 | C6 | `IMAGE_ZAMBONISMOKE_ID` |
| 199 | C7 | `IMAGE_ZOMBIEDANCERHEAD_ID` |
| 200 | C8 | `IMAGE_ZOMBIEBALLOONHEAD_ID` |
| 201 | C9 | `IMAGE_ZOMBIEIMPHEAD_ID` |
| 202 | CA | `IMAGE_ZOMBIEDIGGERHEAD_ID` |
| 203 | CB | `IMAGE_ZOMBIEDIGGERARM_ID` |
| 204 | CC | `IMAGE_ZOMBIEDOLPHINRIDERHEAD_ID` |
| 205 | CD | `IMAGE_ZOMBIEPOGO_ID` |
| 206 | CE | `IMAGE_ZOMBIEBACKUPDANCERHEAD_ID` |
| 207 | CF | `IMAGE_ZOMBIEBOBSLEDHEAD_ID` |
| 208 | D0 | `IMAGE_ZOMBIELADDERHEAD_ID` |
| 209 | D1 | `IMAGE_ZOMBIEYETIHEAD_ID` |
| 210 | D2 | `IMAGE_SEEDPACKETFLASH_ID` |
| 211 | D3 | `IMAGE_ZOMBIEJACKBOXARM_ID` |
| 212 | D4 | `IMAGE_IMITATERCLOUDS_ID` |
| 213 | D5 | `IMAGE_IMITATERPUFFS_ID` |
| 214 | D6 | `IMAGE_ZOMBIE_BOSS_FIREBALL_PARTICLES_ID` |
| 215 | D7 | `IMAGE_ZOMBIE_BOSS_ICEBALL_PARTICLES_ID` |
| 216 | D8 | `IMAGE_ZOMBIE_BOSS_FIREBALL_GROUNDPARTICLES_ID` |
| 217 | D9 | `IMAGE_ZOMBIE_BOSS_ICEBALL_GROUNDPARTICLES_ID` |
| 218 | DA | `IMAGE_DOOMSHROOM_EXPLOSION_BASE_ID` |
| 219 | DB | `IMAGE_RAIN_ID` |
| 220 | DC | `IMAGE_VASE_CHUNKS_ID` |
| 221 | DD | `IMAGE_ZOMBOSS_PARTICLES_ID` |
| 222 | DE | `IMAGE_AWARDPICKUPGLOW_ID` |
| 223 | DF | `IMAGE_ZOMBIE_SEAWEED_ID` |
| 224 | E0 | `IMAGE_PINATA_ID` |
| 225 | E1 | `IMAGE_ZOMBIEFUTUREGLASSES_ID` |
| 226 | E2 | `IMAGE_DUST_PUFFS_ID` |
| 227 | E3 | `IMAGE_REANIM_WALLNUT_BODY_ID` |
| 228 | E4 | `IMAGE_REANIM_WALLNUT_CRACKED1_ID` |
| 229 | E5 | `IMAGE_REANIM_WALLNUT_CRACKED2_ID` |
| 230 | E6 | `IMAGE_REANIM_TALLNUT_CRACKED1_ID` |
| 231 | E7 | `IMAGE_REANIM_TALLNUT_CRACKED2_ID` |
| 232 | E8 | `IMAGE_REANIM_PUMPKIN_DAMAGE1_ID` |
| 233 | E9 | `IMAGE_REANIM_PUMPKIN_DAMAGE3_ID` |
| 234 | EA | `IMAGE_REANIM_ZOMBIE_CONE1_ID` |
| 235 | EB | `IMAGE_REANIM_ZOMBIE_CONE2_ID` |
| 236 | EC | `IMAGE_REANIM_ZOMBIE_CONE3_ID` |
| 237 | ED | `IMAGE_REANIM_ZOMBIE_BUCKET1_ID` |
| 238 | EE | `IMAGE_REANIM_ZOMBIE_BUCKET2_ID` |
| 239 | EF | `IMAGE_REANIM_ZOMBIE_BUCKET3_ID` |
| 240 | F0 | `IMAGE_REANIM_ZOMBIE_DIGGER_HARDHAT_ID` |
| 241 | F1 | `IMAGE_REANIM_ZOMBIE_DIGGER_HARDHAT2_ID` |
| 242 | F2 | `IMAGE_REANIM_ZOMBIE_DIGGER_HARDHAT3_ID` |
| 243 | F3 | `IMAGE_REANIM_ZOMBIE_SCREENDOOR1_ID` |
| 244 | F4 | `IMAGE_REANIM_ZOMBIE_SCREENDOOR2_ID` |
| 245 | F5 | `IMAGE_REANIM_ZOMBIE_SCREENDOOR3_ID` |
| 246 | F6 | `IMAGE_REANIM_ZOMBIE_FLAG1_ID` |
| 247 | F7 | `IMAGE_REANIM_ZOMBIE_FLAG3_ID` |
| 248 | F8 | `IMAGE_REANIM_ZOMBIE_OUTERARM_UPPER2_ID` |
| 249 | F9 | `IMAGE_REANIM_ZOMBIE_FOOTBALL_HELMET_ID` |
| 250 | FA | `IMAGE_REANIM_ZOMBIE_FOOTBALL_HELMET2_ID` |
| 251 | FB | `IMAGE_REANIM_ZOMBIE_FOOTBALL_HELMET3_ID` |
| 252 | FC | `IMAGE_REANIM_ZOMBIE_FOOTBALL_LEFTARM_HAND_ID` |
| 253 | FD | `IMAGE_REANIM_ZOMBIE_FOOTBALL_LEFTARM_UPPER2_ID` |
| 254 | FE | `IMAGE_REANIM_ZOMBIE_PAPER_LEFTARM_UPPER2_ID` |
| 255 | FF | `IMAGE_REANIM_ZOMBIE_PAPER_LEFTARM_LOWER_ID` |
| 256 | 100 | `IMAGE_REANIM_ZOMBIE_PAPER_PAPER2_ID` |
| 257 | 101 | `IMAGE_REANIM_ZOMBIE_PAPER_PAPER3_ID` |
| 258 | 102 | `IMAGE_REANIM_ZOMBIE_PAPER_MADHEAD_ID` |
| 259 | 103 | `IMAGE_REANIM_ZOMBIE_ZAMBONI_1_DAMAGE1_ID` |
| 260 | 104 | `IMAGE_REANIM_ZOMBIE_ZAMBONI_1_DAMAGE2_ID` |
| 261 | 105 | `IMAGE_REANIM_ZOMBIE_ZAMBONI_2_DAMAGE1_ID` |
| 262 | 106 | `IMAGE_REANIM_ZOMBIE_ZAMBONI_2_DAMAGE2_ID` |
| 263 | 107 | `IMAGE_REANIM_ZOMBIE_ZAMBONI_WHEEL_FLAT_ID` |
| 264 | 108 | `IMAGE_REANIM_COIN_SILVER_DOLLAR_ID` |
| 265 | 109 | `IMAGE_REANIM_COIN_GOLD_DOLLAR_ID` |
| 266 | 10A | `IMAGE_REANIM_DIAMOND_ID` |
| 267 | 10B | `IMAGE_REANIM_COINGLOW_ID` |
| 268 | 10C | `IMAGE_REANIM_ZOMBIE_JACKSON_OUTERARM_HAND_ID` |
| 269 | 10D | `IMAGE_REANIM_ZOMBIE_JACKSON_OUTERARM_UPPER2_ID` |
| 270 | 10E | `IMAGE_REANIM_ZOMBIE_DANCER_INNERARM_HAND_ID` |
| 271 | 10F | `IMAGE_REANIM_ZOMBIE_POLEVAULTER_OUTERARM_UPPER2_ID` |
| 272 | 110 | `IMAGE_REANIM_ZOMBIE_OUTERARM_HAND_ID` |
| 273 | 111 | `IMAGE_REANIM_ZOMBIE_BALLOON_OUTERARM_UPPER2_ID` |
| 274 | 112 | `IMAGE_REANIM_ZOMBIE_IMP_ARM1_BONE_ID` |
| 275 | 113 | `IMAGE_REANIM_ZOMBIE_IMP_ARM2_ID` |
| 276 | 114 | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_BODY1_2_ID` |
| 277 | 115 | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_BODY1_3_ID` |
| 278 | 116 | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_DUCKXING_ID` |
| 279 | 117 | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_ZOMBIE_ID` |
| 280 | 118 | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_FOOT2_ID` |
| 281 | 119 | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_HEAD2_ID` |
| 282 | 11A | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_OUTERARM_LOWER2_ID` |
| 283 | 11B | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_HEAD2_REDEYE_ID` |
| 284 | 11C | `IMAGE_REANIM_ZOMBIE_GARGANTUAR_HEAD_REDEYE_ID` |
| 285 | 11D | `IMAGE_REANIM_ZOMBIE_DIGGER_OUTERARM_UPPER2_ID` |
| 286 | 11E | `IMAGE_REANIM_ZOMBIE_DOLPHINRIDER_OUTERARM_UPPER2_ID` |
| 287 | 11F | `IMAGE_REANIM_ZOMBIE_POGO_OUTERARM_UPPER2_ID` |
| 288 | 120 | `IMAGE_REANIM_ZOMBIE_POGO_STICKDAMAGE1_ID` |
| 289 | 121 | `IMAGE_REANIM_ZOMBIE_POGO_STICKDAMAGE2_ID` |
| 290 | 122 | `IMAGE_REANIM_ZOMBIE_POGO_STICK2DAMAGE1_ID` |
| 291 | 123 | `IMAGE_REANIM_ZOMBIE_POGO_STICK2DAMAGE2_ID` |
| 292 | 124 | `IMAGE_REANIM_ZOMBIE_POGO_STICKHANDS2_ID` |
| 293 | 125 | `IMAGE_REANIM_ZOMBIE_BOBSLED_OUTERARM_UPPER2_ID` |
| 294 | 126 | `IMAGE_REANIM_ZOMBIE_BOBSLED_OUTERARM_HAND_ID` |
| 295 | 127 | `IMAGE_REANIM_ZOMBIE_JACKBOX_BOX_ID` |
| 296 | 128 | `IMAGE_REANIM_ZOMBIE_JACKBOX_OUTERARM_LOWER2_ID` |
| 297 | 129 | `IMAGE_REANIM_ZOMBIE_SNORKLE_OUTERARM_UPPER2_ID` |
| 298 | 12A | `IMAGE_REANIM_ZOMBIE_BUNGI_HEAD_SCARED_ID` |
| 299 | 12B | `IMAGE_REANIM_ZOMBIE_CATAPULT_BASKETBALL_ID` |
| 300 | 12C | `IMAGE_REANIM_ZOMBIE_CATAPULT_POLE_ID` |
| 301 | 12D | `IMAGE_REANIM_ZOMBIE_CATAPULT_POLE_DAMAGE_ID` |
| 302 | 12E | `IMAGE_REANIM_ZOMBIE_CATAPULT_POLE_WITHBALL_ID` |
| 303 | 12F | `IMAGE_REANIM_ZOMBIE_CATAPULT_POLE_DAMAGE_WITHBALL_ID` |
| 304 | 130 | `IMAGE_REANIM_ZOMBIE_CATAPULT_SIDING_DAMAGE_ID` |
| 305 | 131 | `IMAGE_REANIM_ZOMBIE_LADDER_1_ID` |
| 306 | 132 | `IMAGE_REANIM_ZOMBIE_LADDER_1_DAMAGE1_ID` |
| 307 | 133 | `IMAGE_REANIM_ZOMBIE_LADDER_1_DAMAGE2_ID` |
| 308 | 134 | `IMAGE_REANIM_ZOMBIE_LADDER_5_ID` |
| 309 | 135 | `IMAGE_REANIM_ZOMBIE_LADDER_OUTERARM_UPPER2_ID` |
| 310 | 136 | `IMAGE_REANIM_ZOMBIE_BOSS_ICEBALL_ID` |
| 311 | 137 | `IMAGE_REANIM_ZOMBIE_BOSS_HEAD_DAMAGE1_ID` |
| 312 | 138 | `IMAGE_REANIM_ZOMBIE_BOSS_HEAD_DAMAGE2_ID` |
| 313 | 139 | `IMAGE_REANIM_ZOMBIE_BOSS_JAW_DAMAGE1_ID` |
| 314 | 13A | `IMAGE_REANIM_ZOMBIE_BOSS_JAW_DAMAGE2_ID` |
| 315 | 13B | `IMAGE_REANIM_ZOMBIE_BOSS_OUTERARM_HAND_DAMAGE1_ID` |
| 316 | 13C | `IMAGE_REANIM_ZOMBIE_BOSS_OUTERARM_HAND_DAMAGE2_ID` |
| 317 | 13D | `IMAGE_REANIM_ZOMBIE_BOSS_OUTERARM_THUMB_DAMAGE1_ID` |
| 318 | 13E | `IMAGE_REANIM_ZOMBIE_BOSS_OUTERARM_THUMB_DAMAGE2_ID` |
| 319 | 13F | `IMAGE_REANIM_ZOMBIE_BOSS_FOOT_DAMAGE1_ID` |
| 320 | 140 | `IMAGE_REANIM_ZOMBIE_BOSS_FOOT_DAMAGE2_ID` |
| 321 | 141 | `IMAGE_REANIM_ZOMBIE_BOSS_EYEGLOW_BLUE_ID` |
| 322 | 142 | `IMAGE_REANIM_ZOMBIE_BOSS_MOUTHGLOW_BLUE_ID` |
| 323 | 143 | `IMAGE_REANIM_CABBAGEPULT_CABBAGE_ID` |
| 324 | 144 | `IMAGE_REANIM_CORNPULT_KERNAL_ID` |
| 325 | 145 | `IMAGE_REANIM_CORNPULT_BUTTER_ID` |
| 326 | 146 | `IMAGE_REANIM_CORNPULT_BUTTER_SPLAT_ID` |
| 327 | 147 | `IMAGE_REANIM_MELONPULT_MELON_ID` |
| 328 | 148 | `IMAGE_REANIM_WINTERMELON_PROJECTILE_ID` |
| 329 | 149 | `IMAGE_REANIM_ZOMBIE_DIGGER_PICKAXE_ID` |
| 330 | 14A | `IMAGE_REANIM_ZOMBIE_HEAD_GROSSOUT_ID` |
| 331 | 14B | `IMAGE_REANIM_ZOMBIE_HEAD_SUNGLASSES1_ID` |
| 332 | 14C | `IMAGE_REANIM_ZOMBIE_HEAD_SUNGLASSES2_ID` |
| 333 | 14D | `IMAGE_REANIM_ZOMBIE_HEAD_SUNGLASSES3_ID` |
| 334 | 14E | `IMAGE_REANIM_ZOMBIE_HEAD_SUNGLASSES4_ID` |
| 335 | 14F | `IMAGE_REANIM_GARLIC_BODY2_ID` |
| 336 | 150 | `IMAGE_REANIM_GARLIC_BODY3_ID` |
| 337 | 151 | `IMAGE_REANIM_COBCANNON_COB_ID` |
| 338 | 152 | `IMAGE_REANIM_ZOMBIE_YETI_OUTERARM_UPPER2_ID` |
| 339 | 153 | `IMAGE_REANIM_ZOMBIE_YETI_OUTERARM_HAND_ID` |
| 340 | 154 | `IMAGE_REANIM_ZOMBIE_SNORKLE_HEAD_ID` |
| 341 | 155 | `IMAGE_REANIM_SELECTORSCREEN_ADVENTURE_BUTTON_ID` |
| 342 | 156 | `IMAGE_REANIM_SELECTORSCREEN_ADVENTURE_HIGHLIGHT_ID` |
| 343 | 157 | `IMAGE_REANIM_SELECTORSCREEN_STARTADVENTURE_BUTTON_ID` |
| 344 | 158 | `IMAGE_REANIM_SELECTORSCREEN_STARTADVENTURE_HIGHLIGHT_ID` |
| 345 | 159 | `IMAGE_REANIM_SELECTORSCREEN_SURVIVAL_BUTTON_ID` |
| 346 | 15A | `IMAGE_REANIM_SELECTORSCREEN_SURVIVAL_HIGHLIGHT_ID` |
| 347 | 15B | `IMAGE_REANIM_SELECTORSCREEN_CHALLENGES_BUTTON_ID` |
| 348 | 15C | `IMAGE_REANIM_SELECTORSCREEN_CHALLENGES_HIGHLIGHT_ID` |
| 349 | 15D | `IMAGE_REANIM_SELECTORSCREEN_VASEBREAKER_BUTTON_ID` |
| 350 | 15E | `IMAGE_REANIM_SELECTORSCREEN_VASEBREAKER_HIGHLIGHT_ID` |
| 351 | 15F | `IMAGE_REANIM_SELECTORSCREEN_WOODSIGN2_PRESS_ID` |
| 352 | 160 | `IMAGE_REANIM_SELECTORSCREEN_BG_ID` |
| 353 | 161 | `IMAGE_REANIM_SELECTORSCREEN_ALMANAC_SHADOW_ID` |
| 354 | 162 | `IMAGE_REANIM_SELECTORSCREEN_KEY_SHADOW_ID` |
| 355 | 163 | `IMAGE_REANIM_TREE_BG_ID` |
| 356 | 164 | `IMAGE_REANIM_POT_TOP_DARK_ID` |
| 357 | 165 | `IMAGE_REANIM_ZENGARDEN_BUGSPRAY_BOTTLE_ID` |
| 358 | 166 | `IMAGE_REANIM_STINKY_TURN3_ID` |
| 359 | 167 | `IMAGE_REANIM_CRAZYDAVE_MOUTH1_ID` |
| 360 | 168 | `IMAGE_REANIM_CRAZYDAVE_MOUTH4_ID` |
| 361 | 169 | `IMAGE_REANIM_CRAZYDAVE_MOUTH5_ID` |
| 362 | 16A | `IMAGE_REANIM_CRAZYDAVE_MOUTH6_ID` |
| 363 | 16B | `IMAGE_REANIM_ZOMBIE_MUSTACHE2_ID` |
| 364 | 16C | `IMAGE_REANIM_ZOMBIE_MUSTACHE3_ID` |
| 365 | 16D | `SOUND_AWOOGA_ID` |
| 366 | 16E | `SOUND_BLEEP_ID` |
| 367 | 16F | `SOUND_BUZZER_ID` |
| 368 | 170 | `SOUND_CHOMP_ID` |
| 369 | 171 | `SOUND_CHOMP2_ID` |
| 370 | 172 | `SOUND_CHOMPSOFT_ID` |
| 371 | 173 | `SOUND_EVILLAUGH_ID` |
| 372 | 174 | `SOUND_FLOOP_ID` |
| 373 | 175 | `SOUND_FROZEN_ID` |
| 374 | 176 | `SOUND_GULP_ID` |
| 375 | 177 | `SOUND_GROAN_ID` |
| 376 | 178 | `SOUND_GROAN2_ID` |
| 377 | 179 | `SOUND_GROAN3_ID` |
| 378 | 17A | `SOUND_GROAN4_ID` |
| 379 | 17B | `SOUND_GROAN5_ID` |
| 380 | 17C | `SOUND_GROAN6_ID` |
| 381 | 17D | `SOUND_LOSEMUSIC_ID` |
| 382 | 17E | `SOUND_MINDCONTROLLED_ID` |
| 383 | 17F | `SOUND_PAUSE_ID` |
| 384 | 180 | `SOUND_PLANT_ID` |
| 385 | 181 | `SOUND_PLANT2_ID` |
| 386 | 182 | `SOUND_POINTS_ID` |
| 387 | 183 | `SOUND_SEEDLIFT_ID` |
| 388 | 184 | `SOUND_SIREN_ID` |
| 389 | 185 | `SOUND_SLURP_ID` |
| 390 | 186 | `SOUND_SPLAT_ID` |
| 391 | 187 | `SOUND_SPLAT2_ID` |
| 392 | 188 | `SOUND_SPLAT3_ID` |
| 393 | 189 | `SOUND_SUKHBIR_ID` |
| 394 | 18A | `SOUND_SUKHBIR2_ID` |
| 395 | 18B | `SOUND_SUKHBIR3_ID` |
| 396 | 18C | `SOUND_SUKHBIR4_ID` |
| 397 | 18D | `SOUND_SUKHBIR5_ID` |
| 398 | 18E | `SOUND_SUKHBIR6_ID` |
| 399 | 18F | `SOUND_TAP_ID` |
| 400 | 190 | `SOUND_TAP2_ID` |
| 401 | 191 | `SOUND_THROW_ID` |
| 402 | 192 | `SOUND_THROW2_ID` |
| 403 | 193 | `SOUND_BLOVER_ID` |
| 404 | 194 | `SOUND_WINMUSIC_ID` |
| 405 | 195 | `SOUND_LAWNMOWER_ID` |
| 406 | 196 | `SOUND_BOING_ID` |
| 407 | 197 | `SOUND_JACKINTHEBOX_ID` |
| 408 | 198 | `SOUND_DIAMOND_ID` |
| 409 | 199 | `SOUND_DOLPHIN_APPEARS_ID` |
| 410 | 19A | `SOUND_DOLPHIN_BEFORE_JUMPING_ID` |
| 411 | 19B | `SOUND_POTATO_MINE_ID` |
| 412 | 19C | `SOUND_ZAMBONI_ID` |
| 413 | 19D | `SOUND_BALLOON_POP_ID` |
| 414 | 19E | `SOUND_THUNDER_ID` |
| 415 | 19F | `SOUND_ZOMBIESPLASH_ID` |
| 416 | 1A0 | `SOUND_BOWLING_ID` |
| 417 | 1A1 | `SOUND_BOWLINGIMPACT_ID` |
| 418 | 1A2 | `SOUND_BOWLINGIMPACT2_ID` |
| 419 | 1A3 | `SOUND_GRAVEBUSTERCHOMP_ID` |
| 420 | 1A4 | `SOUND_GRAVEBUTTON_ID` |
| 421 | 1A5 | `SOUND_LIMBS_POP_ID` |
| 422 | 1A6 | `SOUND_PLANTERN_ID` |
| 423 | 1A7 | `SOUND_POGO_ZOMBIE_ID` |
| 424 | 1A8 | `SOUND_SNOW_PEA_SPARKLES_ID` |
| 425 | 1A9 | `SOUND_PLANT_WATER_ID` |
| 426 | 1AA | `SOUND_ZOMBIE_ENTERING_WATER_ID` |
| 427 | 1AB | `SOUND_ZOMBIE_FALLING_1_ID` |
| 428 | 1AC | `SOUND_ZOMBIE_FALLING_2_ID` |
| 429 | 1AD | `SOUND_PUFF_ID` |
| 430 | 1AE | `SOUND_FUME_ID` |
| 431 | 1AF | `SOUND_HUGE_WAVE_ID` |
| 432 | 1B0 | `SOUND_SLOT_MACHINE_ID` |
| 433 | 1B1 | `SOUND_COIN_ID` |
| 434 | 1B2 | `SOUND_ROLL_IN_ID` |
| 435 | 1B3 | `SOUND_DIGGER_ZOMBIE_ID` |
| 436 | 1B4 | `SOUND_HATCHBACK_CLOSE_ID` |
| 437 | 1B5 | `SOUND_HATCHBACK_OPEN_ID` |
| 438 | 1B6 | `SOUND_KERNELPULT_ID` |
| 439 | 1B7 | `SOUND_KERNELPULT2_ID` |
| 440 | 1B8 | `SOUND_ZOMBAQUARIUM_DIE_ID` |
| 441 | 1B9 | `SOUND_BUNGEE_SCREAM_ID` |
| 442 | 1BA | `SOUND_BUNGEE_SCREAM2_ID` |
| 443 | 1BB | `SOUND_BUNGEE_SCREAM3_ID` |
| 444 | 1BC | `SOUND_BUTTER_ID` |
| 445 | 1BD | `SOUND_JACK_SURPRISE_ID` |
| 446 | 1BE | `SOUND_JACK_SURPRISE2_ID` |
| 447 | 1BF | `SOUND_NEWSPAPER_RARRGH_ID` |
| 448 | 1C0 | `SOUND_NEWSPAPER_RARRGH2_ID` |
| 449 | 1C1 | `SOUND_NEWSPAPER_RIP_ID` |
| 450 | 1C2 | `SOUND_SQUASH_HMM_ID` |
| 451 | 1C3 | `SOUND_SQUASH_HMM2_ID` |
| 452 | 1C4 | `SOUND_VASE_BREAKING_ID` |
| 453 | 1C5 | `SOUND_POOL_CLEANER_ID` |
| 454 | 1C6 | `SOUND_MAGNETSHROOM_ID` |
| 455 | 1C7 | `SOUND_LADDER_ZOMBIE_ID` |
| 456 | 1C8 | `SOUND_GARGANTUAR_THUMP_ID` |
| 457 | 1C9 | `SOUND_BASKETBALL_ID` |
| 458 | 1CA | `SOUND_FIREPEA_ID` |
| 459 | 1CB | `SOUND_IGNITE_ID` |
| 460 | 1CC | `SOUND_IGNITE2_ID` |
| 461 | 1CD | `SOUND_READYSETPLANT_ID` |
| 462 | 1CE | `SOUND_DOOMSHROOM_ID` |
| 463 | 1CF | `SOUND_EXPLOSION_ID` |
| 464 | 1D0 | `SOUND_FINALWAVE_ID` |
| 465 | 1D1 | `SOUND_REVERSE_EXPLOSION_ID` |
| 466 | 1D2 | `SOUND_RVTHROW_ID` |
| 467 | 1D3 | `SOUND_SHIELDHIT_ID` |
| 468 | 1D4 | `SOUND_SHIELDHIT2_ID` |
| 469 | 1D5 | `SOUND_BOSSEXPLOSION_ID` |
| 470 | 1D6 | `SOUND_CHERRYBOMB_ID` |
| 471 | 1D7 | `SOUND_BONK_ID` |
| 472 | 1D8 | `SOUND_SWING_ID` |
| 473 | 1D9 | `SOUND_RAIN_ID` |
| 474 | 1DA | `SOUND_LIGHTFILL_ID` |
| 475 | 1DB | `SOUND_PLASTICHIT_ID` |
| 476 | 1DC | `SOUND_PLASTICHIT2_ID` |
| 477 | 1DD | `SOUND_JALAPENO_ID` |
| 478 | 1DE | `SOUND_BALLOONINFLATE_ID` |
| 479 | 1DF | `SOUND_BIGCHOMP_ID` |
| 480 | 1E0 | `SOUND_MELONIMPACT_ID` |
| 481 | 1E1 | `SOUND_MELONIMPACT2_ID` |
| 482 | 1E2 | `SOUND_PLANTGROW_ID` |
| 483 | 1E3 | `SOUND_SHOOP_ID` |
| 484 | 1E4 | `SOUND_TAPGLASS_ID` |
| 485 | 1E5 | `SOUND_JUICY_ID` |
| 486 | 1E6 | `SOUND_COFFEE_ID` |
| 487 | 1E7 | `SOUND_WAKEUP_ID` |
| 488 | 1E8 | `SOUND_LOWGROAN_ID` |
| 489 | 1E9 | `SOUND_LOWGROAN2_ID` |
| 490 | 1EA | `SOUND_PRIZE_ID` |
| 491 | 1EB | `SOUND_YUCK_ID` |
| 492 | 1EC | `SOUND_YUCK2_ID` |
| 493 | 1ED | `SOUND_GRASSSTEP_ID` |
| 494 | 1EE | `SOUND_SHOVEL_ID` |
| 495 | 1EF | `SOUND_COBLAUNCH_ID` |
| 496 | 1F0 | `SOUND_WATERING_ID` |
| 497 | 1F1 | `SOUND_POLEVAULT_ID` |
| 498 | 1F2 | `SOUND_GRAVESTONE_RUMBLE_ID` |
| 499 | 1F3 | `SOUND_DIRT_RISE_ID` |
| 500 | 1F4 | `SOUND_FERTILIZER_ID` |
| 501 | 1F5 | `SOUND_PORTAL_ID` |
| 502 | 1F6 | `SOUND_BUGSPRAY_ID` |
| 503 | 1F7 | `SOUND_SCREAM_ID` |
| 504 | 1F8 | `SOUND_PAPER_ID` |
| 505 | 1F9 | `SOUND_MONEYFALLS_ID` |
| 506 | 1FA | `SOUND_IMP_ID` |
| 507 | 1FB | `SOUND_IMP2_ID` |
| 508 | 1FC | `SOUND_HYDRAULIC_SHORT_ID` |
| 509 | 1FD | `SOUND_HYDRAULIC_ID` |
| 510 | 1FE | `SOUND_GARGANTUDEATH_ID` |
| 511 | 1FF | `SOUND_CERAMIC_ID` |
| 512 | 200 | `SOUND_BOSSBOULDERATTACK_ID` |
| 513 | 201 | `SOUND_CHIME_ID` |
| 514 | 202 | `SOUND_CRAZYDAVESHORT1_ID` |
| 515 | 203 | `SOUND_CRAZYDAVESHORT2_ID` |
| 516 | 204 | `SOUND_CRAZYDAVESHORT3_ID` |
| 517 | 205 | `SOUND_CRAZYDAVELONG1_ID` |
| 518 | 206 | `SOUND_CRAZYDAVELONG2_ID` |
| 519 | 207 | `SOUND_CRAZYDAVELONG3_ID` |
| 520 | 208 | `SOUND_CRAZYDAVEEXTRALONG1_ID` |
| 521 | 209 | `SOUND_CRAZYDAVEEXTRALONG2_ID` |
| 522 | 20A | `SOUND_CRAZYDAVEEXTRALONG3_ID` |
| 523 | 20B | `SOUND_CRAZYDAVECRAZY_ID` |
| 524 | 20C | `SOUND_PHONOGRAPH_ID` |
| 525 | 20D | `SOUND_DANCER_ID` |
| 526 | 20E | `SOUND_FINALFANFARE_ID` |
| 527 | 20F | `SOUND_CRAZYDAVESCREAM_ID` |
| 528 | 210 | `SOUND_CRAZYDAVESCREAM2_ID` |
| 529 | 211 | `IMAGE_BACKGROUND1_ID` |
| 530 | 212 | `IMAGE_BACKGROUND1_GAMEOVER_INTERIOR_OVERLAY_ID` |
| 531 | 213 | `IMAGE_BACKGROUND1_GAMEOVER_MASK_ID` |
| 532 | 214 | `IMAGE_BACKGROUND1UNSODDED_ID` |
| 533 | 215 | `IMAGE_SOD1ROW_ID` |
| 534 | 216 | `IMAGE_SOD3ROW_ID` |
| 535 | 217 | `IMAGE_BACKGROUND2_ID` |
| 536 | 218 | `IMAGE_BACKGROUND2_GAMEOVER_INTERIOR_OVERLAY_ID` |
| 537 | 219 | `IMAGE_BACKGROUND2_GAMEOVER_MASK_ID` |
| 538 | 21A | `IMAGE_BACKGROUND3_ID` |
| 539 | 21B | `IMAGE_BACKGROUND3_GAMEOVER_INTERIOR_OVERLAY_ID` |
| 540 | 21C | `IMAGE_BACKGROUND3_GAMEOVER_MASK_ID` |
| 541 | 21D | `IMAGE_BACKGROUND4_ID` |
| 542 | 21E | `IMAGE_BACKGROUND4_GAMEOVER_INTERIOR_OVERLAY_ID` |
| 543 | 21F | `IMAGE_BACKGROUND4_GAMEOVER_MASK_ID` |
| 544 | 220 | `IMAGE_FOG_ID` |
| 545 | 221 | `IMAGE_FOG_SOFTWARE_ID` |
| 546 | 222 | `IMAGE_BACKGROUND5_ID` |
| 547 | 223 | `IMAGE_BACKGROUND5_GAMEOVER_MASK_ID` |
| 548 | 224 | `IMAGE_BACKGROUND6BOSS_ID` |
| 549 | 225 | `IMAGE_BACKGROUND6_GAMEOVER_MASK_ID` |
| 550 | 226 | `IMAGE_BACKGROUND_MUSHROOMGARDEN_ID` |
| 551 | 227 | `IMAGE_BACKGROUND_GREENHOUSE_ID` |
| 552 | 228 | `IMAGE_BACKGROUND_GREENHOUSE_OVERLAY_ID` |
| 553 | 229 | `IMAGE_AQUARIUM1_ID` |
| 554 | 22A | `IMAGE_WAVECENTER_ID` |
| 555 | 22B | `IMAGE_WAVESIDE_ID` |
| 556 | 22C | `IMAGE_AWARDSCREEN_BACK_ID` |
| 557 | 22D | `IMAGE_CHALLENGE_BACKGROUND_ID` |
| 558 | 22E | `IMAGE_CHALLENGE_WINDOW_ID` |
| 559 | 22F | `IMAGE_CHALLENGE_WINDOW_HIGHLIGHT_ID` |
| 560 | 230 | `IMAGE_CHALLENGE_BLANK_ID` |
| 561 | 231 | `IMAGE_CHALLENGE_THUMBNAILS_ID` |
| 562 | 232 | `IMAGE_SURVIVAL_THUMBNAILS_ID` |
| 563 | 233 | `IMAGE_LOCK_ID` |
| 564 | 234 | `IMAGE_LOCK_OPEN_ID` |
| 565 | 235 | `IMAGE_ALMANAC_INDEXBACK_ID` |
| 566 | 236 | `IMAGE_ALMANAC_PLANTBACK_ID` |
| 567 | 237 | `IMAGE_ALMANAC_ZOMBIEBACK_ID` |
| 568 | 238 | `IMAGE_ALMANAC_PLANTCARD_ID` |
| 569 | 239 | `IMAGE_ALMANAC_ZOMBIECARD_ID` |
| 570 | 23A | `IMAGE_ALMANAC_ZOMBIEWINDOW_ID` |
| 571 | 23B | `IMAGE_ALMANAC_ZOMBIEWINDOW2_ID` |
| 572 | 23C | `IMAGE_ALMANAC_ZOMBIEBLANK_ID` |
| 573 | 23D | `IMAGE_ALMANAC_GROUNDDAY_ID` |
| 574 | 23E | `IMAGE_ALMANAC_GROUNDNIGHT_ID` |
| 575 | 23F | `IMAGE_ALMANAC_GROUNDPOOL_ID` |
| 576 | 240 | `IMAGE_ALMANAC_GROUNDNIGHTPOOL_ID` |
| 577 | 241 | `IMAGE_ALMANAC_GROUNDROOF_ID` |
| 578 | 242 | `IMAGE_ALMANAC_GROUNDICE_ID` |
| 579 | 243 | `IMAGE_ALMANAC_CLOSEBUTTON_ID` |
| 580 | 244 | `IMAGE_ALMANAC_CLOSEBUTTONHIGHLIGHT_ID` |
| 581 | 245 | `IMAGE_ALMANAC_INDEXBUTTON_ID` |
| 582 | 246 | `IMAGE_ALMANAC_INDEXBUTTONHIGHLIGHT_ID` |
| 583 | 247 | `IMAGE_STORE_BACKGROUND_ID` |
| 584 | 248 | `IMAGE_STORE_BACKGROUNDNIGHT_ID` |
| 585 | 249 | `IMAGE_STORE_CAR_ID` |
| 586 | 24A | `IMAGE_STORE_CAR_NIGHT_ID` |
| 587 | 24B | `IMAGE_STORE_CARCLOSED_ID` |
| 588 | 24C | `IMAGE_STORE_CARCLOSED_NIGHT_ID` |
| 589 | 24D | `IMAGE_STORE_HATCHBACKOPEN_ID` |
| 590 | 24E | `IMAGE_STORE_SIGN_ID` |
| 591 | 24F | `IMAGE_STORE_MAINMENUBUTTON_ID` |
| 592 | 250 | `IMAGE_STORE_MAINMENUBUTTONDOWN_ID` |
| 593 | 251 | `IMAGE_STORE_MAINMENUBUTTONHIGHLIGHT_ID` |
| 594 | 252 | `IMAGE_STORE_NEXTBUTTON_ID` |
| 595 | 253 | `IMAGE_STORE_NEXTBUTTONHIGHLIGHT_ID` |
| 596 | 254 | `IMAGE_STORE_NEXTBUTTONDISABLED_ID` |
| 597 | 255 | `IMAGE_STORE_PREVBUTTON_ID` |
| 598 | 256 | `IMAGE_STORE_PREVBUTTONHIGHLIGHT_ID` |
| 599 | 257 | `IMAGE_STORE_PREVBUTTONDISABLED_ID` |
| 600 | 258 | `IMAGE_STORE_PRICETAG_ID` |
| 601 | 259 | `IMAGE_STORE_PACKETUPGRADE_ID` |
| 602 | 25A | `IMAGE_STORE_MUSHROOMGARDENICON_ID` |
| 603 | 25B | `IMAGE_STORE_AQUARIUMGARDENICON_ID` |
| 604 | 25C | `IMAGE_STORE_TREEOFWISDOMICON_ID` |
| 605 | 25D | `IMAGE_STORE_FIRSTAIDWALLNUTICON_ID` |
| 606 | 25E | `IMAGE_STORE_PVZICON_ID` |
| 607 | 25F | `IMAGE_ZOMBIE_NOTE_ID` |
| 608 | 260 | `IMAGE_ZOMBIE_NOTE1_ID` |
| 609 | 261 | `IMAGE_ZOMBIE_NOTE2_ID` |
| 610 | 262 | `IMAGE_ZOMBIE_NOTE3_ID` |
| 611 | 263 | `IMAGE_ZOMBIE_NOTE4_ID` |
| 612 | 264 | `IMAGE_ZOMBIE_FINAL_NOTE_ID` |
| 613 | 265 | `IMAGE_ZOMBIE_NOTE_HELP_ID` |
| 614 | 266 | `FONT_BRIANNETOD32_ID` |
| 615 | 267 | `FONT_BRIANNETOD32BLACK_ID` |
| 616 | 268 | `IMAGE_REANIM_SUNFLOWER_HEAD_SING1_ID` |
| 617 | 269 | `IMAGE_REANIM_SUNFLOWER_HEAD_SING2_ID` |
| 618 | 26A | `IMAGE_REANIM_SUNFLOWER_HEAD_SING3_ID` |
| 619 | 26B | `IMAGE_REANIM_SUNFLOWER_HEAD_SING4_ID` |
| 620 | 26C | `IMAGE_REANIM_SUNFLOWER_HEAD_SING5_ID` |
| 621 | 26D | `IMAGE_REANIM_SUNFLOWER_HEAD_WINK_ID` |
| 622 | 26E | `IMAGE_REANIM_CREDITS_DISCOLIGHTS_ID` |
| 623 | 26F | `IMAGE_REANIM_CREDITS_FOGMACHINE_ID` |
| 624 | 270 | `IMAGE_CREDITS_ZOMBIENOTE_ID` |
| 625 | 271 | `IMAGE_CREDITS_PLAYBUTTON_ID` |
| 626 | 272 | `RESOURCE_ID_MAX` |

### 框架和其他库的枚举

| 枚举 | 值的个数 | 说明 |
|---|---|---|
| [`AdType`](#adtype) | 2 | 广告的种类 |
| [`Sexy::AnimType`](#sexy-animtype) | 4 | 贴图动画的播放方式 |
| [`Sexy::D3DImageFlags`](#sexy-d3dimageflags) | 4 | Direct3D 贴图标志（位） |
| [`Sexy::EncodingParser::EncodingType`](#sexy-encodingparser-encodingtype) | 5 | 文本编码 |
| [`Sexy::EncodingParser::GetCharReturnType`](#sexy-encodingparser-getcharreturntype) | 4 | 读取字符的结果 |
| [`Sexy::KeyCode`](#sexy-keycode) | 91 | 键盘按键 |
| [`Sexy::LayoutFlags`](#sexy-layoutflags) | 25 | 控件排版标志（位） |
| [`Sexy::PixelFormat`](#sexy-pixelformat) | 5 | 像素格式 |
| [`Sexy::ResourceManager::ResType`](#sexy-resourcemanager-restype) | 3 | 资源的种类 |
| [`Sexy::WinInetHTTPTransfer::EResult`](#sexy-wininethttptransfer-eresult) | 12 | HTTP 传输的结果 |

<a id="adtype"></a>
#### AdType

广告的种类。源码 `SexyAppFramework/InternetManager.h:18`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 1 | 1 | `ADTYPE_POPUP` | 弹出广告：退出游戏时用 IE 窗口打开的本机广告页 |
| 2 | 2 | `ADTYPE_MORE` | “更多游戏”广告：只在广告清单里读写和挑选（最多 4 个），没有显示它的代码 |

<a id="sexy-animtype"></a>
#### Sexy::AnimType

贴图动画的播放方式。源码 `SexyAppFramework/Image.h:21`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `AnimType_None` | 没有动画，只显示静态图 |
| 1 | 1 | `AnimType_Once` | 播放一遍后停在最后一帧 |
| 2 | 2 | `AnimType_PingPong` | 来回循环：0→1→2→3→2→1→0… |
| 3 | 3 | `AnimType_Loop` | 从头到尾反复循环：0→1→2→3→0… |

<a id="sexy-d3dimageflags"></a>
#### Sexy::D3DImageFlags

Direct3D 贴图标志（位）。源码 `SexyAppFramework/D3DInterface.h:22`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 1 | 1 | `D3DImageFlag_MinimizeNumSubdivisions` | 贴图尽量少切块，宽高向上取 2 的幂；粒子图片和资源表的 minsubdivide 会设置 |
| 2 | 2 | `D3DImageFlag_Use64By64Subdivisions` | 贴图切成 64×64 的小块；没有地方设置它 |
| 4 | 4 | `D3DImageFlag_UseA4R4G4B4` | 改用 16 位 A4R4G4B4 贴图；资源表写 a4r4g4b4 时设置 |
| 8 | 8 | `D3DImageFlag_UseA8R8G8B8` | 不透明图片也用 32 位贴图（否则默认 R5G6B5）；资源表写 a8r8g8b8 时设置 |

<a id="sexy-encodingparser-encodingtype"></a>
#### Sexy::EncodingParser::EncodingType

文本编码。源码 `SexyAppFramework/EncodingParser.h:38`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `ASCII` | 每字节一个字符；文件没有 BOM 时自动选用 |
| 1 | 1 | `UTF_8` | UTF-8 编码；文件头是 EF BB BF 时自动选用 |
| 2 | 2 | `UTF_16` | UTF-16 编码，按文件头 BOM 决定字节序；有 BOM 时自动选用 |
| 3 | 3 | `UTF_16_LE` | 固定小端的 UTF-16；没有地方选用它 |
| 4 | 4 | `UTF_16_BE` | 固定大端的 UTF-16；没有地方选用它 |

<a id="sexy-encodingparser-getcharreturntype"></a>
#### Sexy::EncodingParser::GetCharReturnType

读取字符的结果。源码 `SexyAppFramework/EncodingParser.h:47`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `SUCCESSFUL` | 成功读到一个字符 |
| 1 | 1 | `INVALID_CHARACTER` | 字符编码无效，解析器报错 |
| 2 | 2 | `END_OF_FILE` | 文件已读完 |
| 3 | 3 | `FAILURE` | 传入的字符指针为空，解析器报内部错误 |

<a id="sexy-keycode"></a>
#### Sexy::KeyCode

键盘按键。源码 `SexyAppFramework/KeyCodes.h:11`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `KEYCODE_UNKNOWN` |  |
| 1 | 1 | `KEYCODE_LBUTTON` |  |
| 2 | 2 | `KEYCODE_RBUTTON` |  |
| 3 | 3 | `KEYCODE_CANCEL` |  |
| 4 | 4 | `KEYCODE_MBUTTON` |  |
| 8 | 8 | `KEYCODE_BACK` | 退格 |
| 9 | 9 | `KEYCODE_TAB` |  |
| 12 | C | `KEYCODE_CLEAR` |  |
| 13 | D | `KEYCODE_RETURN` | 回车 |
| 16 | 10 | `KEYCODE_SHIFT` | Shift |
| 17 | 11 | `KEYCODE_CONTROL` | Ctrl |
| 18 | 12 | `KEYCODE_MENU` |  |
| 19 | 13 | `KEYCODE_PAUSE` |  |
| 20 | 14 | `KEYCODE_CAPITAL` |  |
| 21 | 15 | `KEYCODE_KANA` |  |
| 21 | 15 | `KEYCODE_HANGEUL` |  |
| 21 | 15 | `KEYCODE_HANGUL` |  |
| 23 | 17 | `KEYCODE_JUNJA` |  |
| 24 | 18 | `KEYCODE_FINAL` |  |
| 25 | 19 | `KEYCODE_HANJA` |  |
| 25 | 19 | `KEYCODE_KANJI` |  |
| 27 | 1B | `KEYCODE_ESCAPE` | Esc |
| 28 | 1C | `KEYCODE_CONVERT` |  |
| 29 | 1D | `KEYCODE_NONCONVERT` |  |
| 30 | 1E | `KEYCODE_ACCEPT` |  |
| 31 | 1F | `KEYCODE_MODECHANGE` |  |
| 32 | 20 | `KEYCODE_SPACE` | 空格 |
| 33 | 21 | `KEYCODE_PRIOR` | Page Up |
| 34 | 22 | `KEYCODE_NEXT` | Page Down |
| 35 | 23 | `KEYCODE_END` |  |
| 36 | 24 | `KEYCODE_HOME` |  |
| 37 | 25 | `KEYCODE_LEFT` |  |
| 38 | 26 | `KEYCODE_UP` |  |
| 39 | 27 | `KEYCODE_RIGHT` |  |
| 40 | 28 | `KEYCODE_DOWN` |  |
| 41 | 29 | `KEYCODE_SELECT` |  |
| 42 | 2A | `KEYCODE_PRINT` |  |
| 43 | 2B | `KEYCODE_EXECUTE` |  |
| 44 | 2C | `KEYCODE_SNAPSHOT` |  |
| 45 | 2D | `KEYCODE_INSERT` |  |
| 46 | 2E | `KEYCODE_DELETE` |  |
| 47 | 2F | `KEYCODE_HELP` |  |
| 48 | 30 | `KEYCODE_ASCIIBEGIN` |  |
| 90 | 5A | `KEYCODE_ASCIIEND` |  |
| 91 | 5B | `KEYCODE_LWIN` |  |
| 92 | 5C | `KEYCODE_RWIN` |  |
| 93 | 5D | `KEYCODE_APPS` |  |
| 96 | 60 | `KEYCODE_NUMPAD0` |  |
| 97 | 61 | `KEYCODE_NUMPAD1` |  |
| 98 | 62 | `KEYCODE_NUMPAD2` |  |
| 99 | 63 | `KEYCODE_NUMPAD3` |  |
| 100 | 64 | `KEYCODE_NUMPAD4` |  |
| 101 | 65 | `KEYCODE_NUMPAD5` |  |
| 102 | 66 | `KEYCODE_NUMPAD6` |  |
| 103 | 67 | `KEYCODE_NUMPAD7` |  |
| 104 | 68 | `KEYCODE_NUMPAD8` |  |
| 105 | 69 | `KEYCODE_NUMPAD9` |  |
| 106 | 6A | `KEYCODE_MULTIPLY` |  |
| 107 | 6B | `KEYCODE_ADD` |  |
| 108 | 6C | `KEYCODE_SEPARATOR` |  |
| 109 | 6D | `KEYCODE_SUBTRACT` |  |
| 110 | 6E | `KEYCODE_DECIMAL` |  |
| 111 | 6F | `KEYCODE_DIVIDE` |  |
| 112 | 70 | `KEYCODE_F1` |  |
| 113 | 71 | `KEYCODE_F2` |  |
| 114 | 72 | `KEYCODE_F3` |  |
| 115 | 73 | `KEYCODE_F4` |  |
| 116 | 74 | `KEYCODE_F5` |  |
| 117 | 75 | `KEYCODE_F6` |  |
| 118 | 76 | `KEYCODE_F7` |  |
| 119 | 77 | `KEYCODE_F8` |  |
| 120 | 78 | `KEYCODE_F9` |  |
| 121 | 79 | `KEYCODE_F10` |  |
| 122 | 7A | `KEYCODE_F11` |  |
| 123 | 7B | `KEYCODE_F12` |  |
| 124 | 7C | `KEYCODE_F13` |  |
| 125 | 7D | `KEYCODE_F14` |  |
| 126 | 7E | `KEYCODE_F15` |  |
| 127 | 7F | `KEYCODE_F16` |  |
| 128 | 80 | `KEYCODE_F17` |  |
| 129 | 81 | `KEYCODE_F18` |  |
| 130 | 82 | `KEYCODE_F19` |  |
| 131 | 83 | `KEYCODE_F20` |  |
| 132 | 84 | `KEYCODE_F21` |  |
| 133 | 85 | `KEYCODE_F22` |  |
| 134 | 86 | `KEYCODE_F23` |  |
| 135 | 87 | `KEYCODE_F24` |  |
| 144 | 90 | `KEYCODE_NUMLOCK` |  |
| 145 | 91 | `KEYCODE_SCROLL` |  |
| 179 | B3 | `KEYCODE_ASCIIBEGIN2` |  |
| 224 | E0 | `KEYCODE_ASCIIEND2` |  |

<a id="sexy-layoutflags"></a>
#### Sexy::LayoutFlags

控件排版标志（位）。源码 `SexyAppFramework/Widget.h:110`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 1 | 1 | `LAY_SameWidth` | 宽度与参照控件相同 |
| 2 | 2 | `LAY_SameHeight` | 高度与参照控件相同 |
| 16 | 10 | `LAY_SetLeft` | X 坐标直接设为给定值 |
| 32 | 20 | `LAY_SetTop` | Y 坐标直接设为给定值 |
| 64 | 40 | `LAY_SetWidth` | 宽度直接设为给定值 |
| 128 | 80 | `LAY_SetHeight` | 高度直接设为给定值 |
| 256 | 100 | `LAY_Above` | 放在参照控件上方 |
| 512 | 200 | `LAY_Below` | 放在参照控件下方 |
| 1024 | 400 | `LAY_Right` | 放在参照控件右边 |
| 2048 | 800 | `LAY_Left` | 放在参照控件左边 |
| 4096 | 1000 | `LAY_SameLeft` | 与参照控件左边缘对齐 |
| 8192 | 2000 | `LAY_SameRight` | 与参照控件右边缘对齐 |
| 16384 | 4000 | `LAY_SameTop` | 与参照控件上边缘对齐 |
| 32768 | 8000 | `LAY_SameBottom` | 与参照控件下边缘对齐 |
| 65536 | 10000 | `LAY_GrowToRight` | 宽度伸到参照控件的右边缘 |
| 131072 | 20000 | `LAY_GrowToLeft` | 宽度伸到参照控件的左边缘 |
| 262144 | 40000 | `LAY_GrowToTop` | 高度伸到参照控件的上边缘 |
| 524288 | 80000 | `LAY_GrowToBottom` | 高度伸到参照控件的下边缘 |
| 1048576 | 100000 | `LAY_HCenter` | 在参照控件内水平居中 |
| 2097152 | 200000 | `LAY_VCenter` | 在参照控件内垂直居中 |
| 4194304 | 400000 | `LAY_Max` | 标志的上限，逐位处理到它为止，不是排版方式 |
| 3 | 3 | `LAY_SameSize` | 宽高都与参照控件相同（SameWidth 加 SameHeight） |
| 20480 | 5000 | `LAY_SameCorner` | 左上角对齐（SameLeft 加 SameTop） |
| 48 | 30 | `LAY_SetPos` | 直接设坐标（SetLeft 加 SetTop） |
| 192 | C0 | `LAY_SetSize` | 直接设宽高（SetWidth 加 SetHeight） |

<a id="sexy-pixelformat"></a>
#### Sexy::PixelFormat

像素格式。源码 `SexyAppFramework/D3DInterface.h:40`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `PixelFormat_Unknown` | 还没建立贴图，或不认识的格式 |
| 1 | 1 | `PixelFormat_A8R8G8B8` | 32 位色，含 8 位透明度；默认格式 |
| 2 | 2 | `PixelFormat_A4R4G4B4` | 16 位色，每个分量 4 位，含透明度；图片指定它或显卡不支持 32 位时用 |
| 4 | 4 | `PixelFormat_R5G6B5` | 16 位色，没有透明度；不透明图片默认用它 |
| 8 | 8 | `PixelFormat_Palette8` | 8 位索引色，配 256 色调色板 |

<a id="sexy-resourcemanager-restype"></a>
#### Sexy::ResourceManager::ResType

资源的种类。源码 `SexyAppFramework/ResourceManager.h:35`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `ResType_Image` | 图片资源 |
| 1 | 1 | `ResType_Sound` | 音效资源 |
| 2 | 2 | `ResType_Font` | 字体资源 |

<a id="sexy-wininethttptransfer-eresult"></a>
#### Sexy::WinInetHTTPTransfer::EResult

HTTP 传输的结果。源码 `SexyAppFramework/WinInetHTTPTransfer.h:27`。

| 值 | 十六进制 | 名字 | 说明 |
|---|---|---|---|
| 0 | 0 | `RESULT_DONE` | 传输完成 |
| 1 | 1 | `RESULT_NOT_STARTED` | 还没开始 |
| 2 | 2 | `RESULT_NOT_COMPLETED` | 传输进行中 |
| 3 | 3 | `RESULT_NOT_FOUND` | 服务器返回 404 |
| 4 | 4 | `RESULT_HTTP_ERROR` | 请求发送失败，或状态码不是 200 |
| 5 | 5 | `RESULT_HTTP_REDIRECT` | 没有使用（本意是 HTTP 重定向） |
| 6 | 6 | `RESULT_ABORTED` | 传输被中止；连接打不开时也是 |
| 7 | 7 | `RESULT_SOCKET_ERROR` | 没有使用（本意是套接字错误） |
| 8 | 8 | `RESULT_INVALID_ADDR` | 网址格式无效 |
| 9 | 9 | `RESULT_CONNECT_FAIL` | 没有使用（本意是连接失败） |
| 10 | A | `RESULT_DISCONNECTED` | 读取数据时断线 |
| 11 | B | `RESULT_INTERNAL_ERROR` | 建立线程或写文件失败 |

## 全局数据

按地址排列，分成八类。原版没有附名字，位置怎么确定的见[数据说明](../../docs/address-tables/data/README.zh-CN.md#内存表的说明)。

### 变量

可读写的全局变量、文件内的静态变量、函数内的静态变量。

| 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 69B0B0 | `bitrev` | `unsigned char[16]` | 16 | ogg（Tremor）：4 位二进制倒序表，16 项，反 MDCT 重排数据用 |
| 69B0C0 | `_floor0_exportbundle` | `vorbis_func_floor` | 24 | ogg（Tremor）：第 0 类 floor（频谱包络）的 6 个处理函数指针 |
| 69B0D8 | `ADJUST_SQRT2` | `long[2]` | 8 | ogg（Tremor）：平方根倒数的修正系数：指数为偶数 8192，为奇数 5792（除以 √2） |
| 69B0E0 | `_floor1_exportbundle` | `vorbis_func_floor` | 24 | ogg（Tremor）：第 1 类 floor（频谱包络）的 6 个处理函数指针 |
| 69B0F8 | `_mapping0_exportbundle` | `vorbis_func_mapping` | 20 | ogg（Tremor）：第 0 类声道映射的 5 个处理函数指针 |
| 69B10C | `_residue0_exportbundle` | `vorbis_func_residue` | 20 | ogg（Tremor）：第 0 类 residue（残差）的 5 个处理函数指针 |
| 69B120 | `_residue1_exportbundle` | `vorbis_func_residue` | 20 | ogg（Tremor）：第 1 类 residue（残差）的 5 个处理函数指针 |
| 69B134 | `_residue2_exportbundle` | `vorbis_func_residue` | 20 | ogg（Tremor）：第 2 类 residue（残差，各声道交错）的 5 个处理函数指针 |
| 69B194 | `__residue_P` | `vorbis_func_residue*[3]` | 12 | ogg（Tremor）：3 类 residue 函数表的指针，下标为数据流里的类型 |
| 69C324 | `__floor_P` | `vorbis_func_floor*[2]` | 8 | ogg（Tremor）：2 类 floor 函数表的指针，下标为数据流里的类型 |
| 69C32C | `__mapping_P` | `vorbis_func_mapping*[1]` | 4 | ogg（Tremor）：声道映射函数表的指针，只有 1 类，下标为数据流里的类型 |
| 69C330 | `_z_errmsg` | `const char*[10]` | 40 | zlib：错误说明文字，10 项，下标为 2 减错误码 |
| 69C358 | `static_l_desc` | `static_tree_desc` | 20 | zlib：字面量和长度树的固定参数：固定码表、附加位数、286 个码、最长 15 位 |
| 69C36C | `static_d_desc` | `static_tree_desc` | 20 | zlib：距离树的固定参数：固定码表、附加位数、30 个码、最长 15 位 |
| 69C380 | `static_bl_desc` | `static_tree_desc` | 20 | zlib：位长码树的固定参数：附加位数、19 个码、最长 7 位，没有固定码表 |
| 69C394 | `msg` | `char[26]` | 26 | libpng 的 png_handle_zTXt：压缩文字块解压失败时的错误文字；`png_handle_zTXt` 内的静态变量 |
| 69C3AE | `loadFuncs` | `bool` | 1 | 是否还要从 j2k-codec.dll 取函数地址；取过后为 false，关闭该库时恢复 true |
| 69C3AF | `gAutoLoadAlpha` | `bool` | 1 | 载入图片时自动找对应的透明度图（文件名前或后加 _），恒为 true；代码里已写死，改它无效 |
| 69C7B4 | `_png_libpng_ver` | `char[12]` | 12 | libpng：版本字符串 1.0.5，建立读写结构时和调用者的版本比对 |
| 69CAC0 | `_png_sig` | `png_byte[8]` | 8 | libpng：PNG 文件开头的 8 字节标志 |
| 69CAC8 | `_png_IHDR` | `png_byte[5]` | 5 | libpng：数据块名 IHDR（文件头：宽高、位深、颜色类型） |
| 69CACD | `gIgnoreJPEG2000Alpha` | `bool` | 1 | 载入 JPEG2000 图片时忽略它的透明度（全设为不透明），恒为 true；代码里已写死，改它无效 |
| 69CACE | `mShowUI` | `bool` | 1 | 程序崩溃时是否弹出错误对话框，恒为 true；代码里已写死，改它无效 |
| 69CACF | `mAllowSubmit` | `bool` | 1 | 崩溃对话框是否允许送出错误报告（还要 mSubmitHost 不为空），恒为 true；代码里已写死，改它无效 |
| 69CAD0 | `_png_IDAT` | `png_byte[5]` | 5 | libpng：数据块名 IDAT（压缩的图像数据） |
| 69CAD5 | `gUseDefaultFonts` | `bool` | 1 | 崩溃对话框是否用系统默认字体；不是 NT 系列的 Windows 时为 true |
| 69CAD6 | `mWriteColoredString` | `bool` | 1 | 控件写字时是否处理 ^颜色^ 标记，恒为 true；代码里已写死，改它无效 |
| 69CAD8 | `_png_IEND` | `png_byte[5]` | 5 | libpng：数据块名 IEND（文件结尾） |
| 69CAE0 | `_png_PLTE` | `png_byte[5]` | 5 | libpng：数据块名 PLTE（调色板） |
| 69CAE8 | `_png_bKGD` | `png_byte[5]` | 5 | libpng：数据块名 bKGD（背景颜色） |
| 69CAF0 | `_png_cHRM` | `png_byte[5]` | 5 | libpng：数据块名 cHRM（三原色和白点的色度） |
| 69CAF8 | `_png_gAMA` | `png_byte[5]` | 5 | libpng：数据块名 gAMA（伽马值） |
| 69CB00 | `_png_hIST` | `png_byte[5]` | 5 | libpng：数据块名 hIST（调色板各颜色的使用频率） |
| 69CB08 | `_png_oFFs` | `png_byte[5]` | 5 | libpng：数据块名 oFFs（图像在页面上的偏移） |
| 69CB10 | `_png_pCAL` | `png_byte[5]` | 5 | libpng：数据块名 pCAL（像素值换算成物理量的标定） |
| 69CB18 | `_png_pHYs` | `png_byte[5]` | 5 | libpng：数据块名 pHYs（像素的物理尺寸） |
| 69CB20 | `_png_sBIT` | `png_byte[5]` | 5 | libpng：数据块名 sBIT（各通道的原始有效位数） |
| 69CB28 | `_png_sRGB` | `png_byte[5]` | 5 | libpng：数据块名 sRGB（标准 sRGB 色彩空间） |
| 69CB30 | `_png_tEXt` | `png_byte[5]` | 5 | libpng：数据块名 tEXt（未压缩的文字说明） |
| 69CB38 | `_png_tIME` | `png_byte[5]` | 5 | libpng：数据块名 tIME（最后修改时间） |
| 69CB40 | `_png_tRNS` | `png_byte[5]` | 5 | libpng：数据块名 tRNS（透明度） |
| 69CB48 | `_png_zTXt` | `png_byte[5]` | 5 | libpng：数据块名 zTXt（压缩的文字说明） |
| 69CB50 | `_png_pass_start` | `int[7]` | 28 | libpng：隔行扫描 7 趟各自的起始列 |
| 69CB6C | `_png_pass_inc` | `int[7]` | 28 | libpng：隔行扫描 7 趟各自的列间隔 |
| 69CB88 | `_png_pass_ystart` | `int[7]` | 28 | libpng：隔行扫描 7 趟各自的起始行 |
| 69CBA4 | `_png_pass_yinc` | `int[7]` | 28 | libpng：隔行扫描 7 趟各自的行间隔 |
| 69CBC0 | `_png_pass_mask` | `int[7]` | 28 | libpng：隔行扫描 7 趟中，每 8 个像素里有效像素的位掩码 |
| 69CBDC | `_png_pass_dsp_mask` | `int[7]` | 28 | libpng：隔行扫描 7 趟边读边显示时，每 8 个像素里要覆盖的位掩码 |
| 69CBF8 | `png_gamma_shift` | `int[8]` | 32 | libpng：建 16 位伽马表时用的乘数，8 项，下标为舍去的低位数 |
| 69CC1C | `aKeyLetters` | `char*` | 4 | 注册码用的 28 个字符，字符的位置就是它的数值（28 进制）；代码不读这个指针 |
| 69CC24 | `gPakInterface` | `PakInterface*` | 4 | 指向唯一的资源包对象 PakInterface（读 main.pak）；代码直接用那个对象，不读这个指针 |
| 69D038 | `BUILD_INFO_MARKER` | `const char*` | 4 | 指向 DYNAMIC_DATA_BLOCK 第 80 字节：8 位构建编号，后接构建日期；代码不读这个指针 |
| 69D03C | `SIGNATURE_CODE_MARKER` | `const char*` | 4 | 指向 DYNAMIC_DATA_BLOCK 第 160 字节：签名码 58785497，验证文件签名时用；代码不读这个指针 |
| 69D044 | `gAlphaComposeColor` | `int` | 4 | 只有透明度图时填的颜色，默认 0xFFFFFF（白）；载入资源时暂时换成该资源的 mAlphaColor |
| 69D6B0 | `gCurTransferId` | `int` | 4 | 下一个网络传输的编号，初值 1；HTTPTransfer 建立、重置、准备传输时各加 1 |
| 69D950 | `gEditWidgetColors` | `int[5][3]` | 60 | 输入框的默认颜色，5 项 RGB：背景、外框、文字、选取底色、选取文字 |
| 69D98C | `gTrailDefMap` | `DefMap` | 12 | 拖尾定义的结构描述：字段表、结构大小、构造函数；读拖尾文件时用 |
| 69DA34 | `gTodStringFormats` | `const TodStringListFormat*` | 4 | 目前使用的文字格式表，初值为 gTodDefaultStringFormats，启动时换成 gLawnStringFormats |
| 69DE1C | `gBossZombieList` | `ZombieType[12]` | 48 | 僵王博士后期放出的 12 种僵尸，随机选一种；最后的伽刚特尔不在第一行出现 |
| 69DE4C | `gTodStringFormatCount` | `int` | 4 | gTodStringFormats 的项数，初值 2，启动时改成 12 |
| 69E150 | `gTrailFlagSymbols` | `DefSymbol[2]` | 16 | 拖尾标志的名字和位号：只有 Loops（位 0），加结尾；正式版只用来算定义校验值 |
| 69E260 | `gEmitterTypeSymbols` | `DefSymbol[6]` | 48 | 粒子发射器形状的名字和数值，5 种加结尾；正式版只用来算定义校验值 |
| 69E2F8 | `gParticleFieldDefFields` | `DefField[4]` | 64 | 粒子力场的字段表：类型、x、y，3 项加结尾 |
| 69E338 | `gParticleFieldDefMap` | `DefMap` | 12 | 粒子力场的结构描述：字段表、结构大小、构造函数 |
| 69E344 | `gEmitterDefMap` | `DefMap` | 12 | 粒子发射器定义的结构描述：字段表、结构大小、构造函数 |
| 69E670 | `gParticleDefFields` | `DefField[2]` | 32 | 粒子系统定义的字段表：只有发射器数组 Emitter 一项，加结尾 |
| 69E690 | `gParticleDefMap` | `DefMap` | 12 | 粒子系统定义的结构描述：字段表、结构大小、构造函数；读粒子文件时用 |
| 69E69C | `gGetCurrentLevelName` | `function*` | 4 | 取目前关卡名字的函数指针，启动时设为 LawnGetCurrentLevelName；正式版只写不读 |
| 69E6A0 | `gAppCloseRequest` | `function*` | 4 | 查询是否要求关闭游戏的函数指针，启动时设为 LawnGetCloseRequest；预载动画时用来中止 |
| 69E6A4 | `gAppHasUsedCheatKeys` | `function*` | 4 | 查询玩家是否用过作弊键的函数指针，启动时设为 LawnHasUsedCheatKeys；只用于调试记录 |
| 69E6A8 | `FILE_COMPILE_TIME_STRING` | `const char*` | 4 | 指向编译时间文字 Apr 20 200915:20:20，其 CRC32 写进存档，读档时不符就不读；代码不读这个指针 |
| 69F07C | `gReanimatorTransformDefMap` | `DefMap` | 12 | 动画变换（一帧）的结构描述：字段表、结构大小、构造函数 |
| 69F148 | `gReanimatorTrackDefFields` | `DefField[3]` | 48 | 动画轨道的字段表：名字 name 和变换数组 t，2 项加结尾 |
| 69F178 | `gReanimatorTrackDefMap` | `DefMap` | 12 | 动画轨道的结构描述：字段表、结构大小、构造函数 |
| 69F184 | `gReanimatorDefFields` | `DefField[3]` | 48 | 动画定义的字段表：轨道数组 track 和帧率 fps，2 项加结尾 |
| 69F1B4 | `gReanimatorDefMap` | `DefMap` | 12 | 动画定义的结构描述：字段表、结构大小、构造函数；读动画文件时用 |
| 69F268 | `gProfileVersion` | `int` | 4 | users.dat（用户列表）的格式版本号，14；读档时不符就不读；代码里已写死，改它无效 |
| 69F270 | `gUserVersion` | `int` | 4 | userN.dat（用户进度）的格式版本号，12；读档时不符就不读；代码里已写死，改它无效 |
| 69F274 | `gUserListWidgetColors` | `int[5][3]` | 60 | 用户对话框里列表的颜色，5 项 RGB：背景、外框、文字、悬停、选中 |
| 69FA24 | `TimePanRightStart` | `int` | 4 | 关卡开场：画面开始右移的时刻，1500 毫秒（150 帧），有戴夫对话时顺延；代码里已写死，改它无效 |
| 69FA7C | `TimeLawnMowerDuration` | `int` | 4 | 关卡开场：每台小推车开进草坪所用的时间，250 毫秒（25 帧）；代码里已写死，改它无效 |
| 6A19F4 | `gLawnTrailArray` | `TrailParams[1]` | 8 | 拖尾效果的定义文件名，只有 IceTrail 一种，下标为 TrailType |
| 6A19FC | `SEED_BANK_OFFSET_X_END` | `int` | 4 | 关卡开场：卡槽右移后的横坐标，10 像素（选卡时为 0）；代码里已写死，改它无效 |
| 6A1A48 | `gDefLoadResPaths` | `DefLoadResPath[4]` | 32 | 按名字找图片时依次试的 4 组前缀和目录：原目录、particles、reanim、images |
| 6A1AD0 | `LostTimePanRightStart` | `int` | 4 | 失败过场：画面开始移向房子、僵尸继续前进的时刻，1500 毫秒（150 帧）；代码里已写死，改它无效 |
| 6A1AD4 | `TimeIntro_PresentsFadeIn` | `int` | 4 | 首次冒险的开场动画：“PopCap Games 出品”开始淡入的时刻，1000 毫秒（100 帧）；代码里已写死，改它无效 |
| 6A2B98 | `gCreditsTimingCount` | `int` | 4 | gCreditsTiming 的项数，268 |
| 6A4FFC | `TimePanRightEnd` | `int` | 4 | 关卡开场：画面右移结束的时刻，3500 毫秒（350 帧），有戴夫对话时顺延 |
| 6A5000 | `TimeEarlyDaveEnterStart` | `int` | 4 | 关卡开场：有戴夫对话时，戴夫开始入场的时刻，2000 毫秒（200 帧） |
| 6A5004 | `LostTimePanRightEnd` | `int` | 4 | 失败过场：画面移到房子、停止移动的时刻，3500 毫秒（350 帧） |
| 6A5008 | `TimeIntro_LogoStart` | `int` | 4 | 首次冒险的开场动画：游戏标志开始出现的时刻，5500 毫秒（550 帧） |
| 6A500C | `TimeIntro_PanRightStart` | `int` | 4 | 首次冒险的开场动画：黑屏结束、画面开始右移的时刻，5890 毫秒（589 帧） |
| 6A5190 | `gTodDefaultStringFormats` | `TodStringListFormat[2]` | 64 | 默认的 2 种文字格式标记 NORMAL、KEYWORD；启动后改用 gLawnStringFormats |
| 6A51D0 | `DIALOG_YES_STRING` | `std::string` | 28 | 对话框“是”按钮的默认文字 YES，字符串表没有 DIALOG_BUTTON_YES 时用 |
| 6A51EC | `DIALOG_NO_STRING` | `std::string` | 28 | 对话框“否”按钮的默认文字 NO，字符串表没有 DIALOG_BUTTON_NO 时用 |
| 6A5208 | `DIALOG_OK_STRING` | `std::string` | 28 | 对话框“确定”按钮的默认文字 OK，字符串表没有 DIALOG_BUTTON_OK 时用 |
| 6A5224 | `DIALOG_CANCEL_STRING` | `std::string` | 28 | 对话框“取消”按钮的默认文字 CANCEL，字符串表没有 DIALOG_BUTTON_CANCEL 时用 |
| 6A5240 | `mErrorString` | `std::string` | 28 | 最近一次 Direct3D 错误的文字；重画时不为空就关闭 3D 加速 |
| 6A525C | `mErrorTitle` | `std::string` | 28 | 崩溃错误报告的标题，内容为 Exception at 段:偏移 |
| 6A5278 | `mErrorText` | `std::string` | 28 | 崩溃错误报告的详情：异常、调用栈、寄存器和系统信息 |
| 6A5294 | `mUserText` | `std::string` | 28 | 玩家在错误报告窗口里填写的说明，送出时附上 |
| 6A52B0 | `mUploadFileName` | `std::string` | 28 | 崩溃报告附带的录像文件名；NotifyCrashHook 返回文件名时改用它 |
| 6A52CC | `mCrashMessage` | `std::wstring` | 28 | 崩溃对话框上方的说明文字；SexyApp::Init 改用 UNEXPECTED_ERROR 字符串 |
| 6A52E8 | `mSubmitHost` | `std::string` | 28 | 接收崩溃报告的服务器，启动时设为 `www.popcap.com`；为空则没有提交按钮 |
| 6A5304 | `mSubmitMessage` | `std::wstring` | 28 | 填写崩溃详情窗口的提示文字；SexyApp::Init 改用 PLEASE_HELP 字符串 |
| 6A5320 | `mSubmitErrorMessage` | `std::wstring` | 28 | 崩溃报告发送失败时的提示；SexyApp::Init 改用 FAILED_CONNECT_POPCAP 字符串 |
| 6A533C | `gAppDataFolder` | `std::string` | 28 | 存档、截图等文件的根目录；只在 Vista 以上设置，为空表示当前目录 |
| 6A5358 | `gLocaleString` | `std::string` | 28 | 数字格式的地区名，默认 English_United States，由 SetNumberLocale 设置 |
| 6A5374 | `gJ2KCodecKey` | `std::string` | 28 | JPEG2000 解码库 j2k-codec.dll 的注册码；SexyApp::Init 设置，首次解码时使用 |
| 6A5390 | `gColorFileName` | `std::string` | 28 | GetImage 最后尝试打开的图片文件名（含扩展名） |
| 6A53AC | `gAlphaFileName` | `std::string` | 28 | GetImage 最后尝试打开的透明度图文件名；只写不读 |
| 6A5A0B | `firstTime` | `bool` | 1 | SexyAppBase::LogScreenSaverError 的静态变量：首次写 ScrError.txt 时为真（覆盖旧文件），之后追加；`Sexy::SexyAppBase::LogScreenSaverError` 内的静态变量 |
| 6A5E38 | `mag01` | `unsigned long[2]` | 8 | MTRand::NextNoAssert 的静态表：梅森旋转算法的异或常数，2 项 { 0, 0x9908B0DF }；`Sexy::MTRand::NextNoAssert` 内的静态变量 |
| 6A5E40 | `needOsCheck` | `bool` | 1 | CheckFor98Mill 的静态变量：是否还没查过系统版本，查过后为假；`Sexy::CheckFor98Mill` 内的静态变量 |
| 6A5E41 | `needOsCheck` | `bool` | 1 | CheckForVista 的静态变量：是否还没查过系统版本，查过后为假；`Sexy::CheckForVista` 内的静态变量 |
| 6A6348 | `registered` | `bool` | 1 | std::locale::_Setgloballocale 的静态变量：是否已登记退出时清理全局 locale 的函数；`std::locale::_Setgloballocale` 内的静态变量 |
| 6A7178 | `gZombieDefeated` | `bool[33]` | 33 | 33 种僵尸是否已击败过，下标为 ZombieType；当前关卡首次出现的僵尸，击败过图鉴才有说明 |
| 6A7199 | `gTextureSizeMustBePow2` | `bool` | 1 | 显卡是否要求贴图边长为 2 的幂；只写不读 |
| 6A7B68 | `gGobalAllocators` | `TodAllocator[128]` | 2560 | 全局内存分配器（128 项），每项专管一种大小的内存块；用于链表节点和动画轨道 |
| 6A8568 | `gRenderHead` | `Sexy::RenderCommand*[256]` | 1024 | TodDrawStringMatrix 用的表（256 项）：各绘制次序的第一条命令，下标为次序加 128 |
| 6A8968 | `gRenderTail` | `Sexy::RenderCommand*[256]` | 1024 | TodDrawStringMatrix 用的表（256 项）：各绘制次序的最后一条命令，新命令接在它后面 |
| 6A8D68 | `gFrameCount` | `int` | 4 | 上次计算帧率以来绘制的帧数，约每秒清零；用来算 gFPSDisplay |
| 6A8D6C | `gFPSDisplay` | `int` | 4 | 画面上显示的每秒帧数（FPS），约每秒更新一次 |
| 6A8D70 | `gRenderTail` | `RenderCommand*[256]` | 1024 | ImageFont::DrawStringEx 用的表（256 项）：各绘制次序的最后一条命令，新命令接在它后面 |
| 6A9174 | `gMaxTextureWidth` | `int` | 4 | 显卡支持的最大贴图宽度（像素），上限 1024；显卡没报告时为 64 |
| 6A9178 | `gRenderHead` | `RenderCommand*[256]` | 1024 | ImageFont::DrawStringEx 用的表（256 项）：各绘制次序的第一条命令，下标为次序加 128 |
| 6A9578 | `gMaxTextureAspectRatio` | `int` | 4 | 显卡允许的贴图最大长宽比；显卡报告 0 时设为 65536 |
| 6A957C | `gMaxTextureHeight` | `int` | 4 | 显卡支持的最大贴图高度（像素），上限 1024；显卡没报告时为 64 |
| 6A9580 | `gMinTextureHeight` | `int` | 4 | 显卡支持的最小贴图高度（像素） |
| 6A9584 | `gMinTextureWidth` | `int` | 4 | 显卡支持的最小贴图宽度（像素），至少为 1 |
| 6A9588 | `gSupportedPixelFormats` | `DWORD` | 4 | 显卡支持的贴图像素格式（PixelFormat 的位组合），用来选择贴图格式 |
| 6A958C | `gHInstance` | `HINSTANCE__*` | 4 | 程序的实例句柄（HINSTANCE），用来创建窗口 |
| 6A9590 | `mPreviousFilter` | `function*` | 4 | 安装崩溃处理前的系统异常过滤函数，SEHCatcher 析构时还原 |
| 6A9598 | `gStartTime` | `__int64` | 8 | 性能统计（调试键 F2）开始的时刻，单位为 CPU 时钟周期 |
| 6A95A0 | `gCollateTime` | `__int64` | 8 | 性能统计中整理记录花掉的时间（CPU 时钟周期），算总时长时扣除 |
| 6A99A8 | `vertexReservoir` | `SWHelper::XYZStruct[64]` | 1280 | SWHelper 裁剪三角形时新产生的顶点的暂存区（64 项），每个三角形从头使用 |
| 6A9EA8 | `gShownMoreSunTutorial` | `bool` | 1 | 是否已出现过“多种向日葵”的提示（冒险一周目 1-3、1-4、1-6、1-7）；主菜单载入玩家资料时清除 |
| 6A9EA9 | `gIsPartnerBuild` | `bool` | 1 | 是否为给媒体和合作伙伴的预览版（主菜单按 u 解锁全部）；本版没有地方设置，恒为假 |
| 6A9EAA | `gSlowMo` | `bool` | 1 | 是否慢速运行（每 4 帧才更新一次），调试键 7 切换 |
| 6A9EAB | `gFastMo` | `bool` | 1 | 是否快速运行（每帧更新 20 次），调试键 6 切换 |
| 6A9EAC | `SEED_BANK_OFFSET_X` | `int` | 4 | 关卡开场时卡槽的横坐标（像素），恒为 0；之后卡槽右移到 10 |
| 6A9EB0 | `gPakFileMapping` | `void*` | 4 | Definition.cpp 里资源包接口的共享内存句柄，首次读文件时建立；各源文件各有一份 |
| 6A9EB4 | `gPakInterfaceP` | `PakInterfaceBase**` | 4 | Definition.cpp 里指向共享内存的指针，内容是资源包接口（gPakInterfaceStat）的地址 |
| 6A9EB8 | `gEffectSystem` | `EffectSystem*` | 4 | 特效系统对象的指针（管理粒子、拖尾、动画、附着物），初始化时设置，释放时清空 |
| 6A9EBC | `gTodVertexReservoirUsed` | `unsigned int` | 4 | gTodVertexReservoir 已用的项数，裁剪每个三角形前清零 |
| 6A9EC0 | `gLawnApp` | `LawnApp*` | 4 | 游戏主对象的指针（LawnApp），WinMain 里创建；与 gSexyAppBase 是同一个对象 |
| 6A9EC4 | `gSlowMoCounter` | `int` | 4 | 慢速运行的帧计数，满 4 时归零并更新一次游戏 |
| 6A9EC8 | `gPakFileMapping` | `void*` | 4 | 资源包接口的共享内存句柄；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9ECC | `gPakInterfaceP` | `PakInterfaceBase**` | 4 | 指向共享的 gPakInterface；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9ED0 | `gMusicFileData` | `MusicFileData[5]` | 20 | ogg、wav、mp3 音乐文件的内容，下标为 MusicFile（5 项）；正式版只写不读 |
| 6A9EE4 | `gReanimatorDefCount` | `int` | 4 | gReanimatorDefArray 的项数，载入后为 143（动画的种类数），释放时清零 |
| 6A9EE8 | `gReanimatorDefArray` | `ReanimatorDefinition*` | 4 | 各种动画的定义数组，下标为 ReanimationType；内容在首次用到或预载时才载入 |
| 6A9EEC | `gReanimationParamArraySize` | `int` | 4 | gReanimationParamArray 的项数，载入后为 143，释放时清零 |
| 6A9EF0 | `gReanimationParamArray` | `ReanimationParams*` | 4 | 各种动画的参数表（种类、文件名、标志）的指针，下标为 ReanimationType |
| 6A9EF4 | `gNeedRecalcVariableToIdMap` | `bool` | 1 | GetIdByVariable 的对照表是否需要重建；取出任一资源组时为真，重建后为假 |
| 6A9EF5 | `gTodTriangleDrawAdditive` | `bool` | 1 | 软件绘图画三角形时是否改用加色混合；画加色图片前设为真，画完清除 |
| 6A9EF6 | `gScreenSaverActive` | `bool` | 1 | 系统屏保是否在运行，为真时暂停更新和绘制；本版不调用检测函数，恒为假 |
| 6A9EF7 | `gIsFailing` | `bool` | 1 | DirectDraw 刷新画面是否正处于失败状态；为真时只尝试重新初始化 |
| 6A9EF8 | `gExtractResourcesByName` | `function*` | 4 | 资源组载入后取出各资源指针的函数；WinMain 里设为 Sexy::ExtractResourcesByName |
| 6A9EFC | `gNumGobalAllocators` | `int` | 4 | gGobalAllocators 已用的项数；遇到新的内存块大小时加 1，全部释放时清零 |
| 6A9F00 | `gFoleyParamArray` | `FoleyParams*` | 4 | 各种音效组的参数表（音高范围、音效编号、标志）的指针，下标为 FoleyType |
| 6A9F04 | `gFoleyParamArraySize` | `int` | 4 | gFoleyParamArray 的项数，初始化后为 104（音效组的种类数） |
| 6A9F08 | `gParticleDefCount` | `int` | 4 | gParticleDefArray 的项数，载入后为 106（粒子效果的种类数），释放时清零 |
| 6A9F0C | `gParticleDefArray` | `TodParticleDefinition*` | 4 | 各种粒子效果的定义数组，下标为 ParticleEffect；载入时读取全部文件 |
| 6A9F10 | `gParticleParamArraySize` | `int` | 4 | 粒子效果参数表的项数（106），只在载入定义时使用 |
| 6A9F14 | `gParticleParamArray` | `ParticleParams*` | 4 | 粒子效果参数表（种类、文件名）的指针；只写不读 |
| 6A9F18 | `gPakFileMapping` | `void*` | 4 | 资源包接口的共享内存句柄；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9F1C | `gPakInterfaceP` | `PakInterfaceBase**` | 4 | 指向共享的 gPakInterface；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9F20 | `gTrailDefCount` | `int` | 4 | gTrailDefArray 的项数，载入后为 1（拖尾的种类数），释放时清零 |
| 6A9F24 | `gTrailDefArray` | `TrailDefinition*` | 4 | 各种拖尾的定义数组，下标为 TrailType |
| 6A9F28 | `gTrailParamArraySize` | `int` | 4 | 拖尾参数表的项数（1），只在载入定义时使用 |
| 6A9F2C | `gTrailParamArray` | `TrailParams*` | 4 | 拖尾参数表（种类、文件名）的指针；只写不读 |
| 6A9F30 | `gPakFileMapping` | `HANDLE` | 4 | 资源包接口的共享内存句柄；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9F34 | `gPakInterfaceP` | `PakInterfaceBase**` | 4 | 指向共享的 gPakInterface；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9F38 | `gSexyAppBase` | `SexyAppBase*` | 4 | 程序主对象的指针（实际是 LawnApp）；SexyAppBase 构造时设置，析构时清空 |
| 6A9F3C | `gDDrawDLL` | `HINSTANCE__*` | 4 | ddraw.dll 的模块句柄；SexyAppBase 构造时载入，析构时释放 |
| 6A9F40 | `gDSoundDLL` | `HINSTANCE__*` | 4 | dsound.dll 的模块句柄；SexyAppBase 构造时载入，析构时释放 |
| 6A9F44 | `gVersionDLL` | `HINSTANCE__*` | 4 | version.dll 的模块句柄，用来读取文件的版本号 |
| 6A9F48 | `gGetLastInputInfoFunc` | `function*` | 4 | user32 的 GetLastInputInfo 函数指针（查最后输入时刻）；本版只写不读 |
| 6A9F4C | `gFPSImage` | `DDImage*` | 4 | 画面右下角显示帧率（或鼠标坐标）用的图片，首次显示时创建 |
| 6A9F50 | `gForceDisplay` | `bool` | 1 | 立即刷新帧率显示的标志；F3 打开帧率显示时为真，刷新一次后清除 |
| 6A9F51 | `gLinearFilter` | `bool` | 1 | 3D 贴图当前是否用线性过滤，避免重复设置；每次开始绘制场景时重置为假 |
| 6A9F52 | `gD3DInterfacePreDrawError` | `bool` | 1 | 最近一次 3D 绘制前设置渲染目标是否失败；退出时为真会询问是否关闭硬件加速 |
| 6A9F53 | `gD3DTestHas32BitTexture` | `bool` | 1 | 3D 测试中显卡是否支持 A8R8G8B8 贴图；为假时改用 A4R4G4B4 |
| 6A9F54 | `gDemoTimeLeftImage` | `DDImage*` | 4 | 播放录像并显示帧率时，剩余时间（时:分:秒）的图片 |
| 6A9F58 | `gPowerSaveTick` | `DWORD` | 4 | 最近收到显示器省电消息的时刻（毫秒）；之后 1 秒内屏保忽略部分消息 |
| 6A9F5C | `gDirectDrawCreateFunc` | `DirectDrawCreateFunc` | 4 | ddraw.dll 的 DirectDrawCreate 函数指针；没有 DirectDrawCreateEx 时才用 |
| 6A9F60 | `gDirectDrawCreateExFunc` | `DirectDrawCreateExFunc` | 4 | ddraw.dll 的 DirectDrawCreateEx 函数指针；为空时改用 DirectDrawCreate |
| 6A9F64 | `gOptimizeSoftwareDrawing` | `bool` | 1 | 屏幕像素是否按红高、绿中、蓝低排列；为真时软件绘图走优化的位运算 |
| 6A9F65 | `mHasDemoFile` | `bool` | 1 | 崩溃报告是否附带录像文件（mUploadFileName） |
| 6A9F66 | `mDebugError` | `bool` | 1 | 是否在崩溃对话框按了 Debug（为真时保留系统错误框）；正式版没有这个按钮 |
| 6A9F67 | `mExiting` | `bool` | 1 | SEHCatcher 的静态成员：是否结束崩溃对话框；关闭窗口或报告发送完后为真 |
| 6A9F68 | `gD3D8Lib` | `HINSTANCE__*` | 4 | d3d8.dll 的模块句柄；3D 测试读取显卡信息时临时载入 |
| 6A9F6C | `gD3D8` | `IDirect3D8*` | 4 | 3D 测试读取显卡信息时临时创建的 Direct3D 8 对象 |
| 6A9F70 | `gPakFileMapping` | `HANDLE` | 4 | 资源包接口的共享内存句柄；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9F74 | `gPakInterfaceP` | `PakInterfaceBase**` | 4 | 指向共享的 gPakInterface；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9F78 | `mApp` | `SexyAppBase*` | 4 | SEHCatcher 的静态成员：程序主对象，SexyAppBase 构造时设置；崩溃时取游戏信息 |
| 6A9F7C | `mDialogFont` | `HFONT__*` | 4 | SEHCatcher 的静态成员：崩溃对话框的字体（Tahoma 8 磅） |
| 6A9F80 | `mBoldFont` | `HFONT__*` | 4 | SEHCatcher 的静态成员：崩溃对话框的粗体（Tahoma 10 磅），用于 Please Wait |
| 6A9F84 | `mYesButtonWindow` | `HWND__*` | 4 | 崩溃对话框的 Send Report 按钮；在填写详情窗口里是 Continue 按钮 |
| 6A9F88 | `mNoButtonWindow` | `HWND__*` | 4 | 崩溃对话框的 Close Now 按钮；在填写详情和发送窗口里是 Abort 按钮 |
| 6A9F8C | `mDebugButtonWindow` | `HWND__*` | 4 | 崩溃对话框的 Debug 按钮；只在调试版创建，正式版恒为空 |
| 6A9F90 | `mEditWindow` | `HWND__*` | 4 | 填写崩溃详情的输入框，内容随报告发送 |
| 6A9F94 | `mImageHelpLib` | `HINSTANCE__*` | 4 | DBGHELP.DLL（没有时用 IMAGEHLP.DLL）的模块句柄，崩溃时载入 |
| 6A9F98 | `mSymInitialize` | `function*` | 4 | 调试库 SymInitialize 的函数指针：初始化符号表 |
| 6A9F9C | `mSymSetOptions` | `function*` | 4 | 调试库 SymSetOptions 的函数指针：设置延迟载入符号 |
| 6A9FA0 | `mUnDecorateSymbolName` | `function*` | 4 | 调试库 UnDecorateSymbolName 的函数指针：还原 C++ 修饰名 |
| 6A9FA4 | `mSymCleanup` | `function*` | 4 | 调试库 SymCleanup 的函数指针；只检查是否为空，没有调用 |
| 6A9FA8 | `mStackWalk` | `function*` | 4 | 调试库 StackWalk 的函数指针：逐层取得调用栈 |
| 6A9FAC | `mSymFunctionTableAccess` | `function*` | 4 | 调试库 SymFunctionTableAccess 的函数指针，传给 StackWalk 用 |
| 6A9FB0 | `mSymGetModuleBase` | `function*` | 4 | 调试库 SymGetModuleBase 的函数指针，传给 StackWalk 用 |
| 6A9FB4 | `mSymGetSymFromAddr` | `function*` | 4 | 调试库 SymGetSymFromAddr 的函数指针：由地址查函数名 |
| 6A9FB8 | `mSymGetLineFromAddr` | `function*` | 4 | 调试库 SymGetLineFromAddr 的函数指针：由地址查源文件和行号，可以为空 |
| 6A9FBC | `gEditWindow` | `HWND__*` | 4 | 崩溃报告发送窗口里显示 Please Wait 的文本框 |
| 6A9FC0 | `aCount` | `int` | 4 | 崩溃报告发送窗口的计数，每秒加 1；除以 10 的余数是 Please Wait 后的点数 |
| 6A9FC4 | `gPerfOn` | `bool` | 1 | 性能统计是否开启，调试键 F2 切换 |
| 6A9FC5 | `gInAssert` | `bool` | 1 | 是否正在处理断言失败，为真时不处理重绘、鼠标和定时器消息；正式版没有断言，恒为假 |
| 6A9FC6 | `gShowLeaks` | `bool` | 1 | 退出时是否写内存泄漏报告 mem_leaks.txt；本版不记录分配，恒为假 |
| 6A9FC7 | `gSexyAllocMapValid` | `bool` | 1 | 内存分配表 gSexyAllocMap 是否可用：构造后为真，析构后为假 |
| 6A9FC8 | `gCPUSpeed` | `__int64` | 8 | 测得的 CPU 频率（赫兹），0 表示还没测；用来把时钟周期换算成毫秒 |
| 6A9FD0 | `gDuration` | `double` | 8 | 性能统计的总时长（毫秒），已扣除整理记录的时间 |
| 6A9FD8 | `gStartCount` | `int` | 4 | 性能统计中尚未结束的计时项数；本版没有计时项，只清零不读取 |
| 6A9FDC | `gPerfRecordTop` | `int` | 4 | 性能统计中尚未整理的记录数；本版没有计时项，恒为 0 |
| 6A9FE0 | `gRandAllowed` | `int` | 4 | 禁止取随机数的嵌套层数，绘制画面和删除控件时加 1；正式版不检查 |
| 6A9FE8 | `gPakFileMapping` | `HANDLE` | 4 | 资源包接口的共享内存句柄；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9FEC | `gPakInterfaceP` | `PakInterfaceBase**` | 4 | 指向共享的 gPakInterface；头文件里的静态变量，每个用到的目标文件一份 |
| 6A9FF0 | `gBass` | `BASS_INSTANCE*` | 4 | BASS 音频库的接口对象（bass.dll 的各函数指针）；首次加载时创建，没人使用时释放 |
| 6A9FF4 | `gBassLoadCount` | `long` | 4 | bass.dll 的使用计数：LoadBassDLL 加 1，FreeBassDLL 减 1，减到 0 时释放 |
| 6A9FF8 | `gFMod` | `FMOD_INSTANCE*` | 4 | FMOD 音频库的接口对象（fmod.dll 的各函数指针）；本版改用 BASS，恒为空 |
| 6A9FFC | `gFModLoadCount` | `long` | 4 | fmod.dll 的使用计数，用法与 gBassLoadCount 相同；本版恒为 0 |
| 6AA000 | `gPakFileMapping` | `HANDLE` | 4 | 资源包接口的共享内存句柄；头文件里的静态变量，每个用到的目标文件一份 |
| 6AA004 | `gPakInterfaceP` | `PakInterfaceBase**` | 4 | 指向共享的 gPakInterface；头文件里的静态变量，每个用到的目标文件一份 |
| 6AA008 | `gJ2KCodec` | `HINSTANCE__*` | 4 | JPEG2000 解码库 j2k-codec.dll 的模块句柄；为空时不能读 jp2、j2k 图片 |
| 6AA00C | `gSexyApp` | `SexyApp*` | 4 | 程序主对象的指针（SexyApp 类型），SexyApp 构造时设置；本版只写不读 |
| 6AA010 | `vertexReservoirUsed` | `unsigned int` | 4 | vertexReservoir 已用的项数，裁剪每个三角形前清零 |
| 6AA014 | `gPakFileMapping` | `HANDLE` | 4 | 资源包接口的共享内存句柄；头文件里的静态变量，每个用到的目标文件一份 |
| 6AA018 | `gDrawTriFunc` | `DrawTriFunc[128]` | 512 | 软件绘制三角形的函数表（128 项，只填了有贴图的 64 项），下标由像素格式和透明、染色、混合等标志位组成 |
| 6AA218 | `gPakInterfaceP` | `PakInterfaceBase**` | 4 | 指向共享的 gPakInterface；头文件里的静态变量，每个用到的目标文件一份 |
| 6AA21C | `seq` | `int` | 4 | ogg（Tremor）：每解码一个音频包就加上声道数的计数，原供调试输出用；没有其他用途 |
| 6AA220 | `TimeEarlyDaveEnterEnd` | `int` | 4 | 关卡开场：疯狂戴夫进场完、开始说话的时刻，2750 毫秒（275 帧） |
| 6AA224 | `TimeEarlyDaveLeaveStart` | `int` | 4 | 关卡开场：疯狂戴夫开始离场的时刻，3250 毫秒（325 帧）；只用来算 TimeEarlyDaveLeaveEnd |
| 6AA228 | `TimeEarlyDaveLeaveEnd` | `int` | 4 | 关卡开场：疯狂戴夫离场完的时刻，4000 毫秒（400 帧）；用来算戴夫对话的时长 mCrazyDaveTime |
| 6AA22C | `TimeSeedChoserSlideOnStart` | `int` | 4 | 关卡开场：选卡界面开始滑入的时刻，4000 毫秒（400 帧）；有戴夫对话时再加 mCrazyDaveTime |
| 6AA230 | `TimeSeedChoserSlideOnEnd` | `int` | 4 | 关卡开场：选卡界面滑入完、开始选卡的时刻，4250 毫秒（425 帧） |
| 6AA234 | `TimeSeedChoserSlideOffStart` | `int` | 4 | 关卡开场：选完卡后选卡界面开始滑出的时刻，4500 毫秒（450 帧） |
| 6AA238 | `TimeSeedChoserSlideOffEnd` | `int` | 4 | 关卡开场：选卡界面滑出完的时刻，4750 毫秒（475 帧） |
| 6AA23C | `TimeSeedBankOnStart` | `int` | 4 | 关卡开场：卡槽开始从上方滑入的时刻，4000 毫秒（400 帧）；不选卡的关卡推迟到画面左移之后 |
| 6AA240 | `TimeSeedBankOnEnd` | `int` | 4 | 关卡开场：卡槽滑入完的时刻，4250 毫秒（425 帧） |
| 6AA244 | `TimePanLeftStart` | `int` | 4 | 关卡开场：画面从街道开始左移回草坪、摆放场上物品的时刻，4500 毫秒（450 帧） |
| 6AA248 | `TimePanLeftEnd` | `int` | 4 | 关卡开场：画面左移到草坪停下的时刻，6000 毫秒（600 帧） |
| 6AA24C | `TimeSeedBankRightStart` | `int` | 4 | 关卡开场：卡槽开始右移 10 像素并变暗的时刻，4750 毫秒（475 帧） |
| 6AA250 | `TimeSeedBankRightEnd` | `int` | 4 | 关卡开场：卡槽右移并变暗完的时刻，6000 毫秒（600 帧） |
| 6AA254 | `TimeRollSodStart` | `int` | 4 | 冒险一周目 1-1、1-2、1-4 开场：开始铺草皮的时刻，6000 毫秒（600 帧） |
| 6AA258 | `TimeRollSodEnd` | `int` | 4 | 冒险一周目 1-1、1-2、1-4 开场：草皮铺完的时刻，8000 毫秒（800 帧） |
| 6AA25C | `TimeGraveStoneStart` | `int` | 4 | 有墓碑的关卡开场：墓碑出土的时刻，6000 毫秒（600 帧） |
| 6AA260 | `TimeGraveStoneEnd` | `int` | 4 | 有墓碑的关卡开场：墓碑段落结束的时刻，7000 毫秒（700 帧）；只用来算时长 |
| 6AA264 | `TimeReadySetPlantStart` | `int` | 4 | 关卡开场：Ready Set Plant 动画开始的时刻，6000 毫秒（600 帧），再加前面各段落的时长 |
| 6AA268 | `TimeReadySetPlantEnd` | `int` | 4 | 关卡开场：Ready Set Plant 动画结束的时刻，7830 毫秒（783 帧）；只用来算时长 |
| 6AA26C | `TimeFogRollIn` | `int` | 4 | 浓雾关卡开场：浓雾开始涌入的时刻，5950 毫秒（595 帧） |
| 6AA270 | `TimeCrazyDaveEnterStart` | `int` | 4 | 关卡开场后段疯狂戴夫开始进场的时刻，6500 毫秒（650 帧）；没有使用 |
| 6AA274 | `TimeCrazyDaveEnterEnd` | `int` | 4 | 关卡开场后段疯狂戴夫进场完的时刻，7250 毫秒（725 帧）；没有使用 |
| 6AA278 | `TimeCrazyDaveLeaveStart` | `int` | 4 | 关卡开场后段疯狂戴夫开始离场的时刻，7750 毫秒（775 帧）；没有使用 |
| 6AA27C | `TimeCrazyDaveLeaveEnd` | `int` | 4 | 关卡开场后段疯狂戴夫离场完的时刻，8500 毫秒（850 帧）；没有使用 |
| 6AA280 | `TimeIntroEnd` | `int` | 4 | 关卡开场结束、开始游戏的时刻，6000 毫秒（600 帧），再加各段落的时长 |
| 6AA284 | `LostTimeBrainGraphicStart` | `int` | 4 | 失败过场：食脑动画出现并惨叫的时刻，6000 毫秒（600 帧） |
| 6AA288 | `LostTimeBrainGraphicShake` | `int` | 4 | 失败过场：食脑动画开始抖动的时刻，7000 毫秒（700 帧） |
| 6AA28C | `LostTimeBrainGraphicCancelShake` | `int` | 4 | 失败过场：食脑动画停止抖动的时刻，8000 毫秒（800 帧） |
| 6AA290 | `LostTimeBrainGraphicEnd` | `int` | 4 | 失败过场：食脑动画换成 anim_screen 段的时刻，11000 毫秒（1100 帧） |
| 6AA294 | `LostTimeEnd` | `int` | 4 | 失败过场结束、弹出游戏结束窗口的时刻，11000 毫秒（1100 帧） |
| 6AA298 | `TimeIntro_LogoEnd` | `int` | 4 | 首次冒险的开场动画：游戏标志由 5 倍缩到原大、屏幕闪光的时刻，5900 毫秒（590 帧） |
| 6AA29C | `TimeIntro_PanRightEnd` | `int` | 4 | 首次冒险的开场动画：画面右移和游戏标志显示结束的时刻，11890 毫秒（1189 帧） |
| 6AA2A0 | `TimeIntro_FadeOut` | `int` | 4 | 首次冒险的开场动画：画面开始变黑、音乐淡出的时刻，10890 毫秒（1089 帧） |
| 6AA2A4 | `TimeIntro_FadeOutEnd` | `int` | 4 | 首次冒险的开场动画：画面变成全黑的时刻，11890 毫秒（1189 帧） |
| 6AA2A8 | `TimeIntro_End` | `int` | 4 | 首次冒险的开场动画结束、进入冒险模式的时刻，13890 毫秒（1389 帧） |
| 6AA2AC | `TimeLawnMowerStart` | `int[6]` | 24 | 关卡开场：各行小推车开始驶入的时刻（毫秒），下标为行：6300、6250、6200、6150、6100、6050 |
| 6AA2C8 | `gTodVertexReservoir` | `Sexy::TriVertex[64]` | 1280 | TodTriangleGroup 裁剪三角形时新产生的顶点的暂存区（64 项），每个三角形从头使用 |
| 6AA7C8 | `gFilterMap` | `std::map<Sexy::Image*,Sexy::Image*>[3]` | 36 | 滤镜图片的缓存（3 个对照表，原图对应处理后的图），下标为 FilterEffect；退出时释放 |
| 6AA7EC | `SAVE_FILE_DATE` | `unsigned int` | 4 | 关卡存档的版本标记（编译时间字符串的 CRC32），存档时写入；读档时不符就不载入 |
| 6AA7F0 | `gRenderCommandPool` | `Sexy::RenderCommand[4096]` | 229376 | TodDrawStringMatrix 的绘制命令池（4096 项），每个字的每层字体占一条 |
| 6E27F0 | `gHesitation` | `HesitationBuffer` | 262192 | 卡顿调试记录的缓冲区（计时器加 256 KB 文字）；正式版没有使用 |
| 722820 | `ZOMBIE_MINDCONTROLLED_COLOR` | `Sexy::Color` | 16 | 被魅惑僵尸的染色，RGB 为 (128, 64, 192) |
| 722830 | `gFPSTimer` | `PerfTimer` | 24 | 计算帧率用的计时器，约每秒重新开始一次 |
| 722848 | `gSEHCatcher` | `Sexy::SEHCatcher` | 1 | 崩溃处理对象，构造时安装异常过滤函数；成员全是静态的 |
| 72284C | `gRenderCritSec` | `Sexy::CritSect` | 24 | ImageFont::DrawStringEx 的临界区，防止多个线程同时用它的 gRenderCommandPool |
| 722864 | `mStaticImage` | `Sexy::Image` | 56 | GraphicsState 的静态成员：Graphics 没有指定目标图片时使用的空图片 |
| 72289C | `White` | `Sexy::Color` | 16 | Color 的静态成员：不透明的白色 (255, 255, 255) |
| 7228AC | `Black` | `Sexy::Color` | 16 | Color 的静态成员：不透明的黑色 (0, 0, 0) |
| 7228C0 | `gRenderCommandPool` | `RenderCommand[4096]` | 229376 | ImageFont::DrawStringEx 的绘制命令池（4096 项），每个字的每层字体占一条 |
| 75A8C0 | `gPerfRecordVector` | `std::vector<PerfRecord>` | 16 | 性能统计的计时记录（名称、时刻、开始或结束）；本版没有计时项，恒为空 |
| 75A8D0 | `gPerfInfoSet` | `PerfInfoSet` | 12 | 性能统计的各项汇总（次数、时长），按名称排序；本版没有计时项，恒为空 |
| 75A8DC | `gStringToIntMap` | `StringToIntMap` | 12 | 调试可调数值（ModVal）的枚举名与整数对照表；没有使用 |
| 75A8E8 | `gSexyAllocMap` | `SexyAllocMap` | 36 | 内存泄漏检查的分配记录（地址对应大小、文件、行号）；本版不记录，恒为空 |
| 75A90C | `gLocaleObject` | `std::locale` | 4 | 数字格式的 locale 对象，默认 English_United States，由 SetNumberLocale 更换 |
| 75A910 | `gCommonMTRand` | `Sexy::MTRand` | 2500 | 全局随机数发生器（梅森旋转算法），Rand() 都用它 |
| 75B2D4 | `gSexyCache` | `Sexy::SexyCache` | 56 | 与外部缓存程序 SexyCache.exe 的连接（共享内存）；该程序没运行或没开调试键时不使用 |
| 75B30C | `gLocaleNumPunct` | `const std::numpunct<char>*` | 4 | gLocaleObject 的数字标点信息（千分位符号和分组），CommaSeperate 使用 |
| 75B310 | `mSubmitReportTransfer` | `Sexy::HTTPTransfer` | 256 | 把崩溃报告发送到 mSubmitHost 的 HTTP 传输对象 |
| 75B410 | `gPakInterfaceStat` | `PakInterface` | 28 | 资源包接口对象，管理 main.pak 里的文件；gPakInterface 指向它 |
| 75B430 | `gSmallPrimes` | `BigInt[53]` | 1060 | 3～251 的质数表（53 项，大整数 BigInt）；没有使用 |
| 75B854 | `aDepthCount` | `int` | 4 | WidgetContainer::SysColorChangedAll 的静态变量：有子控件的容器每执行一次加 1；没有其他用途；`Sexy::WidgetContainer::SysColorChangedAll` 内的静态变量 |
| 75B858 | `_Stinit` | `int` | 4 | std::basic_filebuf\<char>::_Init 的静态变量：字符编码转换的初始状态，恒为 0；`std::basic_filebuf<char,std::char_traits<char> >::_Init` 内的静态变量 |
| 75B85C | `aGetFileVersionInfoSizeFunc` | `function*` | 4 | SexyAppBase::GetProductVersion 的静态变量：version.dll 的 GetFileVersionInfoSizeA 函数指针；`Sexy::SexyAppBase::GetProductVersion` 内的静态变量 |
| 75B860 | `aGetFileVersionInfoFunc` | `function*` | 4 | SexyAppBase::GetProductVersion 的静态变量：version.dll 的 GetFileVersionInfoA 函数指针；`Sexy::SexyAppBase::GetProductVersion` 内的静态变量 |
| 75B864 | `aVerQueryValueFunc` | `function*` | 4 | SexyAppBase::GetProductVersion 的静态变量：version.dll 的 VerQueryValueA 函数指针；`Sexy::SexyAppBase::GetProductVersion` 内的静态变量 |
| 75B868 | `aRetryTick` | `unsigned long` | 4 | SexyAppBase::Redraw 的静态变量：上次重新初始化显示的时刻（毫秒）；窗口未激活时隔 1 秒重试；`Sexy::SexyAppBase::Redraw` 内的静态变量 |
| 75B86C | `aLastTick` | `unsigned long` | 4 | CalculateDemoTimeLeft 的静态变量：上次刷新录像剩余时间的时刻（毫秒），约每秒刷新；`CalculateDemoTimeLeft` 内的静态变量 |
| 75B870 | `aPeriodicTick` | `unsigned long` | 4 | SexyAppBase::DrawDirtyStuff 的静态变量：每隔 1 秒记下的时刻（毫秒）；没有其他用途；`Sexy::SexyAppBase::DrawDirtyStuff` 内的静态变量 |
| 75B874 | `gCreated` | `bool` | 1 | ScreenSaverWindowProc 的静态变量：是否已处理过窗口创建消息；`ScreenSaverWindowProc` 内的静态变量 |
| 75B878 | `gMouseMoveCount` | `int` | 4 | ScreenSaverWindowProc 的静态变量：鼠标移动次数，满 4 次才退出屏保；`ScreenSaverWindowProc` 内的静态变量 |
| 75B87C | `gLastMouseX` | `int` | 4 | ScreenSaverWindowProc 的静态变量：上次的鼠标横坐标（像素），用来判断是否移动；`ScreenSaverWindowProc` 内的静态变量 |
| 75B880 | `gLastMouseY` | `int` | 4 | ScreenSaverWindowProc 的静态变量：上次的鼠标纵坐标（像素），用来判断是否移动；`ScreenSaverWindowProc` 内的静态变量 |
| 75B884 | `gClosed` | `bool` | 1 | ScreenSaverWindowProc 的静态变量：屏保是否正在关闭或输入密码；为真时不处理消息；`ScreenSaverWindowProc` 内的静态变量 |
| 75B888 | `aPasswordFunc` | `function*` | 4 | ScreenSaverWindowProc 的静态变量：PASSWORD.CPL 的验证屏保密码函数（只用于 Win9x）；`ScreenSaverWindowProc` 内的静态变量 |
| 75B89C | `haveInited` | `bool` | 1 | GetBestTextureDimensions 的静态变量：aGoodTextureSize 表是否已算好；`GetBestTextureDimensions` 内的静态变量 |
| 75B89D | `is98Mill` | `bool` | 1 | CheckFor98Mill 的静态变量：系统是否为 Windows 95、98 或 Me；`Sexy::CheckFor98Mill` 内的静态变量 |
| 75B89E | `isVista` | `bool` | 1 | CheckForVista 的静态变量：系统主版本号是否至少为 6（Vista 以上）；`Sexy::CheckForVista` 内的静态变量 |
| 75B8A0 | `fJ2K_getVersion` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 取版本号的函数指针（须不低于 0x120000）；`GetJPEG2000Image` 内的静态变量 |
| 75B8A4 | `fJ2K_Unlock` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 输入注册码的函数指针；`GetJPEG2000Image` 内的静态变量 |
| 75B8A8 | `fJ2K_OpenCustom` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 用自定义读取回调打开图片的函数指针；`GetJPEG2000Image` 内的静态变量 |
| 75B8AC | `fJ2K_OpenFile` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 按文件名打开图片的函数指针；没有调用；`GetJPEG2000Image` 内的静态变量 |
| 75B8B0 | `fJ2K_Close` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 关闭图片的函数指针；`GetJPEG2000Image` 内的静态变量 |
| 75B8B4 | `fJ2K_GetInfo` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 取图片宽、高、分量数的函数指针；`GetJPEG2000Image` 内的静态变量 |
| 75B8B8 | `fJ2K_GetResolutionDimensions` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 取指定分辨率层宽高的函数指针（用第 0 层）；`GetJPEG2000Image` 内的静态变量 |
| 75B8BC | `fJ2K_Decode` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 解码图片的函数指针（每像素 4 字节）；`GetJPEG2000Image` 内的静态变量 |
| 75B8C0 | `fJ2K_getLastError` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 取最后错误码的函数指针；`GetJPEG2000Image` 内的静态变量 |
| 75B8C4 | `fJ2K_getErrorStr` | `function*` | 4 | GetJPEG2000Image 的静态变量：j2k-codec.dll 由错误码取说明文字的函数指针；`GetJPEG2000Image` 内的静态变量 |
| 75B8C8 | `aMap` | `WindowMap` | 12 | ChangeDisplayWindowEnumProc 的静态变量：全屏前各窗口的位置，恢复分辨率后还原；`ChangeDisplayWindowEnumProc` 内的静态变量 |
| 75B8D4 | `aMap` | `std::map<int,int>` | 12 | GetIdByVariable 的静态变量：由资源的值（图片、字体指针或音效编号）查 ResourceId 的对照表；`GetIdByVariable` 内的静态变量 |
| 75B8E0 | `aGoodTextureSize` | `int[1024]` | 4096 | GetBestTextureDimensions 的静态表：下标为图片边长（0～1023），值为贴图分块边长；`GetBestTextureDimensions` 内的静态变量 |
| 75C8E0 | `aColor` | `Sexy::Color` | 16 | Widget::GetColor 的静态变量：颜色下标超出范围时返回的默认颜色（黑色）；`Sexy::Widget::GetColor` 内的静态变量 |
| 75C8F0 | `$S1` | `unsigned int` | 4 | 函数内静态变量的「已初始化」标志；`Sexy::Widget::GetColor` 内的静态变量 |
| 75C8F4 | `$S1` | `unsigned int` | 4 | 函数内静态变量的「已初始化」标志；`ChangeDisplayWindowEnumProc` 内的静态变量 |
| 75C8F8 | `$S2` | `unsigned int` | 4 | 函数内静态变量的「已初始化」标志；`GetIdByVariable` 内的静态变量 |
| 75C8FC | `aFont` | `Sexy::SysFont` | 32 | CalculateDemoTimeLeft 的静态变量：显示录像剩余时间的字体（Tahoma 8 磅）；`CalculateDemoTimeLeft` 内的静态变量 |
| 75C91C | `$S4` | `unsigned int` | 4 | 函数内静态变量的「已初始化」标志；`CalculateDemoTimeLeft` 内的静态变量 |
| 75C920 | `aFont` | `Sexy::SysFont` | 32 | FPSDrawCoords 的静态变量：显示鼠标坐标的字体（Tahoma 8 磅）；`FPSDrawCoords` 内的静态变量 |
| 75C940 | `$S3` | `unsigned int` | 4 | 函数内静态变量的「已初始化」标志；`FPSDrawCoords` 内的静态变量 |
| 75C944 | `aFont` | `Sexy::SysFont` | 32 | CalculateFPS 的静态变量：显示帧率的字体（Tahoma 8 磅）；`CalculateFPS` 内的静态变量 |
| 75C964 | `$S2` | `unsigned int` | 4 | 函数内静态变量的「已初始化」标志；`CalculateFPS` 内的静态变量 |
| 75C968 | `aTick` | `unsigned long` | 4 | SexyAppBase::Process 的静态变量：录像快进时上次绘制画面的时刻（毫秒），每秒绘制一次；`Sexy::SexyAppBase::Process` 内的静态变量 |
| 75C96C | `$S5` | `unsigned int` | 4 | 函数内静态变量的「已初始化」标志；`Sexy::SexyAppBase::Process` 内的静态变量 |

#### 变量：原版里的位置只是推定（3 个）

没有找到指向下面这些数据的地址，所以没有直接的证据说明原版的这些位置是什么。这不表示程序一定没有用到它们。左栏是在 ML7 里的地址。内容也不能帮助确认：在原版的文件里，3 个没有内容，要到程序启动时才设为 0。

| ML7 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 6A719C | `__@@_PchSym_@00@…` | `int` | 4 | 编译器为预编译头产生的符号；名字含有目标文件的路径，换一个构建文件夹就不同 |
| 6A9170 | `mPFPoints` | `const Sexy::Point*` | 4 | Graphics 的静态成员：PolyFill 正在填充的多边形的顶点数组，供排序和求边用 |
| 6A9FE4 | `gSampleString` | `const char*` | 4 | 首个调试可调数值（ModVal）的标识字符串；没有使用 |

### 资源指针

图片、声音、字体。

| 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 6A71A0 | `Sexy::SOUND_SHIELDHIT` | `int` | 4 | 声音编号：`sounds/shieldhit` |
| 6A71A4 | `Sexy::SOUND_PAUSE` | `int` | 4 | 声音编号：`sounds/pause` |
| 6A71A8 | `Sexy::IMAGE_TROPHY_HI_RES` | `Sexy::Image*` | 4 | 图片：`images/trophy_hi_res` |
| 6A71AC | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_ICEBALL` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_iceball` |
| 6A71B0 | `Sexy::IMAGE_POOL` | `Sexy::Image*` | 4 | 图片：`images/pool` |
| 6A71B4 | `Sexy::IMAGE_OPTIONS_CHECKBOX1` | `Sexy::Image*` | 4 | 图片：`images/options_checkbox1` |
| 6A71B8 | `Sexy::SOUND_GRASSSTEP` | `int` | 4 | 声音编号：`sounds/grassstep` |
| 6A71BC | `Sexy::IMAGE_DOOMSHROOM_EXPLOSION_BASE` | `Sexy::Image*` | 4 | 图片：`particles/DoomShroom_Explosion_Base` |
| 6A71C0 | `Sexy::IMAGE_BACKGROUND3` | `Sexy::Image*` | 4 | 图片：`images/background3` |
| 6A71C4 | `Sexy::SOUND_HATCHBACK_OPEN` | `int` | 4 | 声音编号：`sounds/hatchback_open` |
| 6A71C8 | `Sexy::IMAGE_TROPHY` | `Sexy::Image*` | 4 | 图片：`images/trophy` |
| 6A71CC | `Sexy::IMAGE_SHOVELBANK` | `Sexy::Image*` | 4 | 图片：`images/ShovelBank` |
| 6A71D0 | `Sexy::IMAGE_FERTILIZER` | `Sexy::Image*` | 4 | 图片：`images/Fertilizer` |
| 6A71D4 | `Sexy::IMAGE_BACKGROUND6_GAMEOVER_MASK` | `Sexy::Image*` | 4 | 图片：`images/background6_gameover_mask` |
| 6A71D8 | `Sexy::SOUND_CRAZYDAVESCREAM` | `int` | 4 | 声音编号：`sounds/crazydavescream` |
| 6A71DC | `Sexy::IMAGE_IMITATERSEEDDISABLED` | `Sexy::Image*` | 4 | 图片：`images/ImitaterSeedDisabled` |
| 6A71E0 | `Sexy::IMAGE_STORE_PRICETAG` | `Sexy::Image*` | 4 | 图片：`images/Store_PriceTag` |
| 6A71E4 | `Sexy::IMAGE_REANIM_ZOMBIE_JACKBOX_OUTERARM_LOWER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_jackbox_outerarm_lower2` |
| 6A71E8 | `Sexy::IMAGE_PACKET_PLANTS` | `Sexy::Image*` | 4 | 图片：`images/packet_plants` |
| 6A71EC | `Sexy::SOUND_PLANT` | `int` | 4 | 声音编号：`sounds/plant` |
| 6A71F0 | `Sexy::IMAGE_REANIM_ZOMBIE_IMP_ARM1_BONE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_imp_arm1_bone` |
| 6A71F4 | `Sexy::IMAGE_ZOMBIE_NOTE2` | `Sexy::Image*` | 4 | 图片：`images/ZombieNoteBlack2` |
| 6A71F8 | `Sexy::IMAGE_REANIM_CREDITS_FOGMACHINE` | `Sexy::Image*` | 4 | 图片：`reanim/Credits_fogmachine` |
| 6A71FC | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_HEAD_DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_head_damage2` |
| 6A7200 | `Sexy::IMAGE_REANIM_TALLNUT_CRACKED1` | `Sexy::Image*` | 4 | 图片：`reanim/Tallnut_cracked1` |
| 6A7204 | `Sexy::IMAGE_COBCANNON_TARGET` | `Sexy::Image*` | 4 | 图片：`images/CobCannon_target` |
| 6A7208 | `Sexy::SOUND_ZOMBAQUARIUM_DIE` | `int` | 4 | 声音编号：`sounds/zombaquarium_die` |
| 6A720C | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_JAW_DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_jaw_damage2` |
| 6A7210 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_CHALLENGES_HIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_Challenges_Highlight` |
| 6A7214 | `Sexy::IMAGE_BACKGROUND4_GAMEOVER_MASK` | `Sexy::Image*` | 4 | 图片：`images/background4_gameover_mask` |
| 6A7218 | `Sexy::IMAGE_REANIM_ZOMBIE_HEAD_SUNGLASSES4` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_head_sunglasses4` |
| 6A721C | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_OUTERARM_HAND_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_outerarm_hand_damage1` |
| 6A7220 | `Sexy::IMAGE_CRATER_FADING` | `Sexy::Image*` | 4 | 图片：`images/crater_fading` |
| 6A7224 | `Sexy::FONT_BRIANNETOD16` | `Sexy::Font*` | 4 | 字体：`data/BrianneTod16.txt` |
| 6A7228 | `Sexy::SOUND_HYDRAULIC_SHORT` | `int` | 4 | 声音编号：`sounds/hydraulic_short` |
| 6A722C | `Sexy::SOUND_BASKETBALL` | `int` | 4 | 声音编号：`sounds/basketball` |
| 6A7230 | `Sexy::SOUND_HATCHBACK_CLOSE` | `int` | 4 | 声音编号：`sounds/hatchback_close` |
| 6A7234 | `Sexy::IMAGE_REANIM_CRAZYDAVE_MOUTH4` | `Sexy::Image*` | 4 | 图片：`reanim/CrazyDave_Mouth4` |
| 6A7238 | `Sexy::IMAGE_COBCANNON_POPCORN` | `Sexy::Image*` | 4 | 图片：`images/CobCannon_popcorn` |
| 6A723C | `Sexy::IMAGE_TOMBSTONES` | `Sexy::Image*` | 4 | 图片：`images/Tombstones` |
| 6A7240 | `Sexy::IMAGE_REANIM_WALLNUT_BODY` | `Sexy::Image*` | 4 | 图片：`reanim/Wallnut_body` |
| 6A7244 | `Sexy::IMAGE_REANIM_ZOMBIE_ZAMBONI_2_DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_zamboni_2_damage2` |
| 6A7248 | `Sexy::FONT_DWARVENTODCRAFT18BRIGHTGREENINSET` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft18BrightGreenInset.txt` |
| 6A724C | `Sexy::IMAGE_WAVESIDE` | `Sexy::Image*` | 4 | 图片：`images/waveside` |
| 6A7250 | `Sexy::IMAGE_REANIM_ZOMBIE_PAPER_LEFTARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_paper_leftarm_upper2` |
| 6A7254 | `Sexy::IMAGE_REANIM_ZOMBIE_CATAPULT_POLE_WITHBALL` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_catapult_pole_withball` |
| 6A7258 | `Sexy::IMAGE_BUTTON_RIGHT` | `Sexy::Image*` | 4 | 图片：`images/button_right` |
| 6A725C | `Sexy::IMAGE_STORE_TREEOFWISDOMICON` | `Sexy::Image*` | 4 | 图片：`images/Store_TreeOfWisdomIcon` |
| 6A7260 | `Sexy::IMAGE_ZOMBIEIMPHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieImpHead` |
| 6A7264 | `Sexy::IMAGE_ZOMBIEBALLOONHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieBalloonHead` |
| 6A7268 | `Sexy::IMAGE_SELECTORSCREEN_QUIT2` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_Quit2` |
| 6A726C | `Sexy::IMAGE_BACKGROUND1_GAMEOVER_MASK` | `Sexy::Image*` | 4 | 图片：`images/background1_gameover_mask` |
| 6A7270 | `Sexy::IMAGE_REANIM_ZOMBIE_PAPER_PAPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_paper_paper2` |
| 6A7274 | `Sexy::SOUND_BOING` | `int` | 4 | 声音编号：`sounds/boing` |
| 6A7278 | `Sexy::IMAGE_SNOWFLAKES` | `Sexy::Image*` | 4 | 图片：`particles/snowflakes` |
| 6A727C | `Sexy::SOUND_LADDER_ZOMBIE` | `int` | 4 | 声音编号：`sounds/ladder_zombie` |
| 6A7280 | `Sexy::IMAGE_REANIM_ZOMBIE_DIGGER_HARDHAT2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_digger_hardhat2` |
| 6A7284 | `Sexy::IMAGE_REANIM_CORNPULT_BUTTER` | `Sexy::Image*` | 4 | 图片：`reanim/Cornpult_butter` |
| 6A7288 | `Sexy::SOUND_SUKHBIR2` | `int` | 4 | 声音编号：`sounds/sukhbir2` |
| 6A728C | `Sexy::SOUND_PUFF` | `int` | 4 | 声音编号：`sounds/puff` |
| 6A7290 | `Sexy::SOUND_DOLPHIN_APPEARS` | `int` | 4 | 声音编号：`sounds/dolphin_appears` |
| 6A7294 | `Sexy::IMAGE_REANIM_CRAZYDAVE_MOUTH6` | `Sexy::Image*` | 4 | 图片：`reanim/CrazyDave_Mouth6` |
| 6A7298 | `Sexy::IMAGE_SOD3ROW` | `Sexy::Image*` | 4 | 图片：`images/sod3row` |
| 6A729C | `Sexy::IMAGE_SELECTORSCREEN_ALMANACHIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_AlmanacHighlight` |
| 6A72A0 | `Sexy::IMAGE_BUTTON_LEFT` | `Sexy::Image*` | 4 | 图片：`images/button_left` |
| 6A72A4 | `Sexy::IMAGE_ZOMBIE_FINAL_NOTE` | `Sexy::Image*` | 4 | 图片：`images/ZombieFinalNoteBlack` |
| 6A72A8 | `Sexy::SOUND_CERAMIC` | `int` | 4 | 声音编号：`sounds/ceramic` |
| 6A72AC | `Sexy::IMAGE_ZEN_GOLDTOOLRETICLE` | `Sexy::Image*` | 4 | 图片：`images/Zen_GoldToolReticle` |
| 6A72B0 | `Sexy::IMAGE_STORE_SPEECHBUBBLE` | `Sexy::Image*` | 4 | 图片：`images/Store_SpeechBubble` |
| 6A72B4 | `Sexy::IMAGE_ZOMBIE_NOTE4` | `Sexy::Image*` | 4 | 图片：`images/ZombieNoteBlack4` |
| 6A72B8 | `Sexy::SOUND_READYSETPLANT` | `int` | 4 | 声音编号：`sounds/readysetplant` |
| 6A72BC | `Sexy::IMAGE_REANIM_ZOMBIE_DANCER_INNERARM_HAND` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_dancer_innerarm_hand` |
| 6A72C0 | `Sexy::SOUND_PLASTICHIT2` | `int` | 4 | 声音编号：`sounds/plastichit2` |
| 6A72C4 | `Sexy::IMAGE_WATERINGCAN` | `Sexy::Image*` | 4 | 图片：`images/WateringCan` |
| 6A72C8 | `Sexy::IMAGE_CHALLENGE_WINDOW` | `Sexy::Image*` | 4 | 图片：`images/Challenge_Window` |
| 6A72CC | `Sexy::IMAGE_PINATA` | `Sexy::Image*` | 4 | 图片：`particles/pinata` |
| 6A72D0 | `Sexy::SOUND_EVILLAUGH` | `int` | 4 | 声音编号：`sounds/evillaugh` |
| 6A72D4 | `Sexy::SOUND_BOSSEXPLOSION` | `int` | 4 | 声音编号：`sounds/bossexplosion` |
| 6A72D8 | `Sexy::FONT_TINYBOLD` | `Sexy::Font*` | 4 | 字体：`data/Pix118Bold.txt` |
| 6A72DC | `Sexy::SOUND_GROAN5` | `int` | 4 | 声音编号：`sounds/groan5` |
| 6A72E0 | `Sexy::IMAGE_SELECTORSCREEN_STORE` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_Store` |
| 6A72E4 | `Sexy::IMAGE_REANIM_SUNFLOWER_HEAD_SING3` | `Sexy::Image*` | 4 | 图片：`reanim/SunFlower_head_sing3` |
| 6A72E8 | `Sexy::IMAGE_SEEDPACKETSILHOUETTE` | `Sexy::Image*` | 4 | 图片：`images/SeedPacketSilhouette` |
| 6A72EC | `Sexy::FONT_DWARVENTODCRAFT15` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft15.txt` |
| 6A72F0 | `Sexy::SOUND_POTATO_MINE` | `int` | 4 | 声音编号：`sounds/potato_mine` |
| 6A72F4 | `Sexy::IMAGE_ZOMBIE_BOSS_ICEBALL_GROUNDPARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/Zombie_boss_iceball_groundparticles` |
| 6A72F8 | `Sexy::IMAGE_REANIM_ZOMBIE_CATAPULT_BASKETBALL` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_catapult_basketball` |
| 6A72FC | `Sexy::IMAGE_REANIM_WALLNUT_CRACKED1` | `Sexy::Image*` | 4 | 图片：`reanim/Wallnut_cracked1` |
| 6A7300 | `Sexy::IMAGE_REANIM_COIN_SILVER_DOLLAR` | `Sexy::Image*` | 4 | 图片：`reanim/Coin_silver_dollar` |
| 6A7304 | `Sexy::SOUND_GRAVEBUSTERCHOMP` | `int` | 4 | 声音编号：`sounds/gravebusterchomp` |
| 6A7308 | `Sexy::IMAGE_REANIM_WINTERMELON_PROJECTILE` | `Sexy::Image*` | 4 | 图片：`reanim/WinterMelon_projectile` |
| 6A730C | `Sexy::IMAGE_REANIM_ZOMBIE_YETI_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_yeti_outerarm_upper2` |
| 6A7310 | `Sexy::IMAGE_DIALOG_BIGBOTTOMMIDDLE` | `Sexy::Image*` | 4 | 图片：`images/dialog_bigbottommiddle` |
| 6A7314 | `Sexy::FONT_DWARVENTODCRAFT18` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft18.txt` |
| 6A7318 | `Sexy::IMAGE_BACKGROUND2_GAMEOVER_INTERIOR_OVERLAY` | `Sexy::Image*` | 4 | 图片：`images/background2_gameover_interior_overlay` |
| 6A731C | `Sexy::IMAGE_ZOMBIEDOLPHINRIDERHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieDolphinRiderHead` |
| 6A7320 | `Sexy::IMAGE_ICON_POOLCLEANER` | `Sexy::Image*` | 4 | 图片：`images/icon_poolcleaner` |
| 6A7324 | `Sexy::SOUND_RVTHROW` | `int` | 4 | 声音编号：`sounds/RVthrow` |
| 6A7328 | `Sexy::SOUND_ROLL_IN` | `int` | 4 | 声音编号：`sounds/roll_in` |
| 6A732C | `Sexy::SOUND_MONEYFALLS` | `int` | 4 | 声音编号：`sounds/moneyfalls` |
| 6A7330 | `Sexy::IMAGE_REANIM_ZOMBIE_BUCKET3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_bucket3` |
| 6A7334 | `Sexy::IMAGE_OPTIONS_MENUBACK` | `Sexy::Image*` | 4 | 图片：`images/options_menuback` |
| 6A7338 | `Sexy::IMAGE_CREDITS_PLAYBUTTON` | `Sexy::Image*` | 4 | 图片：`images/Credits_PlayButton` |
| 6A733C | `Sexy::SOUND_COIN` | `int` | 4 | 声音编号：`sounds/coin` |
| 6A7340 | `Sexy::IMAGE_BACKGROUND1UNSODDED` | `Sexy::Image*` | 4 | 图片：`images/background1unsodded` |
| 6A7344 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_VASEBREAKER_HIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_Vasebreaker_Highlight` |
| 6A7348 | `Sexy::SOUND_THROW2` | `int` | 4 | 声音编号：`sounds/throw2` |
| 6A734C | `Sexy::SOUND_SUKHBIR4` | `int` | 4 | 声音编号：`sounds/sukhbir4` |
| 6A7350 | `Sexy::IMAGE_REANIM_ZOMBIE_ZAMBONI_1_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_zamboni_1_damage1` |
| 6A7354 | `Sexy::SOUND_PORTAL` | `int` | 4 | 声音编号：`sounds/portal` |
| 6A7358 | `Sexy::IMAGE_PLANTSHADOW2` | `Sexy::Image*` | 4 | 图片：`images/plantshadow2` |
| 6A735C | `Sexy::IMAGE_DIALOG_TOPRIGHT` | `Sexy::Image*` | 4 | 图片：`images/dialog_topright` |
| 6A7360 | `Sexy::SOUND_NEWSPAPER_RARRGH2` | `int` | 4 | 声音编号：`sounds/newspaper_rarrgh2` |
| 6A7364 | `Sexy::IMAGE_ZOMBIE_BOSS_FIREBALL_GROUNDPARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/Zombie_boss_fireball_groundparticles` |
| 6A7368 | `Sexy::IMAGE_SHOVEL_HI_RES` | `Sexy::Image*` | 4 | 图片：`images/shovel_hi_res` |
| 6A736C | `Sexy::SOUND_BUTTER` | `int` | 4 | 声音编号：`sounds/butter` |
| 6A7370 | `Sexy::SOUND_LOSEMUSIC` | `int` | 4 | 声音编号：`sounds/losemusic` |
| 6A7374 | `Sexy::SOUND_BUGSPRAY` | `int` | 4 | 声音编号：`sounds/bugspray` |
| 6A7378 | `Sexy::IMAGE_TREEFOOD` | `Sexy::Image*` | 4 | 图片：`images/TreeFood` |
| 6A737C | `Sexy::IMAGE_REANIM_ZOMBIE_FOOTBALL_HELMET2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_football_helmet2` |
| 6A7380 | `Sexy::IMAGE_IMITATERSEED` | `Sexy::Image*` | 4 | 图片：`images/ImitaterSeed` |
| 6A7384 | `Sexy::FONT_CONTINUUMBOLD14` | `Sexy::Font*` | 4 | 字体：`data/ContinuumBold14.txt` |
| 6A7388 | `Sexy::IMAGE_STORE_AQUARIUMGARDENICON` | `Sexy::Image*` | 4 | 图片：`images/Store_AquariumGardenIcon` |
| 6A738C | `Sexy::IMAGE_REANIM_ZOMBIE_ZAMBONI_2_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_zamboni_2_damage1` |
| 6A7390 | `Sexy::SOUND_SQUASH_HMM2` | `int` | 4 | 声音编号：`sounds/squash_hmm2` |
| 6A7394 | `Sexy::IMAGE_ZOMBIEYETIHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieYetiHead` |
| 6A7398 | `Sexy::IMAGE_REANIM_ZOMBIE_SCREENDOOR1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_screendoor1` |
| 6A739C | `Sexy::IMAGE_BUTTON_DOWN_LEFT` | `Sexy::Image*` | 4 | 图片：`images/button_down_left` |
| 6A73A0 | `Sexy::SOUND_SQUASH_HMM` | `int` | 4 | 声音编号：`sounds/squash_hmm` |
| 6A73A4 | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_BODY1_3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_body1_3` |
| 6A73A8 | `Sexy::IMAGE_REANIM_GARLIC_BODY3` | `Sexy::Image*` | 4 | 图片：`reanim/Garlic_body3` |
| 6A73AC | `Sexy::SOUND_SLOT_MACHINE` | `int` | 4 | 声音编号：`sounds/slotmachine` |
| 6A73B0 | `Sexy::IMAGE_REANIM_ZOMBIE_OUTERARM_HAND` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_outerarm_hand` |
| 6A73B4 | `Sexy::IMAGE_REANIM_ZOMBIE_DOLPHINRIDER_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_dolphinrider_outerarm_upper2` |
| 6A73B8 | `Sexy::IMAGE_REANIM_ZOMBIE_BUCKET1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_bucket1` |
| 6A73BC | `Sexy::IMAGE_MELONPULT_PARTICLES` | `Sexy::Image*` | 4 | 图片：`images/Melonpult_particles` |
| 6A73C0 | `Sexy::IMAGE_STORE_PREVBUTTONDISABLED` | `Sexy::Image*` | 4 | 图片：`images/Store_PrevButtonDisabled` |
| 6A73C4 | `Sexy::SOUND_POOL_CLEANER` | `int` | 4 | 声音编号：`sounds/pool_cleaner` |
| 6A73C8 | `Sexy::IMAGE_CONVEYORBELT` | `Sexy::Image*` | 4 | 图片：`images/ConveyorBelt` |
| 6A73CC | `Sexy::IMAGE_ALMANAC_GROUNDNIGHTPOOL` | `Sexy::Image*` | 4 | 图片：`images/Almanac_GroundNightPool` |
| 6A73D0 | `Sexy::IMAGE_WALLNUTPARTICLESLARGE` | `Sexy::Image*` | 4 | 图片：`particles/wallnutparticleslarge` |
| 6A73D4 | `Sexy::IMAGE_ZOMBIE_NOTE_HELP` | `Sexy::Image*` | 4 | 图片：`images/ZombieNoteHelpBlack` |
| 6A73D8 | `Sexy::IMAGE_ZOMBIE_NOTE1` | `Sexy::Image*` | 4 | 图片：`images/ZombieNoteBlack1` |
| 6A73DC | `Sexy::IMAGE_STORE_HATCHBACKOPEN` | `Sexy::Image*` | 4 | 图片：`images/Store_HatchbackOpen` |
| 6A73E0 | `Sexy::IMAGE_SEEDS` | `Sexy::Image*` | 4 | 图片：`images/seeds` |
| 6A73E4 | `Sexy::IMAGE_REANIM_ZOMBIE_CONE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_cone2` |
| 6A73E8 | `Sexy::IMAGE_POTATOMINE_PARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/potatomine_particles` |
| 6A73EC | `Sexy::SOUND_IMP2` | `int` | 4 | 声音编号：`sounds/imp2` |
| 6A73F0 | `Sexy::IMAGE_REANIM_ZOMBIE_DIGGER_PICKAXE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_digger_pickaxe` |
| 6A73F4 | `Sexy::IMAGE_ALMANAC_INDEXBUTTONHIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/Almanac_IndexButtonHighlight` |
| 6A73F8 | `Sexy::SOUND_YUCK2` | `int` | 4 | 声音编号：`sounds/yuck2` |
| 6A73FC | `Sexy::IMAGE_ALMANAC_INDEXBUTTON` | `Sexy::Image*` | 4 | 图片：`images/Almanac_IndexButton` |
| 6A7400 | `Sexy::IMAGE_REANIM_ZOMBIE_CATAPULT_POLE_DAMAGE_WITHBALL` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_catapult_pole_damage_withball` |
| 6A7404 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_KEY_SHADOW` | `Sexy::Image*` | 4 | 图片：`reanim/Selectorscreen_key_shadow` |
| 6A7408 | `Sexy::IMAGE_PROJECTILESNOWPEA` | `Sexy::Image*` | 4 | 图片：`images/projectilesnowpea` |
| 6A740C | `Sexy::IMAGE_AWARDPICKUPGLOW` | `Sexy::Image*` | 4 | 图片：`particles/AwardPickupGlow` |
| 6A7410 | `Sexy::IMAGE_WALLNUT_BOWLINGSTRIPE` | `Sexy::Image*` | 4 | 图片：`images/Wallnut_bowlingstripe` |
| 6A7414 | `Sexy::SOUND_PLANT_WATER` | `int` | 4 | 声音编号：`sounds/plant_water` |
| 6A7418 | `Sexy::IMAGE_POOL_CAUSTIC_EFFECT` | `Sexy::Image*` | 4 | 图片：`images/pool_caustic_effect` |
| 6A741C | `Sexy::IMAGE_DIALOG_HEADER` | `Sexy::Image*` | 4 | 图片：`images/dialog_header` |
| 6A7420 | `Sexy::IMAGE_ZOMBIE_BOBSLED1` | `Sexy::Image*` | 4 | 图片：`images/Zombie_bobsled1` |
| 6A7424 | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_OUTERARM_HAND_DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_outerarm_hand_damage2` |
| 6A7428 | `Sexy::IMAGE_ZAMBONISMOKE` | `Sexy::Image*` | 4 | 图片：`particles/ZamboniSmoke` |
| 6A742C | `Sexy::IMAGE_SELECTORSCREEN_ZENGARDEN` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_ZenGarden` |
| 6A7430 | `Sexy::IMAGE_SEEDPACKET_LARGER` | `Sexy::Image*` | 4 | 图片：`images/SeedPacket_Larger` |
| 6A7434 | `Sexy::IMAGE_STORE_FIRSTAIDWALLNUTICON` | `Sexy::Image*` | 4 | 图片：`images/Store_FirstAidWallnutIcon` |
| 6A7438 | `Sexy::SOUND_JACK_SURPRISE` | `int` | 4 | 声音编号：`sounds/jack_surprise` |
| 6A743C | `Sexy::IMAGE_PHONOGRAPH` | `Sexy::Image*` | 4 | 图片：`images/Phonograph` |
| 6A7440 | `Sexy::IMAGE_BACKGROUND5_GAMEOVER_MASK` | `Sexy::Image*` | 4 | 图片：`images/background5_gameover_mask` |
| 6A7444 | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_FOOT_DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_foot_damage2` |
| 6A7448 | `Sexy::IMAGE_FLAGMETER` | `Sexy::Image*` | 4 | 图片：`images/FlagMeter` |
| 6A744C | `Sexy::IMAGE_BUG_SPRAY` | `Sexy::Image*` | 4 | 图片：`images/bug_spray` |
| 6A7450 | `Sexy::IMAGE_AWARDSCREEN_BACK` | `Sexy::Image*` | 4 | 图片：`images/AwardScreen_Back` |
| 6A7454 | `Sexy::SOUND_TAPGLASS` | `int` | 4 | 声音编号：`sounds/tapglass` |
| 6A7458 | `Sexy::SOUND_IGNITE` | `int` | 4 | 声音编号：`sounds/ignite` |
| 6A745C | `Sexy::IMAGE_REANIM_ZOMBIE_IMP_ARM2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_imp_arm2` |
| 6A7460 | `Sexy::IMAGE_SEEDCHOOSER_BACKGROUND` | `Sexy::Image*` | 4 | 图片：`images/SeedChooser_BackGround` |
| 6A7464 | `Sexy::IMAGE_REANIM_ZOMBIE_PAPER_PAPER3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_paper_paper3` |
| 6A7468 | `Sexy::IMAGE_REANIM_STINKY_TURN3` | `Sexy::Image*` | 4 | 图片：`reanim/Stinky_turn3` |
| 6A746C | `Sexy::IMAGE_AQUARIUM1` | `Sexy::Image*` | 4 | 图片：`images/aquarium1` |
| 6A7470 | `Sexy::SOUND_CRAZYDAVESHORT1` | `int` | 4 | 声音编号：`sounds/crazydaveshort1` |
| 6A7474 | `Sexy::IMAGE_SUNFLOWER_TROPHY` | `Sexy::Image*` | 4 | 图片：`images/Sunflower_trophy` |
| 6A7478 | `Sexy::IMAGE_REANIM_ZOMBIE_MUSTACHE3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_mustache3` |
| 6A747C | `Sexy::IMAGE_FLAGMETERLEVELPROGRESS` | `Sexy::Image*` | 4 | 图片：`images/FlagMeterLevelProgress` |
| 6A7480 | `Sexy::IMAGE_BACKGROUND3_GAMEOVER_MASK` | `Sexy::Image*` | 4 | 图片：`images/background3_gameover_mask` |
| 6A7484 | `Sexy::IMAGE_WHITEWATER_SHADOW` | `Sexy::Image*` | 4 | 图片：`images/whitewater_shadow` |
| 6A7488 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_STARTADVENTURE_HIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_StartAdventure_Highlight` |
| 6A748C | `Sexy::IMAGE_POOL_BASE_NIGHT` | `Sexy::Image*` | 4 | 图片：`images/pool_base_night` |
| 6A7490 | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_OUTERARM_LOWER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_outerarm_lower2` |
| 6A7494 | `Sexy::IMAGE_REANIM_ZOMBIE_FOOTBALL_LEFTARM_HAND` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_football_leftarm_hand` |
| 6A7498 | `Sexy::FONT_PICO129` | `Sexy::Font*` | 4 | 字体：`data/Pico129.txt` |
| 6A749C | `Sexy::IMAGE_REANIM_ZOMBIE_POLEVAULTER_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_polevaulter_outerarm_upper2` |
| 6A74A0 | `Sexy::IMAGE_STORE_CARCLOSED` | `Sexy::Image*` | 4 | 图片：`images/Store_CarClosed` |
| 6A74A4 | `Sexy::IMAGE_ALMANAC_PLANTCARD` | `Sexy::Image*` | 4 | 图片：`images/Almanac_PlantCard` |
| 6A74A8 | `Sexy::SOUND_SWING` | `int` | 4 | 声音编号：`sounds/swing` |
| 6A74AC | `Sexy::SOUND_PLANTGROW` | `int` | 4 | 声音编号：`sounds/plantgrow` |
| 6A74B0 | `Sexy::FONT_HOUSEOFTERROR16` | `Sexy::Font*` | 4 | 字体：`data/HouseofTerror16.txt` |
| 6A74B4 | `Sexy::IMAGE_LOCK_OPEN` | `Sexy::Image*` | 4 | 图片：`images/lock_open` |
| 6A74B8 | `Sexy::IMAGE_REANIM_GARLIC_BODY2` | `Sexy::Image*` | 4 | 图片：`reanim/Garlic_body2` |
| 6A74BC | `Sexy::SOUND_MELONIMPACT` | `int` | 4 | 声音编号：`sounds/melonimpact` |
| 6A74C0 | `Sexy::IMAGE_REANIM_ZOMBIE_SNORKLE_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_snorkle_outerarm_upper2` |
| 6A74C4 | `Sexy::SOUND_PHONOGRAPH` | `int` | 4 | 声音编号：`sounds/phonograph` |
| 6A74C8 | `Sexy::IMAGE_REANIM_ZOMBIE_DIGGER_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_digger_outerarm_upper2` |
| 6A74CC | `Sexy::IMAGE_DIALOG_TOPLEFT` | `Sexy::Image*` | 4 | 图片：`images/dialog_topleft` |
| 6A74D0 | `Sexy::IMAGE_DIALOG_BIGBOTTOMLEFT` | `Sexy::Image*` | 4 | 图片：`images/dialog_bigbottomleft` |
| 6A74D4 | `Sexy::IMAGE_TITLESCREEN` | `Sexy::Image*` | 4 | 图片：`images/titlescreen` |
| 6A74D8 | `Sexy::SOUND_CHOMP` | `int` | 4 | 声音编号：`sounds/chomp` |
| 6A74DC | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_DUCKXING` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_duckxing` |
| 6A74E0 | `Sexy::IMAGE_REANIM_SODROLLCAP` | `Sexy::Image*` | 4 | 图片：`reanim/SodRollCap` |
| 6A74E4 | `Sexy::SOUND_HUGE_WAVE` | `int` | 4 | 声音编号：`sounds/hugewave` |
| 6A74E8 | `Sexy::IMAGE_ZOMBIEFOOTBALLHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieFootballHead` |
| 6A74EC | `Sexy::IMAGE_WATERINGCANGOLD` | `Sexy::Image*` | 4 | 图片：`images/WateringCanGold` |
| 6A74F0 | `Sexy::SOUND_CRAZYDAVEEXTRALONG2` | `int` | 4 | 声音编号：`sounds/crazydaveextralong2` |
| 6A74F4 | `Sexy::IMAGE_REANIM_SUNFLOWER_HEAD_SING2` | `Sexy::Image*` | 4 | 图片：`reanim/SunFlower_head_sing2` |
| 6A74F8 | `Sexy::IMAGE_PROJECTILE_STAR` | `Sexy::Image*` | 4 | 图片：`images/Projectile_star` |
| 6A74FC | `Sexy::IMAGE_STORE_PACKETUPGRADE` | `Sexy::Image*` | 4 | 图片：`images/Store_PacketUpgrade` |
| 6A7500 | `Sexy::IMAGE_REANIM_ZOMBIE_POGO_STICKHANDS2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_pogo_stickhands2` |
| 6A7504 | `Sexy::IMAGE_REANIM_ZOMBIE_CONE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_cone1` |
| 6A7508 | `Sexy::IMAGE_REANIM_CRAZYDAVE_MOUTH1` | `Sexy::Image*` | 4 | 图片：`reanim/CrazyDave_Mouth1` |
| 6A750C | `Sexy::IMAGE_REANIM_SELECTORSCREEN_SURVIVAL_BUTTON` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_Survival_button` |
| 6A7510 | `Sexy::IMAGE_RAIN` | `Sexy::Image*` | 4 | 图片：`particles/Rain` |
| 6A7514 | `Sexy::IMAGE_FOG` | `Sexy::Image*` | 4 | 图片：`images/fog` |
| 6A7518 | `Sexy::SOUND_CHOMPSOFT` | `int` | 4 | 声音编号：`sounds/chompsoft` |
| 6A751C | `Sexy::IMAGE_SELECTORSCREEN_QUIT1` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_Quit1` |
| 6A7520 | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_ZOMBIE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_zombie` |
| 6A7524 | `Sexy::IMAGE_SEEDCHOOSER_IMITATERADDON` | `Sexy::Image*` | 4 | 图片：`images/SeedChooser_ImitaterAddOn` |
| 6A7528 | `Sexy::IMAGE_REANIM_ZOMBIE_DIGGER_HARDHAT3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_digger_hardhat3` |
| 6A752C | `Sexy::IMAGE_ALMANAC_GROUNDICE` | `Sexy::Image*` | 4 | 图片：`images/Almanac_GroundIce` |
| 6A7530 | `Sexy::SOUND_GARGANTUDEATH` | `int` | 4 | 声音编号：`sounds/gargantudeath` |
| 6A7534 | `Sexy::IMAGE_REANIM_ZOMBIE_POGO_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_pogo_outerarm_upper2` |
| 6A7538 | `Sexy::IMAGE_ZEN_WHEELBARROW` | `Sexy::Image*` | 4 | 图片：`images/Zen_WheelBarrow` |
| 6A753C | `Sexy::IMAGE_ZEN_NEED_ICONS` | `Sexy::Image*` | 4 | 图片：`images/zen_need_icons` |
| 6A7540 | `Sexy::IMAGE_CHOCOLATE` | `Sexy::Image*` | 4 | 图片：`images/Chocolate` |
| 6A7544 | `Sexy::SOUND_LOWGROAN2` | `int` | 4 | 声音编号：`sounds/lowgroan2` |
| 6A7548 | `Sexy::IMAGE_SELECTORSCREEN_ZENGARDENHIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_ZenGardenHighlight` |
| 6A754C | `Sexy::IMAGE_NIGHT_GRAVE_GRAPHIC` | `Sexy::Image*` | 4 | 图片：`images/Night_grave_graphic` |
| 6A7550 | `Sexy::SOUND_COFFEE` | `int` | 4 | 声音编号：`sounds/coffee` |
| 6A7554 | `Sexy::IMAGE_REANIM_WALLNUT_CRACKED2` | `Sexy::Image*` | 4 | 图片：`reanim/Wallnut_cracked2` |
| 6A7558 | `Sexy::IMAGE_REANIM_SUNFLOWER_HEAD_SING1` | `Sexy::Image*` | 4 | 图片：`reanim/SunFlower_head_sing1` |
| 6A755C | `Sexy::SOUND_FINALFANFARE` | `int` | 4 | 声音编号：`sounds/finalfanfare` |
| 6A7560 | `Sexy::IMAGE_STORE_CARCLOSED_NIGHT` | `Sexy::Image*` | 4 | 图片：`images/Store_CarClosed_Night` |
| 6A7564 | `Sexy::SOUND_KERNELPULT` | `int` | 4 | 声音编号：`sounds/kernelpult` |
| 6A7568 | `Sexy::IMAGE_BACKGROUND1_GAMEOVER_INTERIOR_OVERLAY` | `Sexy::Image*` | 4 | 图片：`images/background1_gameover_interior_overlay` |
| 6A756C | `Sexy::SOUND_VASE_BREAKING` | `int` | 4 | 声音编号：`sounds/vase_breaking` |
| 6A7570 | `Sexy::IMAGE_FOG_SOFTWARE` | `Sexy::Image*` | 4 | 图片：`images/fog_software` |
| 6A7574 | `Sexy::IMAGE_BACKGROUND4` | `Sexy::Image*` | 4 | 图片：`images/background4` |
| 6A7578 | `Sexy::SOUND_GARGANTUAR_THUMP` | `int` | 4 | 声音编号：`sounds/gargantuar_thump` |
| 6A757C | `Sexy::IMAGE_TACO` | `Sexy::Image*` | 4 | 图片：`images/Taco` |
| 6A7580 | `Sexy::SOUND_ZOMBIE_ENTERING_WATER` | `int` | 4 | 声音编号：`sounds/zombie_entering_water` |
| 6A7584 | `Sexy::SOUND_AWOOGA` | `int` | 4 | 声音编号：`sounds/awooga` |
| 6A7588 | `Sexy::SOUND_BUNGEE_SCREAM` | `int` | 4 | 声音编号：`sounds/bungee_scream` |
| 6A758C | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_OUTERARM_THUMB_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_outerarm_thumb_damage1` |
| 6A7590 | `Sexy::IMAGE_SELECTORSCREEN_OPTIONS1` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_Options1` |
| 6A7594 | `Sexy::SOUND_BUTTONCLICK` | `int` | 4 | 声音编号：`sounds/buttonclick` |
| 6A7598 | `Sexy::IMAGE_BACKGROUND_MUSHROOMGARDEN` | `Sexy::Image*` | 4 | 图片：`images/Background_MushroomGarden` |
| 6A759C | `Sexy::IMAGE_REANIM_ZOMBIE_LADDER_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_ladder_outerarm_upper2` |
| 6A75A0 | `Sexy::IMAGE_REANIM_ZOMBIE_CATAPULT_POLE_DAMAGE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_catapult_pole_damage` |
| 6A75A4 | `Sexy::IMAGE_ALMANAC_CLOSEBUTTONHIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/Almanac_CloseButtonHighlight` |
| 6A75A8 | `Sexy::SOUND_SUKHBIR3` | `int` | 4 | 声音编号：`sounds/sukhbir3` |
| 6A75AC | `Sexy::IMAGE_CHALLENGE_WINDOW_HIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/Challenge_Window_Highlight` |
| 6A75B0 | `Sexy::IMAGE_ZOMBIEPOLEVAULTERHEAD` | `Sexy::Image*` | 4 | 图片：`particles/zombiepolevaulterhead` |
| 6A75B4 | `Sexy::IMAGE_ZEN_NEXTGARDEN` | `Sexy::Image*` | 4 | 图片：`images/Zen_NextGarden` |
| 6A75B8 | `Sexy::IMAGE_POOLSPARKLY` | `Sexy::Image*` | 4 | 图片：`particles/poolsparkly` |
| 6A75BC | `Sexy::IMAGE_REANIM_ZOMBIE_JACKSON_OUTERARM_HAND` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_Jackson_outerarm_hand` |
| 6A75C0 | `Sexy::IMAGE_FLAGMETERPARTS` | `Sexy::Image*` | 4 | 图片：`images/FlagMeterParts` |
| 6A75C4 | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_BODY1_2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_body1_2` |
| 6A75C8 | `Sexy::FONT_HOUSEOFTERROR20` | `Sexy::Font*` | 4 | 字体：`data/HouseofTerror20.txt` |
| 6A75CC | `Sexy::IMAGE_ZEN_GARDENGLOVE` | `Sexy::Image*` | 4 | 图片：`images/Zen_GardenGlove` |
| 6A75D0 | `Sexy::IMAGE_OPTIONS_BACKTOGAMEBUTTON0` | `Sexy::Image*` | 4 | 图片：`images/options_backtogamebutton0` |
| 6A75D4 | `Sexy::FONT_DWARVENTODCRAFT36BRIGHTGREENINSET` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft36BrightGreenInset.txt` |
| 6A75D8 | `Sexy::SOUND_CRAZYDAVESCREAM2` | `int` | 4 | 声音编号：`sounds/crazydavescream2` |
| 6A75DC | `Sexy::SOUND_FINALWAVE` | `int` | 4 | 声音编号：`sounds/finalwave` |
| 6A75E0 | `Sexy::SOUND_CHIME` | `int` | 4 | 声音编号：`sounds/chime` |
| 6A75E4 | `Sexy::IMAGE_SEEDCHOOSER_BUTTON2` | `Sexy::Image*` | 4 | 图片：`images/SeedChooser_Button2` |
| 6A75E8 | `Sexy::IMAGE_STORE_MUSHROOMGARDENICON` | `Sexy::Image*` | 4 | 图片：`images/Store_MushroomGardenIcon` |
| 6A75EC | `Sexy::SOUND_LIGHTFILL` | `int` | 4 | 声音编号：`sounds/lightfill` |
| 6A75F0 | `Sexy::IMAGE_REANIM_ZOMBIE_LADDER_5` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_ladder_5` |
| 6A75F4 | `Sexy::IMAGE_REANIM_CRAZYDAVE_MOUTH5` | `Sexy::Image*` | 4 | 图片：`reanim/CrazyDave_Mouth5` |
| 6A75F8 | `Sexy::SOUND_PLANTERN` | `int` | 4 | 声音编号：`sounds/plantern` |
| 6A75FC | `Sexy::IMAGE_SELECTORSCREEN_OPTIONS2` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_Options2` |
| 6A7600 | `Sexy::IMAGE_REANIM_ZOMBIE_ZAMBONI_WHEEL_FLAT` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_zamboni_wheel_flat` |
| 6A7604 | `Sexy::IMAGE_REANIM_ZOMBIE_JACKBOX_BOX` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_jackbox_box` |
| 6A7608 | `Sexy::IMAGE_POOL_NIGHT` | `Sexy::Image*` | 4 | 图片：`images/pool_night` |
| 6A760C | `Sexy::IMAGE_ICETRAP_PARTICLES` | `Sexy::Image*` | 4 | 图片：`images/icetrap_particles` |
| 6A7610 | `Sexy::IMAGE_ALMANAC_ZOMBIEWINDOW` | `Sexy::Image*` | 4 | 图片：`images/Almanac_ZombieWindow` |
| 6A7614 | `Sexy::IMAGE_CHALLENGE_THUMBNAILS` | `Sexy::Image*` | 4 | 图片：`images/Challenge_Thumbnails` |
| 6A7618 | `Sexy::SOUND_PAPER` | `int` | 4 | 声音编号：`sounds/paper` |
| 6A761C | `Sexy::IMAGE_SELECTORSCREEN_HELP1` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_Help1` |
| 6A7620 | `Sexy::IMAGE_REANIM_ZOMBIE_POGO_STICK2DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_pogo_stick2damage2` |
| 6A7624 | `Sexy::IMAGE_REANIM_ZOMBIE_LADDER_1_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_ladder_1_damage1` |
| 6A7628 | `Sexy::IMAGE_IMITATERPUFFS` | `Sexy::Image*` | 4 | 图片：`particles/ImitaterPuffs` |
| 6A762C | `Sexy::IMAGE_DIALOG_TOPMIDDLE` | `Sexy::Image*` | 4 | 图片：`images/dialog_topmiddle` |
| 6A7630 | `Sexy::FONT_DWARVENTODCRAFT12` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft12.txt` |
| 6A7634 | `Sexy::IMAGE_POOL_BASE` | `Sexy::Image*` | 4 | 图片：`images/pool_base` |
| 6A7638 | `Sexy::IMAGE_TOMBSTONE_MOUNDS` | `Sexy::Image*` | 4 | 图片：`images/Tombstone_mounds` |
| 6A763C | `Sexy::IMAGE_STORE_CAR` | `Sexy::Image*` | 4 | 图片：`images/Store_Car` |
| 6A7640 | `Sexy::SOUND_CHOMP2` | `int` | 4 | 声音编号：`sounds/chomp2` |
| 6A7644 | `Sexy::IMAGE_STORE_NEXTBUTTON` | `Sexy::Image*` | 4 | 图片：`images/Store_NextButton` |
| 6A7648 | `Sexy::IMAGE_SNOWPEA_PUFF` | `Sexy::Image*` | 4 | 图片：`particles/snowpea_puff` |
| 6A764C | `Sexy::IMAGE_ICE_SPARKLES` | `Sexy::Image*` | 4 | 图片：`images/ice_sparkles` |
| 6A7650 | `Sexy::SOUND_SNOW_PEA_SPARKLES` | `int` | 4 | 声音编号：`sounds/snow_pea_sparkles` |
| 6A7654 | `Sexy::IMAGE_CRATER_WATER_NIGHT` | `Sexy::Image*` | 4 | 图片：`images/crater_water_night` |
| 6A7658 | `Sexy::IMAGE_ZOMBIE_NOTE3` | `Sexy::Image*` | 4 | 图片：`images/ZombieNoteBlack3` |
| 6A765C | `Sexy::IMAGE_ALMANAC_INDEXBACK` | `Sexy::Image*` | 4 | 图片：`images/Almanac_IndexBack` |
| 6A7660 | `Sexy::IMAGE_ALMANAC_CLOSEBUTTON` | `Sexy::Image*` | 4 | 图片：`images/Almanac_CloseButton` |
| 6A7664 | `Sexy::IMAGE_REANIM_COBCANNON_COB` | `Sexy::Image*` | 4 | 图片：`reanim/CobCannon_cob` |
| 6A7668 | `Sexy::IMAGE_CONVEYORBELT_BACKDROP` | `Sexy::Image*` | 4 | 图片：`images/ConveyorBelt_backdrop` |
| 6A766C | `Sexy::IMAGE_REANIM_ZOMBIE_HEAD_SUNGLASSES1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_head_sunglasses1` |
| 6A7670 | `Sexy::IMAGE_REANIM_POT_TOP_DARK` | `Sexy::Image*` | 4 | 图片：`reanim/Pot_top_dark` |
| 6A7674 | `Sexy::IMAGE_STORE_SIGN` | `Sexy::Image*` | 4 | 图片：`images/Store_Sign` |
| 6A7678 | `Sexy::SOUND_IMP` | `int` | 4 | 声音编号：`sounds/imp` |
| 6A767C | `Sexy::IMAGE_ALMANAC_IMITATER` | `Sexy::Image*` | 4 | 图片：`images/Almanac_Imitater` |
| 6A7680 | `Sexy::IMAGE_BACKGROUND6BOSS` | `Sexy::Image*` | 4 | 图片：`images/background6boss` |
| 6A7684 | `Sexy::IMAGE_REANIM_DIAMOND` | `Sexy::Image*` | 4 | 图片：`reanim/Diamond` |
| 6A7688 | `Sexy::IMAGE_PRESENTOPEN` | `Sexy::Image*` | 4 | 图片：`images/PresentOpen` |
| 6A768C | `Sexy::IMAGE_POOL_SHADING` | `Sexy::Image*` | 4 | 图片：`images/pool_shading` |
| 6A7690 | `Sexy::IMAGE_REANIM_ZOMBIE_SCREENDOOR3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_screendoor3` |
| 6A7694 | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_HEAD2_REDEYE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_head2_redeye` |
| 6A7698 | `Sexy::IMAGE_ALMANAC_ZOMBIEBLANK` | `Sexy::Image*` | 4 | 图片：`images/Almanac_ZombieBlank` |
| 6A769C | `Sexy::SOUND_JALAPENO` | `int` | 4 | 声音编号：`sounds/jalapeno` |
| 6A76A0 | `Sexy::SOUND_GRAVEBUTTON` | `int` | 4 | 声音编号：`sounds/gravebutton` |
| 6A76A4 | `Sexy::IMAGE_ZOMBOSS_PARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/Zomboss_particles` |
| 6A76A8 | `Sexy::IMAGE_PROJECTILEPEA` | `Sexy::Image*` | 4 | 图片：`images/projectilepea` |
| 6A76AC | `Sexy::SOUND_GROAN2` | `int` | 4 | 声音编号：`sounds/groan2` |
| 6A76B0 | `Sexy::IMAGE_REANIM_ZOMBIE_LADDER_1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_ladder_1` |
| 6A76B4 | `Sexy::SOUND_LOADINGBAR_FLOWER` | `int` | 4 | 声音编号：`sounds/loadingbar_flower` |
| 6A76B8 | `Sexy::IMAGE_ALMANAC_ZOMBIEBACK` | `Sexy::Image*` | 4 | 图片：`images/Almanac_ZombieBack` |
| 6A76BC | `Sexy::SOUND_THUNDER` | `int` | 4 | 声音编号：`sounds/thunder` |
| 6A76C0 | `Sexy::IMAGE_STAR_SPLATS` | `Sexy::Image*` | 4 | 图片：`particles/Star_splats` |
| 6A76C4 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_SURVIVAL_HIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_Survival_Highlight` |
| 6A76C8 | `Sexy::IMAGE_PROJECTILECACTUS` | `Sexy::Image*` | 4 | 图片：`images/ProjectileCactus` |
| 6A76CC | `Sexy::SOUND_THROW` | `int` | 4 | 声音编号：`sounds/throw` |
| 6A76D0 | `Sexy::SOUND_GROAN3` | `int` | 4 | 声音编号：`sounds/groan3` |
| 6A76D4 | `Sexy::IMAGE_ZOMBIE_SEAWEED` | `Sexy::Image*` | 4 | 图片：`particles/Zombie_seaweed` |
| 6A76D8 | `Sexy::IMAGE_REANIM_ZOMBIE_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_outerarm_upper2` |
| 6A76DC | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_FOOT2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_foot2` |
| 6A76E0 | `Sexy::SOUND_SPLAT` | `int` | 4 | 声音编号：`sounds/splat` |
| 6A76E4 | `Sexy::SOUND_NEWSPAPER_RARRGH` | `int` | 4 | 声音编号：`sounds/newspaper_rarrgh` |
| 6A76E8 | `Sexy::IMAGE_REANIM_SUNFLOWER_HEAD_SING4` | `Sexy::Image*` | 4 | 图片：`reanim/SunFlower_head_sing4` |
| 6A76EC | `Sexy::SOUND_CRAZYDAVEEXTRALONG3` | `int` | 4 | 声音编号：`sounds/crazydaveextralong3` |
| 6A76F0 | `Sexy::IMAGE_DIALOG_BOTTOMRIGHT` | `Sexy::Image*` | 4 | 图片：`images/dialog_bottomright` |
| 6A76F4 | `Sexy::IMAGE_REANIM_ZOMBIE_FOOTBALL_HELMET` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_football_helmet` |
| 6A76F8 | `Sexy::IMAGE_REANIM_SUNFLOWER_HEAD_WINK` | `Sexy::Image*` | 4 | 图片：`reanim/SunFlower_head_wink` |
| 6A76FC | `Sexy::IMAGE_SEEDCHOOSER_BUTTON_DISABLED` | `Sexy::Image*` | 4 | 图片：`images/SeedChooser_Button_Disabled` |
| 6A7700 | `Sexy::IMAGE_REANIM_CORNPULT_KERNAL` | `Sexy::Image*` | 4 | 图片：`reanim/Cornpult_kernal` |
| 6A7704 | `Sexy::IMAGE_ALMANAC_GROUNDNIGHT` | `Sexy::Image*` | 4 | 图片：`images/Almanac_GroundNight` |
| 6A7708 | `Sexy::SOUND_DIAMOND` | `int` | 4 | 声音编号：`sounds/diamond` |
| 6A770C | `Sexy::IMAGE_REANIM_ZOMBIE_YETI_OUTERARM_HAND` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_yeti_outerarm_hand` |
| 6A7710 | `Sexy::IMAGE_PEA_PARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/pea_particles` |
| 6A7714 | `Sexy::FONT_HOUSEOFTERROR28` | `Sexy::Font*` | 4 | 字体：`data/HouseofTerror28.txt` |
| 6A7718 | `Sexy::SOUND_SUKHBIR` | `int` | 4 | 声音编号：`sounds/sukhbir` |
| 6A771C | `Sexy::IMAGE_ZOMBIE_BOSS_FIREBALL_PARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/Zombie_boss_fireball_particles` |
| 6A7720 | `Sexy::IMAGE_PVZ_LOGO` | `Sexy::Image*` | 4 | 图片：`images/PvZ_Logo` |
| 6A7724 | `Sexy::IMAGE_BACKGROUND5` | `Sexy::Image*` | 4 | 图片：`images/background5` |
| 6A7728 | `Sexy::SOUND_DIRT_RISE` | `int` | 4 | 声音编号：`sounds/dirt_rise` |
| 6A772C | `Sexy::IMAGE_DIRTSMALL` | `Sexy::Image*` | 4 | 图片：`images/dirtsmall` |
| 6A7730 | `Sexy::IMAGE_STORE_NEXTBUTTONHIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/Store_NextButtonHighlight` |
| 6A7734 | `Sexy::FONT_CONTINUUMBOLD14OUTLINE` | `Sexy::Font*` | 4 | 字体：`data/ContinuumBold14Outback.txt` |
| 6A7738 | `Sexy::SOUND_LOADINGBAR_ZOMBIE` | `int` | 4 | 声音编号：`sounds/loadingbar_zombie` |
| 6A773C | `Sexy::IMAGE_CHALLENGE_BLANK` | `Sexy::Image*` | 4 | 图片：`images/Challenge_Blank` |
| 6A7740 | `Sexy::SOUND_BLEEP` | `int` | 4 | 声音编号：`sounds/bleep` |
| 6A7744 | `Sexy::IMAGE_SPOTLIGHT2` | `Sexy::Image*` | 4 | 图片：`images/spotlight2` |
| 6A7748 | `Sexy::IMAGE_REANIM_ZENGARDEN_BUGSPRAY_BOTTLE` | `Sexy::Image*` | 4 | 图片：`reanim/ZenGarden_bugspray_bottle` |
| 6A774C | `Sexy::SOUND_IGNITE2` | `int` | 4 | 声音编号：`sounds/ignite2` |
| 6A7750 | `Sexy::IMAGE_ZOMBIE_NOTE_SMALL` | `Sexy::Image*` | 4 | 图片：`images/ZombieNoteSmall` |
| 6A7754 | `Sexy::IMAGE_ROCKSMALL` | `Sexy::Image*` | 4 | 图片：`images/RockSmall` |
| 6A7758 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_WOODSIGN2_PRESS` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_WoodSign2_press` |
| 6A775C | `Sexy::IMAGE_IMITATERCLOUDS` | `Sexy::Image*` | 4 | 图片：`particles/ImitaterClouds` |
| 6A7760 | `Sexy::IMAGE_ALMANAC_GROUNDROOF` | `Sexy::Image*` | 4 | 图片：`images/Almanac_GroundRoof` |
| 6A7764 | `Sexy::SOUND_SHOOP` | `int` | 4 | 声音编号：`sounds/shoop` |
| 6A7768 | `Sexy::IMAGE_ZOMBIEPOGO` | `Sexy::Image*` | 4 | 图片：`particles/ZombiePogo` |
| 6A776C | `Sexy::IMAGE_MONEYBAG_HI_RES` | `Sexy::Image*` | 4 | 图片：`images/moneybag_hi_res` |
| 6A7770 | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_MOUTHGLOW_BLUE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_mouthglow_blue` |
| 6A7774 | `Sexy::IMAGE_LOCK` | `Sexy::Image*` | 4 | 图片：`images/lock` |
| 6A7778 | `Sexy::IMAGE_WALLNUTPARTICLESSMALL` | `Sexy::Image*` | 4 | 图片：`particles/wallnutparticlessmall` |
| 6A777C | `Sexy::SOUND_YUCK` | `int` | 4 | 声音编号：`sounds/yuck` |
| 6A7780 | `Sexy::IMAGE_SEEDCHOOSER_BUTTON2_GLOW` | `Sexy::Image*` | 4 | 图片：`images/SeedChooser_Button2_Glow` |
| 6A7784 | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_HEAD_REDEYE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_head_redeye` |
| 6A7788 | `Sexy::IMAGE_ICE` | `Sexy::Image*` | 4 | 图片：`images/ice` |
| 6A778C | `Sexy::IMAGE_STORE_BACKGROUND` | `Sexy::Image*` | 4 | 图片：`images/Store_Background` |
| 6A7790 | `Sexy::SOUND_JUICY` | `int` | 4 | 声音编号：`sounds/juicy` |
| 6A7794 | `Sexy::SOUND_GULP` | `int` | 4 | 声音编号：`sounds/gulp` |
| 6A7798 | `Sexy::IMAGE_BACKGROUND2_GAMEOVER_MASK` | `Sexy::Image*` | 4 | 图片：`images/background2_gameover_mask` |
| 6A779C | `Sexy::SOUND_POINTS` | `int` | 4 | 声音编号：`sounds/points` |
| 6A77A0 | `Sexy::IMAGE_DIRTBIG` | `Sexy::Image*` | 4 | 图片：`images/dirtbig` |
| 6A77A4 | `Sexy::IMAGE_DIALOG_CENTERMIDDLE` | `Sexy::Image*` | 4 | 图片：`images/dialog_centermiddle` |
| 6A77A8 | `Sexy::IMAGE_ZOMBIEBOBSLEDHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieBobSledHead` |
| 6A77AC | `Sexy::SOUND_WAKEUP` | `int` | 4 | 声音编号：`sounds/wakeup` |
| 6A77B0 | `Sexy::IMAGE_STAR_PARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/Star_particles` |
| 6A77B4 | `Sexy::IMAGE_CRATER_ROOF_LEFT` | `Sexy::Image*` | 4 | 图片：`images/crater_roof_left` |
| 6A77B8 | `Sexy::FONT_DWARVENTODCRAFT36GREENINSET` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft36GreenInset.txt` |
| 6A77BC | `Sexy::IMAGE_BLANK` | `Sexy::Image*` | 4 | 图片：`images/blank` |
| 6A77C0 | `Sexy::IMAGE_DIALOG_BOTTOMLEFT` | `Sexy::Image*` | 4 | 图片：`images/dialog_bottomleft` |
| 6A77C4 | `Sexy::IMAGE_BACKGROUND1` | `Sexy::Image*` | 4 | 图片：`images/background1` |
| 6A77C8 | `Sexy::IMAGE_REANIM_ZOMBIE_SCREENDOOR2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_screendoor2` |
| 6A77CC | `Sexy::IMAGE_REANIM_ZOMBIE_LADDER_1_DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_ladder_1_damage2` |
| 6A77D0 | `Sexy::IMAGE_REANIM_ZOMBIE_HEAD_SUNGLASSES2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_head_sunglasses2` |
| 6A77D4 | `Sexy::IMAGE_REANIM_ZOMBIE_CONE3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_cone3` |
| 6A77D8 | `Sexy::IMAGE_REANIM_TALLNUT_CRACKED2` | `Sexy::Image*` | 4 | 图片：`reanim/Tallnut_cracked2` |
| 6A77DC | `Sexy::SOUND_ZAMBONI` | `int` | 4 | 声音编号：`sounds/zamboni` |
| 6A77E0 | `Sexy::IMAGE_SEEDCHOOSER_BUTTON_GLOW` | `Sexy::Image*` | 4 | 图片：`images/SeedChooser_Button_Glow` |
| 6A77E4 | `Sexy::IMAGE_MONEYBAG` | `Sexy::Image*` | 4 | 图片：`images/moneybag` |
| 6A77E8 | `Sexy::SOUND_WATERING` | `int` | 4 | 声音编号：`sounds/watering` |
| 6A77EC | `Sexy::SOUND_FROZEN` | `int` | 4 | 声音编号：`sounds/frozen` |
| 6A77F0 | `Sexy::IMAGE_ZOMBIEBACKUPDANCERHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieBackupDancerHead` |
| 6A77F4 | `Sexy::IMAGE_SUNBANK` | `Sexy::Image*` | 4 | 图片：`images/sunbank` |
| 6A77F8 | `Sexy::FONT_BRIANNETOD12` | `Sexy::Font*` | 4 | 字体：`data/BrianneTod12.txt` |
| 6A77FC | `Sexy::IMAGE_STORE_CAR_NIGHT` | `Sexy::Image*` | 4 | 图片：`images/Store_Car_Night` |
| 6A7800 | `Sexy::SOUND_SUKHBIR5` | `int` | 4 | 声音编号：`sounds/sukhbir5` |
| 6A7804 | `Sexy::IMAGE_STORE_NEXTBUTTONDISABLED` | `Sexy::Image*` | 4 | 图片：`images/Store_NextButtonDisabled` |
| 6A7808 | `Sexy::IMAGE_STORE_MAINMENUBUTTONHIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/Store_MainMenuButtonHighlight` |
| 6A780C | `Sexy::IMAGE_CHALLENGE_BACKGROUND` | `Sexy::Image*` | 4 | 图片：`images/Challenge_Background` |
| 6A7810 | `Sexy::SOUND_HYDRAULIC` | `int` | 4 | 声音编号：`sounds/hydraulic` |
| 6A7814 | `Sexy::SOUND_FUME` | `int` | 4 | 声音编号：`sounds/fume` |
| 6A7818 | `Sexy::IMAGE_ZOMBIELADDERHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieLadderHead` |
| 6A781C | `Sexy::IMAGE_REANIM_ZOMBIE_FLAG3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_flag3` |
| 6A7820 | `Sexy::IMAGE_REANIM_ZOMBIE_GARGANTUAR_HEAD2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_gargantuar_head2` |
| 6A7824 | `Sexy::IMAGE_CREDITS_ZOMBIENOTE` | `Sexy::Image*` | 4 | 图片：`images/Credits_ZombieNoteBlack` |
| 6A7828 | `Sexy::SOUND_SEEDLIFT` | `int` | 4 | 声音编号：`sounds/seedlift` |
| 6A782C | `Sexy::IMAGE_REANIM_ZOMBIE_POGO_STICK2DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_pogo_stick2damage1` |
| 6A7830 | `Sexy::IMAGE_PUFFSHROOM_PUFF1` | `Sexy::Image*` | 4 | 图片：`particles/PuffShroom_puff1` |
| 6A7834 | `Sexy::IMAGE_SELECTORSCREEN_ALMANAC` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_Almanac` |
| 6A7838 | `Sexy::IMAGE_REANIM_ZOMBIE_ZAMBONI_1_DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_zamboni_1_damage2` |
| 6A783C | `Sexy::IMAGE_ICON_RAKE` | `Sexy::Image*` | 4 | 图片：`images/icon_rake` |
| 6A7840 | `Sexy::IMAGE_SURVIVAL_THUMBNAILS` | `Sexy::Image*` | 4 | 图片：`images/Survival_Thumbnails` |
| 6A7844 | `Sexy::IMAGE_ALMANAC_ZOMBIEWINDOW2` | `Sexy::Image*` | 4 | 图片：`images/Almanac_ZombieWindow2` |
| 6A7848 | `Sexy::IMAGE_ALMANAC_GROUNDDAY` | `Sexy::Image*` | 4 | 图片：`images/Almanac_GroundDay` |
| 6A784C | `Sexy::IMAGE_SELECTORSCREEN_STOREHIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_StoreHighlight` |
| 6A7850 | `Sexy::IMAGE_BUNGEECORD` | `Sexy::Image*` | 4 | 图片：`images/BungeeCord` |
| 6A7854 | `Sexy::IMAGE_ZOMBIE_BOBSLED_INSIDE` | `Sexy::Image*` | 4 | 图片：`images/Zombie_bobsled_inside` |
| 6A7858 | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_JAW_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_jaw_damage1` |
| 6A785C | `Sexy::IMAGE_OPTIONS_SLIDERSLOT` | `Sexy::Image*` | 4 | 图片：`images/options_sliderslot` |
| 6A7860 | `Sexy::IMAGE_MINIGAME_TROPHY` | `Sexy::Image*` | 4 | 图片：`images/Minigame_trophy` |
| 6A7864 | `Sexy::IMAGE_DIALOG_CENTERLEFT` | `Sexy::Image*` | 4 | 图片：`images/dialog_centerleft` |
| 6A7868 | `Sexy::IMAGE_STORE_PVZICON` | `Sexy::Image*` | 4 | 图片：`images/Store_PvZIcon` |
| 6A786C | `Sexy::SOUND_FLOOP` | `int` | 4 | 声音编号：`sounds/floop` |
| 6A7870 | `Sexy::IMAGE_WHITEPIXEL` | `Sexy::Image*` | 4 | 图片：`particles/whitepixel` |
| 6A7874 | `Sexy::IMAGE_REANIM_ZOMBIE_POGO_STICKDAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_pogo_stickdamage2` |
| 6A7878 | `Sexy::IMAGE_BRAIN` | `Sexy::Image*` | 4 | 图片：`images/Brain` |
| 6A787C | `Sexy::IMAGE_SNOWPEA_SPLATS` | `Sexy::Image*` | 4 | 图片：`particles/snowpea_splats` |
| 6A7880 | `Sexy::IMAGE_SLOTMACHINE_OVERLAY` | `Sexy::Image*` | 4 | 图片：`images/SlotMachine_Overlay` |
| 6A7884 | `Sexy::IMAGE_OPTIONS_BACKTOGAMEBUTTON2` | `Sexy::Image*` | 4 | 图片：`images/options_backtogamebutton2` |
| 6A7888 | `Sexy::SOUND_LIMBS_POP` | `int` | 4 | 声音编号：`sounds/limbs_pop` |
| 6A788C | `Sexy::SOUND_DIGGER_ZOMBIE` | `int` | 4 | 声音编号：`sounds/digger_zombie` |
| 6A7890 | `Sexy::IMAGE_EDITBOX` | `Sexy::Image*` | 4 | 图片：`images/editbox` |
| 6A7894 | `Sexy::SOUND_POLEVAULT` | `int` | 4 | 声音编号：`sounds/polevault` |
| 6A7898 | `Sexy::SOUND_DOOMSHROOM` | `int` | 4 | 声音编号：`sounds/doomshroom` |
| 6A789C | `Sexy::IMAGE_ZOMBIEFUTUREGLASSES` | `Sexy::Image*` | 4 | 图片：`particles/ZombieFutureGlasses` |
| 6A78A0 | `Sexy::IMAGE_REANIM_ZOMBIE_PAPER_LEFTARM_LOWER` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_paper_leftarm_lower` |
| 6A78A4 | `Sexy::IMAGE_BUTTON_DOWN_RIGHT` | `Sexy::Image*` | 4 | 图片：`images/button_down_right` |
| 6A78A8 | `Sexy::SOUND_JACK_SURPRISE2` | `int` | 4 | 声音编号：`sounds/jack_surprise2` |
| 6A78AC | `Sexy::IMAGE_WINTERMELON_PARTICLES` | `Sexy::Image*` | 4 | 图片：`images/WinterMelon_particles` |
| 6A78B0 | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_EYEGLOW_BLUE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_eyeglow_blue` |
| 6A78B4 | `Sexy::IMAGE_PARTNER_LOGO` | `Sexy::Image*` | 4 | 图片：`properties/partner_logo` |
| 6A78B8 | `Sexy::IMAGE_STORE_PREVBUTTONHIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/Store_PrevButtonHighlight` |
| 6A78BC | `Sexy::SOUND_TAP2` | `int` | 4 | 声音编号：`sounds/tap2` |
| 6A78C0 | `Sexy::SOUND_PLANT2` | `int` | 4 | 声音编号：`sounds/plant2` |
| 6A78C4 | `Sexy::IMAGE_REANIM_ZOMBIE_POGO_STICKDAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_pogo_stickdamage1` |
| 6A78C8 | `Sexy::IMAGE_REANIM_CORNPULT_BUTTER_SPLAT` | `Sexy::Image*` | 4 | 图片：`reanim/Cornpult_butter_splat` |
| 6A78CC | `Sexy::SOUND_WINMUSIC` | `int` | 4 | 声音编号：`sounds/winmusic` |
| 6A78D0 | `Sexy::IMAGE_REANIM_ZOMBIE_FOOTBALL_LEFTARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/zombie_football_leftarm_upper2` |
| 6A78D4 | `Sexy::IMAGE_REANIM_TREE_BG` | `Sexy::Image*` | 4 | 图片：`reanim/tree_bg` |
| 6A78D8 | `Sexy::IMAGE_ZOMBIEJACKBOXARM` | `Sexy::Image*` | 4 | 图片：`particles/ZombieJackboxArm` |
| 6A78DC | `Sexy::IMAGE_PLANTSHADOW` | `Sexy::Image*` | 4 | 图片：`images/plantshadow` |
| 6A78E0 | `Sexy::IMAGE_CRATER_WATER_DAY` | `Sexy::Image*` | 4 | 图片：`images/crater_water_day` |
| 6A78E4 | `Sexy::SOUND_SCREAM` | `int` | 4 | 声音编号：`sounds/scream` |
| 6A78E8 | `Sexy::IMAGE_REANIM_MELONPULT_MELON` | `Sexy::Image*` | 4 | 图片：`reanim/Melonpult_melon` |
| 6A78EC | `Sexy::SOUND_REVERSE_EXPLOSION` | `int` | 4 | 声音编号：`sounds/reverse_explosion` |
| 6A78F0 | `Sexy::SOUND_GROAN4` | `int` | 4 | 声音编号：`sounds/groan4` |
| 6A78F4 | `Sexy::IMAGE_BUTTON_MIDDLE` | `Sexy::Image*` | 4 | 图片：`images/button_middle` |
| 6A78F8 | `Sexy::SOUND_SPLAT2` | `int` | 4 | 声音编号：`sounds/splat2` |
| 6A78FC | `Sexy::SOUND_SIREN` | `int` | 4 | 声音编号：`sounds/siren` |
| 6A7900 | `Sexy::IMAGE_WATERDROP` | `Sexy::Image*` | 4 | 图片：`images/waterdrop` |
| 6A7904 | `Sexy::IMAGE_REANIM_PUMPKIN_DAMAGE3` | `Sexy::Image*` | 4 | 图片：`reanim/Pumpkin_damage3` |
| 6A7908 | `Sexy::IMAGE_REANIM_CREDITS_DISCOLIGHTS` | `Sexy::Image*` | 4 | 图片：`reanim/Credits_DiscoLights` |
| 6A790C | `Sexy::SOUND_ZOMBIE_FALLING_2` | `int` | 4 | 声音编号：`sounds/zombie_falling_2` |
| 6A7910 | `Sexy::IMAGE_ZOMBIEDIGGERARM` | `Sexy::Image*` | 4 | 图片：`particles/ZombieDiggerArm` |
| 6A7914 | `Sexy::SOUND_SLURP` | `int` | 4 | 声音编号：`sounds/slurp` |
| 6A7918 | `Sexy::SOUND_CRAZYDAVECRAZY` | `int` | 4 | 声音编号：`sounds/crazydavecrazy` |
| 6A791C | `Sexy::SOUND_BONK` | `int` | 4 | 声音编号：`sounds/bonk` |
| 6A7920 | `Sexy::IMAGE_REANIM_COIN_GOLD_DOLLAR` | `Sexy::Image*` | 4 | 图片：`reanim/Coin_gold_dollar` |
| 6A7924 | `Sexy::IMAGE_ZOMBIE_BOBSLED4` | `Sexy::Image*` | 4 | 图片：`images/Zombie_bobsled4` |
| 6A7928 | `Sexy::IMAGE_REANIM_CABBAGEPULT_CABBAGE` | `Sexy::Image*` | 4 | 图片：`reanim/Cabbagepult_cabbage` |
| 6A792C | `Sexy::IMAGE_SOD1ROW` | `Sexy::Image*` | 4 | 图片：`images/sod1row` |
| 6A7930 | `Sexy::IMAGE_ALMANAC` | `Sexy::Image*` | 4 | 图片：`images/Almanac` |
| 6A7934 | `Sexy::IMAGE_LOADBAR_GRASS` | `Sexy::Image*` | 4 | 图片：`images/LoadBar_grass` |
| 6A7938 | `Sexy::IMAGE_SHOVEL` | `Sexy::Image*` | 4 | 图片：`images/shovel` |
| 6A793C | `Sexy::IMAGE_BACKGROUND4_GAMEOVER_INTERIOR_OVERLAY` | `Sexy::Image*` | 4 | 图片：`images/background4_gameover_interior_overlay` |
| 6A7940 | `Sexy::IMAGE_CARKEYS` | `Sexy::Image*` | 4 | 图片：`images/CarKeys` |
| 6A7944 | `Sexy::SOUND_DANCER` | `int` | 4 | 声音编号：`sounds/dancer` |
| 6A7948 | `Sexy::IMAGE_WHITEWATER` | `Sexy::Image*` | 4 | 图片：`images/whitewater` |
| 6A794C | `Sexy::SOUND_ZOMBIE_FALLING_1` | `int` | 4 | 声音编号：`sounds/zombie_falling_1` |
| 6A7950 | `Sexy::IMAGE_SEEDBANK` | `Sexy::Image*` | 4 | 图片：`images/SeedBank` |
| 6A7954 | `Sexy::IMAGE_REANIM_ZOMBIE_SNORKLE_HEAD` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_snorkle_head` |
| 6A7958 | `Sexy::IMAGE_REANIM_SUNFLOWER_HEAD_SING5` | `Sexy::Image*` | 4 | 图片：`reanim/SunFlower_head_sing5` |
| 6A795C | `Sexy::IMAGE_REANIM_ZOMBIE_HEAD_GROSSOUT` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_head_grossout` |
| 6A7960 | `Sexy::IMAGE_REANIM_ZOMBIE_BOBSLED_OUTERARM_HAND` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_bobsled_outerarm_hand` |
| 6A7964 | `Sexy::SOUND_LOWGROAN` | `int` | 4 | 声音编号：`sounds/lowgroan` |
| 6A7968 | `Sexy::SOUND_BUNGEE_SCREAM2` | `int` | 4 | 声音编号：`sounds/bungee_scream2` |
| 6A796C | `Sexy::IMAGE_REANIM_ZOMBIE_HEAD_SUNGLASSES3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_head_sunglasses3` |
| 6A7970 | `Sexy::SOUND_BLOVER` | `int` | 4 | 声音编号：`sounds/blover` |
| 6A7974 | `Sexy::SOUND_SHIELDHIT2` | `int` | 4 | 声音编号：`sounds/shieldhit2` |
| 6A7978 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_VASEBREAKER_BUTTON` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_Vasebreaker_button` |
| 6A797C | `Sexy::IMAGE_ALMANAC_GROUNDPOOL` | `Sexy::Image*` | 4 | 图片：`images/Almanac_GroundPool` |
| 6A7980 | `Sexy::SOUND_TAP` | `int` | 4 | 声音编号：`sounds/tap` |
| 6A7984 | `Sexy::IMAGE_BUTTON_DOWN_MIDDLE` | `Sexy::Image*` | 4 | 图片：`images/button_down_middle` |
| 6A7988 | `Sexy::SOUND_PRIZE` | `int` | 4 | 声音编号：`sounds/prize` |
| 6A798C | `Sexy::IMAGE_ICETRAP2` | `Sexy::Image*` | 4 | 图片：`images/icetrap2` |
| 6A7990 | `Sexy::FONT_BRIANNETOD32BLACK` | `Sexy::Font*` | 4 | 字体：`data/BrianneTod32Black.txt` |
| 6A7994 | `Sexy::IMAGE_ZOMBIE_BOBSLED2` | `Sexy::Image*` | 4 | 图片：`images/Zombie_bobsled2` |
| 6A7998 | `Sexy::IMAGE_REANIM_ZOMBIE_BUNGI_HEAD_SCARED` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_bungi_head_scared` |
| 6A799C | `Sexy::SOUND_NEWSPAPER_RIP` | `int` | 4 | 声音编号：`sounds/newspaper_rip` |
| 6A79A0 | `Sexy::IMAGE_ICE_CAP` | `Sexy::Image*` | 4 | 图片：`images/ice_cap` |
| 6A79A4 | `Sexy::IMAGE_DUST_PUFFS` | `Sexy::Image*` | 4 | 图片：`particles/Dust_puffs` |
| 6A79A8 | `Sexy::SOUND_LAWNMOWER` | `int` | 4 | 声音编号：`sounds/lawnmower` |
| 6A79AC | `Sexy::SOUND_BOSSBOULDERATTACK` | `int` | 4 | 声音编号：`sounds/bossboulderattack` |
| 6A79B0 | `Sexy::IMAGE_ICON_ROOFCLEANER` | `Sexy::Image*` | 4 | 图片：`images/icon_roofcleaner` |
| 6A79B4 | `Sexy::IMAGE_LOADBAR_DIRT` | `Sexy::Image*` | 4 | 图片：`images/LoadBar_dirt` |
| 6A79B8 | `Sexy::IMAGE_STORE_PREVBUTTON` | `Sexy::Image*` | 4 | 图片：`images/Store_PrevButton` |
| 6A79BC | `Sexy::SOUND_FERTILIZER` | `int` | 4 | 声音编号：`sounds/fertilizer` |
| 6A79C0 | `Sexy::SOUND_CRAZYDAVELONG2` | `int` | 4 | 声音编号：`sounds/crazydavelong2` |
| 6A79C4 | `Sexy::IMAGE_WATERPARTICLE` | `Sexy::Image*` | 4 | 图片：`images/waterparticle` |
| 6A79C8 | `Sexy::SOUND_GROAN6` | `int` | 4 | 声音编号：`sounds/groan6` |
| 6A79CC | `Sexy::IMAGE_SEEDCHOOSER_BUTTON` | `Sexy::Image*` | 4 | 图片：`images/SeedChooser_Button` |
| 6A79D0 | `Sexy::IMAGE_SELECTORSCREEN_HELP2` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_Help2` |
| 6A79D4 | `Sexy::IMAGE_REANIM_PUMPKIN_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Pumpkin_damage1` |
| 6A79D8 | `Sexy::IMAGE_POOL_SHADING_NIGHT` | `Sexy::Image*` | 4 | 图片：`images/pool_shading_night` |
| 6A79DC | `Sexy::IMAGE_DIALOG_BIGBOTTOMRIGHT` | `Sexy::Image*` | 4 | 图片：`images/dialog_bigbottomright` |
| 6A79E0 | `Sexy::IMAGE_STORE_MAINMENUBUTTONDOWN` | `Sexy::Image*` | 4 | 图片：`images/Store_MainMenuButtonDown` |
| 6A79E4 | `Sexy::IMAGE_SPOTLIGHT` | `Sexy::Image*` | 4 | 图片：`images/spotlight` |
| 6A79E8 | `Sexy::SOUND_BOWLINGIMPACT2` | `int` | 4 | 声音编号：`sounds/bowlingimpact2` |
| 6A79EC | `Sexy::IMAGE_STORE_SPEECHBUBBLE2` | `Sexy::Image*` | 4 | 图片：`images/Store_SpeechBubble2` |
| 6A79F0 | `Sexy::SOUND_SUKHBIR6` | `int` | 4 | 声音编号：`sounds/sukhbir6` |
| 6A79F4 | `Sexy::FONT_DWARVENTODCRAFT18YELLOW` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft18Yellow.txt` |
| 6A79F8 | `Sexy::IMAGE_REANIM_ZOMBIE_FLAG1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_flag1` |
| 6A79FC | `Sexy::IMAGE_DIALOG_CENTERRIGHT` | `Sexy::Image*` | 4 | 图片：`images/dialog_centerright` |
| 6A7A00 | `Sexy::IMAGE_COINBANK` | `Sexy::Image*` | 4 | 图片：`images/coinbank` |
| 6A7A04 | `Sexy::IMAGE_BEGHOULED_TWIST_OVERLAY` | `Sexy::Image*` | 4 | 图片：`images/Beghouled_Twist_overlay` |
| 6A7A08 | `Sexy::IMAGE_PRESENT` | `Sexy::Image*` | 4 | 图片：`images/Present` |
| 6A7A0C | `Sexy::IMAGE_BUNGEETARGET` | `Sexy::Image*` | 4 | 图片：`images/BungeeTarget` |
| 6A7A10 | `Sexy::IMAGE_ZOMBIE_BOSS_ICEBALL_PARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/Zombie_boss_iceball_particles` |
| 6A7A14 | `Sexy::IMAGE_ALMANAC_PLANTBACK` | `Sexy::Image*` | 4 | 图片：`images/Almanac_PlantBack` |
| 6A7A18 | `Sexy::SOUND_RAIN` | `int` | 4 | 声音编号：`sounds/rain` |
| 6A7A1C | `Sexy::SOUND_CHERRYBOMB` | `int` | 4 | 声音编号：`sounds/cherrybomb` |
| 6A7A20 | `Sexy::SOUND_BIGCHOMP` | `int` | 4 | 声音编号：`sounds/bigchomp` |
| 6A7A24 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_ADVENTURE_HIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_Adventure_Highlight` |
| 6A7A28 | `Sexy::IMAGE_DIALOG_BOTTOMMIDDLE` | `Sexy::Image*` | 4 | 图片：`images/dialog_bottommiddle` |
| 6A7A2C | `Sexy::SOUND_PLASTICHIT` | `int` | 4 | 声音编号：`sounds/plastichit` |
| 6A7A30 | `Sexy::SOUND_MAGNETSHROOM` | `int` | 4 | 声音编号：`sounds/magnetshroom` |
| 6A7A34 | `Sexy::SOUND_CRAZYDAVESHORT3` | `int` | 4 | 声音编号：`sounds/crazydaveshort3` |
| 6A7A38 | `Sexy::SOUND_CRAZYDAVELONG1` | `int` | 4 | 声音编号：`sounds/crazydavelong1` |
| 6A7A3C | `Sexy::IMAGE_REANIM_SELECTORSCREEN_ALMANAC_SHADOW` | `Sexy::Image*` | 4 | 图片：`reanim/Selectorscreen_almanac_shadow` |
| 6A7A40 | `Sexy::FONT_DWARVENTODCRAFT24` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft24.txt` |
| 6A7A44 | `Sexy::IMAGE_ZOMBIE_NOTE` | `Sexy::Image*` | 4 | 图片：`images/ZombieNote` |
| 6A7A48 | `Sexy::IMAGE_VASE_CHUNKS` | `Sexy::Image*` | 4 | 图片：`particles/vase_chunks` |
| 6A7A4C | `Sexy::IMAGE_REANIM_ZOMBIE_BOBSLED_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_bobsled_outerarm_upper2` |
| 6A7A50 | `Sexy::SOUND_POGO_ZOMBIE` | `int` | 4 | 声音编号：`sounds/pogo_zombie` |
| 6A7A54 | `Sexy::IMAGE_REANIM_ZOMBIE_JACKSON_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_Jackson_outerarm_upper2` |
| 6A7A58 | `Sexy::SOUND_FIREPEA` | `int` | 4 | 声音编号：`sounds/firepea` |
| 6A7A5C | `Sexy::IMAGE_ZENSHOPBUTTON_HIGHLIGHT` | `Sexy::Image*` | 4 | 图片：`images/zenshopbutton_highlight` |
| 6A7A60 | `Sexy::IMAGE_REANIM_ZOMBIE_FOOTBALL_HELMET3` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_football_helmet3` |
| 6A7A64 | `Sexy::IMAGE_REANIM_ZOMBIE_BALLOON_OUTERARM_UPPER2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_balloon_outerarm_upper2` |
| 6A7A68 | `Sexy::IMAGE_ICETRAP` | `Sexy::Image*` | 4 | 图片：`images/icetrap` |
| 6A7A6C | `Sexy::SOUND_MELONIMPACT2` | `int` | 4 | 声音编号：`sounds/melonimpact2` |
| 6A7A70 | `Sexy::SOUND_JACKINTHEBOX` | `int` | 4 | 声音编号：`sounds/jackinthebox` |
| 6A7A74 | `Sexy::SOUND_CRAZYDAVELONG3` | `int` | 4 | 声音编号：`sounds/crazydavelong3` |
| 6A7A78 | `Sexy::IMAGE_ZOMBIE_BOBSLED3` | `Sexy::Image*` | 4 | 图片：`images/Zombie_bobsled3` |
| 6A7A7C | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_FOOT_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_foot_damage1` |
| 6A7A80 | `Sexy::IMAGE_OPTIONS_SLIDERKNOB2` | `Sexy::Image*` | 4 | 图片：`images/options_sliderknob2` |
| 6A7A84 | `Sexy::SOUND_SPLAT3` | `int` | 4 | 声音编号：`sounds/splat3` |
| 6A7A88 | `Sexy::SOUND_BOWLING` | `int` | 4 | 声音编号：`sounds/bowling` |
| 6A7A8C | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_OUTERARM_THUMB_DAMAGE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_outerarm_thumb_damage2` |
| 6A7A90 | `Sexy::IMAGE_REANIM_ZOMBIE_BOSS_HEAD_DAMAGE1` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_boss_head_damage1` |
| 6A7A94 | `Sexy::SOUND_GRAVESTONE_RUMBLE` | `int` | 4 | 声音编号：`sounds/gravestone_rumble` |
| 6A7A98 | `Sexy::IMAGE_BACKGROUND3_GAMEOVER_INTERIOR_OVERLAY` | `Sexy::Image*` | 4 | 图片：`images/background3_gameover_interior_overlay` |
| 6A7A9C | `Sexy::IMAGE_REANIM_SELECTORSCREEN_BG` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_BG` |
| 6A7AA0 | `Sexy::SOUND_BALLOONINFLATE` | `int` | 4 | 声音编号：`sounds/ballooninflate` |
| 6A7AA4 | `Sexy::IMAGE_PLANTSPEECHBUBBLE` | `Sexy::Image*` | 4 | 图片：`images/plantspeechbubble` |
| 6A7AA8 | `Sexy::SOUND_SHOVEL` | `int` | 4 | 声音编号：`sounds/shovel` |
| 6A7AAC | `Sexy::SOUND_MINDCONTROLLED` | `int` | 4 | 声音编号：`sounds/mindcontrolled` |
| 6A7AB0 | `Sexy::SOUND_DOLPHIN_BEFORE_JUMPING` | `int` | 4 | 声音编号：`sounds/dolphin_before_jumping` |
| 6A7AB4 | `Sexy::SOUND_CRAZYDAVESHORT2` | `int` | 4 | 声音编号：`sounds/crazydaveshort2` |
| 6A7AB8 | `Sexy::SOUND_BOWLINGIMPACT` | `int` | 4 | 声音编号：`sounds/bowlingimpact` |
| 6A7ABC | `Sexy::IMAGE_ZENSHOPBUTTON` | `Sexy::Image*` | 4 | 图片：`images/zenshopbutton` |
| 6A7AC0 | `Sexy::IMAGE_SCARY_POT` | `Sexy::Image*` | 4 | 图片：`images/Scary_Pot` |
| 6A7AC4 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_ADVENTURE_BUTTON` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_Adventure_button` |
| 6A7AC8 | `Sexy::SOUND_ZOMBIESPLASH` | `int` | 4 | 声音编号：`sounds/zombiesplash` |
| 6A7ACC | `Sexy::IMAGE_PEA_SHADOWS` | `Sexy::Image*` | 4 | 图片：`images/pea_shadows` |
| 6A7AD0 | `Sexy::IMAGE_WAVECENTER` | `Sexy::Image*` | 4 | 图片：`images/wavecenter` |
| 6A7AD4 | `Sexy::FONT_DWARVENTODCRAFT18GREENINSET` | `Sexy::Font*` | 4 | 字体：`data/DwarvenTodcraft18GreenInset.txt` |
| 6A7AD8 | `Sexy::FONT_BRIANNETOD32` | `Sexy::Font*` | 4 | 字体：`data/BrianneTod32.txt` |
| 6A7ADC | `Sexy::SOUND_CRAZYDAVEEXTRALONG1` | `int` | 4 | 声音编号：`sounds/crazydaveextralong1` |
| 6A7AE0 | `Sexy::IMAGE_ZOMBIEDIGGERHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieDiggerHead` |
| 6A7AE4 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_CHALLENGES_BUTTON` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_Challenges_button` |
| 6A7AE8 | `Sexy::IMAGE_SELECTORSCREEN_LEVELNUMBERS` | `Sexy::Image*` | 4 | 图片：`images/SelectorScreen_LevelNumbers` |
| 6A7AEC | `Sexy::IMAGE_POPCAP_LOGO` | `Sexy::Image*` | 4 | 图片：`images/PopCap_Logo` |
| 6A7AF0 | `Sexy::IMAGE_BACKGROUND_GREENHOUSE` | `Sexy::Image*` | 4 | 图片：`images/Background_Greenhouse` |
| 6A7AF4 | `Sexy::SOUND_GROAN` | `int` | 4 | 声音编号：`sounds/groan` |
| 6A7AF8 | `Sexy::IMAGE_REANIM_ZOMBIE_BUCKET2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_bucket2` |
| 6A7AFC | `Sexy::IMAGE_SEEDPACKETFLASH` | `Sexy::Image*` | 4 | 图片：`particles/SeedPacketFlash` |
| 6A7B00 | `Sexy::IMAGE_REANIM_ZOMBIE_CATAPULT_POLE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_catapult_pole` |
| 6A7B04 | `Sexy::IMAGE_STORE_MAINMENUBUTTON` | `Sexy::Image*` | 4 | 图片：`images/Store_MainMenuButton` |
| 6A7B08 | `Sexy::IMAGE_BACKGROUND2` | `Sexy::Image*` | 4 | 图片：`images/background2` |
| 6A7B0C | `Sexy::IMAGE_ALMANAC_ZOMBIECARD` | `Sexy::Image*` | 4 | 图片：`images/Almanac_ZombieCard` |
| 6A7B10 | `Sexy::IMAGE_REANIM_COINGLOW` | `Sexy::Image*` | 4 | 图片：`reanim/coinglow` |
| 6A7B14 | `Sexy::IMAGE_CRATER_ROOF_CENTER` | `Sexy::Image*` | 4 | 图片：`images/crater_roof_center` |
| 6A7B18 | `Sexy::IMAGE_ZOMBIEDANCERHEAD` | `Sexy::Image*` | 4 | 图片：`particles/ZombieDancerHead` |
| 6A7B1C | `Sexy::IMAGE_REANIM_ZOMBIE_MUSTACHE2` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_mustache2` |
| 6A7B20 | `Sexy::IMAGE_CRATER` | `Sexy::Image*` | 4 | 图片：`images/crater` |
| 6A7B24 | `Sexy::FONT_IMAGE_HOUSEOFTERROR28` | `Sexy::Image*` | 4 | 字体：`data/houseofterror28` |
| 6A7B28 | `Sexy::IMAGE_STORE_BACKGROUNDNIGHT` | `Sexy::Image*` | 4 | 图片：`images/Store_BackgroundNight` |
| 6A7B2C | `Sexy::SOUND_COBLAUNCH` | `int` | 4 | 声音编号：`sounds/coblaunch` |
| 6A7B30 | `Sexy::IMAGE_SNOWPEA_PARTICLES` | `Sexy::Image*` | 4 | 图片：`particles/snowpea_particles` |
| 6A7B34 | `Sexy::IMAGE_REANIM_ZOMBIE_PAPER_MADHEAD` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_paper_madhead` |
| 6A7B38 | `Sexy::IMAGE_PEA_SPLATS` | `Sexy::Image*` | 4 | 图片：`particles/pea_splats` |
| 6A7B3C | `Sexy::SOUND_BUNGEE_SCREAM3` | `int` | 4 | 声音编号：`sounds/bungee_scream3` |
| 6A7B40 | `Sexy::SOUND_BALLOON_POP` | `int` | 4 | 声音编号：`sounds/balloon_pop` |
| 6A7B44 | `Sexy::IMAGE_REANIM_SELECTORSCREEN_STARTADVENTURE_BUTTON` | `Sexy::Image*` | 4 | 图片：`reanim/SelectorScreen_StartAdventure_Button1` |
| 6A7B48 | `Sexy::IMAGE_ZEN_MONEYSIGN` | `Sexy::Image*` | 4 | 图片：`images/Zen_MoneySign` |
| 6A7B4C | `Sexy::IMAGE_OPTIONS_CHECKBOX0` | `Sexy::Image*` | 4 | 图片：`images/options_checkbox0` |
| 6A7B50 | `Sexy::SOUND_KERNELPULT2` | `int` | 4 | 声音编号：`sounds/kernelpult2` |
| 6A7B54 | `Sexy::SOUND_EXPLOSION` | `int` | 4 | 声音编号：`sounds/explosion` |
| 6A7B58 | `Sexy::IMAGE_REANIM_ZOMBIE_DIGGER_HARDHAT` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_digger_hardhat` |
| 6A7B5C | `Sexy::IMAGE_BACKGROUND_GREENHOUSE_OVERLAY` | `Sexy::Image*` | 4 | 图片：`images/Background_greenhouse_overlay` |
| 6A7B60 | `Sexy::SOUND_BUZZER` | `int` | 4 | 声音编号：`sounds/buzzer` |
| 6A7B64 | `Sexy::IMAGE_REANIM_ZOMBIE_CATAPULT_SIDING_DAMAGE` | `Sexy::Image*` | 4 | 图片：`reanim/Zombie_catapult_siding_damage` |

### 常量表

常量表和有初值的数据。

| 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 65247C | `initlocks$initializer$` | `function*` | 4 | 启动时初始化 `initlocks` 的函数指针 |
| 652480 | `initlocks$initializer$` | `function*` | 4 | 启动时初始化 `initlocks` 的函数指针 |
| 652484 | `init_atexit$initializer$` | `function*` | 4 | 启动时初始化 `init_atexit` 的函数指针 |
| 652488 | `classic_locale$initializer$` | `function*` | 4 | 启动时初始化 `classic_locale` 的函数指针 |
| 65248C | `vtMissing$initializer$` | `function*` | 4 | 启动时初始化 `vtMissing` 的函数指针 |
| 652490 | `TimeEarlyDaveEnterEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeEarlyDaveEnterEnd` 的函数指针 |
| 652494 | `TimeEarlyDaveLeaveStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeEarlyDaveLeaveStart` 的函数指针 |
| 652498 | `TimeEarlyDaveLeaveEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeEarlyDaveLeaveEnd` 的函数指针 |
| 65249C | `TimeSeedChoserSlideOnStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeSeedChoserSlideOnStart` 的函数指针 |
| 6524A0 | `TimeSeedChoserSlideOnEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeSeedChoserSlideOnEnd` 的函数指针 |
| 6524A4 | `TimeSeedChoserSlideOffStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeSeedChoserSlideOffStart` 的函数指针 |
| 6524A8 | `TimeSeedChoserSlideOffEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeSeedChoserSlideOffEnd` 的函数指针 |
| 6524AC | `TimeSeedBankOnStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeSeedBankOnStart` 的函数指针 |
| 6524B0 | `TimeSeedBankOnEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeSeedBankOnEnd` 的函数指针 |
| 6524B4 | `TimePanLeftStart$initializer$` | `function*` | 4 | 启动时初始化 `TimePanLeftStart` 的函数指针 |
| 6524B8 | `TimePanLeftEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimePanLeftEnd` 的函数指针 |
| 6524BC | `TimeSeedBankRightStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeSeedBankRightStart` 的函数指针 |
| 6524C0 | `TimeSeedBankRightEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeSeedBankRightEnd` 的函数指针 |
| 6524C4 | `TimeRollSodStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeRollSodStart` 的函数指针 |
| 6524C8 | `TimeRollSodEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeRollSodEnd` 的函数指针 |
| 6524CC | `TimeGraveStoneStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeGraveStoneStart` 的函数指针 |
| 6524D0 | `TimeGraveStoneEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeGraveStoneEnd` 的函数指针 |
| 6524D4 | `TimeLawnMowerStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeLawnMowerStart` 的函数指针 |
| 6524D8 | `TimeReadySetPlantStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeReadySetPlantStart` 的函数指针 |
| 6524DC | `TimeReadySetPlantEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeReadySetPlantEnd` 的函数指针 |
| 6524E0 | `TimeFogRollIn$initializer$` | `function*` | 4 | 启动时初始化 `TimeFogRollIn` 的函数指针 |
| 6524E4 | `TimeCrazyDaveEnterStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeCrazyDaveEnterStart` 的函数指针 |
| 6524E8 | `TimeCrazyDaveEnterEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeCrazyDaveEnterEnd` 的函数指针 |
| 6524EC | `TimeCrazyDaveLeaveStart$initializer$` | `function*` | 4 | 启动时初始化 `TimeCrazyDaveLeaveStart` 的函数指针 |
| 6524F0 | `TimeCrazyDaveLeaveEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeCrazyDaveLeaveEnd` 的函数指针 |
| 6524F4 | `TimeIntroEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeIntroEnd` 的函数指针 |
| 6524F8 | `LostTimeBrainGraphicStart$initializer$` | `function*` | 4 | 启动时初始化 `LostTimeBrainGraphicStart` 的函数指针 |
| 6524FC | `LostTimeBrainGraphicShake$initializer$` | `function*` | 4 | 启动时初始化 `LostTimeBrainGraphicShake` 的函数指针 |
| 652500 | `LostTimeBrainGraphicCancelShake$initializer$` | `function*` | 4 | 启动时初始化 `LostTimeBrainGraphicCancelShake` 的函数指针 |
| 652504 | `LostTimeBrainGraphicEnd$initializer$` | `function*` | 4 | 启动时初始化 `LostTimeBrainGraphicEnd` 的函数指针 |
| 652508 | `LostTimeEnd$initializer$` | `function*` | 4 | 启动时初始化 `LostTimeEnd` 的函数指针 |
| 65250C | `TimeIntro_LogoEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeIntro_LogoEnd` 的函数指针 |
| 652510 | `TimeIntro_PanRightEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeIntro_PanRightEnd` 的函数指针 |
| 652514 | `TimeIntro_FadeOut$initializer$` | `function*` | 4 | 启动时初始化 `TimeIntro_FadeOut` 的函数指针 |
| 652518 | `TimeIntro_FadeOutEnd$initializer$` | `function*` | 4 | 启动时初始化 `TimeIntro_FadeOutEnd` 的函数指针 |
| 65251C | `TimeIntro_End$initializer$` | `function*` | 4 | 启动时初始化 `TimeIntro_End` 的函数指针 |
| 652520 | `gTodVertexReservoir$initializer$` | `function*` | 4 | 启动时初始化 `gTodVertexReservoir` 的函数指针 |
| 652524 | `gFilterMap$initializer$` | `function*` | 4 | 启动时初始化 `gFilterMap` 的函数指针 |
| 652528 | `gLawnStringFormats$initializer$` | `function*` | 4 | 启动时初始化 `gLawnStringFormats` 的函数指针 |
| 65252C | `SAVE_FILE_DATE$initializer$` | `function*` | 4 | 启动时初始化 `SAVE_FILE_DATE` 的函数指针 |
| 652530 | `gRenderCommandPool$initializer$` | `function*` | 4 | 启动时初始化 `gRenderCommandPool` 的函数指针 |
| 652534 | `gHesitation$initializer$` | `function*` | 4 | 启动时初始化 `gHesitation` 的函数指针 |
| 652538 | `gTodDefaultStringFormats$initializer$` | `function*` | 4 | 启动时初始化 `gTodDefaultStringFormats` 的函数指针 |
| 65253C | `ZOMBIE_MINDCONTROLLED_COLOR$initializer$` | `function*` | 4 | 启动时初始化 `ZOMBIE_MINDCONTROLLED_COLOR` 的函数指针 |
| 658C08 | `sincos_lookup0` | `LOOKUP_T[1026]` | 4104 | ogg（Tremor）：反 MDCT 用的正弦、余弦表，513 对，角度为 2iπ/4096 |
| 659C10 | `sincos_lookup1` | `LOOKUP_T[1024]` | 4096 | ogg（Tremor）：反 MDCT 用的正弦、余弦表，512 对，角度为 (2i+1)π/4096 |
| 65AC10 | `FROMdB_LOOKUP` | `const ogg_int32_t[35]` | 140 | ogg（Tremor）：floor0 分贝转振幅的粗查表，35 项，每项差 4 分贝 |
| 65AC9C | `RGB_order` | `const int[3]` | 12 | libjpeg：减色时增加各分量级数的次序：绿、红、蓝；`select_ncolors` 内的静态变量 |
| 65ACA8 | `FROMdB2_LOOKUP` | `const ogg_int32_t[32]` | 128 | ogg（Tremor）：floor0 分贝转振幅的细查表，32 项，每项差 1/8 分贝 |
| 65AD28 | `INVSQ_LOOKUP_I` | `const long[65]` | 260 | ogg（Tremor）：平方根倒数查表，65 项，对应 0.5 到 1，65536 代表 1 |
| 65AE2C | `bl_order` | `const uch[19]` | 19 | zlib：压缩时写出 19 个位长码长度的次序，少用的排在后面 |
| 65AE40 | `INVSQ_LOOKUP_IDel` | `const long[64]` | 256 | ogg（Tremor）：INVSQ_LOOKUP_I 相邻两项的差，64 项，用于线性插值 |
| 65AF40 | `COS_LOOKUP_I` | `const ogg_int32_t[129]` | 516 | ogg（Tremor）：余弦查表，129 项，角度 0 到 π，16384 代表 1 |
| 65B148 | `barklook` | `const int[28]` | 112 | ogg（Tremor）：Bark 刻度 0～27 各自的起始频率（赫兹），28 项 |
| 65B1B8 | `MLOOP_1` | `const unsigned char[64]` | 64 | ogg（Tremor）：floor0 归一化的右移位数（10～15），64 项；0 表示改查 MLOOP_2 |
| 65B1F8 | `MLOOP_2` | `const unsigned char[64]` | 64 | ogg（Tremor）：floor0 归一化的右移位数（4～9），64 项；0 表示改查 MLOOP_3 |
| 65B238 | `MLOOP_3` | `const unsigned char[8]` | 8 | ogg（Tremor）：floor0 归一化的右移位数（0～3），8 项 |
| 65B240 | `FLOOR_fromdB_LOOKUP` | `const ogg_int32_t[256]` | 1024 | ogg（Tremor）：floor1 分贝转振幅的表，256 项，下标为曲线高度 |
| 65B640 | `_inflate_copyright` | `const char[47]` | 47 | zlib：解压部分的版权字符串（1.1.3 版），没有使用 |
| 65B670 | `cplens` | `const uInt[31]` | 124 | zlib：解压时长度码 257～285 的基础长度，31 项，末两项无效 |
| 65B6EC | `bits_dc_luminance` | `const UINT8[17]` | 17 | libjpeg：标准亮度直流霍夫曼表中各码长（1～16 位）的码数，第 0 项不用；`std_huff_tables` 内的静态变量 |
| 65B700 | `cplext` | `const uInt[31]` | 124 | zlib：解压时长度码 257～285 的附加位数，31 项，112 表示无效 |
| 65B77C | `val_dc_luminance` | `const UINT8[12]` | 12 | libjpeg：标准亮度直流霍夫曼表的符号，12 项，按码长从短到长排列；`std_huff_tables` 内的静态变量 |
| 65B788 | `cpdist` | `const uInt[30]` | 120 | zlib：解压时距离码 0～29 的基础距离，30 项 |
| 65B800 | `cpdext` | `const uInt[30]` | 120 | zlib：解压时距离码 0～29 的附加位数，30 项 |
| 65B878 | `aanscales` | `const INT16[64]` | 128 | libjpeg（jddctmgr.c）：解压用快速整数 DCT 的缩放系数，64 项，16384 代表 1；`start_pass` 内的静态变量 |
| 65B8F8 | `aanscalefactor` | `const double[8]` | 64 | libjpeg（jddctmgr.c）：解压用浮点 DCT 每行、每列的缩放系数，8 项；`start_pass` 内的静态变量 |
| 65B938 | `base_dither_matrix` | `const UINT8[16][16]` | 256 | libjpeg：减色用的 16×16 有序抖动矩阵，值 0～255 |
| 65BA38 | `extend_test` | `const int[16]` | 64 | libjpeg（jdhuff.c）：系数符号扩展的判断值，16 项，第 n 项为 2^(n-1) |
| 65BA78 | `extend_offset` | `const int[16]` | 64 | libjpeg（jdhuff.c）：系数符号扩展要加的偏移，16 项，第 n 项为 1-2^n |
| 65BAB8 | `extend_test` | `const int[16]` | 64 | libjpeg 渐进式解码（jdphuff.c）：系数符号扩展的判断值，16 项，第 n 项为 2^(n-1) |
| 65BAF8 | `extend_offset` | `const int[16]` | 64 | libjpeg 渐进式解码（jdphuff.c）：系数符号扩展要加的偏移，16 项，第 n 项为 1-2^n |
| 65BB38 | `aanscales` | `const INT16[64]` | 128 | libjpeg（jcdctmgr.c）：压缩用快速整数 DCT 的缩放系数，64 项，16384 代表 1；`start_pass_fdctmgr` 内的静态变量 |
| 65BBB8 | `aanscalefactor` | `const double[8]` | 64 | libjpeg（jcdctmgr.c）：压缩用浮点 DCT 每行、每列的缩放系数，8 项；`start_pass_fdctmgr` 内的静态变量 |
| 65BBF8 | `vwin64` | `LOOKUP_T[32]` | 128 | ogg（Tremor）：块长 64 的窗函数上升半边，32 项 |
| 65BC78 | `vwin128` | `LOOKUP_T[64]` | 256 | ogg（Tremor）：块长 128 的窗函数上升半边，64 项 |
| 65BD78 | `vwin256` | `LOOKUP_T[128]` | 512 | ogg（Tremor）：块长 256 的窗函数上升半边，128 项 |
| 65BF78 | `vwin512` | `LOOKUP_T[256]` | 1024 | ogg（Tremor）：块长 512 的窗函数上升半边，256 项 |
| 65C378 | `vwin1024` | `LOOKUP_T[512]` | 2048 | ogg（Tremor）：块长 1024 的窗函数上升半边，512 项 |
| 65CB78 | `vwin2048` | `LOOKUP_T[1024]` | 4096 | ogg（Tremor）：块长 2048 的窗函数上升半边，1024 项 |
| 65DB78 | `vwin4096` | `LOOKUP_T[2048]` | 8192 | ogg（Tremor）：块长 4096 的窗函数上升半边，2048 项 |
| 65FB78 | `vwin8192` | `LOOKUP_T[4096]` | 16384 | ogg（Tremor）：块长 8192 的窗函数上升半边，4096 项 |
| 663B78 | `border` | `const uInt[19]` | 76 | zlib：解压时读取 19 个位长码长度的次序 |
| 663BC4 | `bits_dc_chrominance` | `const UINT8[17]` | 17 | libjpeg：标准色度直流霍夫曼表中各码长（1～16 位）的码数，第 0 项不用；`std_huff_tables` 内的静态变量 |
| 663BD8 | `extra_lbits` | `const int[29]` | 116 | zlib：压缩时 29 个长度码各自的附加位数 |
| 663C4C | `val_dc_chrominance` | `const UINT8[12]` | 12 | libjpeg：标准色度直流霍夫曼表的符号，12 项，按码长从短到长排列；`std_huff_tables` 内的静态变量 |
| 663C58 | `extra_dbits` | `const int[30]` | 120 | zlib：压缩时 30 个距离码各自的附加位数 |
| 663CD0 | `extra_blbits` | `const int[19]` | 76 | zlib：压缩时 19 个位长码各自的附加位数 |
| 663D1C | `bits_ac_luminance` | `const UINT8[17]` | 17 | libjpeg：标准亮度交流霍夫曼表中各码长（1～16 位）的码数，第 0 项不用；`std_huff_tables` 内的静态变量 |
| 663D30 | `static_ltree` | `const ct_data[288]` | 1152 | zlib：压缩用固定霍夫曼树的字面量和长度码表，288 项，每项为编码和码长 |
| 6641B0 | `static_dtree` | `const ct_data[30]` | 120 | zlib：压缩用固定霍夫曼树的距离码表，30 项，码长都是 5 位 |
| 664228 | `__dist_code` | `const unsigned char[512]` | 512 | zlib：匹配距离转距离码的表，512 项；距离 256 以上除以 128 后查后半 |
| 664428 | `__length_code` | `const unsigned char[256]` | 256 | zlib：匹配长度（减 3）转长度码的表，256 项 |
| 664528 | `base_length` | `const int[29]` | 116 | zlib：29 个长度码各自的起始长度（减 3 后） |
| 66459C | `bits_ac_chrominance` | `const UINT8[17]` | 17 | libjpeg：标准色度交流霍夫曼表中各码长（1～16 位）的码数，第 0 项不用；`std_huff_tables` 内的静态变量 |
| 6645B0 | `base_dist` | `const int[30]` | 120 | zlib：30 个距离码各自的起始距离（减 1 后） |
| 664628 | `_jpeg_natural_order` | `const int[80]` | 320 | libjpeg：之字形次序转自然次序的表，64 项，另加 16 个 63 防越界 |
| 664768 | `first_pool_slop` | `const size_t[2]` | 8 | libjpeg：首个小对象内存池多申请的字节数：永久类 1600，图像类 16000 |
| 664770 | `extra_pool_slop` | `const size_t[2]` | 8 | libjpeg：后续小对象内存池多申请的字节数：永久类 0，图像类 5000 |
| 664778 | `_deflate_copyright` | `const char[53]` | 53 | zlib：压缩部分的版权字符串（1.1.3 版），没有使用 |
| 6647B0 | `configuration_table` | `const config[10]` | 120 | zlib：压缩级别 0～9 的参数：匹配长度门槛、搜索次数上限和压缩函数 |
| 664828 | `_jpeg_std_message_table` | `const char* const[125]` | 500 | libjpeg：标准的错误和提示文字表，124 条加结尾空指针，下标为信息编号 |
| 664A1C | `png_digit` | `PNG_CONST char[16]` | 16 | libpng：十六进制数字字符表（16 项），出错信息里把块名的非字母字符写成 [XX] |
| 664A5C | `CHILLED_SPEED_FACTOR` | `const float` | 4 | 僵尸被减速时的移动速度倍率，0.4 |
| 664A60 | `std_luminance_quant_tbl` | `const unsigned int[64]` | 256 | libjpeg：标准亮度量化表（64 项，对应品质 50）；`jpeg_set_linear_quality` 内的静态变量 |
| 664B60 | `std_chrominance_quant_tbl` | `const unsigned int[64]` | 256 | libjpeg：标准色度量化表（64 项，对应品质 50）；`jpeg_set_linear_quality` 内的静态变量 |
| 664C60 | `val_ac_luminance` | `const UINT8[162]` | 162 | libjpeg：标准亮度交流霍夫曼表的符号，162 项，按码长从短到长排列；`std_huff_tables` 内的静态变量 |
| 664D08 | `val_ac_chrominance` | `const UINT8[162]` | 162 | libjpeg：标准色度交流霍夫曼表的符号，162 项，按码长从短到长排列；`std_huff_tables` 内的静态变量 |
| 664DB0 | `gRegKeyTranslationTable` | `const char[94][2]` | 188 | 注册名里重音字母换成普通字母的对照表，93 对加结尾的 0；验证注册码时用 |
| 664E6C | `THOWN_ZOMBIE_GRAVITY` | `const float` | 4 | 被伽刚特尔扔出的小鬼受的重力：垂直速度每帧减 0.05 |
| 664E70 | `DYNAMIC_DATA_BLOCK` | `const char[400]` | 400 | 嵌在程序里的数据块，每 80 字节一段：第 2 段是构建编号和日期，第 3 段是签名码 |
| 665000 | `crc_table` | `const uLongf[256]` | 1024 | zlib：CRC-32 查表，256 项 |
| 665410 | `CLIP_HEIGHT_OFF` | `const float` | 4 | 僵尸裁剪高度的特殊值 -200，表示不裁剪；也当作从墓碑钻出时的起始高度 |
| 665414 | `CLIP_HEIGHT_LIMIT` | `const float` | 4 | 僵尸的裁剪高度大于 -100 才生效，裁掉图像和判定范围的下端 |
| 665418 | `BOSS_BALL_OFFSET_Y` | `const float` | 4 | 僵王博士的火球、冰球相对所在行的纵向偏移，-90 像素 |
| 66541C | `STINKY_COIN_OFFSET_Y` | `const float` | 4 | 禅境花园的蜗牛捡钱币时，目标点比钱币坐标低 30 像素 |
| 665420 | `DEFAULT_FIELD_PLACEHOLDER` | `const float` | 4 | 动画变换数据的占位值 -10000，表示这一帧没有写，沿用前一帧的值 |
| 665424 | `SOUND_EFFECT_VOLUME_FACTOR` | `const float` | 4 | 音效音量的比例（头文件里的常量，每个目标文件一份） |
| 665428 | `SOUND_EFFECT_VOLUME_FACTOR` | `const float` | 4 | 音效音量的比例（头文件里的常量，每个目标文件一份） |
| 66542C | `gLawnStringFormatCount` | `const int` | 4 | gLawnStringFormats 的项数，固定为 12；代码里已写死，改它无效 |
| 665430 | `gFlowerCenter` | `const float[3][2]` | 24 | 主菜单 3 朵花的中心坐标（x、y）；点在 20 像素以内就播放花的动画 |
| 6752A0 | `aMaskData` | `const unsigned short[5]` | 10 | EncodingParser::GetUTF8Char：判断 UTF-8 首字节的掩码，5 项，对应 1～5 个后续字节；`Sexy::EncodingParser::GetUTF8Char` 内的静态变量 |
| 676A8C | `aMaskData` | `const unsigned short[5]` | 10 | Buffer.cpp 的 GetUTF8Char：判断 UTF-8 首字节的掩码，5 项，对应 1～5 个后续字节；`GetUTF8Char` 内的静态变量 |
| 69B148 | `_inflate_mask` | `unsigned int[17]` | 68 | zlib：取低 n 位的掩码，17 项，下标 n 为 0～16 |
| 69B1A0 | `fixed_tl` | `inflate_huft[512]` | 4096 | zlib：固定霍夫曼块的字面量和长度解码表，512 项，一次查 9 位 |
| 69C1A0 | `fixed_td` | `inflate_huft[32]` | 256 | zlib：固定霍夫曼块的距离解码表，32 项，一次查 5 位 |
| 69C2A0 | `mask` | `unsigned long[33]` | 132 | ogg（Tremor）：读取 n 位数据时的掩码，33 项，下标 n 为 0～32 |
| 69C3B0 | `crc_lookup` | `ogg_uint32_t[256]` | 1024 | ogg（Tremor）：Ogg 页校验和的 CRC-32 查表，256 项 |
| 69C7C0 | `onebppswaptable` | `png_byte[256]` | 256 | libpng：每像素 1 位时，把字节内像素次序倒过来的表，256 项 |
| 69C8C0 | `twobppswaptable` | `png_byte[256]` | 256 | libpng：每像素 2 位时，把字节内像素次序倒过来的表，256 项 |
| 69C9C0 | `fourbppswaptable` | `png_byte[256]` | 256 | libpng：每像素 4 位时，把字节内像素次序倒过来的表，256 项 |
| 69D050 | `gMsgTable` | `struct{DWORD,char*}[30]` | 240 | 崩溃报告用的异常代码和名称对照表，29 种，末项 0xFFFFFFFF 表示结束 |
| 69D140 | `aKeyCodeArray` | `KeyNameEntry[87]` | 1392 | 按键名称和按键代码（KeyCode）的对照表，87 项 |
| 69D6C0 | `gFingerCursorData` | `unsigned char[256]` | 256 | 手形鼠标指针的图形，32×32 单色，前 128 字节是 AND 掩码，后 128 字节是 XOR 掩码 |
| 69D7C0 | `gDraggingCursorData` | `unsigned char[256]` | 256 | 拖动时的手形鼠标指针图形，格式同 gFingerCursorData |
| 69D908 | `gInitialListWidgetColors` | `int[6][3]` | 72 | 列表控件的默认颜色，6 项 RGB：背景、外框、文字、悬停、选中、选中文字 |
| 69D998 | `gButtonWidgetColors` | `int[6][3]` | 72 | 按钮的默认颜色，6 项 RGB：文字、悬停文字、深外框、浅外框、中外框、底色 |
| 69D9E0 | `gDialogColors` | `int[7][3]` | 84 | 对话框的默认颜色，7 项 RGB：标题、正文、页脚、按钮文字、悬停按钮文字、底色、外框 |
| 69DA38 | `gDialogButtonColors` | `int[6][3]` | 72 | 对话框按钮的默认颜色，6 项 RGB，次序同 gButtonWidgetColors |
| 69DA80 | `gZombieDefs` | `ZombieDefinition[33]` | 924 | 33 种僵尸的定义：动画、出怪点数、起始关卡、最早波次、出怪权重、名字，下标为 ZombieType |
| 69DE50 | `gGreenhouseGridPlacement` | `SpecialGridPlacement[32]` | 512 | 禅境花园温室的 32 个盆栽位置：像素坐标和行列号（8 列 4 行） |
| 69E050 | `gMushroomGridPlacement` | `SpecialGridPlacement[8]` | 128 | 禅境花园蘑菇园的 8 个盆栽位置：像素坐标和行列号 |
| 69E0D0 | `gAquariumGridPlacement` | `SpecialGridPlacement[8]` | 128 | 禅境花园水族馆的 8 个盆栽位置：像素坐标和行列号 |
| 69E160 | `gTrailDefFields` | `DefField[10]` | 160 | 拖尾定义的字段表（名字、偏移、类型），9 项加结尾 |
| 69E200 | `gParticleTypeSymbols` | `DefSymbol[12]` | 96 | 粒子力场类型的名字和数值，11 种加结尾；正式版只用来算定义校验值 |
| 69E290 | `gParticleFlagSymbols` | `DefSymbol[13]` | 104 | 粒子标志的名字和位号，12 种加结尾；正式版只用来算定义校验值 |
| 69E350 | `gEmitterDefFields` | `DefField[50]` | 800 | 粒子发射器定义的字段表（名字、偏移、类型），49 项加结尾 |
| 69E6B0 | `gResources` | `void*[627]` | 2508 | 全部图片、字体、音效变量的地址，626 项加结尾空指针，下标为 ResourceId |
| 69F088 | `gReanimatorTransformDefFields` | `DefField[12]` | 192 | 动画变换的字段表：位置、倾斜、缩放、帧、透明度、图片、字体、文字，11 项加结尾 |
| 69F1C0 | `gProjectileDefinition` | `ProjectileDefinition[14]` | 168 | 14 种子弹的定义：类型、贴图行号（全为 0）、伤害，下标为 ProjectileType |
| 69F2B0 | `gPlantDefs` | `PlantDefinition[53]` | 1908 | 53 种植物的定义：动画、阳光价格、冷却时间、攻击或产出间隔、名字等，下标为 SeedType |
| 69FA28 | `gLawnDialogColors` | `int[7][3]` | 84 | 游戏对话框的默认颜色，7 项 RGB，次序同 gDialogColors；标题和正文随后改成金黄色 |
| 69FA80 | `gLawnEditWidgetColors` | `int[5][4]` | 80 | 游戏输入框的颜色，5 项 RGBA，次序同 gEditWidgetColors |
| 69FAD0 | `gLawnFoleyParamArray` | `FoleyParams[104]` | 5408 | 104 种音效组的参数：音高变化范围、随机选用的音效（最多 10 个）和标志，下标为 FoleyType |
| 6A0FF0 | `gLawnParticleArray` | `ParticleParams[106]` | 848 | 106 种粒子效果的定义文件名，下标为 ParticleEffect |
| 6A1340 | `gLawnReanimationArray` | `ReanimationParams[143]` | 1716 | 143 种动画的定义文件名和标志，下标为 ReanimationType |
| 6A1A00 | `gGameButtonColors` | `int[6][3]` | 72 | GameButton 按钮的默认颜色，6 项 RGB，次序同 gButtonWidgetColors |
| 6A1A68 | `gDefTrackEaseSymbols` | `DefSymbol[13]` | 104 | 参数轨道曲线的名字和 TodCurves 值，12 种加结尾；只供解析 XML，正式版没有使用 |
| 6A1AD8 | `gCreditsTiming` | `CreditsTiming[268]` | 4288 | 片尾 MV 的歌词时间表，268 项：动画帧号、向日葵口型、歌词字的横坐标、脑子图标的动作 |
| 6A2BA0 | `gChallengeDefs` | `ChallengeDefinition[72]` | 1728 | 72 个模式（生存、小游戏、解谜等）的定义：图标、所在页和行列、名字，下标为 GameMode 减 1 |
| 6A3260 | `gArtChallengeWallnut` | `SeedType[6][9]` | 216 | 隐藏小游戏“坚果艺术”的图案，6 行 9 列，每格要种的植物（坚果），-1 表示不用种 |
| 6A3338 | `gArtChallengeSunFlower` | `SeedType[6][9]` | 216 | 隐藏小游戏“太阳花艺术”的图案，6 行 9 列，每格要种的植物，-1 表示不用种 |
| 6A3410 | `gArtChallengeStarfruit` | `SeedType[6][9]` | 216 | 小游戏“看星星”的图案，6 行 9 列，每格要种的植物（杨桃），-1 表示不用种 |
| 6A34E8 | `gZombieWaves` | `int[50]` | 200 | 冒险模式 50 关的僵尸波数（4～30），下标为关卡减 1；二周目起多数关再增加 |
| 6A35B0 | `gZombieAllowedLevels` | `ZombieAllowedLevels[33]` | 6732 | 冒险模式出怪表：33 种僵尸在 50 关里各自能否出现（1 能），下标为 ZombieType |
| 6A5010 | `gLawnStringFormats` | `TodStringListFormat[12]` | 384 | 游戏文字的 12 种格式标记（如 {KEYWORD}）：名字、字体、颜色、行距增减、标志 |

### 虚表

虚函数表：每 4 字节是一个虚函数的地址。

| 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 652630 | `std::bad_alloc::vftable` | `function*[2]` | 8 | 类 `std::bad_alloc` 的虚表，2 个函数 |
| 65263C | `std::logic_error::vftable` | `function*[2]` | 8 | 类 `std::logic_error` 的虚表，2 个函数 |
| 652648 | `std::length_error::vftable` | `function*[2]` | 8 | 类 `std::length_error` 的虚表，2 个函数 |
| 652654 | `std::out_of_range::vftable` | `function*[2]` | 8 | 类 `std::out_of_range` 的虚表，2 个函数 |
| 652688 | `std::locale::facet::vftable` | `function*[1]` | 4 | 类 `std::locale::facet` 的虚表，1 个函数 |
| 652690 | `std::locale::_Locimp::vftable` | `function*[1]` | 4 | 类 `std::locale::_Locimp` 的虚表，1 个函数 |
| 652724 | `??_7?$ctype@D@std@@6B@` | `function*[11]` | 44 | 类 `std::ctype<char>` 的虚表，11 个函数 |
| 652754 | `??_7?$num_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `function*[12]` | 48 | 类 `std::num_get<char>` 的虚表，12 个函数 |
| 652788 | `??_7?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `function*[9]` | 36 | 类 `std::num_put<char>` 的虚表，9 个函数 |
| 6527B0 | `??_7?$codecvt@DDH@std@@6B@` | `function*[8]` | 32 | 类 `std::codecvt<char, char, int>` 的虚表，8 个函数 |
| 6527D4 | `??_7?$numpunct@D@std@@6B@` | `function*[6]` | 24 | 类 `std::numpunct<char>` 的虚表，6 个函数 |
| 6527F0 | `std::runtime_error::vftable` | `function*[2]` | 8 | 类 `std::runtime_error` 的虚表，2 个函数 |
| 652898 | `??_7?$codecvt@_WDH@std@@6B@` | `function*[8]` | 32 | 类 `std::codecvt<wchar_t, char, int>` 的虚表，8 个函数 |
| 6528BC | `??_7?$codecvt@GDH@std@@6B@` | `function*[8]` | 32 | 类 `std::codecvt<unsigned short, char, int>` 的虚表，8 个函数 |
| 6528E4 | `??_7?$ctype@_W@std@@6B@` | `function*[15]` | 60 | 类 `std::ctype<wchar_t>` 的虚表，15 个函数 |
| 652924 | `??_7?$ctype@G@std@@6B@` | `function*[15]` | 60 | 类 `std::ctype<unsigned short>` 的虚表，15 个函数 |
| 652964 | `??_7?$time_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `function*[2]` | 8 | 类 `std::time_put<wchar_t>` 的虚表，2 个函数 |
| 652970 | `??_7?$num_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `function*[12]` | 48 | 类 `std::num_get<wchar_t>` 的虚表，12 个函数 |
| 6529A4 | `??_7?$num_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `function*[9]` | 36 | 类 `std::num_put<wchar_t>` 的虚表，9 个函数 |
| 6529CC | `??_7?$collate@_W@std@@6B@` | `function*[4]` | 16 | 类 `std::collate<wchar_t>` 的虚表，4 个函数 |
| 6529E0 | `??_7?$messages@_W@std@@6B@` | `function*[4]` | 16 | 类 `std::messages<wchar_t>` 的虚表，4 个函数 |
| 6529F4 | `??_7?$money_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `function*[3]` | 12 | 类 `std::money_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` 的虚表，3 个函数 |
| 652A04 | `??_7?$money_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `function*[3]` | 12 | 类 `std::money_put<wchar_t>` 的虚表，3 个函数 |
| 652A14 | `??_7?$_Mpunct@_W@std@@6B@` | `function*[10]` | 40 | 类 `std::_Mpunct<wchar_t>` 的虚表，10 个函数 |
| 652A40 | `??_7?$num_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `function*[12]` | 48 | 类 `std::num_get<unsigned short>` 的虚表，12 个函数 |
| 652A74 | `??_7?$num_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `function*[9]` | 36 | 类 `std::num_put<unsigned short>` 的虚表，9 个函数 |
| 652A9C | `??_7?$collate@G@std@@6B@` | `function*[4]` | 16 | 类 `std::collate<unsigned short>` 的虚表，4 个函数 |
| 652AB0 | `??_7?$messages@G@std@@6B@` | `function*[4]` | 16 | 类 `std::messages<unsigned short>` 的虚表，4 个函数 |
| 652AC4 | `??_7?$money_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `function*[3]` | 12 | 类 `std::money_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` 的虚表，3 个函数 |
| 652AD4 | `??_7?$money_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `function*[3]` | 12 | 类 `std::money_put<unsigned short>` 的虚表，3 个函数 |
| 652AE4 | `??_7?$_Mpunct@G@std@@6B@` | `function*[10]` | 40 | 类 `std::_Mpunct<unsigned short>` 的虚表，10 个函数 |
| 652B10 | `??_7?$time_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `function*[2]` | 8 | 类 `std::time_put<unsigned short>` 的虚表，2 个函数 |
| 652B1C | `??_7?$numpunct@_W@std@@6B@` | `function*[6]` | 24 | 类 `std::numpunct<wchar_t>` 的虚表，6 个函数 |
| 652B38 | `??_7?$numpunct@G@std@@6B@` | `function*[6]` | 24 | 类 `std::numpunct<unsigned short>` 的虚表，6 个函数 |
| 652B54 | `??_7?$moneypunct@_W$0A@@std@@6B@` | `function*[10]` | 40 | 类 `std::moneypunct<wchar_t, 0>` 的虚表，10 个函数 |
| 652B80 | `??_7?$moneypunct@_W$00@std@@6B@` | `function*[10]` | 40 | 类 `std::moneypunct<wchar_t, 1>` 的虚表，10 个函数 |
| 652BAC | `??_7?$moneypunct@G$0A@@std@@6B@` | `function*[10]` | 40 | 类 `std::moneypunct<unsigned short, 0>` 的虚表，10 个函数 |
| 652BD8 | `??_7?$moneypunct@G$00@std@@6B@` | `function*[10]` | 40 | 类 `std::moneypunct<unsigned short, 1>` 的虚表，10 个函数 |
| 652CEC | `??_7?$time_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `function*[7]` | 28 | 类 `std::time_get<wchar_t, std::istreambuf_iterator<wchar_t, std::char_traits<wchar_t>>>` 的虚表，7 个函数 |
| 652D0C | `??_7?$time_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `function*[7]` | 28 | 类 `std::time_get<unsigned short, std::istreambuf_iterator<unsigned short, std::char_traits<unsigned short>>>` 的虚表，7 个函数 |
| 652D34 | `??_7?$collate@D@std@@6B@` | `function*[4]` | 16 | 类 `std::collate<char>` 的虚表，4 个函数 |
| 652D48 | `??_7?$messages@D@std@@6B@` | `function*[4]` | 16 | 类 `std::messages<char>` 的虚表，4 个函数 |
| 652D5C | `??_7?$money_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `function*[3]` | 12 | 类 `std::money_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` 的虚表，3 个函数 |
| 652D6C | `??_7?$money_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `function*[3]` | 12 | 类 `std::money_put<char>` 的虚表，3 个函数 |
| 652D7C | `??_7?$_Mpunct@D@std@@6B@` | `function*[10]` | 40 | 类 `std::_Mpunct<char>` 的虚表，10 个函数 |
| 652DA8 | `??_7?$time_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `function*[2]` | 8 | 类 `std::time_put<char>` 的虚表，2 个函数 |
| 652DB4 | `??_7?$moneypunct@D$0A@@std@@6B@` | `function*[10]` | 40 | 类 `std::moneypunct<char, 0>` 的虚表，10 个函数 |
| 652DE0 | `??_7?$moneypunct@D$00@std@@6B@` | `function*[10]` | 40 | 类 `std::moneypunct<char, 1>` 的虚表，10 个函数 |
| 652E0C | `??_7?$time_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `function*[7]` | 28 | 类 `std::time_get<char, std::istreambuf_iterator<char, std::char_traits<char>>>` 的虚表，7 个函数 |
| 652F70 | `std::exception::vftable` | `function*[2]` | 8 | 类 `std::exception` 的虚表，2 个函数 |
| 652F90 | `std::bad_cast::vftable` | `function*[2]` | 8 | 类 `std::bad_cast` 的虚表，2 个函数 |
| 652F9C | `std::bad_typeid::vftable` | `function*[2]` | 8 | 类 `std::bad_typeid` 的虚表，2 个函数 |
| 652FA8 | `std::__non_rtti_object::vftable` | `function*[2]` | 8 | 类 `std::__non_rtti_object` 的虚表，2 个函数 |
| 652FB4 | `type_info::vftable` | `function*[1]` | 4 | 类 `type_info` 的虚表，1 个函数 |
| 653080 | `std::bad_exception::vftable` | `function*[2]` | 8 | 类 `std::bad_exception` 的虚表，2 个函数 |
| 6553E8 | `_com_error::vftable` | `function*[1]` | 4 | 类 `_com_error` 的虚表，1 个函数 |
| 6555C0 | `AlmanacDialog::vftable` | `function*[78]` | 312 | 类 `AlmanacDialog` 的虚表，78 个函数 |
| 6556F8 | `AlmanacDialog::vftable` | `function*[7]` | 28 | 类 `AlmanacDialog` 的虚表，7 个函数 |
| 655B90 | `AwardScreen::vftable` | `function*[70]` | 280 | 类 `AwardScreen` 的虚表，70 个函数 |
| 656CA8 | `Board::vftable` | `function*[70]` | 280 | 类 `Board` 的虚表，70 个函数 |
| 656DC0 | `Board::vftable` | `function*[7]` | 28 | 类 `Board` 的虚表，7 个函数 |
| 657A18 | `ChallengeScreen::vftable` | `function*[70]` | 280 | 类 `ChallengeScreen` 的虚表，70 个函数 |
| 657B30 | `ChallengeScreen::vftable` | `function*[7]` | 28 | 类 `ChallengeScreen` 的虚表，7 个函数 |
| 657BDC | `Sexy::EditListener::vftable` | `function*[4]` | 16 | 类 `Sexy::EditListener` 的虚表，4 个函数 |
| 657E28 | `ContinueDialog::vftable` | `function*[78]` | 312 | 类 `ContinueDialog` 的虚表，78 个函数 |
| 657F60 | `ContinueDialog::vftable` | `function*[7]` | 28 | 类 `ContinueDialog` 的虚表，7 个函数 |
| 658168 | `CreditScreen::vftable` | `function*[70]` | 280 | 类 `CreditScreen` 的虚表，70 个函数 |
| 658280 | `CreditScreen::vftable` | `function*[7]` | 28 | 类 `CreditScreen` 的虚表，7 个函数 |
| 6582A0 | `CreditsOverlay::vftable` | `function*[70]` | 280 | 类 `CreditsOverlay` 的虚表，70 个函数 |
| 658584 | `DataReader::vftable` | `function*[1]` | 4 | 类 `DataReader` 的虚表，1 个函数 |
| 658588 | `DataReaderException::vftable` | `function*[2]` | 8 | 类 `DataReaderException` 的虚表，2 个函数 |
| 6585D4 | `DataSync::vftable` | `function*[1]` | 4 | 类 `DataSync` 的虚表，1 个函数 |
| 6585DC | `DataWriter::vftable` | `function*[1]` | 4 | 类 `DataWriter` 的虚表，1 个函数 |
| 658710 | `NewLawnButton::vftable` | `function*[73]` | 292 | 类 `NewLawnButton` 的虚表，73 个函数 |
| 658838 | `LawnStoneButton::vftable` | `function*[73]` | 292 | 类 `LawnStoneButton` 的虚表，73 个函数 |
| 665540 | `GameSelector::vftable` | `function*[70]` | 280 | 类 `GameSelector` 里 `Widget` 子对象的虚表，70 个函数 |
| 665658 | `GameSelector::vftable` | `function*[7]` | 28 | 类 `GameSelector` 的虚表，7 个函数 |
| 665678 | `GameSelectorOverlay::vftable` | `function*[70]` | 280 | 类 `GameSelectorOverlay` 的虚表，70 个函数 |
| 667BA0 | `LawnApp::vftable` | `function*[108]` | 432 | 类 `LawnApp` 的虚表，108 个函数 |
| 667D50 | `LawnApp::vftable` | `function*[2]` | 8 | 类 `LawnApp` 的虚表，2 个函数 |
| 667D70 | `LawnEditWidget::vftable` | `function*[77]` | 308 | 类 `LawnEditWidget` 的虚表，77 个函数 |
| 667ED0 | `LawnDialog::vftable` | `function*[78]` | 312 | 类 `LawnDialog` 的虚表，78 个函数 |
| 668008 | `LawnDialog::vftable` | `function*[7]` | 28 | 类 `LawnDialog` 的虚表，7 个函数 |
| 668028 | `ReanimationWidget::vftable` | `function*[70]` | 280 | 类 `ReanimationWidget` 的虚表，70 个函数 |
| 668140 | `GameOverDialog::vftable` | `function*[78]` | 312 | 类 `GameOverDialog` 的虚表，78 个函数 |
| 668278 | `GameOverDialog::vftable` | `function*[7]` | 28 | 类 `GameOverDialog` 里 `ButtonListener` 子对象的虚表，7 个函数（主表另有一张，78 个函数） |
| 6686B0 | `Sexy::SliderListener::vftable` | `function*[1]` | 4 | 类 `Sexy::SliderListener` 的虚表，1 个函数 |
| 6686B4 | `Sexy::CheckboxListener::vftable` | `function*[1]` | 4 | 类 `Sexy::CheckboxListener` 的虚表，1 个函数 |
| 6686B8 | `NewOptionsDialog::vftable` | `function*[76]` | 304 | 类 `NewOptionsDialog` 的虚表，76 个函数 |
| 6687E8 | `NewOptionsDialog::vftable` | `function*[7]` | 28 | 类 `NewOptionsDialog` 的虚表，7 个函数 |
| 668804 | `NewOptionsDialog::vftable` | `function*[1]` | 4 | 类 `NewOptionsDialog` 的虚表，1 个函数 |
| 668808 | `NewOptionsDialog::vftable` | `function*[1]` | 4 | 类 `NewOptionsDialog` 的虚表，1 个函数 |
| 668840 | `NewUserDialog::vftable` | `function*[78]` | 312 | 类 `NewUserDialog` 的虚表，78 个函数 |
| 668978 | `NewUserDialog::vftable` | `function*[7]` | 28 | 类 `NewUserDialog` 的虚表，7 个函数 |
| 668994 | `NewUserDialog::vftable` | `function*[4]` | 16 | 类 `NewUserDialog` 的虚表，4 个函数 |
| 6690E8 | `ProfileMgr::vftable` | `function*[1]` | 4 | 类 `ProfileMgr` 的虚表，1 个函数 |
| 66D578 | `SeedChooserScreen::vftable` | `function*[72]` | 288 | 类 `SeedChooserScreen` 的虚表，72 个函数 |
| 66D698 | `ImitaterDialog::vftable` | `function*[78]` | 312 | 类 `ImitaterDialog` 的虚表，78 个函数 |
| 66D7D0 | `ImitaterDialog::vftable` | `function*[7]` | 28 | 类 `ImitaterDialog` 的虚表，7 个函数 |
| 66DAF0 | `StoreScreen::vftable` | `function*[76]` | 304 | 类 `StoreScreen` 的虚表，76 个函数 |
| 66DC20 | `StoreScreen::vftable` | `function*[7]` | 28 | 类 `StoreScreen` 的虚表，7 个函数 |
| 66DC40 | `StoreScreenOverlay::vftable` | `function*[70]` | 280 | 类 `StoreScreenOverlay` 的虚表，70 个函数 |
| 66DD90 | `TitleScreen::vftable` | `function*[70]` | 280 | 类 `TitleScreen` 的虚表，70 个函数 |
| 66DEA8 | `TitleScreen::vftable` | `function*[7]` | 28 | 类 `TitleScreen` 的虚表，7 个函数 |
| 66E4E8 | `Sexy::ListListener::vftable` | `function*[3]` | 12 | 类 `Sexy::ListListener` 的虚表，3 个函数 |
| 66E4F8 | `UserDialog::vftable` | `function*[78]` | 312 | 类 `UserDialog` 的虚表，78 个函数 |
| 66E630 | `UserDialog::vftable` | `function*[7]` | 28 | 类 `UserDialog` 的虚表，7 个函数 |
| 66E64C | `UserDialog::vftable` | `function*[3]` | 12 | 类 `UserDialog` 的虚表，3 个函数 |
| 66E658 | `UserDialog::vftable` | `function*[4]` | 16 | 类 `UserDialog` 的虚表，4 个函数 |
| 66F794 | `Sexy::Widget::vftable` | `function*[70]` | 280 | 类 `Sexy::Widget` 的虚表，70 个函数 |
| 66F8B4 | `Sexy::WidgetManager::vftable` | `function*[30]` | 120 | 类 `Sexy::WidgetManager` 的虚表，30 个函数 |
| 66F934 | `Sexy::WidgetContainer::vftable` | `function*[30]` | 120 | 类 `Sexy::WidgetContainer` 的虚表，30 个函数 |
| 66F9B0 | `Sexy::ButtonListener::vftable` | `function*[7]` | 28 | 类 `Sexy::ButtonListener` 的虚表，7 个函数 |
| 66F9D4 | `Sexy::Dialog::vftable` | `function*[76]` | 304 | 类 `Sexy::Dialog` 的虚表，76 个函数 |
| 66FB08 | `Sexy::Dialog::vftable` | `function*[7]` | 28 | 类 `Sexy::Dialog` 的虚表，7 个函数 |
| 66FB2C | `Sexy::ButtonWidget::vftable` | `function*[73]` | 292 | 类 `Sexy::ButtonWidget` 的虚表，73 个函数 |
| 66FC54 | `Sexy::DialogButton::vftable` | `function*[73]` | 292 | 类 `Sexy::DialogButton` 的虚表，73 个函数 |
| 66FD7C | `Sexy::ScrollListener::vftable` | `function*[1]` | 4 | 类 `Sexy::ScrollListener` 的虚表，1 个函数 |
| 66FD84 | `Sexy::Slider::vftable` | `function*[72]` | 288 | 类 `Sexy::Slider` 的虚表，72 个函数 |
| 66FEAC | `Sexy::ListWidget::vftable` | `function*[84]` | 336 | 类 `Sexy::ListWidget` 的虚表，84 个函数 |
| 670000 | `Sexy::ListWidget::vftable` | `function*[1]` | 4 | 类 `Sexy::ListWidget` 的虚表，1 个函数 |
| 67000C | `Sexy::HyperlinkWidget::vftable` | `function*[73]` | 292 | 类 `Sexy::HyperlinkWidget` 的虚表，73 个函数 |
| 670134 | `Sexy::EditWidget::vftable` | `function*[77]` | 308 | 类 `Sexy::EditWidget` 的虚表，77 个函数 |
| 67026C | `Sexy::Checkbox::vftable` | `function*[72]` | 288 | 类 `Sexy::Checkbox` 的虚表，72 个函数 |
| 671338 | `std::ios_base::vftable` | `function*[1]` | 4 | 类 `std::ios_base` 的虚表，1 个函数 |
| 671340 | `??_7?$basic_ios@DU?$char_traits@D@std@@@std@@6B@` | `function*[1]` | 4 | 类 `std::basic_ios<char>` 的虚表，1 个函数 |
| 671348 | `??_7?$basic_streambuf@DU?$char_traits@D@std@@@std@@6B@` | `function*[14]` | 56 | 类 `std::basic_streambuf<char>` 的虚表，14 个函数 |
| 671384 | `??_7?$basic_istream@DU?$char_traits@D@std@@@std@@6B@` | `function*[1]` | 4 | 类 `std::basic_istream<char>` 的虚表，1 个函数 |
| 67138C | `??_7?$basic_ostream@DU?$char_traits@D@std@@@std@@6B@` | `function*[1]` | 4 | 类 `std::basic_ostream<char>` 的虚表，1 个函数 |
| 671394 | `??_7?$basic_iostream@DU?$char_traits@D@std@@@std@@6B@` | `function*[1]` | 4 | 类 `std::basic_iostream<char>` 的虚表，1 个函数 |
| 67139C | `??_7?$basic_filebuf@DU?$char_traits@D@std@@@std@@6B@` | `function*[14]` | 56 | 类 `std::basic_filebuf<char>` 的虚表，14 个函数 |
| 6713D8 | `??_7?$basic_fstream@DU?$char_traits@D@std@@@std@@6B@` | `function*[1]` | 4 | 类 `std::basic_fstream<char>` 的虚表，1 个函数 |
| 6713F0 | `std::ios_base::failure::vftable` | `function*[2]` | 8 | 类 `std::ios_base::failure` 的虚表，2 个函数 |
| 6713FC | `Sexy::DialogListener::vftable` | `function*[2]` | 8 | 类 `Sexy::DialogListener` 的虚表，2 个函数 |
| 67140C | `Sexy::SexyAppBase::vftable` | `function*[99]` | 396 | 类 `Sexy::SexyAppBase` 的虚表，99 个函数 |
| 67159C | `Sexy::SexyAppBase::vftable` | `function*[2]` | 8 | 类 `Sexy::SexyAppBase` 的虚表，2 个函数 |
| 672380 | `Sexy::NativeDisplay::vftable` | `function*[1]` | 4 | 类 `Sexy::NativeDisplay` 的虚表，1 个函数 |
| 67238C | `Sexy::DDImage::vftable` | `function*[51]` | 204 | 类 `Sexy::DDImage` 的虚表，51 个函数 |
| 67245C | `Sexy::Image::vftable` | `function*[17]` | 68 | 类 `Sexy::Image` 的虚表，17 个函数 |
| 6724A4 | `Sexy::MemoryImage::vftable` | `function*[35]` | 140 | 类 `Sexy::MemoryImage` 的虚表，35 个函数 |
| 672534 | `Sexy::D3DInterface::vftable` | `function*[1]` | 4 | 类 `Sexy::D3DInterface` 的虚表，1 个函数 |
| 67253C | `Sexy::D3DTester::vftable` | `function*[1]` | 4 | 类 `Sexy::D3DTester` 的虚表，1 个函数 |
| 672544 | `Sexy::DDInterface::vftable` | `function*[1]` | 4 | 类 `Sexy::DDInterface` 的虚表，1 个函数 |
| 67254C | `Sexy::Graphics::vftable` | `function*[1]` | 4 | 类 `Sexy::Graphics` 的虚表，1 个函数 |
| 672554 | `Sexy::SysFont::vftable` | `function*[12]` | 48 | 类 `Sexy::SysFont` 的虚表，12 个函数 |
| 672588 | `Sexy::D3DTestImage::vftable` | `function*[1]` | 4 | 类 `Sexy::D3DTestImage` 的虚表，1 个函数 |
| 672590 | `Sexy::D3DTester::TestException::vftable` | `function*[2]` | 8 | 类 `Sexy::D3DTester::TestException` 的虚表，2 个函数 |
| 67259C | `Sexy::Font::vftable` | `function*[12]` | 48 | 类 `Sexy::Font` 的虚表，12 个函数 |
| 6725D0 | `Sexy::FontData::vftable` | `function*[13]` | 52 | 类 `Sexy::FontData` 的虚表，13 个函数 |
| 672608 | `Sexy::ActiveFontLayer::vftable` | `function*[1]` | 4 | 类 `Sexy::ActiveFontLayer` 的虚表，1 个函数 |
| 672614 | `Sexy::ImageFont::vftable` | `function*[24]` | 96 | 类 `Sexy::ImageFont` 的虚表，24 个函数 |
| 6752B0 | `Sexy::EncodingParser::vftable` | `function*[9]` | 36 | 类 `Sexy::EncodingParser` 的虚表，9 个函数 |
| 6752D8 | `Sexy::XMLParser::vftable` | `function*[10]` | 40 | 类 `Sexy::XMLParser` 的虚表，10 个函数 |
| 675304 | `Sexy::HTTPTransfer::vftable` | `function*[1]` | 4 | 类 `Sexy::HTTPTransfer` 的虚表，1 个函数 |
| 67530C | `Sexy::Buffer::vftable` | `function*[1]` | 4 | 类 `Sexy::Buffer` 的虚表，1 个函数 |
| 675314 | `Sexy::ResourceManager::vftable` | `function*[19]` | 76 | 类 `Sexy::ResourceManager` 的虚表，19 个函数 |
| 675364 | `Sexy::PropertiesParser::vftable` | `function*[1]` | 4 | 类 `Sexy::PropertiesParser` 的虚表，1 个函数 |
| 67536C | `Sexy::InternetManager::vftable` | `function*[2]` | 8 | 类 `Sexy::InternetManager` 的虚表，2 个函数 |
| 675378 | `Sexy::BetaSupport::vftable` | `function*[1]` | 4 | 类 `Sexy::BetaSupport` 的虚表，1 个函数 |
| 675380 | `Sexy::WinInetHTTPTransfer::vftable` | `function*[1]` | 4 | 类 `Sexy::WinInetHTTPTransfer` 的虚表，1 个函数 |
| 675388 | `Sexy::ResourceManager::BaseRes::vftable` | `function*[2]` | 8 | 类 `Sexy::ResourceManager::BaseRes` 的虚表，2 个函数 |
| 675394 | `Sexy::ResourceManager::ImageRes::vftable` | `function*[2]` | 8 | 类 `Sexy::ResourceManager::ImageRes` 的虚表，2 个函数 |
| 6753A0 | `Sexy::ResourceManager::SoundRes::vftable` | `function*[2]` | 8 | 类 `Sexy::ResourceManager::SoundRes` 的虚表，2 个函数 |
| 6753AC | `Sexy::ResourceManager::FontRes::vftable` | `function*[2]` | 8 | 类 `Sexy::ResourceManager::FontRes` 的虚表，2 个函数 |
| 6753B8 | `Sexy::ResourceManagerException::vftable` | `function*[2]` | 8 | 类 `Sexy::ResourceManagerException` 的虚表，2 个函数 |
| 6753C4 | `Sexy::DataElement::vftable` | `function*[2]` | 8 | 类 `Sexy::DataElement` 的虚表，2 个函数 |
| 6753D0 | `Sexy::SingleDataElement::vftable` | `function*[2]` | 8 | 类 `Sexy::SingleDataElement` 的虚表，2 个函数 |
| 6753DC | `Sexy::ListDataElement::vftable` | `function*[2]` | 8 | 类 `Sexy::ListDataElement` 的虚表，2 个函数 |
| 6753E8 | `Sexy::DescParser::vftable` | `function*[13]` | 52 | 类 `Sexy::DescParser` 的虚表，13 个函数 |
| 675F1C | `Sexy::SoundInstance::vftable` | `function*[12]` | 48 | 类 `Sexy::SoundInstance` 的虚表，12 个函数 |
| 675F54 | `Sexy::SoundManager::vftable` | `function*[18]` | 72 | 类 `Sexy::SoundManager` 的虚表，18 个函数 |
| 675FA0 | `Sexy::DSoundInstance::vftable` | `function*[12]` | 48 | 类 `Sexy::DSoundInstance` 的虚表，12 个函数 |
| 675FD4 | `Sexy::DSoundManager::vftable` | `function*[18]` | 72 | 类 `Sexy::DSoundManager` 的虚表，18 个函数 |
| 676020 | `Sexy::FMOD_INSTANCE::vftable` | `function*[1]` | 4 | 类 `Sexy::FMOD_INSTANCE` 的虚表，1 个函数 |
| 676028 | `Sexy::BASS_INSTANCE::vftable` | `function*[1]` | 4 | 类 `Sexy::BASS_INSTANCE` 的虚表，1 个函数 |
| 676034 | `Sexy::MusicInterface::vftable` | `function*[20]` | 80 | 类 `Sexy::MusicInterface` 的虚表，20 个函数 |
| 67608C | `Sexy::BassMusicInterface::vftable` | `function*[20]` | 80 | 类 `Sexy::BassMusicInterface` 的虚表，20 个函数 |
| 6760E4 | `Sexy::FModMusicInterface::vftable` | `function*[22]` | 88 | 类 `Sexy::FModMusicInterface` 的虚表，22 个函数 |
| 6762C0 | `ImageLib::Image::vftable` | `function*[1]` | 4 | 类 `ImageLib::Image` 的虚表，1 个函数 |
| 6767FC | `Sexy::SexyApp::vftable` | `function*[106]` | 424 | 类 `Sexy::SexyApp` 的虚表，106 个函数 |
| 6769A8 | `Sexy::SexyApp::vftable` | `function*[2]` | 8 | 类 `Sexy::SexyApp` 的虚表，2 个函数 |
| 676AA4 | `PakInterface::vftable` | `function*[14]` | 56 | 类 `PakInterface` 的虚表，14 个函数 |
| 676B04 | `BigInt::vftable` | `function*[1]` | 4 | 类 `BigInt` 的虚表，1 个函数 |

### 类型信息

运行时类型信息和异常类型。

| 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 67F880 | `??_R4?$num_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::num_get<char,std::istreambuf_iterator<char>>` 的完整对象定位信息 |
| 67F894 | `??_R3?$num_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::num_get<char,std::istreambuf_iterator<char>>` 的继承层次描述 |
| 67F8A4 | `??_R2?$num_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::num_get<char,std::istreambuf_iterator<char>>` 的基类表 |
| 67F8B0 | `??_R1A@?0A@EA@?$num_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::num_get<char,std::istreambuf_iterator<char>>` 的基类描述 |
| 67F8CC | `??_R3messages_base@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::messages_base` 的继承层次描述 |
| 67F8DC | `??_R2messages_base@std@@8` | `BaseClassArray` | 8 | `std::messages_base` 的基类表 |
| 67F8E8 | `??_R1A@?0A@EA@messages_base@std@@8` | `BaseClassDescriptor` | 28 | `std::messages_base` 的基类描述 |
| 67F904 | `??_R3money_base@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::money_base` 的继承层次描述 |
| 67F914 | `??_R2money_base@std@@8` | `BaseClassArray` | 8 | `std::money_base` 的基类表 |
| 67F920 | `??_R1A@?0A@EA@money_base@std@@8` | `BaseClassDescriptor` | 28 | `std::money_base` 的基类描述 |
| 67F93C | `??_R3time_base@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::time_base` 的继承层次描述 |
| 67F94C | `??_R2time_base@std@@8` | `BaseClassArray` | 8 | `std::time_base` 的基类表 |
| 67F958 | `??_R1A@?0A@EA@time_base@std@@8` | `BaseClassDescriptor` | 28 | `std::time_base` 的基类描述 |
| 67F974 | `??_R4?$codecvt@_WDH@std@@6B@` | `CompleteObjectLocator` | 20 | `std::codecvt<wchar_t,char,int>` 的完整对象定位信息 |
| 67F988 | `??_R3?$codecvt@_WDH@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::codecvt<wchar_t,char,int>` 的继承层次描述 |
| 67F998 | `??_R2?$codecvt@_WDH@std@@8` | `BaseClassArray` | 12 | `std::codecvt<wchar_t,char,int>` 的基类表 |
| 67F9A8 | `??_R1A@?0A@EA@?$codecvt@_WDH@std@@8` | `BaseClassDescriptor` | 28 | `std::codecvt<wchar_t,char,int>` 的基类描述 |
| 67F9C4 | `??_R4?$codecvt@GDH@std@@6B@` | `CompleteObjectLocator` | 20 | `std::codecvt<unsigned short,char,int>` 的完整对象定位信息 |
| 67F9D8 | `??_R3?$codecvt@GDH@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::codecvt<unsigned short,char,int>` 的继承层次描述 |
| 67F9E8 | `??_R2?$codecvt@GDH@std@@8` | `BaseClassArray` | 12 | `std::codecvt<unsigned short,char,int>` 的基类表 |
| 67F9F8 | `??_R1A@?0A@EA@?$codecvt@GDH@std@@8` | `BaseClassDescriptor` | 28 | `std::codecvt<unsigned short,char,int>` 的基类描述 |
| 67FA14 | `??_R4?$ctype@_W@std@@6B@` | `CompleteObjectLocator` | 20 | `std::ctype<wchar_t>` 的完整对象定位信息 |
| 67FA28 | `??_R3?$ctype@_W@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::ctype<wchar_t>` 的继承层次描述 |
| 67FA38 | `??_R2?$ctype@_W@std@@8` | `BaseClassArray` | 12 | `std::ctype<wchar_t>` 的基类表 |
| 67FA48 | `??_R1A@?0A@EA@?$ctype@_W@std@@8` | `BaseClassDescriptor` | 28 | `std::ctype<wchar_t>` 的基类描述 |
| 67FA64 | `??_R4?$ctype@G@std@@6B@` | `CompleteObjectLocator` | 20 | `std::ctype<unsigned short>` 的完整对象定位信息 |
| 67FA78 | `??_R3?$ctype@G@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::ctype<unsigned short>` 的继承层次描述 |
| 67FA88 | `??_R2?$ctype@G@std@@8` | `BaseClassArray` | 12 | `std::ctype<unsigned short>` 的基类表 |
| 67FA98 | `??_R1A@?0A@EA@?$ctype@G@std@@8` | `BaseClassDescriptor` | 28 | `std::ctype<unsigned short>` 的基类描述 |
| 67FAB4 | `??_R4?$time_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::time_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的完整对象定位信息 |
| 67FAC8 | `??_R3?$time_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::time_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的继承层次描述 |
| 67FAD8 | `??_R2?$time_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::time_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的基类表 |
| 67FAE4 | `??_R1A@?0A@EA@?$time_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::time_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的基类描述 |
| 67FB00 | `??_R4?$num_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::num_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的完整对象定位信息 |
| 67FB14 | `??_R3?$num_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::num_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的继承层次描述 |
| 67FB24 | `??_R2?$num_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::num_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的基类表 |
| 67FB30 | `??_R1A@?0A@EA@?$num_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::num_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的基类描述 |
| 67FB4C | `??_R4?$num_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::num_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的完整对象定位信息 |
| 67FB60 | `??_R3?$num_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::num_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的继承层次描述 |
| 67FB70 | `??_R2?$num_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::num_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的基类表 |
| 67FB7C | `??_R1A@?0A@EA@?$num_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::num_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的基类描述 |
| 67FB98 | `??_R4?$collate@_W@std@@6B@` | `CompleteObjectLocator` | 20 | `std::collate<wchar_t>` 的完整对象定位信息 |
| 67FBAC | `??_R3?$collate@_W@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::collate<wchar_t>` 的继承层次描述 |
| 67FBBC | `??_R2?$collate@_W@std@@8` | `BaseClassArray` | 8 | `std::collate<wchar_t>` 的基类表 |
| 67FBC8 | `??_R1A@?0A@EA@?$collate@_W@std@@8` | `BaseClassDescriptor` | 28 | `std::collate<wchar_t>` 的基类描述 |
| 67FBE4 | `??_R4?$messages@_W@std@@6B@` | `CompleteObjectLocator` | 20 | `std::messages<wchar_t>` 的完整对象定位信息 |
| 67FBF8 | `??_R3?$messages@_W@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::messages<wchar_t>` 的继承层次描述 |
| 67FC08 | `??_R2?$messages@_W@std@@8` | `BaseClassArray` | 12 | `std::messages<wchar_t>` 的基类表 |
| 67FC18 | `??_R1A@?0A@EA@?$messages@_W@std@@8` | `BaseClassDescriptor` | 28 | `std::messages<wchar_t>` 的基类描述 |
| 67FC34 | `??_R4?$money_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::money_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的完整对象定位信息 |
| 67FC48 | `??_R3?$money_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::money_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的继承层次描述 |
| 67FC58 | `??_R2?$money_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::money_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的基类表 |
| 67FC64 | `??_R1A@?0A@EA@?$money_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::money_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的基类描述 |
| 67FC80 | `??_R4?$money_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::money_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的完整对象定位信息 |
| 67FC94 | `??_R3?$money_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::money_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的继承层次描述 |
| 67FCA4 | `??_R2?$money_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::money_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的基类表 |
| 67FCB0 | `??_R1A@?0A@EA@?$money_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::money_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的基类描述 |
| 67FCCC | `??_R4?$_Mpunct@_W@std@@6B@` | `CompleteObjectLocator` | 20 | `std::_Mpunct<wchar_t>` 的完整对象定位信息 |
| 67FCE0 | `??_R3?$_Mpunct@_W@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::_Mpunct<wchar_t>` 的继承层次描述 |
| 67FCF0 | `??_R2?$_Mpunct@_W@std@@8` | `BaseClassArray` | 12 | `std::_Mpunct<wchar_t>` 的基类表 |
| 67FD00 | `??_R1A@?0A@EA@?$_Mpunct@_W@std@@8` | `BaseClassDescriptor` | 28 | `std::_Mpunct<wchar_t>` 的基类描述 |
| 67FD1C | `??_R4?$num_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::num_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的完整对象定位信息 |
| 67FD30 | `??_R3?$num_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::num_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的继承层次描述 |
| 67FD40 | `??_R2?$num_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::num_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的基类表 |
| 67FD4C | `??_R1A@?0A@EA@?$num_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::num_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的基类描述 |
| 67FD68 | `??_R4?$num_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::num_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的完整对象定位信息 |
| 67FD7C | `??_R3?$num_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::num_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的继承层次描述 |
| 67FD8C | `??_R2?$num_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::num_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的基类表 |
| 67FD98 | `??_R1A@?0A@EA@?$num_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::num_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的基类描述 |
| 67FDB4 | `??_R4?$collate@G@std@@6B@` | `CompleteObjectLocator` | 20 | `std::collate<unsigned short>` 的完整对象定位信息 |
| 67FDC8 | `??_R3?$collate@G@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::collate<unsigned short>` 的继承层次描述 |
| 67FDD8 | `??_R2?$collate@G@std@@8` | `BaseClassArray` | 8 | `std::collate<unsigned short>` 的基类表 |
| 67FDE4 | `??_R1A@?0A@EA@?$collate@G@std@@8` | `BaseClassDescriptor` | 28 | `std::collate<unsigned short>` 的基类描述 |
| 67FE00 | `??_R4?$messages@G@std@@6B@` | `CompleteObjectLocator` | 20 | `std::messages<unsigned short>` 的完整对象定位信息 |
| 67FE14 | `??_R3?$messages@G@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::messages<unsigned short>` 的继承层次描述 |
| 67FE24 | `??_R2?$messages@G@std@@8` | `BaseClassArray` | 12 | `std::messages<unsigned short>` 的基类表 |
| 67FE34 | `??_R1A@?0A@EA@?$messages@G@std@@8` | `BaseClassDescriptor` | 28 | `std::messages<unsigned short>` 的基类描述 |
| 67FE50 | `??_R4?$money_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::money_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的完整对象定位信息 |
| 67FE64 | `??_R3?$money_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::money_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的继承层次描述 |
| 67FE74 | `??_R2?$money_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::money_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的基类表 |
| 67FE80 | `??_R1A@?0A@EA@?$money_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::money_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的基类描述 |
| 67FE9C | `??_R4?$money_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::money_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的完整对象定位信息 |
| 67FEB0 | `??_R3?$money_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::money_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的继承层次描述 |
| 67FEC0 | `??_R2?$money_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::money_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的基类表 |
| 67FECC | `??_R1A@?0A@EA@?$money_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::money_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的基类描述 |
| 67FEE8 | `??_R4?$_Mpunct@G@std@@6B@` | `CompleteObjectLocator` | 20 | `std::_Mpunct<unsigned short>` 的完整对象定位信息 |
| 67FEFC | `??_R3?$_Mpunct@G@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::_Mpunct<unsigned short>` 的继承层次描述 |
| 67FF0C | `??_R2?$_Mpunct@G@std@@8` | `BaseClassArray` | 12 | `std::_Mpunct<unsigned short>` 的基类表 |
| 67FF1C | `??_R1A@?0A@EA@?$_Mpunct@G@std@@8` | `BaseClassDescriptor` | 28 | `std::_Mpunct<unsigned short>` 的基类描述 |
| 67FF38 | `??_R4?$time_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::time_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的完整对象定位信息 |
| 67FF4C | `??_R3?$time_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::time_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的继承层次描述 |
| 67FF5C | `??_R2?$time_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::time_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的基类表 |
| 67FF68 | `??_R1A@?0A@EA@?$time_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::time_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的基类描述 |
| 67FF84 | `??_R4?$numpunct@_W@std@@6B@` | `CompleteObjectLocator` | 20 | `std::numpunct<wchar_t>` 的完整对象定位信息 |
| 67FF98 | `??_R3?$numpunct@_W@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::numpunct<wchar_t>` 的继承层次描述 |
| 67FFA8 | `??_R2?$numpunct@_W@std@@8` | `BaseClassArray` | 8 | `std::numpunct<wchar_t>` 的基类表 |
| 67FFB4 | `??_R1A@?0A@EA@?$numpunct@_W@std@@8` | `BaseClassDescriptor` | 28 | `std::numpunct<wchar_t>` 的基类描述 |
| 67FFD0 | `??_R4?$numpunct@G@std@@6B@` | `CompleteObjectLocator` | 20 | `std::numpunct<unsigned short>` 的完整对象定位信息 |
| 67FFE4 | `??_R3?$numpunct@G@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::numpunct<unsigned short>` 的继承层次描述 |
| 67FFF4 | `??_R2?$numpunct@G@std@@8` | `BaseClassArray` | 8 | `std::numpunct<unsigned short>` 的基类表 |
| 680000 | `??_R1A@?0A@EA@?$numpunct@G@std@@8` | `BaseClassDescriptor` | 28 | `std::numpunct<unsigned short>` 的基类描述 |
| 68001C | `??_R4?$moneypunct@_W$0A@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::moneypunct<wchar_t,0>` 的完整对象定位信息 |
| 680030 | `??_R3?$moneypunct@_W$0A@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::moneypunct<wchar_t,0>` 的继承层次描述 |
| 680040 | `??_R2?$moneypunct@_W$0A@@std@@8` | `BaseClassArray` | 16 | `std::moneypunct<wchar_t,0>` 的基类表 |
| 680054 | `??_R1A@?0A@EA@?$moneypunct@_W$0A@@std@@8` | `BaseClassDescriptor` | 28 | `std::moneypunct<wchar_t,0>` 的基类描述 |
| 680070 | `??_R4?$moneypunct@_W$00@std@@6B@` | `CompleteObjectLocator` | 20 | `std::moneypunct<wchar_t,1>` 的完整对象定位信息 |
| 680084 | `??_R3?$moneypunct@_W$00@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::moneypunct<wchar_t,1>` 的继承层次描述 |
| 680094 | `??_R2?$moneypunct@_W$00@std@@8` | `BaseClassArray` | 16 | `std::moneypunct<wchar_t,1>` 的基类表 |
| 6800A8 | `??_R1A@?0A@EA@?$moneypunct@_W$00@std@@8` | `BaseClassDescriptor` | 28 | `std::moneypunct<wchar_t,1>` 的基类描述 |
| 6800C4 | `??_R4?$moneypunct@G$0A@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::moneypunct<unsigned short,0>` 的完整对象定位信息 |
| 6800D8 | `??_R3?$moneypunct@G$0A@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::moneypunct<unsigned short,0>` 的继承层次描述 |
| 6800E8 | `??_R2?$moneypunct@G$0A@@std@@8` | `BaseClassArray` | 16 | `std::moneypunct<unsigned short,0>` 的基类表 |
| 6800FC | `??_R1A@?0A@EA@?$moneypunct@G$0A@@std@@8` | `BaseClassDescriptor` | 28 | `std::moneypunct<unsigned short,0>` 的基类描述 |
| 680118 | `??_R4?$moneypunct@G$00@std@@6B@` | `CompleteObjectLocator` | 20 | `std::moneypunct<unsigned short,1>` 的完整对象定位信息 |
| 68012C | `??_R3?$moneypunct@G$00@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::moneypunct<unsigned short,1>` 的继承层次描述 |
| 68013C | `??_R2?$moneypunct@G$00@std@@8` | `BaseClassArray` | 16 | `std::moneypunct<unsigned short,1>` 的基类表 |
| 680150 | `??_R1A@?0A@EA@?$moneypunct@G$00@std@@8` | `BaseClassDescriptor` | 28 | `std::moneypunct<unsigned short,1>` 的基类描述 |
| 68016C | `??_R4?$time_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::time_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的完整对象定位信息 |
| 680180 | `??_R3?$time_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::time_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的继承层次描述 |
| 680190 | `??_R2?$time_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassArray` | 12 | `std::time_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的基类表 |
| 6801A0 | `??_R1A@?0A@EA@?$time_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::time_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的基类描述 |
| 6801BC | `??_R4?$time_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::time_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的完整对象定位信息 |
| 6801D0 | `??_R3?$time_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::time_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的继承层次描述 |
| 6801E0 | `??_R2?$time_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassArray` | 12 | `std::time_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的基类表 |
| 6801F0 | `??_R1A@?0A@EA@?$time_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::time_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的基类描述 |
| 68020C | `??_R4?$collate@D@std@@6B@` | `CompleteObjectLocator` | 20 | `std::collate<char>` 的完整对象定位信息 |
| 680220 | `??_R3?$collate@D@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::collate<char>` 的继承层次描述 |
| 680230 | `??_R2?$collate@D@std@@8` | `BaseClassArray` | 8 | `std::collate<char>` 的基类表 |
| 68023C | `??_R1A@?0A@EA@?$collate@D@std@@8` | `BaseClassDescriptor` | 28 | `std::collate<char>` 的基类描述 |
| 680258 | `??_R4?$messages@D@std@@6B@` | `CompleteObjectLocator` | 20 | `std::messages<char>` 的完整对象定位信息 |
| 68026C | `??_R3?$messages@D@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::messages<char>` 的继承层次描述 |
| 68027C | `??_R2?$messages@D@std@@8` | `BaseClassArray` | 12 | `std::messages<char>` 的基类表 |
| 68028C | `??_R1A@?0A@EA@?$messages@D@std@@8` | `BaseClassDescriptor` | 28 | `std::messages<char>` 的基类描述 |
| 6802A8 | `??_R4?$money_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::money_get<char,std::istreambuf_iterator<char>>` 的完整对象定位信息 |
| 6802BC | `??_R3?$money_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::money_get<char,std::istreambuf_iterator<char>>` 的继承层次描述 |
| 6802CC | `??_R2?$money_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::money_get<char,std::istreambuf_iterator<char>>` 的基类表 |
| 6802D8 | `??_R1A@?0A@EA@?$money_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::money_get<char,std::istreambuf_iterator<char>>` 的基类描述 |
| 6802F4 | `??_R4?$money_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::money_put<char,std::ostreambuf_iterator<char>>` 的完整对象定位信息 |
| 680308 | `??_R3?$money_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::money_put<char,std::ostreambuf_iterator<char>>` 的继承层次描述 |
| 680318 | `??_R2?$money_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::money_put<char,std::ostreambuf_iterator<char>>` 的基类表 |
| 680324 | `??_R1A@?0A@EA@?$money_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::money_put<char,std::ostreambuf_iterator<char>>` 的基类描述 |
| 680340 | `??_R4?$_Mpunct@D@std@@6B@` | `CompleteObjectLocator` | 20 | `std::_Mpunct<char>` 的完整对象定位信息 |
| 680354 | `??_R3?$_Mpunct@D@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::_Mpunct<char>` 的继承层次描述 |
| 680364 | `??_R2?$_Mpunct@D@std@@8` | `BaseClassArray` | 12 | `std::_Mpunct<char>` 的基类表 |
| 680374 | `??_R1A@?0A@EA@?$_Mpunct@D@std@@8` | `BaseClassDescriptor` | 28 | `std::_Mpunct<char>` 的基类描述 |
| 680390 | `??_R4?$time_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::time_put<char,std::ostreambuf_iterator<char>>` 的完整对象定位信息 |
| 6803A4 | `??_R3?$time_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::time_put<char,std::ostreambuf_iterator<char>>` 的继承层次描述 |
| 6803B4 | `??_R2?$time_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::time_put<char,std::ostreambuf_iterator<char>>` 的基类表 |
| 6803C0 | `??_R1A@?0A@EA@?$time_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::time_put<char,std::ostreambuf_iterator<char>>` 的基类描述 |
| 6803DC | `??_R4?$moneypunct@D$0A@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::moneypunct<char,0>` 的完整对象定位信息 |
| 6803F0 | `??_R3?$moneypunct@D$0A@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::moneypunct<char,0>` 的继承层次描述 |
| 680400 | `??_R2?$moneypunct@D$0A@@std@@8` | `BaseClassArray` | 16 | `std::moneypunct<char,0>` 的基类表 |
| 680414 | `??_R1A@?0A@EA@?$moneypunct@D$0A@@std@@8` | `BaseClassDescriptor` | 28 | `std::moneypunct<char,0>` 的基类描述 |
| 680430 | `??_R4?$moneypunct@D$00@std@@6B@` | `CompleteObjectLocator` | 20 | `std::moneypunct<char,1>` 的完整对象定位信息 |
| 680444 | `??_R3?$moneypunct@D$00@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::moneypunct<char,1>` 的继承层次描述 |
| 680454 | `??_R2?$moneypunct@D$00@std@@8` | `BaseClassArray` | 16 | `std::moneypunct<char,1>` 的基类表 |
| 680468 | `??_R1A@?0A@EA@?$moneypunct@D$00@std@@8` | `BaseClassDescriptor` | 28 | `std::moneypunct<char,1>` 的基类描述 |
| 680484 | `??_R4?$time_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::time_get<char,std::istreambuf_iterator<char>>` 的完整对象定位信息 |
| 680498 | `??_R3?$time_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::time_get<char,std::istreambuf_iterator<char>>` 的继承层次描述 |
| 6804A8 | `??_R2?$time_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassArray` | 12 | `std::time_get<char,std::istreambuf_iterator<char>>` 的基类表 |
| 6804B8 | `??_R1A@?0A@EA@?$time_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::time_get<char,std::istreambuf_iterator<char>>` 的基类描述 |
| 6804D4 | `??_R4exception@std@@6B@` | `CompleteObjectLocator` | 20 | `std::exception` 的完整对象定位信息 |
| 6804E8 | `??_R4bad_cast@std@@6B@` | `CompleteObjectLocator` | 20 | `std::bad_cast` 的完整对象定位信息 |
| 6804FC | `??_R3bad_cast@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::bad_cast` 的继承层次描述 |
| 68050C | `??_R2bad_cast@std@@8` | `BaseClassArray` | 8 | `std::bad_cast` 的基类表 |
| 680518 | `??_R1A@?0A@EA@bad_cast@std@@8` | `BaseClassDescriptor` | 28 | `std::bad_cast` 的基类描述 |
| 680534 | `??_R4bad_typeid@std@@6B@` | `CompleteObjectLocator` | 20 | `std::bad_typeid` 的完整对象定位信息 |
| 680548 | `??_R3bad_typeid@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::bad_typeid` 的继承层次描述 |
| 680558 | `??_R2bad_typeid@std@@8` | `BaseClassArray` | 8 | `std::bad_typeid` 的基类表 |
| 680564 | `??_R1A@?0A@EA@bad_typeid@std@@8` | `BaseClassDescriptor` | 28 | `std::bad_typeid` 的基类描述 |
| 680580 | `??_R4__non_rtti_object@std@@6B@` | `CompleteObjectLocator` | 20 | `std::__non_rtti_object` 的完整对象定位信息 |
| 680594 | `??_R3__non_rtti_object@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::__non_rtti_object` 的继承层次描述 |
| 6805A4 | `??_R2__non_rtti_object@std@@8` | `BaseClassArray` | 12 | `std::__non_rtti_object` 的基类表 |
| 6805B4 | `??_R1A@?0A@EA@__non_rtti_object@std@@8` | `BaseClassDescriptor` | 28 | `std::__non_rtti_object` 的基类描述 |
| 6805D0 | `??_R4type_info@@6B@` | `CompleteObjectLocator` | 20 | `type_info` 的完整对象定位信息 |
| 6805E4 | `??_R3type_info@@8` | `ClassHierarchyDescriptor` | 16 | `type_info` 的继承层次描述 |
| 6805F4 | `??_R2type_info@@8` | `BaseClassArray` | 4 | `type_info` 的基类表 |
| 6805FC | `??_R1A@?0A@EA@type_info@@8` | `BaseClassDescriptor` | 28 | `type_info` 的基类描述 |
| 680618 | `??_R4bad_exception@std@@6B@` | `CompleteObjectLocator` | 20 | `std::bad_exception` 的完整对象定位信息 |
| 68062C | `??_R3bad_exception@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::bad_exception` 的继承层次描述 |
| 68063C | `??_R2bad_exception@std@@8` | `BaseClassArray` | 8 | `std::bad_exception` 的基类表 |
| 680648 | `??_R1A@?0A@EA@bad_exception@std@@8` | `BaseClassDescriptor` | 28 | `std::bad_exception` 的基类描述 |
| 680664 | `??_R4_com_error@@6B@` | `CompleteObjectLocator` | 20 | `_com_error` 的完整对象定位信息 |
| 680678 | `??_R3_com_error@@8` | `ClassHierarchyDescriptor` | 16 | `_com_error` 的继承层次描述 |
| 680688 | `??_R2_com_error@@8` | `BaseClassArray` | 4 | `_com_error` 的基类表 |
| 680690 | `??_R1A@?0A@EA@_com_error@@8` | `BaseClassDescriptor` | 28 | `_com_error` 的基类描述 |
| 6806AC | `??_R1A@?0A@EA@DescParser@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DescParser` 的基类描述 |
| 6806C8 | `??_R3DescParser@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::DescParser` 的继承层次描述 |
| 6806D8 | `??_R2DescParser@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::DescParser` 的基类表 |
| 6806E4 | `??_R1A@?0A@EA@EncodingParser@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::EncodingParser` 的基类描述 |
| 680700 | `??_R3EncodingParser@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::EncodingParser` 的继承层次描述 |
| 680710 | `??_R2EncodingParser@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::EncodingParser` 的基类表 |
| 680718 | `??_R4Checkbox@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::Checkbox` 的完整对象定位信息 |
| 68072C | `??_R3Checkbox@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::Checkbox` 的继承层次描述 |
| 68073C | `??_R2Checkbox@Sexy@@8` | `BaseClassArray` | 12 | `Sexy::Checkbox` 的基类表 |
| 68074C | `??_R1A@?0A@EA@Checkbox@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::Checkbox` 的基类描述 |
| 680768 | `??_R4EditWidget@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::EditWidget` 的完整对象定位信息 |
| 68077C | `??_R3EditWidget@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::EditWidget` 的继承层次描述 |
| 68078C | `??_R2EditWidget@Sexy@@8` | `BaseClassArray` | 12 | `Sexy::EditWidget` 的基类表 |
| 68079C | `??_R1A@?0A@EA@EditWidget@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::EditWidget` 的基类描述 |
| 6807B8 | `??_R4HyperlinkWidget@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::HyperlinkWidget` 的完整对象定位信息 |
| 6807CC | `??_R3HyperlinkWidget@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::HyperlinkWidget` 的继承层次描述 |
| 6807DC | `??_R2HyperlinkWidget@Sexy@@8` | `BaseClassArray` | 16 | `Sexy::HyperlinkWidget` 的基类表 |
| 6807F0 | `??_R1A@?0A@EA@HyperlinkWidget@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::HyperlinkWidget` 的基类描述 |
| 68080C | `??_R4ListWidget@Sexy@@6BScrollListener@1@@` | `CompleteObjectLocator` | 20 | `Sexy::ListWidget` 的完整对象定位信息（基类 `Sexy::ScrollListener` 部分） |
| 680820 | `??_R4ListWidget@Sexy@@6BWidget@1@@` | `CompleteObjectLocator` | 20 | `Sexy::ListWidget` 的完整对象定位信息（基类 `Sexy::Widget` 部分） |
| 680834 | `??_R3ListWidget@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ListWidget` 的继承层次描述 |
| 680844 | `??_R2ListWidget@Sexy@@8` | `BaseClassArray` | 16 | `Sexy::ListWidget` 的基类表 |
| 680858 | `??_R1A@?0A@EA@ListWidget@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ListWidget` 的基类描述 |
| 680874 | `??_R4Slider@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::Slider` 的完整对象定位信息 |
| 680888 | `??_R3Slider@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::Slider` 的继承层次描述 |
| 680898 | `??_R2Slider@Sexy@@8` | `BaseClassArray` | 12 | `Sexy::Slider` 的基类表 |
| 6808A8 | `??_R1A@?0A@EA@Slider@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::Slider` 的基类描述 |
| 6808C4 | `??_R1II@?0A@EA@ScrollListener@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ScrollListener` 的基类描述 |
| 6808E0 | `??_R4ScrollListener@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ScrollListener` 的完整对象定位信息 |
| 6808F4 | `??_R3ScrollListener@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ScrollListener` 的继承层次描述 |
| 680904 | `??_R2ScrollListener@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::ScrollListener` 的基类表 |
| 68090C | `??_R1A@?0A@EA@ScrollListener@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ScrollListener` 的基类描述 |
| 680928 | `??_R4DialogButton@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::DialogButton` 的完整对象定位信息 |
| 68093C | `??_R3DialogButton@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::DialogButton` 的继承层次描述 |
| 68094C | `??_R2DialogButton@Sexy@@8` | `BaseClassArray` | 16 | `Sexy::DialogButton` 的基类表 |
| 680960 | `??_R1A@?0A@EA@DialogButton@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DialogButton` 的基类描述 |
| 68097C | `??_R4ButtonWidget@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ButtonWidget` 的完整对象定位信息 |
| 680990 | `??_R3ButtonWidget@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ButtonWidget` 的继承层次描述 |
| 6809A0 | `??_R2ButtonWidget@Sexy@@8` | `BaseClassArray` | 12 | `Sexy::ButtonWidget` 的基类表 |
| 6809B0 | `??_R1A@?0A@EA@ButtonWidget@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ButtonWidget` 的基类描述 |
| 6809CC | `??_R4Dialog@Sexy@@6BButtonListener@1@@` | `CompleteObjectLocator` | 20 | `Sexy::Dialog` 的完整对象定位信息（基类 `Sexy::ButtonListener` 部分） |
| 6809E0 | `??_R4Dialog@Sexy@@6BWidget@1@@` | `CompleteObjectLocator` | 20 | `Sexy::Dialog` 的完整对象定位信息（基类 `Sexy::Widget` 部分） |
| 6809F4 | `??_R3Dialog@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::Dialog` 的继承层次描述 |
| 680A04 | `??_R2Dialog@Sexy@@8` | `BaseClassArray` | 16 | `Sexy::Dialog` 的基类表 |
| 680A18 | `??_R1II@?0A@EA@ButtonListener@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ButtonListener` 的基类描述 |
| 680A34 | `??_R1A@?0A@EA@Dialog@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::Dialog` 的基类描述 |
| 680A50 | `??_R4ButtonListener@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ButtonListener` 的完整对象定位信息 |
| 680A64 | `??_R3ButtonListener@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ButtonListener` 的继承层次描述 |
| 680A74 | `??_R2ButtonListener@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::ButtonListener` 的基类表 |
| 680A7C | `??_R1A@?0A@EA@ButtonListener@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ButtonListener` 的基类描述 |
| 680A98 | `??_R4WidgetContainer@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::WidgetContainer` 的完整对象定位信息 |
| 680AAC | `??_R4WidgetManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::WidgetManager` 的完整对象定位信息 |
| 680AC0 | `??_R3WidgetManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::WidgetManager` 的继承层次描述 |
| 680AD0 | `??_R2WidgetManager@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::WidgetManager` 的基类表 |
| 680ADC | `??_R1A@?0A@EA@WidgetManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::WidgetManager` 的基类描述 |
| 680AF8 | `??_R4Widget@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::Widget` 的完整对象定位信息 |
| 680B0C | `??_R3Widget@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::Widget` 的继承层次描述 |
| 680B1C | `??_R2Widget@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::Widget` 的基类表 |
| 680B28 | `??_R1A@?0A@EA@WidgetContainer@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::WidgetContainer` 的基类描述 |
| 680B44 | `??_R3WidgetContainer@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::WidgetContainer` 的继承层次描述 |
| 680B54 | `??_R2WidgetContainer@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::WidgetContainer` 的基类表 |
| 680B5C | `??_R1A@?0A@EA@Widget@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::Widget` 的基类描述 |
| 680B78 | `??_R4out_of_range@std@@6B@` | `CompleteObjectLocator` | 20 | `std::out_of_range` 的完整对象定位信息 |
| 680B8C | `??_R3out_of_range@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::out_of_range` 的继承层次描述 |
| 680B9C | `??_R2out_of_range@std@@8` | `BaseClassArray` | 12 | `std::out_of_range` 的基类表 |
| 680BAC | `??_R1A@?0A@EA@out_of_range@std@@8` | `BaseClassDescriptor` | 28 | `std::out_of_range` 的基类描述 |
| 680BC8 | `??_R4length_error@std@@6B@` | `CompleteObjectLocator` | 20 | `std::length_error` 的完整对象定位信息 |
| 680BDC | `??_R3length_error@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::length_error` 的继承层次描述 |
| 680BEC | `??_R2length_error@std@@8` | `BaseClassArray` | 12 | `std::length_error` 的基类表 |
| 680BFC | `??_R1A@?0A@EA@length_error@std@@8` | `BaseClassDescriptor` | 28 | `std::length_error` 的基类描述 |
| 680C18 | `??_R4logic_error@std@@6B@` | `CompleteObjectLocator` | 20 | `std::logic_error` 的完整对象定位信息 |
| 680C2C | `??_R3logic_error@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::logic_error` 的继承层次描述 |
| 680C3C | `??_R2logic_error@std@@8` | `BaseClassArray` | 8 | `std::logic_error` 的基类表 |
| 680C48 | `??_R1A@?0A@EA@logic_error@std@@8` | `BaseClassDescriptor` | 28 | `std::logic_error` 的基类描述 |
| 680C64 | `??_R4bad_alloc@std@@6B@` | `CompleteObjectLocator` | 20 | `std::bad_alloc` 的完整对象定位信息 |
| 680C78 | `??_R3bad_alloc@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::bad_alloc` 的继承层次描述 |
| 680C88 | `??_R2bad_alloc@std@@8` | `BaseClassArray` | 8 | `std::bad_alloc` 的基类表 |
| 680C94 | `??_R1A@?0A@EA@exception@std@@8` | `BaseClassDescriptor` | 28 | `std::exception` 的基类描述 |
| 680CB0 | `??_R3exception@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::exception` 的继承层次描述 |
| 680CC0 | `??_R2exception@std@@8` | `BaseClassArray` | 4 | `std::exception` 的基类表 |
| 680CC8 | `??_R1A@?0A@EA@bad_alloc@std@@8` | `BaseClassDescriptor` | 28 | `std::bad_alloc` 的基类描述 |
| 680CE4 | `??_R4?$codecvt@DDH@std@@6B@` | `CompleteObjectLocator` | 20 | `std::codecvt<char,char,int>` 的完整对象定位信息 |
| 680CF8 | `??_R3?$codecvt@DDH@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::codecvt<char,char,int>` 的继承层次描述 |
| 680D08 | `??_R2?$codecvt@DDH@std@@8` | `BaseClassArray` | 12 | `std::codecvt<char,char,int>` 的基类表 |
| 680D18 | `??_R1A@?0A@EA@?$codecvt@DDH@std@@8` | `BaseClassDescriptor` | 28 | `std::codecvt<char,char,int>` 的基类描述 |
| 680D34 | `??_R4SexyAppBase@Sexy@@6BDialogListener@1@@` | `CompleteObjectLocator` | 20 | `Sexy::SexyAppBase` 的完整对象定位信息（基类 `Sexy::DialogListener` 部分） |
| 680D48 | `??_R4SexyAppBase@Sexy@@6BButtonListener@1@@` | `CompleteObjectLocator` | 20 | `Sexy::SexyAppBase` 的完整对象定位信息（基类 `Sexy::ButtonListener` 部分） |
| 680D5C | `??_R3SexyAppBase@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::SexyAppBase` 的继承层次描述 |
| 680D6C | `??_R2SexyAppBase@Sexy@@8` | `BaseClassArray` | 12 | `Sexy::SexyAppBase` 的基类表 |
| 680D7C | `??_R13?0A@EA@DialogListener@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DialogListener` 的基类描述 |
| 680D98 | `??_R1A@?0A@EA@SexyAppBase@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::SexyAppBase` 的基类描述 |
| 680DB4 | `??_R4DialogListener@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::DialogListener` 的完整对象定位信息 |
| 680DC8 | `??_R3DialogListener@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::DialogListener` 的继承层次描述 |
| 680DD8 | `??_R2DialogListener@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::DialogListener` 的基类表 |
| 680DE0 | `??_R1A@?0A@EA@DialogListener@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DialogListener` 的基类描述 |
| 680DFC | `??_R4?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::num_put<char,std::ostreambuf_iterator<char>>` 的完整对象定位信息 |
| 680E10 | `??_R3?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::num_put<char,std::ostreambuf_iterator<char>>` 的继承层次描述 |
| 680E20 | `??_R2?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassArray` | 8 | `std::num_put<char,std::ostreambuf_iterator<char>>` 的基类表 |
| 680E2C | `??_R1A@?0A@EA@?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::num_put<char,std::ostreambuf_iterator<char>>` 的基类描述 |
| 680E48 | `??_R4?$numpunct@D@std@@6B@` | `CompleteObjectLocator` | 20 | `std::numpunct<char>` 的完整对象定位信息 |
| 680E5C | `??_R3?$numpunct@D@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::numpunct<char>` 的继承层次描述 |
| 680E6C | `??_R2?$numpunct@D@std@@8` | `BaseClassArray` | 8 | `std::numpunct<char>` 的基类表 |
| 680E78 | `??_R1A@?0A@EA@?$numpunct@D@std@@8` | `BaseClassDescriptor` | 28 | `std::numpunct<char>` 的基类描述 |
| 680E94 | `??_R4failure@ios_base@std@@6B@` | `CompleteObjectLocator` | 20 | `std::ios_base::failure` 的完整对象定位信息 |
| 680EA8 | `??_R3failure@ios_base@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::ios_base::failure` 的继承层次描述 |
| 680EB8 | `??_R2failure@ios_base@std@@8` | `BaseClassArray` | 12 | `std::ios_base::failure` 的基类表 |
| 680EC8 | `??_R1A@?0A@EA@failure@ios_base@std@@8` | `BaseClassDescriptor` | 28 | `std::ios_base::failure` 的基类描述 |
| 680EE4 | `??_R4?$ctype@D@std@@6B@` | `CompleteObjectLocator` | 20 | `std::ctype<char>` 的完整对象定位信息 |
| 680EF8 | `??_R3?$ctype@D@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::ctype<char>` 的继承层次描述 |
| 680F08 | `??_R2?$ctype@D@std@@8` | `BaseClassArray` | 12 | `std::ctype<char>` 的基类表 |
| 680F18 | `??_R1A@?0A@EA@?$ctype@D@std@@8` | `BaseClassDescriptor` | 28 | `std::ctype<char>` 的基类描述 |
| 680F34 | `??_R3ctype_base@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::ctype_base` 的继承层次描述 |
| 680F44 | `??_R2ctype_base@std@@8` | `BaseClassArray` | 8 | `std::ctype_base` 的基类表 |
| 680F50 | `??_R1A@?0A@EA@ctype_base@std@@8` | `BaseClassDescriptor` | 28 | `std::ctype_base` 的基类描述 |
| 680F6C | `??_R3codecvt_base@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::codecvt_base` 的继承层次描述 |
| 680F7C | `??_R2codecvt_base@std@@8` | `BaseClassArray` | 8 | `std::codecvt_base` 的基类表 |
| 680F88 | `??_R1A@?0A@EA@codecvt_base@std@@8` | `BaseClassDescriptor` | 28 | `std::codecvt_base` 的基类描述 |
| 680FA4 | `??_R4facet@locale@std@@6B@` | `CompleteObjectLocator` | 20 | `std::locale::facet` 的完整对象定位信息 |
| 680FB8 | `??_R3facet@locale@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::locale::facet` 的继承层次描述 |
| 680FC8 | `??_R2facet@locale@std@@8` | `BaseClassArray` | 4 | `std::locale::facet` 的基类表 |
| 680FD0 | `??_R1A@?0A@EA@facet@locale@std@@8` | `BaseClassDescriptor` | 28 | `std::locale::facet` 的基类描述 |
| 680FEC | `??_R4runtime_error@std@@6B@` | `CompleteObjectLocator` | 20 | `std::runtime_error` 的完整对象定位信息 |
| 681000 | `??_R3runtime_error@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::runtime_error` 的继承层次描述 |
| 681010 | `??_R2runtime_error@std@@8` | `BaseClassArray` | 8 | `std::runtime_error` 的基类表 |
| 68101C | `??_R1A@?0A@EA@runtime_error@std@@8` | `BaseClassDescriptor` | 28 | `std::runtime_error` 的基类描述 |
| 681038 | `??_R4?$basic_fstream@DU?$char_traits@D@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::basic_fstream<char>` 的完整对象定位信息 |
| 68104C | `??_R3?$basic_fstream@DU?$char_traits@D@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::basic_fstream<char>` 的继承层次描述 |
| 68105C | `??_R2?$basic_fstream@DU?$char_traits@D@std@@@std@@8` | `BaseClassArray` | 40 | `std::basic_fstream<char>` 的基类表 |
| 681088 | `??_R1A@?0A@EA@?$basic_fstream@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_fstream<char>` 的基类描述 |
| 6810A4 | `??_R4?$basic_filebuf@DU?$char_traits@D@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::basic_filebuf<char>` 的完整对象定位信息 |
| 6810B8 | `??_R3?$basic_filebuf@DU?$char_traits@D@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::basic_filebuf<char>` 的继承层次描述 |
| 6810C8 | `??_R2?$basic_filebuf@DU?$char_traits@D@std@@@std@@8` | `BaseClassArray` | 8 | `std::basic_filebuf<char>` 的基类表 |
| 6810D4 | `??_R1A@?0A@EA@?$basic_filebuf@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_filebuf<char>` 的基类描述 |
| 6810F0 | `??_R4?$basic_iostream@DU?$char_traits@D@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::basic_iostream<char>` 的完整对象定位信息 |
| 681104 | `??_R3?$basic_iostream@DU?$char_traits@D@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::basic_iostream<char>` 的继承层次描述 |
| 681114 | `??_R2?$basic_iostream@DU?$char_traits@D@std@@@std@@8` | `BaseClassArray` | 36 | `std::basic_iostream<char>` 的基类表 |
| 68113C | `??_R17?0A@EA@?$basic_ostream@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_ostream<char>` 的基类描述 |
| 681158 | `??_R1A@?0A@EA@?$basic_iostream@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_iostream<char>` 的基类描述 |
| 681174 | `??_R4?$basic_ostream@DU?$char_traits@D@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::basic_ostream<char>` 的完整对象定位信息 |
| 681188 | `??_R3?$basic_ostream@DU?$char_traits@D@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::basic_ostream<char>` 的继承层次描述 |
| 681198 | `??_R2?$basic_ostream@DU?$char_traits@D@std@@@std@@8` | `BaseClassArray` | 16 | `std::basic_ostream<char>` 的基类表 |
| 6811AC | `??_R1A@?0A@EA@?$basic_ostream@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_ostream<char>` 的基类描述 |
| 6811C8 | `??_R4?$basic_istream@DU?$char_traits@D@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::basic_istream<char>` 的完整对象定位信息 |
| 6811DC | `??_R3?$basic_istream@DU?$char_traits@D@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::basic_istream<char>` 的继承层次描述 |
| 6811EC | `??_R2?$basic_istream@DU?$char_traits@D@std@@@std@@8` | `BaseClassArray` | 16 | `std::basic_istream<char>` 的基类表 |
| 681200 | `??_R13A@3EA@?$_Iosb@H@std@@8` | `BaseClassDescriptor` | 28 | `std::_Iosb<int>` 的基类描述 |
| 68121C | `??_R1A@A@3EA@ios_base@std@@8` | `BaseClassDescriptor` | 28 | `std::ios_base` 的基类描述 |
| 681238 | `??_R1A@A@3FA@?$basic_ios@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_ios<char>` 的基类描述 |
| 681254 | `??_R1A@?0A@EA@?$basic_istream@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_istream<char>` 的基类描述 |
| 681270 | `??_R4?$basic_streambuf@DU?$char_traits@D@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::basic_streambuf<char>` 的完整对象定位信息 |
| 681284 | `??_R3?$basic_streambuf@DU?$char_traits@D@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::basic_streambuf<char>` 的继承层次描述 |
| 681294 | `??_R2?$basic_streambuf@DU?$char_traits@D@std@@@std@@8` | `BaseClassArray` | 4 | `std::basic_streambuf<char>` 的基类表 |
| 68129C | `??_R1A@?0A@EA@?$basic_streambuf@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_streambuf<char>` 的基类描述 |
| 6812B8 | `??_R4?$basic_ios@DU?$char_traits@D@std@@@std@@6B@` | `CompleteObjectLocator` | 20 | `std::basic_ios<char>` 的完整对象定位信息 |
| 6812CC | `??_R3?$basic_ios@DU?$char_traits@D@std@@@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::basic_ios<char>` 的继承层次描述 |
| 6812DC | `??_R2?$basic_ios@DU?$char_traits@D@std@@@std@@8` | `BaseClassArray` | 12 | `std::basic_ios<char>` 的基类表 |
| 6812EC | `??_R1A@?0A@EA@?$basic_ios@DU?$char_traits@D@std@@@std@@8` | `BaseClassDescriptor` | 28 | `std::basic_ios<char>` 的基类描述 |
| 681308 | `??_R4ios_base@std@@6B@` | `CompleteObjectLocator` | 20 | `std::ios_base` 的完整对象定位信息 |
| 68131C | `??_R3ios_base@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::ios_base` 的继承层次描述 |
| 68132C | `??_R2ios_base@std@@8` | `BaseClassArray` | 8 | `std::ios_base` 的基类表 |
| 681338 | `??_R13?0A@EA@?$_Iosb@H@std@@8` | `BaseClassDescriptor` | 28 | `std::_Iosb<int>` 的基类描述 |
| 681354 | `??_R3?$_Iosb@H@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::_Iosb<int>` 的继承层次描述 |
| 681364 | `??_R2?$_Iosb@H@std@@8` | `BaseClassArray` | 4 | `std::_Iosb<int>` 的基类表 |
| 68136C | `??_R1A@?0A@EA@?$_Iosb@H@std@@8` | `BaseClassDescriptor` | 28 | `std::_Iosb<int>` 的基类描述 |
| 681388 | `??_R1A@?0A@EA@ios_base@std@@8` | `BaseClassDescriptor` | 28 | `std::ios_base` 的基类描述 |
| 6813A4 | `??_R4ImageFont@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ImageFont` 的完整对象定位信息 |
| 6813B8 | `??_R3ImageFont@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ImageFont` 的继承层次描述 |
| 6813C8 | `??_R2ImageFont@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::ImageFont` 的基类表 |
| 6813D4 | `??_R1A@?0A@EA@ImageFont@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ImageFont` 的基类描述 |
| 6813F0 | `??_R4ActiveFontLayer@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ActiveFontLayer` 的完整对象定位信息 |
| 681404 | `??_R3ActiveFontLayer@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ActiveFontLayer` 的继承层次描述 |
| 681414 | `??_R2ActiveFontLayer@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::ActiveFontLayer` 的基类表 |
| 68141C | `??_R1A@?0A@EA@ActiveFontLayer@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ActiveFontLayer` 的基类描述 |
| 681438 | `??_R4FontData@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::FontData` 的完整对象定位信息 |
| 68144C | `??_R3FontData@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::FontData` 的继承层次描述 |
| 68145C | `??_R2FontData@Sexy@@8` | `BaseClassArray` | 12 | `Sexy::FontData` 的基类表 |
| 68146C | `??_R1A@?0A@EA@FontData@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::FontData` 的基类描述 |
| 681488 | `??_R4Font@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::Font` 的完整对象定位信息 |
| 68149C | `??_R4TestException@D3DTester@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::D3DTester::TestException` 的完整对象定位信息 |
| 6814B0 | `??_R3TestException@D3DTester@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::D3DTester::TestException` 的继承层次描述 |
| 6814C0 | `??_R2TestException@D3DTester@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::D3DTester::TestException` 的基类表 |
| 6814CC | `??_R1A@?0A@EA@TestException@D3DTester@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::D3DTester::TestException` 的基类描述 |
| 6814E8 | `??_R4D3DTestImage@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::D3DTestImage` 的完整对象定位信息 |
| 6814FC | `??_R3D3DTestImage@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::D3DTestImage` 的继承层次描述 |
| 68150C | `??_R2D3DTestImage@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::D3DTestImage` 的基类表 |
| 681514 | `??_R1A@?0A@EA@D3DTestImage@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::D3DTestImage` 的基类描述 |
| 681530 | `??_R4SysFont@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::SysFont` 的完整对象定位信息 |
| 681544 | `??_R3SysFont@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::SysFont` 的继承层次描述 |
| 681554 | `??_R2SysFont@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::SysFont` 的基类表 |
| 681560 | `??_R1A@?0A@EA@Font@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::Font` 的基类描述 |
| 68157C | `??_R3Font@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::Font` 的继承层次描述 |
| 68158C | `??_R2Font@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::Font` 的基类表 |
| 681594 | `??_R1A@?0A@EA@SysFont@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::SysFont` 的基类描述 |
| 6815B0 | `??_R4Graphics@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::Graphics` 的完整对象定位信息 |
| 6815C4 | `??_R3Graphics@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::Graphics` 的继承层次描述 |
| 6815D4 | `??_R2Graphics@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::Graphics` 的基类表 |
| 6815E0 | `??_R13?0A@EA@GraphicsState@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::GraphicsState` 的基类描述 |
| 6815FC | `??_R3GraphicsState@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::GraphicsState` 的继承层次描述 |
| 68160C | `??_R2GraphicsState@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::GraphicsState` 的基类表 |
| 681614 | `??_R1A@?0A@EA@GraphicsState@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::GraphicsState` 的基类描述 |
| 681630 | `??_R1A@?0A@EA@Graphics@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::Graphics` 的基类描述 |
| 68164C | `??_R4DDInterface@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::DDInterface` 的完整对象定位信息 |
| 681660 | `??_R3DDInterface@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::DDInterface` 的继承层次描述 |
| 681670 | `??_R2DDInterface@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::DDInterface` 的基类表 |
| 68167C | `??_R1A@?0A@EA@DDInterface@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DDInterface` 的基类描述 |
| 681698 | `??_R4D3DTester@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::D3DTester` 的完整对象定位信息 |
| 6816AC | `??_R3D3DTester@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::D3DTester` 的继承层次描述 |
| 6816BC | `??_R2D3DTester@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::D3DTester` 的基类表 |
| 6816C4 | `??_R1A@?0A@EA@D3DTester@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::D3DTester` 的基类描述 |
| 6816E0 | `??_R4D3DInterface@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::D3DInterface` 的完整对象定位信息 |
| 6816F4 | `??_R3D3DInterface@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::D3DInterface` 的继承层次描述 |
| 681704 | `??_R2D3DInterface@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::D3DInterface` 的基类表 |
| 68170C | `??_R1A@?0A@EA@D3DInterface@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::D3DInterface` 的基类描述 |
| 681728 | `??_R4MemoryImage@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::MemoryImage` 的完整对象定位信息 |
| 68173C | `??_R4Image@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::Image` 的完整对象定位信息 |
| 681750 | `??_R4DDImage@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::DDImage` 的完整对象定位信息 |
| 681764 | `??_R3DDImage@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::DDImage` 的继承层次描述 |
| 681774 | `??_R2DDImage@Sexy@@8` | `BaseClassArray` | 12 | `Sexy::DDImage` 的基类表 |
| 681784 | `??_R1A@?0A@EA@MemoryImage@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::MemoryImage` 的基类描述 |
| 6817A0 | `??_R3MemoryImage@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::MemoryImage` 的继承层次描述 |
| 6817B0 | `??_R2MemoryImage@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::MemoryImage` 的基类表 |
| 6817BC | `??_R1A@?0A@EA@Image@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::Image` 的基类描述 |
| 6817D8 | `??_R3Image@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::Image` 的继承层次描述 |
| 6817E8 | `??_R2Image@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::Image` 的基类表 |
| 6817F0 | `??_R1A@?0A@EA@DDImage@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DDImage` 的基类描述 |
| 68180C | `??_R4NativeDisplay@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::NativeDisplay` 的完整对象定位信息 |
| 681820 | `??_R3NativeDisplay@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::NativeDisplay` 的继承层次描述 |
| 681830 | `??_R2NativeDisplay@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::NativeDisplay` 的基类表 |
| 681838 | `??_R1A@?0A@EA@NativeDisplay@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::NativeDisplay` 的基类描述 |
| 681854 | `??_R4DescParser@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::DescParser` 的完整对象定位信息 |
| 681868 | `??_R4ListDataElement@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ListDataElement` 的完整对象定位信息 |
| 68187C | `??_R3ListDataElement@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ListDataElement` 的继承层次描述 |
| 68188C | `??_R2ListDataElement@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::ListDataElement` 的基类表 |
| 681898 | `??_R1A@?0A@EA@ListDataElement@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ListDataElement` 的基类描述 |
| 6818B4 | `??_R4SingleDataElement@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::SingleDataElement` 的完整对象定位信息 |
| 6818C8 | `??_R3SingleDataElement@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::SingleDataElement` 的继承层次描述 |
| 6818D8 | `??_R2SingleDataElement@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::SingleDataElement` 的基类表 |
| 6818E4 | `??_R1A@?0A@EA@SingleDataElement@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::SingleDataElement` 的基类描述 |
| 681900 | `??_R4DataElement@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::DataElement` 的完整对象定位信息 |
| 681914 | `??_R3DataElement@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::DataElement` 的继承层次描述 |
| 681924 | `??_R2DataElement@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::DataElement` 的基类表 |
| 68192C | `??_R1A@?0A@EA@DataElement@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DataElement` 的基类描述 |
| 681948 | `??_R4ResourceManagerException@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ResourceManagerException` 的完整对象定位信息 |
| 68195C | `??_R3ResourceManagerException@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ResourceManagerException` 的继承层次描述 |
| 68196C | `??_R2ResourceManagerException@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::ResourceManagerException` 的基类表 |
| 681978 | `??_R1A@?0A@EA@ResourceManagerException@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ResourceManagerException` 的基类描述 |
| 681994 | `??_R4FontRes@ResourceManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ResourceManager::FontRes` 的完整对象定位信息 |
| 6819A8 | `??_R3FontRes@ResourceManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ResourceManager::FontRes` 的继承层次描述 |
| 6819B8 | `??_R2FontRes@ResourceManager@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::ResourceManager::FontRes` 的基类表 |
| 6819C4 | `??_R1A@?0A@EA@FontRes@ResourceManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ResourceManager::FontRes` 的基类描述 |
| 6819E0 | `??_R4SoundRes@ResourceManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ResourceManager::SoundRes` 的完整对象定位信息 |
| 6819F4 | `??_R3SoundRes@ResourceManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ResourceManager::SoundRes` 的继承层次描述 |
| 681A04 | `??_R2SoundRes@ResourceManager@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::ResourceManager::SoundRes` 的基类表 |
| 681A10 | `??_R1A@?0A@EA@SoundRes@ResourceManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ResourceManager::SoundRes` 的基类描述 |
| 681A2C | `??_R4ImageRes@ResourceManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ResourceManager::ImageRes` 的完整对象定位信息 |
| 681A40 | `??_R3ImageRes@ResourceManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ResourceManager::ImageRes` 的继承层次描述 |
| 681A50 | `??_R2ImageRes@ResourceManager@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::ResourceManager::ImageRes` 的基类表 |
| 681A5C | `??_R1A@?0A@EA@ImageRes@ResourceManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ResourceManager::ImageRes` 的基类描述 |
| 681A78 | `??_R4BaseRes@ResourceManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ResourceManager::BaseRes` 的完整对象定位信息 |
| 681A8C | `??_R3BaseRes@ResourceManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ResourceManager::BaseRes` 的继承层次描述 |
| 681A9C | `??_R2BaseRes@ResourceManager@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::ResourceManager::BaseRes` 的基类表 |
| 681AA4 | `??_R1A@?0A@EA@BaseRes@ResourceManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ResourceManager::BaseRes` 的基类描述 |
| 681AC0 | `??_R4WinInetHTTPTransfer@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::WinInetHTTPTransfer` 的完整对象定位信息 |
| 681AD4 | `??_R3WinInetHTTPTransfer@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::WinInetHTTPTransfer` 的继承层次描述 |
| 681AE4 | `??_R2WinInetHTTPTransfer@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::WinInetHTTPTransfer` 的基类表 |
| 681AEC | `??_R1A@?0A@EA@WinInetHTTPTransfer@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::WinInetHTTPTransfer` 的基类描述 |
| 681B08 | `??_R4BetaSupport@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::BetaSupport` 的完整对象定位信息 |
| 681B1C | `??_R3BetaSupport@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::BetaSupport` 的继承层次描述 |
| 681B2C | `??_R2BetaSupport@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::BetaSupport` 的基类表 |
| 681B34 | `??_R1A@?0A@EA@BetaSupport@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::BetaSupport` 的基类描述 |
| 681B50 | `??_R4InternetManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::InternetManager` 的完整对象定位信息 |
| 681B64 | `??_R3InternetManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::InternetManager` 的继承层次描述 |
| 681B74 | `??_R2InternetManager@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::InternetManager` 的基类表 |
| 681B7C | `??_R1A@?0A@EA@InternetManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::InternetManager` 的基类描述 |
| 681B98 | `??_R4PropertiesParser@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::PropertiesParser` 的完整对象定位信息 |
| 681BAC | `??_R3PropertiesParser@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::PropertiesParser` 的继承层次描述 |
| 681BBC | `??_R2PropertiesParser@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::PropertiesParser` 的基类表 |
| 681BC4 | `??_R1A@?0A@EA@PropertiesParser@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::PropertiesParser` 的基类描述 |
| 681BE0 | `??_R4ResourceManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::ResourceManager` 的完整对象定位信息 |
| 681BF4 | `??_R3ResourceManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::ResourceManager` 的继承层次描述 |
| 681C04 | `??_R2ResourceManager@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::ResourceManager` 的基类表 |
| 681C0C | `??_R1A@?0A@EA@ResourceManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::ResourceManager` 的基类描述 |
| 681C28 | `??_R4Buffer@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::Buffer` 的完整对象定位信息 |
| 681C3C | `??_R3Buffer@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::Buffer` 的继承层次描述 |
| 681C4C | `??_R2Buffer@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::Buffer` 的基类表 |
| 681C54 | `??_R1A@?0A@EA@Buffer@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::Buffer` 的基类描述 |
| 681C70 | `??_R4HTTPTransfer@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::HTTPTransfer` 的完整对象定位信息 |
| 681C84 | `??_R3HTTPTransfer@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::HTTPTransfer` 的继承层次描述 |
| 681C94 | `??_R2HTTPTransfer@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::HTTPTransfer` 的基类表 |
| 681C9C | `??_R1A@?0A@EA@HTTPTransfer@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::HTTPTransfer` 的基类描述 |
| 681CB8 | `??_R4XMLParser@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::XMLParser` 的完整对象定位信息 |
| 681CCC | `??_R3XMLParser@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::XMLParser` 的继承层次描述 |
| 681CDC | `??_R2XMLParser@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::XMLParser` 的基类表 |
| 681CE8 | `??_R1A@?0A@EA@XMLParser@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::XMLParser` 的基类描述 |
| 681D04 | `??_R4EncodingParser@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::EncodingParser` 的完整对象定位信息 |
| 681D18 | `??_R4_Locimp@locale@std@@6B@` | `CompleteObjectLocator` | 20 | `std::locale::_Locimp` 的完整对象定位信息 |
| 681D2C | `??_R3_Locimp@locale@std@@8` | `ClassHierarchyDescriptor` | 16 | `std::locale::_Locimp` 的继承层次描述 |
| 681D3C | `??_R2_Locimp@locale@std@@8` | `BaseClassArray` | 8 | `std::locale::_Locimp` 的基类表 |
| 681D48 | `??_R1A@?0A@EA@_Locimp@locale@std@@8` | `BaseClassDescriptor` | 28 | `std::locale::_Locimp` 的基类描述 |
| 681D64 | `??_R4FModMusicInterface@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::FModMusicInterface` 的完整对象定位信息 |
| 681D78 | `??_R3FModMusicInterface@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::FModMusicInterface` 的继承层次描述 |
| 681D88 | `??_R2FModMusicInterface@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::FModMusicInterface` 的基类表 |
| 681D94 | `??_R1A@?0A@EA@FModMusicInterface@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::FModMusicInterface` 的基类描述 |
| 681DB0 | `??_R4BassMusicInterface@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::BassMusicInterface` 的完整对象定位信息 |
| 681DC4 | `??_R3BassMusicInterface@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::BassMusicInterface` 的继承层次描述 |
| 681DD4 | `??_R2BassMusicInterface@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::BassMusicInterface` 的基类表 |
| 681DE0 | `??_R1A@?0A@EA@BassMusicInterface@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::BassMusicInterface` 的基类描述 |
| 681DFC | `??_R4MusicInterface@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::MusicInterface` 的完整对象定位信息 |
| 681E10 | `??_R3MusicInterface@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::MusicInterface` 的继承层次描述 |
| 681E20 | `??_R2MusicInterface@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::MusicInterface` 的基类表 |
| 681E28 | `??_R1A@?0A@EA@MusicInterface@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::MusicInterface` 的基类描述 |
| 681E44 | `??_R4BASS_INSTANCE@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::BASS_INSTANCE` 的完整对象定位信息 |
| 681E58 | `??_R3BASS_INSTANCE@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::BASS_INSTANCE` 的继承层次描述 |
| 681E68 | `??_R2BASS_INSTANCE@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::BASS_INSTANCE` 的基类表 |
| 681E70 | `??_R1A@?0A@EA@BASS_INSTANCE@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::BASS_INSTANCE` 的基类描述 |
| 681E8C | `??_R4FMOD_INSTANCE@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::FMOD_INSTANCE` 的完整对象定位信息 |
| 681EA0 | `??_R3FMOD_INSTANCE@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::FMOD_INSTANCE` 的继承层次描述 |
| 681EB0 | `??_R2FMOD_INSTANCE@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::FMOD_INSTANCE` 的基类表 |
| 681EB8 | `??_R1A@?0A@EA@FMOD_INSTANCE@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::FMOD_INSTANCE` 的基类描述 |
| 681ED4 | `??_R4DSoundManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::DSoundManager` 的完整对象定位信息 |
| 681EE8 | `??_R3DSoundManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::DSoundManager` 的继承层次描述 |
| 681EF8 | `??_R2DSoundManager@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::DSoundManager` 的基类表 |
| 681F04 | `??_R1A@?0A@EA@DSoundManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DSoundManager` 的基类描述 |
| 681F20 | `??_R4DSoundInstance@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::DSoundInstance` 的完整对象定位信息 |
| 681F34 | `??_R3DSoundInstance@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::DSoundInstance` 的继承层次描述 |
| 681F44 | `??_R2DSoundInstance@Sexy@@8` | `BaseClassArray` | 8 | `Sexy::DSoundInstance` 的基类表 |
| 681F50 | `??_R1A@?0A@EA@DSoundInstance@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::DSoundInstance` 的基类描述 |
| 681F6C | `??_R4SoundManager@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::SoundManager` 的完整对象定位信息 |
| 681F80 | `??_R3SoundManager@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::SoundManager` 的继承层次描述 |
| 681F90 | `??_R2SoundManager@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::SoundManager` 的基类表 |
| 681F98 | `??_R1A@?0A@EA@SoundManager@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::SoundManager` 的基类描述 |
| 681FB4 | `??_R4SoundInstance@Sexy@@6B@` | `CompleteObjectLocator` | 20 | `Sexy::SoundInstance` 的完整对象定位信息 |
| 681FC8 | `??_R3SoundInstance@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::SoundInstance` 的继承层次描述 |
| 681FD8 | `??_R2SoundInstance@Sexy@@8` | `BaseClassArray` | 4 | `Sexy::SoundInstance` 的基类表 |
| 681FE0 | `??_R1A@?0A@EA@SoundInstance@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::SoundInstance` 的基类描述 |
| 681FFC | `??_R4Image@ImageLib@@6B@` | `CompleteObjectLocator` | 20 | `ImageLib::Image` 的完整对象定位信息 |
| 682010 | `??_R3Image@ImageLib@@8` | `ClassHierarchyDescriptor` | 16 | `ImageLib::Image` 的继承层次描述 |
| 682020 | `??_R2Image@ImageLib@@8` | `BaseClassArray` | 4 | `ImageLib::Image` 的基类表 |
| 682028 | `??_R1A@?0A@EA@Image@ImageLib@@8` | `BaseClassDescriptor` | 28 | `ImageLib::Image` 的基类描述 |
| 682044 | `??_R4SexyApp@Sexy@@6BDialogListener@1@@` | `CompleteObjectLocator` | 20 | `Sexy::SexyApp` 的完整对象定位信息（基类 `Sexy::DialogListener` 部分） |
| 682058 | `??_R4SexyApp@Sexy@@6BButtonListener@1@@` | `CompleteObjectLocator` | 20 | `Sexy::SexyApp` 的完整对象定位信息（基类 `Sexy::ButtonListener` 部分） |
| 68206C | `??_R3SexyApp@Sexy@@8` | `ClassHierarchyDescriptor` | 16 | `Sexy::SexyApp` 的继承层次描述 |
| 68207C | `??_R2SexyApp@Sexy@@8` | `BaseClassArray` | 16 | `Sexy::SexyApp` 的基类表 |
| 682090 | `??_R1A@?0A@EA@SexyApp@Sexy@@8` | `BaseClassDescriptor` | 28 | `Sexy::SexyApp` 的基类描述 |
| 6820AC | `??_R4PakInterface@@6B@` | `CompleteObjectLocator` | 20 | `PakInterface` 的完整对象定位信息 |
| 6820C0 | `??_R3PakInterface@@8` | `ClassHierarchyDescriptor` | 16 | `PakInterface` 的继承层次描述 |
| 6820D0 | `??_R2PakInterface@@8` | `BaseClassArray` | 8 | `PakInterface` 的基类表 |
| 6820DC | `??_R1A@?0A@EA@PakInterface@@8` | `BaseClassDescriptor` | 28 | `PakInterface` 的基类描述 |
| 6820F8 | `??_R3PakInterfaceBase@@8` | `ClassHierarchyDescriptor` | 16 | `PakInterfaceBase` 的继承层次描述 |
| 682108 | `??_R2PakInterfaceBase@@8` | `BaseClassArray` | 4 | `PakInterfaceBase` 的基类表 |
| 682110 | `??_R1A@?0A@EA@PakInterfaceBase@@8` | `BaseClassDescriptor` | 28 | `PakInterfaceBase` 的基类描述 |
| 68212C | `??_R4BigInt@@6B@` | `CompleteObjectLocator` | 20 | `BigInt` 的完整对象定位信息 |
| 682140 | `??_R3BigInt@@8` | `ClassHierarchyDescriptor` | 16 | `BigInt` 的继承层次描述 |
| 682150 | `??_R2BigInt@@8` | `BaseClassArray` | 4 | `BigInt` 的基类表 |
| 682158 | `??_R1A@?0A@EA@BigInt@@8` | `BaseClassDescriptor` | 28 | `BigInt` 的基类描述 |
| 685D88 | `__TI3?AV__non_rtti_object@std@@` | `ThrowInfo` | 16 | 抛出 `std::__non_rtti_object` 时的异常资料，可以被 3 种类型接住 |
| 685D98 | `__CT??_R0?AVbad_typeid@std@@@8??0bad_typeid@std@@QAE@ABV01@@Z12` | `CatchableType` | 28 | 异常以 `std::bad_typeid` 类型接住时的资料，对象 12 字节 |
| 685DB4 | `__CTA3?AV__non_rtti_object@std@@` | `CatchableTypeArray` | 16 | `std::__non_rtti_object` 可以被哪 3 种类型接住的表 |
| 685DC4 | `__CT??_R0?AV__non_rtti_object@std@@@8??0__non_rtti_object@std@@QAE@ABV01@@Z12` | `CatchableType` | 28 | 异常以 `std::__non_rtti_object` 类型接住时的资料，对象 12 字节 |
| 68610C | `__TI2?AVbad_exception@std@@` | `ThrowInfo` | 16 | 抛出 `std::bad_exception` 时的异常资料，可以被 2 种类型接住 |
| 68611C | `__CTA2?AVbad_exception@std@@` | `CatchableTypeArray` | 12 | `std::bad_exception` 可以被哪 2 种类型接住的表 |
| 686128 | `__CT??_R0?AVbad_exception@std@@@8??0bad_exception@std@@QAE@ABV01@@Z12` | `CatchableType` | 28 | 异常以 `std::bad_exception` 类型接住时的资料，对象 12 字节 |
| 6865EC | `__TI1?AV_com_error@@` | `ThrowInfo` | 16 | 抛出 `_com_error` 时的异常资料，可以被 1 种类型接住 |
| 6865FC | `__CTA1?AV_com_error@@` | `CatchableTypeArray` | 8 | `_com_error` 可以被哪 1 种类型接住的表 |
| 686604 | `__CT??_R0?AV_com_error@@@8??0_com_error@@QAE@ABV0@@Z16` | `CatchableType` | 28 | 异常以 `_com_error` 类型接住时的资料，对象 16 字节 |
| 686620 | `__CT??_R0?AVexception@std@@@8??0exception@std@@QAE@ABV01@@Z12` | `CatchableType` | 28 | 异常以 `std::exception` 类型接住时的资料，对象 12 字节 |
| 68663C | `__CT??_R0?AVbad_alloc@std@@@8??0bad_alloc@std@@QAE@ABV01@@Z12` | `CatchableType` | 28 | 异常以 `std::bad_alloc` 类型接住时的资料，对象 12 字节 |
| 686658 | `__CTA2?AVbad_alloc@std@@` | `CatchableTypeArray` | 12 | `std::bad_alloc` 可以被哪 2 种类型接住的表 |
| 686664 | `__TI2?AVbad_alloc@std@@` | `ThrowInfo` | 16 | 抛出 `std::bad_alloc` 时的异常资料，可以被 2 种类型接住 |
| 686674 | `__CT??_R0?AVDataReaderException@@@8??0DataReaderException@@QAE@ABV0@@Z12` | `CatchableType` | 28 | 异常以 `DataReaderException` 类型接住时的资料，对象 12 字节 |
| 686690 | `__CTA2?AVDataReaderException@@` | `CatchableTypeArray` | 12 | `DataReaderException` 可以被哪 2 种类型接住的表 |
| 68669C | `__TI2?AVDataReaderException@@` | `ThrowInfo` | 16 | 抛出 `DataReaderException` 时的异常资料，可以被 2 种类型接住 |
| 6866AC | `__CT??_R0?AVlogic_error@std@@@8??0logic_error@std@@QAE@ABV01@@Z40` | `CatchableType` | 28 | 异常以 `std::logic_error` 类型接住时的资料，对象 40 字节 |
| 6866C8 | `__CT??_R0?AVlength_error@std@@@8??0length_error@std@@QAE@ABV01@@Z40` | `CatchableType` | 28 | 异常以 `std::length_error` 类型接住时的资料，对象 40 字节 |
| 6866E4 | `__CTA3?AVlength_error@std@@` | `CatchableTypeArray` | 16 | `std::length_error` 可以被哪 3 种类型接住的表 |
| 6866F4 | `__TI3?AVlength_error@std@@` | `ThrowInfo` | 16 | 抛出 `std::length_error` 时的异常资料，可以被 3 种类型接住 |
| 686704 | `__CT??_R0?AVout_of_range@std@@@8??0out_of_range@std@@QAE@ABV01@@Z40` | `CatchableType` | 28 | 异常以 `std::out_of_range` 类型接住时的资料，对象 40 字节 |
| 686720 | `__CTA3?AVout_of_range@std@@` | `CatchableTypeArray` | 16 | `std::out_of_range` 可以被哪 3 种类型接住的表 |
| 686730 | `__TI3?AVout_of_range@std@@` | `ThrowInfo` | 16 | 抛出 `std::out_of_range` 时的异常资料，可以被 3 种类型接住 |
| 686740 | `__CT??_R0?AVruntime_error@std@@@8??0runtime_error@std@@QAE@ABV01@@Z40` | `CatchableType` | 28 | 异常以 `std::runtime_error` 类型接住时的资料，对象 40 字节 |
| 68675C | `__CTA2?AVruntime_error@std@@` | `CatchableTypeArray` | 12 | `std::runtime_error` 可以被哪 2 种类型接住的表 |
| 686768 | `__TI2?AVruntime_error@std@@` | `ThrowInfo` | 16 | 抛出 `std::runtime_error` 时的异常资料，可以被 2 种类型接住 |
| 686778 | `__CT??_R0?AVfailure@ios_base@std@@@8??0failure@ios_base@std@@QAE@ABV012@@Z40` | `CatchableType` | 28 | 异常以 `std::ios_base::failure` 类型接住时的资料，对象 40 字节 |
| 686794 | `__CTA3?AVfailure@ios_base@std@@` | `CatchableTypeArray` | 16 | `std::ios_base::failure` 可以被哪 3 种类型接住的表 |
| 6867A4 | `__TI3?AVfailure@ios_base@std@@` | `ThrowInfo` | 16 | 抛出 `std::ios_base::failure` 时的异常资料，可以被 3 种类型接住 |
| 6867B4 | `__CT??_R0?AVbad_cast@std@@@8??0bad_cast@std@@QAE@ABV01@@Z12` | `CatchableType` | 28 | 异常以 `std::bad_cast` 类型接住时的资料，对象 12 字节 |
| 6867D0 | `__CTA2?AVbad_cast@std@@` | `CatchableTypeArray` | 12 | `std::bad_cast` 可以被哪 2 种类型接住的表 |
| 6867DC | `__TI2?AVbad_cast@std@@` | `ThrowInfo` | 16 | 抛出 `std::bad_cast` 时的异常资料，可以被 2 种类型接住 |
| 6867EC | `__CT??_R0?AUTestException@D3DTester@Sexy@@@8??0TestException@D3DTester@Sexy@@QAE@ABU012@@Z40` | `CatchableType` | 28 | 异常以 `Sexy::D3DTester::TestException` 类型接住时的资料，对象 40 字节 |
| 686808 | `__CTA2?AUTestException@D3DTester@Sexy@@` | `CatchableTypeArray` | 12 | `Sexy::D3DTester::TestException` 可以被哪 2 种类型接住的表 |
| 686814 | `__TI2?AUTestException@D3DTester@Sexy@@` | `ThrowInfo` | 16 | 抛出 `Sexy::D3DTester::TestException` 时的异常资料，可以被 2 种类型接住 |
| 686824 | `__CT??_R0?AUResourceManagerException@Sexy@@@8??0ResourceManagerException@Sexy@@QAE@ABU01@@Z40` | `CatchableType` | 28 | 异常以 `Sexy::ResourceManagerException` 类型接住时的资料，对象 40 字节 |
| 686840 | `__CTA2?AUResourceManagerException@Sexy@@` | `CatchableTypeArray` | 12 | `Sexy::ResourceManagerException` 可以被哪 2 种类型接住的表 |
| 68684C | `__TI2?AUResourceManagerException@Sexy@@` | `ThrowInfo` | 16 | 抛出 `Sexy::ResourceManagerException` 时的异常资料，可以被 2 种类型接住 |
| 699060 | `??_R0?AV?$num_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@@8` | `TypeDescriptor` | 82 | `std::num_get<char,std::istreambuf_iterator<char>>` 的类型描述（type_info 对象） |
| 699120 | `??_R0?AUmessages_base@std@@@8` | `TypeDescriptor` | 32 | `std::messages_base` 的类型描述（type_info 对象） |
| 699140 | `??_R0?AUmoney_base@std@@@8` | `TypeDescriptor` | 29 | `std::money_base` 的类型描述（type_info 对象） |
| 699160 | `??_R0?AUtime_base@std@@@8` | `TypeDescriptor` | 28 | `std::time_base` 的类型描述（type_info 对象） |
| 69917C | `??_R0?AV?$codecvt@_WDH@std@@@8` | `TypeDescriptor` | 33 | `std::codecvt<wchar_t,char,int>` 的类型描述（type_info 对象） |
| 6991A0 | `??_R0?AV?$codecvt@GDH@std@@@8` | `TypeDescriptor` | 32 | `std::codecvt<unsigned short,char,int>` 的类型描述（type_info 对象） |
| 6991C0 | `??_R0?AV?$ctype@_W@std@@@8` | `TypeDescriptor` | 29 | `std::ctype<wchar_t>` 的类型描述（type_info 对象） |
| 6991E0 | `??_R0?AV?$ctype@G@std@@@8` | `TypeDescriptor` | 28 | `std::ctype<unsigned short>` 的类型描述（type_info 对象） |
| 699200 | `??_R0?AV?$time_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@@8` | `TypeDescriptor` | 86 | `std::time_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的类型描述（type_info 对象） |
| 699258 | `??_R0?AV?$num_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@@8` | `TypeDescriptor` | 85 | `std::num_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的类型描述（type_info 对象） |
| 6992B0 | `??_R0?AV?$num_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@@8` | `TypeDescriptor` | 85 | `std::num_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的类型描述（type_info 对象） |
| 699308 | `??_R0?AV?$collate@_W@std@@@8` | `TypeDescriptor` | 31 | `std::collate<wchar_t>` 的类型描述（type_info 对象） |
| 699328 | `??_R0?AV?$messages@_W@std@@@8` | `TypeDescriptor` | 32 | `std::messages<wchar_t>` 的类型描述（type_info 对象） |
| 699348 | `??_R0?AV?$money_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@@8` | `TypeDescriptor` | 87 | `std::money_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的类型描述（type_info 对象） |
| 6993A0 | `??_R0?AV?$money_put@_WV?$ostreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@@8` | `TypeDescriptor` | 87 | `std::money_put<wchar_t,std::ostreambuf_iterator<wchar_t>>` 的类型描述（type_info 对象） |
| 6993F8 | `??_R0?AV?$_Mpunct@_W@std@@@8` | `TypeDescriptor` | 31 | `std::_Mpunct<wchar_t>` 的类型描述（type_info 对象） |
| 699418 | `??_R0?AV?$num_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@@8` | `TypeDescriptor` | 82 | `std::num_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的类型描述（type_info 对象） |
| 699470 | `??_R0?AV?$num_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@@8` | `TypeDescriptor` | 82 | `std::num_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的类型描述（type_info 对象） |
| 6994C4 | `??_R0?AV?$collate@G@std@@@8` | `TypeDescriptor` | 30 | `std::collate<unsigned short>` 的类型描述（type_info 对象） |
| 6994E4 | `??_R0?AV?$messages@G@std@@@8` | `TypeDescriptor` | 31 | `std::messages<unsigned short>` 的类型描述（type_info 对象） |
| 699508 | `??_R0?AV?$money_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@@8` | `TypeDescriptor` | 84 | `std::money_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的类型描述（type_info 对象） |
| 699560 | `??_R0?AV?$money_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@@8` | `TypeDescriptor` | 84 | `std::money_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的类型描述（type_info 对象） |
| 6995B4 | `??_R0?AV?$_Mpunct@G@std@@@8` | `TypeDescriptor` | 30 | `std::_Mpunct<unsigned short>` 的类型描述（type_info 对象） |
| 6995D8 | `??_R0?AV?$time_put@GV?$ostreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@@8` | `TypeDescriptor` | 83 | `std::time_put<unsigned short,std::ostreambuf_iterator<unsigned short>>` 的类型描述（type_info 对象） |
| 69962C | `??_R0?AV?$numpunct@_W@std@@@8` | `TypeDescriptor` | 32 | `std::numpunct<wchar_t>` 的类型描述（type_info 对象） |
| 69964C | `??_R0?AV?$numpunct@G@std@@@8` | `TypeDescriptor` | 31 | `std::numpunct<unsigned short>` 的类型描述（type_info 对象） |
| 69966C | `??_R0?AV?$moneypunct@_W$0A@@std@@@8` | `TypeDescriptor` | 38 | `std::moneypunct<wchar_t,0>` 的类型描述（type_info 对象） |
| 699694 | `??_R0?AV?$moneypunct@_W$00@std@@@8` | `TypeDescriptor` | 37 | `std::moneypunct<wchar_t,1>` 的类型描述（type_info 对象） |
| 6996BC | `??_R0?AV?$moneypunct@G$0A@@std@@@8` | `TypeDescriptor` | 37 | `std::moneypunct<unsigned short,0>` 的类型描述（type_info 对象） |
| 6996E4 | `??_R0?AV?$moneypunct@G$00@std@@@8` | `TypeDescriptor` | 36 | `std::moneypunct<unsigned short,1>` 的类型描述（type_info 对象） |
| 699708 | `??_R0?AV?$time_get@_WV?$istreambuf_iterator@_WU?$char_traits@_W@std@@@std@@@std@@@8` | `TypeDescriptor` | 86 | `std::time_get<wchar_t,std::istreambuf_iterator<wchar_t>>` 的类型描述（type_info 对象） |
| 699760 | `??_R0?AV?$time_get@GV?$istreambuf_iterator@GU?$char_traits@G@std@@@std@@@std@@@8` | `TypeDescriptor` | 83 | `std::time_get<unsigned short,std::istreambuf_iterator<unsigned short>>` 的类型描述（type_info 对象） |
| 6997B8 | `??_R0?AV?$collate@D@std@@@8` | `TypeDescriptor` | 30 | `std::collate<char>` 的类型描述（type_info 对象） |
| 6997D8 | `??_R0?AV?$messages@D@std@@@8` | `TypeDescriptor` | 31 | `std::messages<char>` 的类型描述（type_info 对象） |
| 6997F8 | `??_R0?AV?$money_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@@8` | `TypeDescriptor` | 84 | `std::money_get<char,std::istreambuf_iterator<char>>` 的类型描述（type_info 对象） |
| 699850 | `??_R0?AV?$money_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@@8` | `TypeDescriptor` | 84 | `std::money_put<char,std::ostreambuf_iterator<char>>` 的类型描述（type_info 对象） |
| 6998A4 | `??_R0?AV?$_Mpunct@D@std@@@8` | `TypeDescriptor` | 30 | `std::_Mpunct<char>` 的类型描述（type_info 对象） |
| 6998C8 | `??_R0?AV?$time_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@@8` | `TypeDescriptor` | 83 | `std::time_put<char,std::ostreambuf_iterator<char>>` 的类型描述（type_info 对象） |
| 69991C | `??_R0?AV?$moneypunct@D$0A@@std@@@8` | `TypeDescriptor` | 37 | `std::moneypunct<char,0>` 的类型描述（type_info 对象） |
| 699944 | `??_R0?AV?$moneypunct@D$00@std@@@8` | `TypeDescriptor` | 36 | `std::moneypunct<char,1>` 的类型描述（type_info 对象） |
| 699968 | `??_R0?AV?$time_get@DV?$istreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@@8` | `TypeDescriptor` | 83 | `std::time_get<char,std::istreambuf_iterator<char>>` 的类型描述（type_info 对象） |
| 699B0C | `??_R0?AVbad_typeid@std@@@8` | `TypeDescriptor` | 29 | `std::bad_typeid` 的类型描述（type_info 对象） |
| 699B2C | `??_R0?AV__non_rtti_object@std@@@8` | `TypeDescriptor` | 36 | `std::__non_rtti_object` 的类型描述（type_info 对象） |
| 699B54 | `??_R0?AVtype_info@@@8` | `TypeDescriptor` | 24 | `type_info` 的类型描述（type_info 对象） |
| 699FC4 | `??_R0?AVbad_exception@std@@@8` | `TypeDescriptor` | 32 | `std::bad_exception` 的类型描述（type_info 对象） |
| 69B05C | `??_R0?AV_com_error@@@8` | `TypeDescriptor` | 25 | `_com_error` 的类型描述（type_info 对象） |
| 69B078 | `??_R0?AVexception@std@@@8` | `TypeDescriptor` | 28 | `std::exception` 的类型描述（type_info 对象） |
| 69B094 | `??_R0?AVbad_alloc@std@@@8` | `TypeDescriptor` | 28 | `std::bad_alloc` 的类型描述（type_info 对象） |
| 6A53C8 | `??_R0?AVDataReaderException@@@8` | `TypeDescriptor` | 34 | `DataReaderException` 的类型描述（type_info 对象） |
| 6A53EC | `??_R0?AVlogic_error@std@@@8` | `TypeDescriptor` | 30 | `std::logic_error` 的类型描述（type_info 对象） |
| 6A540C | `??_R0?AVlength_error@std@@@8` | `TypeDescriptor` | 31 | `std::length_error` 的类型描述（type_info 对象） |
| 6A542C | `??_R0?AVout_of_range@std@@@8` | `TypeDescriptor` | 31 | `std::out_of_range` 的类型描述（type_info 对象） |
| 6A544C | `??_R0?AUResourceManagerException@Sexy@@@8` | `TypeDescriptor` | 44 | `Sexy::ResourceManagerException` 的类型描述（type_info 对象） |
| 6A5478 | `??_R0?AVEncodingParser@Sexy@@@8` | `TypeDescriptor` | 34 | `Sexy::EncodingParser` 的类型描述（type_info 对象） |
| 6A549C | `??_R0?AVDescParser@Sexy@@@8` | `TypeDescriptor` | 30 | `Sexy::DescParser` 的类型描述（type_info 对象） |
| 6A54BC | `??_R0?AVCheckbox@Sexy@@@8` | `TypeDescriptor` | 28 | `Sexy::Checkbox` 的类型描述（type_info 对象） |
| 6A54D8 | `??_R0?AVEditWidget@Sexy@@@8` | `TypeDescriptor` | 30 | `Sexy::EditWidget` 的类型描述（type_info 对象） |
| 6A54F8 | `??_R0?AVHyperlinkWidget@Sexy@@@8` | `TypeDescriptor` | 35 | `Sexy::HyperlinkWidget` 的类型描述（type_info 对象） |
| 6A551C | `??_R0?AVListWidget@Sexy@@@8` | `TypeDescriptor` | 30 | `Sexy::ListWidget` 的类型描述（type_info 对象） |
| 6A553C | `??_R0?AVSlider@Sexy@@@8` | `TypeDescriptor` | 26 | `Sexy::Slider` 的类型描述（type_info 对象） |
| 6A5558 | `??_R0?AVScrollListener@Sexy@@@8` | `TypeDescriptor` | 34 | `Sexy::ScrollListener` 的类型描述（type_info 对象） |
| 6A557C | `??_R0?AVDialogButton@Sexy@@@8` | `TypeDescriptor` | 32 | `Sexy::DialogButton` 的类型描述（type_info 对象） |
| 6A559C | `??_R0?AVButtonWidget@Sexy@@@8` | `TypeDescriptor` | 32 | `Sexy::ButtonWidget` 的类型描述（type_info 对象） |
| 6A55BC | `??_R0?AVDialog@Sexy@@@8` | `TypeDescriptor` | 26 | `Sexy::Dialog` 的类型描述（type_info 对象） |
| 6A55D8 | `??_R0?AVButtonListener@Sexy@@@8` | `TypeDescriptor` | 34 | `Sexy::ButtonListener` 的类型描述（type_info 对象） |
| 6A55FC | `??_R0?AVWidgetManager@Sexy@@@8` | `TypeDescriptor` | 33 | `Sexy::WidgetManager` 的类型描述（type_info 对象） |
| 6A5620 | `??_R0?AVWidgetContainer@Sexy@@@8` | `TypeDescriptor` | 35 | `Sexy::WidgetContainer` 的类型描述（type_info 对象） |
| 6A5644 | `??_R0?AVWidget@Sexy@@@8` | `TypeDescriptor` | 26 | `Sexy::Widget` 的类型描述（type_info 对象） |
| 6A5660 | `??_R0?AVMemoryImage@Sexy@@@8` | `TypeDescriptor` | 31 | `Sexy::MemoryImage` 的类型描述（type_info 对象） |
| 6A5680 | `??_R0?AVDDImage@Sexy@@@8` | `TypeDescriptor` | 27 | `Sexy::DDImage` 的类型描述（type_info 对象） |
| 6A569C | `??_R0?AV?$codecvt@DDH@std@@@8` | `TypeDescriptor` | 32 | `std::codecvt<char,char,int>` 的类型描述（type_info 对象） |
| 6A56BC | `??_R0?AVSexyAppBase@Sexy@@@8` | `TypeDescriptor` | 31 | `Sexy::SexyAppBase` 的类型描述（type_info 对象） |
| 6A56DC | `??_R0?AVDialogListener@Sexy@@@8` | `TypeDescriptor` | 34 | `Sexy::DialogListener` 的类型描述（type_info 对象） |
| 6A5700 | `??_R0?AV?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@@8` | `TypeDescriptor` | 82 | `std::num_put<char,std::ostreambuf_iterator<char>>` 的类型描述（type_info 对象） |
| 6A5754 | `??_R0?AV?$numpunct@D@std@@@8` | `TypeDescriptor` | 31 | `std::numpunct<char>` 的类型描述（type_info 对象） |
| 6A5774 | `??_R0?AV?$ctype@D@std@@@8` | `TypeDescriptor` | 28 | `std::ctype<char>` 的类型描述（type_info 对象） |
| 6A5790 | `??_R0?AUctype_base@std@@@8` | `TypeDescriptor` | 29 | `std::ctype_base` 的类型描述（type_info 对象） |
| 6A57B0 | `??_R0?AVcodecvt_base@std@@@8` | `TypeDescriptor` | 31 | `std::codecvt_base` 的类型描述（type_info 对象） |
| 6A57D0 | `??_R0?AVfacet@locale@std@@@8` | `TypeDescriptor` | 31 | `std::locale::facet` 的类型描述（type_info 对象） |
| 6A57F0 | `??_R0?AV?$basic_fstream@DU?$char_traits@D@std@@@std@@@8` | `TypeDescriptor` | 58 | `std::basic_fstream<char>` 的类型描述（type_info 对象） |
| 6A582C | `??_R0?AV?$basic_filebuf@DU?$char_traits@D@std@@@std@@@8` | `TypeDescriptor` | 58 | `std::basic_filebuf<char>` 的类型描述（type_info 对象） |
| 6A5868 | `??_R0?AV?$basic_iostream@DU?$char_traits@D@std@@@std@@@8` | `TypeDescriptor` | 59 | `std::basic_iostream<char>` 的类型描述（type_info 对象） |
| 6A58A4 | `??_R0?AV?$basic_ostream@DU?$char_traits@D@std@@@std@@@8` | `TypeDescriptor` | 58 | `std::basic_ostream<char>` 的类型描述（type_info 对象） |
| 6A58E0 | `??_R0?AV?$basic_istream@DU?$char_traits@D@std@@@std@@@8` | `TypeDescriptor` | 58 | `std::basic_istream<char>` 的类型描述（type_info 对象） |
| 6A591C | `??_R0?AV?$basic_streambuf@DU?$char_traits@D@std@@@std@@@8` | `TypeDescriptor` | 60 | `std::basic_streambuf<char>` 的类型描述（type_info 对象） |
| 6A5958 | `??_R0?AV?$basic_ios@DU?$char_traits@D@std@@@std@@@8` | `TypeDescriptor` | 54 | `std::basic_ios<char>` 的类型描述（type_info 对象） |
| 6A5990 | `??_R0?AV?$_Iosb@H@std@@@8` | `TypeDescriptor` | 28 | `std::_Iosb<int>` 的类型描述（type_info 对象） |
| 6A59AC | `??_R0?AVios_base@std@@@8` | `TypeDescriptor` | 27 | `std::ios_base` 的类型描述（type_info 对象） |
| 6A59C8 | `??_R0?AVruntime_error@std@@@8` | `TypeDescriptor` | 32 | `std::runtime_error` 的类型描述（type_info 对象） |
| 6A59E8 | `??_R0?AVfailure@ios_base@std@@@8` | `TypeDescriptor` | 35 | `std::ios_base::failure` 的类型描述（type_info 对象） |
| 6A5A0C | `??_R0?AVImage@Sexy@@@8` | `TypeDescriptor` | 25 | `Sexy::Image` 的类型描述（type_info 对象） |
| 6A5A28 | `??_R0?AVbad_cast@std@@@8` | `TypeDescriptor` | 27 | `std::bad_cast` 的类型描述（type_info 对象） |
| 6A5A44 | `??_R0?AVImageFont@Sexy@@@8` | `TypeDescriptor` | 29 | `Sexy::ImageFont` 的类型描述（type_info 对象） |
| 6A5A64 | `??_R0?AVActiveFontLayer@Sexy@@@8` | `TypeDescriptor` | 35 | `Sexy::ActiveFontLayer` 的类型描述（type_info 对象） |
| 6A5A88 | `??_R0?AVFontData@Sexy@@@8` | `TypeDescriptor` | 28 | `Sexy::FontData` 的类型描述（type_info 对象） |
| 6A5AA4 | `??_R0?AVD3DTestImage@Sexy@@@8` | `TypeDescriptor` | 32 | `Sexy::D3DTestImage` 的类型描述（type_info 对象） |
| 6A5AC4 | `??_R0?AVFont@Sexy@@@8` | `TypeDescriptor` | 24 | `Sexy::Font` 的类型描述（type_info 对象） |
| 6A5ADC | `??_R0?AVSysFont@Sexy@@@8` | `TypeDescriptor` | 27 | `Sexy::SysFont` 的类型描述（type_info 对象） |
| 6A5AF8 | `??_R0?AVGraphicsState@Sexy@@@8` | `TypeDescriptor` | 33 | `Sexy::GraphicsState` 的类型描述（type_info 对象） |
| 6A5B1C | `??_R0?AVGraphics@Sexy@@@8` | `TypeDescriptor` | 28 | `Sexy::Graphics` 的类型描述（type_info 对象） |
| 6A5B38 | `??_R0?AVDDInterface@Sexy@@@8` | `TypeDescriptor` | 31 | `Sexy::DDInterface` 的类型描述（type_info 对象） |
| 6A5B58 | `??_R0?AVD3DTester@Sexy@@@8` | `TypeDescriptor` | 29 | `Sexy::D3DTester` 的类型描述（type_info 对象） |
| 6A5B78 | `??_R0?AVD3DInterface@Sexy@@@8` | `TypeDescriptor` | 32 | `Sexy::D3DInterface` 的类型描述（type_info 对象） |
| 6A5B98 | `??_R0?AVNativeDisplay@Sexy@@@8` | `TypeDescriptor` | 33 | `Sexy::NativeDisplay` 的类型描述（type_info 对象） |
| 6A5BBC | `??_R0?AUTestException@D3DTester@Sexy@@@8` | `TypeDescriptor` | 43 | `Sexy::D3DTester::TestException` 的类型描述（type_info 对象） |
| 6A5BE8 | `??_R0?AVListDataElement@Sexy@@@8` | `TypeDescriptor` | 35 | `Sexy::ListDataElement` 的类型描述（type_info 对象） |
| 6A5C0C | `??_R0?AVSingleDataElement@Sexy@@@8` | `TypeDescriptor` | 37 | `Sexy::SingleDataElement` 的类型描述（type_info 对象） |
| 6A5C34 | `??_R0?AVDataElement@Sexy@@@8` | `TypeDescriptor` | 31 | `Sexy::DataElement` 的类型描述（type_info 对象） |
| 6A5C54 | `??_R0?AUFontRes@ResourceManager@Sexy@@@8` | `TypeDescriptor` | 43 | `Sexy::ResourceManager::FontRes` 的类型描述（type_info 对象） |
| 6A5C80 | `??_R0?AUSoundRes@ResourceManager@Sexy@@@8` | `TypeDescriptor` | 44 | `Sexy::ResourceManager::SoundRes` 的类型描述（type_info 对象） |
| 6A5CAC | `??_R0?AUImageRes@ResourceManager@Sexy@@@8` | `TypeDescriptor` | 44 | `Sexy::ResourceManager::ImageRes` 的类型描述（type_info 对象） |
| 6A5CD8 | `??_R0?AUBaseRes@ResourceManager@Sexy@@@8` | `TypeDescriptor` | 43 | `Sexy::ResourceManager::BaseRes` 的类型描述（type_info 对象） |
| 6A5D04 | `??_R0?AVWinInetHTTPTransfer@Sexy@@@8` | `TypeDescriptor` | 39 | `Sexy::WinInetHTTPTransfer` 的类型描述（type_info 对象） |
| 6A5D2C | `??_R0?AVBetaSupport@Sexy@@@8` | `TypeDescriptor` | 31 | `Sexy::BetaSupport` 的类型描述（type_info 对象） |
| 6A5D4C | `??_R0?AVInternetManager@Sexy@@@8` | `TypeDescriptor` | 35 | `Sexy::InternetManager` 的类型描述（type_info 对象） |
| 6A5D70 | `??_R0?AVPropertiesParser@Sexy@@@8` | `TypeDescriptor` | 36 | `Sexy::PropertiesParser` 的类型描述（type_info 对象） |
| 6A5D94 | `??_R0?AVResourceManager@Sexy@@@8` | `TypeDescriptor` | 35 | `Sexy::ResourceManager` 的类型描述（type_info 对象） |
| 6A5DB8 | `??_R0?AVBuffer@Sexy@@@8` | `TypeDescriptor` | 26 | `Sexy::Buffer` 的类型描述（type_info 对象） |
| 6A5DD4 | `??_R0?AVHTTPTransfer@Sexy@@@8` | `TypeDescriptor` | 32 | `Sexy::HTTPTransfer` 的类型描述（type_info 对象） |
| 6A5DF4 | `??_R0?AVXMLParser@Sexy@@@8` | `TypeDescriptor` | 29 | `Sexy::XMLParser` 的类型描述（type_info 对象） |
| 6A5E14 | `??_R0?AV_Locimp@locale@std@@@8` | `TypeDescriptor` | 33 | `std::locale::_Locimp` 的类型描述（type_info 对象） |
| 6A5E44 | `??_R0?AVFModMusicInterface@Sexy@@@8` | `TypeDescriptor` | 38 | `Sexy::FModMusicInterface` 的类型描述（type_info 对象） |
| 6A5E6C | `??_R0?AVBassMusicInterface@Sexy@@@8` | `TypeDescriptor` | 38 | `Sexy::BassMusicInterface` 的类型描述（type_info 对象） |
| 6A5E94 | `??_R0?AVMusicInterface@Sexy@@@8` | `TypeDescriptor` | 34 | `Sexy::MusicInterface` 的类型描述（type_info 对象） |
| 6A5EB8 | `??_R0?AUBASS_INSTANCE@Sexy@@@8` | `TypeDescriptor` | 33 | `Sexy::BASS_INSTANCE` 的类型描述（type_info 对象） |
| 6A5EDC | `??_R0?AUFMOD_INSTANCE@Sexy@@@8` | `TypeDescriptor` | 33 | `Sexy::FMOD_INSTANCE` 的类型描述（type_info 对象） |
| 6A5F00 | `??_R0?AVDSoundManager@Sexy@@@8` | `TypeDescriptor` | 33 | `Sexy::DSoundManager` 的类型描述（type_info 对象） |
| 6A5F24 | `??_R0?AVDSoundInstance@Sexy@@@8` | `TypeDescriptor` | 34 | `Sexy::DSoundInstance` 的类型描述（type_info 对象） |
| 6A5F48 | `??_R0?AVSoundManager@Sexy@@@8` | `TypeDescriptor` | 32 | `Sexy::SoundManager` 的类型描述（type_info 对象） |
| 6A5F68 | `??_R0?AVSoundInstance@Sexy@@@8` | `TypeDescriptor` | 33 | `Sexy::SoundInstance` 的类型描述（type_info 对象） |
| 6A5F8C | `??_R0?AVImage@ImageLib@@@8` | `TypeDescriptor` | 29 | `ImageLib::Image` 的类型描述（type_info 对象） |
| 6A5FAC | `??_R0?AVSexyApp@Sexy@@@8` | `TypeDescriptor` | 27 | `Sexy::SexyApp` 的类型描述（type_info 对象） |
| 6A5FC8 | `??_R0?AVPakInterface@@@8` | `TypeDescriptor` | 27 | `PakInterface` 的类型描述（type_info 对象） |
| 6A5FE4 | `??_R0?AVPakInterfaceBase@@@8` | `TypeDescriptor` | 31 | `PakInterfaceBase` 的类型描述（type_info 对象） |
| 6A6004 | `??_R0?AVBigInt@@@8` | `TypeDescriptor` | 21 | `BigInt` 的类型描述（type_info 对象） |

### 运行库的数据

C／C++ 运行库和系统库的数据。

| 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 65201C | `ADVAPI32_NULL_THUNK_DATA` | `IAT terminator` | 4 | ADVAPI32 的导入地址表的结束项（零） |
| 652064 | `GDI32_NULL_THUNK_DATA` | `IAT terminator` | 4 | GDI32 的导入地址表的结束项（零） |
| 652280 | `KERNEL32_NULL_THUNK_DATA` | `IAT terminator` | 4 | KERNEL32 的导入地址表的结束项（零） |
| 652290 | `OLEAUT32_NULL_THUNK_DATA` | `IAT terminator` | 4 | OLEAUT32 的导入地址表的结束项（零） |
| 652298 | `SHELL32_NULL_THUNK_DATA` | `IAT terminator` | 4 | SHELL32 的导入地址表的结束项（零） |
| 6523DC | `USER32_NULL_THUNK_DATA` | `IAT terminator` | 4 | USER32 的导入地址表的结束项（零） |
| 6523FC | `WININET_NULL_THUNK_DATA` | `IAT terminator` | 4 | WININET 的导入地址表的结束项（零） |
| 65242C | `WINMM_NULL_THUNK_DATA` | `IAT terminator` | 4 | WINMM 的导入地址表的结束项（零） |
| 652468 | `WSOCK32_NULL_THUNK_DATA` | `IAT terminator` | 4 | WSOCK32 的导入地址表的结束项（零） |
| 652474 | `ole32_NULL_THUNK_DATA` | `IAT terminator` | 4 | ole32 的导入地址表的结束项（零） |
| 652478 | `__xc_a` | `function*[1]` | 4 | C 运行库：C++ 全局对象初始化函数表的开头 |
| 6525D0 | `__xc_z` | `function*[1]` | 4 | C 运行库：C++ 全局对象初始化函数表的结尾 |
| 6525D4 | `__xi_a` | `function*[1]` | 4 | C 运行库：C 初始化函数表的开头 |
| 6525D8 | `pinit` | `function*` | 4 | C 运行库：启动时调用的函数指针，指向 __onexitinit（建立 atexit 的函数表）（`onexit.obj`） |
| 6525DC | `pinit` | `function*` | 4 | C 运行库：启动时调用的函数指针，指向 __initstdio（建立标准输入输出的文件流）（`_file.obj`） |
| 6525E0 | `pinit` | `function*` | 4 | C 运行库：启动时调用的函数指针，指向 _sse2_mathfcns_init（选择 SSE2 版的数学函数）（`mathfcns.obj`） |
| 6525E4 | `pinit` | `function*` | 4 | C 运行库：启动时调用的函数指针，指向 __initmbctable（建立多字节字符表）（`mbctype.obj`） |
| 6525E8 | `pinit` | `function*` | 4 | C 运行库：启动时调用的函数指针，指向 __sse2_available_init（检查处理器是否支持 SSE2）（`cpu_disp.obj`） |
| 6525EC | `pinit` | `function*` | 4 | C++ 标准库：启动时调用的函数指针，指向 _InitCPLocHash（清空 _CPLocHash）（`xmbtowc.obj`） |
| 6525F0 | `pinit` | `function*` | 4 | C 运行库：启动时调用的函数指针，指向 __CxxSetUnhandledExceptionFilter（设置未处理异常的函数）（`wincrt0.obj`） |
| 6525F4 | `__xi_z` | `function*[1]` | 4 | C 运行库：C 初始化函数表的结尾 |
| 6525F8 | `__xp_a` | `function*[1]` | 4 | C 运行库：退出前函数表的开头 |
| 6525FC | `pterm` | `function*` | 4 | C 运行库：退出时调用的函数指针，指向 __termcon（关闭控制台句柄） |
| 652600 | `pterm` | `function*` | 4 | C 运行库：退出时调用的函数指针，指向 __endstdio（写出各文件流的缓冲并收尾） |
| 652604 | `__xp_z` | `function*[1]` | 4 | C 运行库：退出前函数表的结尾 |
| 652608 | `__xt_a` | `function*[1]` | 4 | C 运行库：退出函数表的开头 |
| 65260C | `__xt_z` | `function*[1]` | 4 | C 运行库：退出函数表的结尾 |
| 652698 | `valid` | `const int[15]` | 60 | C++ 标准库 _Fiopen：14 种合法的文件打开模式组合，末项 0 表示结束；`std::_Fiopen` 内的静态变量 |
| 65271C | `std::_BADOFF` | `const long` | 4 | C++ 标准库：表示无效的文件位置（-1） |
| 652E28 | `digits` | `const char[37]` | 37 | C++ 标准库 _Stoulx：数字字符表 0～9、a～z，字符的位置就是它的数值 |
| 652E50 | `ndigs` | `const char[37]` | 37 | C++ 标准库：各种进位制一次最多可以读的位数（`xstoul.obj`） |
| 652EA8 | `pows` | `const float[6]` | 24 | C++ 标准库：10 的幂的表（10 的 1、2、4、8…次方）（`xfdtento.obj`） |
| 652EC0 | `npows` | `const unsigned int` | 4 | C++ 标准库：pows 的项数减 1（`xfdtento.obj`） |
| 652ED0 | `pows` | `const double[9]` | 72 | C++ 标准库：10 的幂的表（10 的 1、2、4、8…次方）（`xdtento.obj`） |
| 652F18 | `npows` | `const unsigned int` | 4 | C++ 标准库：pows 的项数减 1（`xdtento.obj`） |
| 652F20 | `pows` | `const double[9]` | 72 | C++ 标准库：10 的幂的表（10 的 1、2、4、8…次方）（`xldtento.obj`） |
| 652F68 | `npows` | `const unsigned int` | 4 | C++ 标准库：pows 的项数减 1（`xldtento.obj`） |
| 653010 | `_One` | `unsigned __int64` | 8 | C 运行库：ceil 的 SSE2 版本用的常数或表（`ceil_pentium4.obj`） |
| 653020 | `_Bns` | `unsigned __int64` | 8 | C 运行库：ceil 的 SSE2 版本用的常数或表（`ceil_pentium4.obj`） |
| 653030 | `_Zero` | `unsigned __int64` | 8 | C 运行库：ceil 的 SSE2 版本用的常数或表（`ceil_pentium4.obj`） |
| 653040 | `_S` | `unsigned __int64` | 8 | C 运行库 ceil 的 SSE2 实现：把双精度数右移 52 位之后，用它（0x7FF）保留 11 位指数，去掉符号位；调试信息里符号的宽度是 8 字节，指令从这里一次读 16 字节 |
| 653050 | `_NegZero` | `unsigned __int64` | 8 | C 运行库：ceil 的 SSE2 版本用的常数或表（`ceil_pentium4.obj`） |
| 653058 | `ExceptionTemplate` | `EHExceptionRecord` | 32 | C 运行库：抛出 C++ 异常时填写的异常记录样板（`throw.obj`）；`_CxxThrowException` 内的静态变量 |
| 653078 | `_pDestructExceptionObject` | `function*` | 4 | C 运行库：释放异常对象的函数指针，指向 __DestructExceptionObject |
| 6530D8 | `__lc_category` | `const <unnamed-tag>[6]` | 72 | C 运行库：六种区域设置类别的名字和函数 |
| 653120 | `_first_127char` | `const char[127]` | 127 | C 运行库：字符 1～127 的列表，检查代码页是否和 ASCII 相同（`setlocal.obj`） |
| 6531B0 | `__newctype` | `const unsigned short[384]` | 768 | C 运行库：字符分类表 |
| 6534B0 | `_wctype` | `const unsigned short[258]` | 516 | C 运行库：宽字符分类表 |
| 6536B8 | `__newclmap` | `const unsigned char[384]` | 384 | C 运行库：转成小写的对照表 |
| 653838 | `__newcumap` | `const unsigned char[384]` | 384 | C 运行库：转成大写的对照表 |
| 6539B8 | `_FPinit` | `function*` | 4 | C 运行库：浮点支持的初始化函数指针 |
| 6539BC | `_FPmtinit` | `function*` | 4 | C 运行库：多线程浮点支持的初始化函数指针 |
| 6539C0 | `_FPmtterm` | `function*` | 4 | C 运行库：多线程浮点支持的结束函数指针 |
| 653B60 | `ccsField` | `const char[5]` | 5 | C 运行库：打开文件的模式字符串里「ccs」这一段（`_open.obj`）；`_openfile` 内的静态变量 |
| 653B68 | `utf8encoding` | `const char[6]` | 6 | C 运行库：打开文件的模式字符串里「UTF-8」这一段（`_open.obj`）；`_openfile` 内的静态变量 |
| 653B70 | `utf16encoding` | `const char[9]` | 9 | C 运行库：打开文件的模式字符串里「UTF-16LE」这一段（`_open.obj`）；`_openfile` 内的静态变量 |
| 653B7C | `unicodeencoding` | `const char[8]` | 8 | C 运行库：打开文件的模式字符串里「UNICODE」这一段（`_open.obj`）；`_openfile` 内的静态变量 |
| 653BA0 | `__lookuptable` | `const char[89]` | 89 | C 运行库：printf 系列格式字符串的状态表 |
| 6541F8 | `__dnames` | `const char[22]` | 22 | C 运行库：星期的英文缩写 |
| 654210 | `__mnames` | `const char[37]` | 37 | C 运行库：月份的英文缩写 |
| 654238 | `GS_ExceptionPointers` | `_EXCEPTION_POINTERS` | 8 | C 运行库：栈保护检查失败时交给系统的异常指针（`gs_report.obj`） |
| 654240 | `INF` | `const unsigned int[4]` | 16 | C 运行库数学错误处理（libm_error）用的常数：正无穷和负无穷，2 个 double；没有找到直接引用这个地址的指令 |
| 654250 | `BIG` | `const unsigned int[4]` | 16 | C 运行库：数学函数的出错处理用的常数或表（`libm_error.obj`） |
| 654260 | `ZERO` | `const unsigned int[4]` | 16 | C 运行库：数学函数的出错处理用的常数或表（`libm_error.obj`） |
| 654270 | `INF_32` | `const unsigned int[2]` | 8 | C 运行库：数学函数的出错处理用的常数或表（`libm_error.obj`） |
| 654278 | `NAN_32` | `const unsigned int[2]` | 8 | C 运行库：数学函数的出错处理用的常数或表（`libm_error.obj`） |
| 654280 | `ZERO_32` | `const unsigned int[2]` | 8 | C 运行库：数学函数的出错处理用的常数或表（`libm_error.obj`） |
| 654288 | `libm_largef` | `const float[2]` | 8 | C 运行库：数学函数的出错处理用的常数或表（`libm_error.obj`） |
| 654290 | `libm_smallf` | `const float[2]` | 8 | C 运行库：数学函数的出错处理用的常数或表（`libm_error.obj`） |
| 654298 | `libm_small` | `const double[2]` | 16 | C 运行库：数学函数的出错处理用的常数或表（`libm_error.obj`） |
| 654300 | `ccsField` | `const wchar_t[5]` | 10 | C 运行库：打开文件的模式字符串里「ccs」这一段（`_wopen.obj`）；`_wopenfile` 内的静态变量 |
| 65430C | `utf8encoding` | `const wchar_t[6]` | 12 | C 运行库：打开文件的模式字符串里「UTF-8」这一段（`_wopen.obj`）；`_wopenfile` 内的静态变量 |
| 654318 | `utf16encoding` | `const wchar_t[9]` | 18 | C 运行库：打开文件的模式字符串里「UTF-16LE」这一段（`_wopen.obj`）；`_wopenfile` 内的静态变量 |
| 65432C | `unicodeencoding` | `const wchar_t[8]` | 16 | C 运行库：打开文件的模式字符串里「UNICODE」这一段（`_wopen.obj`）；`_wopenfile` 内的静态变量 |
| 654848 | `__rg_language` | `const tagLOCALETAB[65]` | 520 | C 运行库：语言名和缩写的对照表 |
| 654A50 | `__rg_country` | `const tagLOCALETAB[23]` | 184 | C 运行库：国家名和缩写的对照表 |
| 654B08 | `__rglangidNotDefault` | `const unsigned short[10]` | 20 | C 运行库：不能当作该语言预设值的语言编号 |
| 6550F8 | `tokenTable` | `const char*[11]` | 44 | C 运行库：还原修饰名时用的关键字表（`undname.obj`） |
| 655124 | `rttiTable` | `const char*[5]` | 20 | C 运行库：还原修饰名时用的 RTTI 数据名称表（`undname.obj`） |
| 655138 | `nameTable` | `const char*[80]` | 320 | C 运行库：还原修饰名时用的运算符和特殊成员名称表（`undname.obj`） |
| 655278 | `__lookuptable_s` | `const unsigned char[89]` | 89 | C 运行库：安全版 printf 系列格式字符串的状态表 |
| 6553EC | `CLSID_InternetExplorer` | `_GUID` | 16 | 组件 Internet Explorer 的编号 |
| 6553FC | `IID_IWebBrowser2` | `_GUID` | 16 | 接口 IWebBrowser2 的编号 |
| 6713DC | `??_8?$basic_fstream@DU?$char_traits@D@std@@@std@@7B?$basic_istream@DU?$char_traits@D@std@@@1@@` | `vbtable` | 8 | 虚基类偏移表 |
| 6713E4 | `??_8?$basic_fstream@DU?$char_traits@D@std@@@std@@7B?$basic_ostream@DU?$char_traits@D@std@@@1@@` | `vbtable` | 8 | 虚基类偏移表 |
| 6715A4 | `_IID_IDirectDraw` | `IID` | 16 | 接口 IDirectDraw 的编号 |
| 6715B4 | `_IID_IDirectDraw7` | `IID` | 16 | 接口 IDirectDraw7 的编号 |
| 6715C4 | `_IID_IDirectDrawSurface` | `IID` | 16 | 接口 IDirectDrawSurface 的编号 |
| 6715D4 | `_IID_IDirectDrawSurface7` | `IID` | 16 | 接口 IDirectDrawSurface7 的编号 |
| 6715E4 | `_IID_IDirect3D7` | `IID` | 16 | 接口 IDirect3D7 的编号 |
| 6715F4 | `_IID_IDirect3DHALDevice` | `IID` | 16 | 接口 IDirect3DHALDevice 的编号 |
| 67A370 | `_One` | `unsigned __int64` | 8 | C 运行库：floor 的 SSE2 版本用的常数或表（`floor_pentium4.obj`） |
| 67A380 | `_Bns` | `unsigned __int64` | 8 | C 运行库：floor 的 SSE2 版本用的常数或表（`floor_pentium4.obj`） |
| 67A390 | `_NegOne` | `unsigned __int64` | 8 | C 运行库：floor 的 SSE2 版本用的常数或表（`floor_pentium4.obj`） |
| 67A3A0 | `_NegZero` | `unsigned __int64` | 8 | C 运行库：floor 的 SSE2 版本用的常数或表（`floor_pentium4.obj`） |
| 67A3B0 | `_S` | `unsigned __int64` | 8 | C 运行库 floor 的 SSE2 实现：把双精度数右移 52 位之后，用它（0x7FF）保留 11 位指数，去掉符号位；调试信息里符号的宽度是 8 字节，指令从这里一次读 16 字节 |
| 67A3C0 | `rcp_t1` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67A7D0 | `log2_t1` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67AFE0 | `rcp_t2` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67B3F0 | `log2_t2` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67BC00 | `rcp_t3` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67C410 | `log2_t3` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67D420 | `clv` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67D440 | `exp2_tbl` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DC40 | `Shifter` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DC50 | `SIGMASK` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DC60 | `ONEMASK` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DC70 | `ABSVALMASK` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DC80 | `cev` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCA8 | `HALFSIG` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCB0 | `LHN` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCB8 | `sNaN` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCC0 | `INF` | `unsigned __int64` | 8 | C 运行库 pow 的 SSE2 实现：正无穷大，指数为无穷大、结果发散时返回 |
| 67DCC8 | `NEG_INF` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCD0 | `NEG_ZERO` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCD8 | `NEG_BIG` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCE0 | `POS_BIG` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCE8 | `EMIN` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DCF0 | `QIND` | `unsigned __int64` | 8 | C 运行库：pow 的 SSE2 版本用的常数或表（`pow_pentium4.obj`） |
| 67DD00 | `One` | `unsigned __int64` | 8 | C 运行库 x87 数学函数公用：1.0，用加法把信号 NaN 变成静默 NaN |
| 67DD08 | `_DEFAULT_CW_in_mem` | `unsigned short` | 2 | C 运行库：x87 预设的控制字 |
| 67DD0A | `_pi_by_2_to_61` | `real80` | 10 | C 运行库：π 乘以 2 的 61 次方（参数化简用） |
| 67DD14 | `DblMax` | `unsigned __int64` | 8 | C 运行库：数学函数共用的部分用的常数或表（`common.obj`） |
| 67DD1C | `DblMin` | `unsigned __int64` | 8 | C 运行库：数学函数共用的部分用的常数或表（`common.obj`） |
| 67DD24 | `IeeeAdjO` | `unsigned __int64` | 8 | C 运行库：数学函数共用的部分用的常数或表（`common.obj`） |
| 67DD2C | `IeeeAdjU` | `unsigned __int64` | 8 | C 运行库：数学函数共用的部分用的常数或表（`common.obj`） |
| 67DD34 | `_infinity` | `unsigned __int64` | 8 | C 运行库：数学函数共用的部分用的常数或表（`common.obj`） |
| 67DD3C | `_zero` | `unsigned __int64` | 8 | C 运行库：数学函数共用的部分用的常数或表（`common.obj`） |
| 67DD50 | `emask` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67DD60 | `CC` | `unsigned __int64` | 8 | C 运行库 log10 的 SSE2 实现：尾数乘倒数表后减去的常数，两个 0.43359375；调试信息里符号的宽度是 8 字节，指令从这里一次读 16 字节 |
| 67DD70 | `Magic` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67DD80 | `hi_mask` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67DD90 | `LOG10_2` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67DDA0 | `place_L` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67DDC0 | `One` | `unsigned __int64` | 8 | C 运行库 log10 的 SSE2 实现：两个 1.0，用来把尾数变成 1～2 的数；调试信息里符号的宽度是 8 字节，指令从这里一次读 16 字节 |
| 67DDD0 | `Zero` | `unsigned __int64` | 8 | C 运行库 log10 的 SSE2 实现：两个 0.0，用来判断参数是否为 0；调试信息里符号的宽度是 8 字节，指令从这里一次读 16 字节 |
| 67DDE0 | `Two52` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67DDF0 | `Infs` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67DE00 | `NaN` | `unsigned __int64` | 8 | C 运行库 log10 的 SSE2 实现：NaN 常数；没有找到直接引用这个地址的指令 |
| 67DE10 | `coeff` | `unsigned __int64` | 8 | C 运行库 log10 的 SSE2 实现：多项式系数，8 个 double，指令分四次、每次读 16 字节；调试信息里符号的宽度是 8 字节 |
| 67DE50 | `T_Tbl` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67E260 | `CB_Tbl` | `unsigned __int64` | 8 | C 运行库：log10 的 SSE2 版本用的常数或表（`log10_pentium4.obj`） |
| 67E670 | `DblMax` | `unsigned __int64` | 8 | C 运行库：x87 数学函数的分派和出错处理用的常数或表（`87cdisp.obj`） |
| 67E678 | `DblMin` | `unsigned __int64` | 8 | C 运行库：x87 数学函数的分派和出错处理用的常数或表（`87cdisp.obj`） |
| 67E680 | `IeeeAdjO` | `unsigned __int64` | 8 | C 运行库：x87 数学函数的分派和出错处理用的常数或表（`87cdisp.obj`） |
| 67E688 | `IeeeAdjU` | `unsigned __int64` | 8 | C 运行库：x87 数学函数的分派和出错处理用的常数或表（`87cdisp.obj`） |
| 67E690 | `_infinity` | `unsigned __int64` | 8 | C 运行库：x87 数学函数的分派和出错处理用的常数或表（`87cdisp.obj`） |
| 67E698 | `_zero` | `unsigned __int64` | 8 | C 运行库：x87 数学函数的分派和出错处理用的常数或表（`87cdisp.obj`） |
| 67E6A0 | `Ctable` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EEA0 | `SC_1` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EEB0 | `SC_2` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EEC0 | `SC_3` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EED0 | `SC_4` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EEE0 | `PI32INV` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EEE8 | `SHIFTER` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EEF0 | `P_2` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EF00 | `P_1` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EF08 | `P_3` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EF10 | `TWO_POW_55` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EF18 | `TWO_POW_M55` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EF20 | `ALL_ONES` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EF28 | `NEG_ZERO` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EF30 | `ONE` | `unsigned __int64` | 8 | C 运行库 cos 的 SSE2 实现：1.0，参数极小时返回 1 减参数的绝对值 |
| 67EF40 | `SIGN_MASK` | `unsigned __int64` | 8 | C 运行库：cos 的 SSE2 版本用的常数或表（`cos_pentium4.obj`） |
| 67EF50 | `Ctable` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F750 | `SC_1` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F760 | `SC_2` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F770 | `SC_3` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F780 | `SC_4` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F790 | `PI32INV` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F798 | `SHIFTER` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F7A0 | `P_2` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F7B0 | `P_1` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F7B8 | `P_3` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F7C0 | `TWO_POW_55` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F7C8 | `TWO_POW_M55` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F7D0 | `ALL_ONES` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F7D8 | `NEG_ZERO` | `unsigned __int64` | 8 | C 运行库：sin 的 SSE2 版本用的常数或表（`sin_pentium4.obj`） |
| 67F7E0 | `ONE` | `unsigned __int64` | 8 | C 运行库 sin 的 SSE2 实现：1.0；没有找到直接引用这个地址的指令 |
| 67F7F0 | `_load_config_used` | `IMAGE_LOAD_CONFIG_DIRECTORY32_2` | 72 | C 运行库：映像的加载设置（指向栈保护随机数和异常处理函数表）。ML1 里内容不同：写着的函数表项数是 1,091，不是 1,095 |
| 682180 | `__safe_se_handler_table` | `RVA[1095]` | 4380 | C 运行库：合法的异常处理函数表（SafeSEH）。ML1 里内容不同：少 4 个函数，只有 1,091 项（4,364 字节） |
| 6832A0 | `__rtc_izz` | `function*[1]` | 4 | C 运行库：运行时检查初始化函数表的结尾 |
| 6832A8 | `__rtc_tzz` | `function*[1]` | 4 | C 运行库：运行时检查结束函数表的结尾 |
| 69747C | `__IMPORT_DESCRIPTOR_KERNEL32` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | KERNEL32.dll 的导入描述 |
| 697490 | `__IMPORT_DESCRIPTOR_USER32` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | USER32.dll 的导入描述 |
| 6974A4 | `__IMPORT_DESCRIPTOR_WININET` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | WININET.dll 的导入描述 |
| 6974B8 | `__IMPORT_DESCRIPTOR_WINMM` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | WINMM.dll 的导入描述 |
| 6974CC | `__IMPORT_DESCRIPTOR_WSOCK32` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | WSOCK32.dll 的导入描述 |
| 6974E0 | `__IMPORT_DESCRIPTOR_GDI32` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | GDI32.dll 的导入描述 |
| 6974F4 | `__IMPORT_DESCRIPTOR_ADVAPI32` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | ADVAPI32.dll 的导入描述 |
| 697508 | `__IMPORT_DESCRIPTOR_SHELL32` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | SHELL32.dll 的导入描述 |
| 69751C | `__IMPORT_DESCRIPTOR_ole32` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | ole32.dll 的导入描述 |
| 697530 | `__IMPORT_DESCRIPTOR_OLEAUT32` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | OLEAUT32.dll 的导入描述 |
| 697544 | `__NULL_IMPORT_DESCRIPTOR` | `IMAGE_IMPORT_DESCRIPTOR` | 20 | 导入描述表的结束项 |
| 699000 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699004 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699008 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份）。原版里有三份内容相同，这里只是按顺序写，不能确定它属于哪个目标文件 |
| 69900C | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份）。原版里有三份内容相同，这里只是按顺序写，不能确定它属于哪个目标文件 |
| 699010 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699014 | `mods` | `const wchar_t*[15]` | 60 | C++ 标准库：std::_Fiopen 用的打开模式字符串（宽字符），次序和 valid 相同（`fiopen.obj`）；`std::_Fiopen` 内的静态变量 |
| 699050 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699054 | `std::ios_base::_Sync` | `bool` | 1 | C++ 标准库：C++ 标准流是否和 C 的文件流同步 |
| 699058 | `init` | `long` | 4 | C++ 标准库的锁初始化计数，初值 -1；加到 0 时建立 4 个互斥量，减到负数时销毁 |
| 69905C | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 6990B8 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 6990BC | `atcount_cdecl` | `unsigned int` | 4 | C++ 标准库：atfuns_cdecl 剩余的空位数（`iosptrs.obj`） |
| 6990C0 | `_PJP_CPP_Copyright` | `char[91]` | 91 | C++ 标准库：C++ 标准库的版权文字 |
| 69911C | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 6997B4 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 6999BC | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 6999C0 | `_FDenorm` | `_Dconst` | 16 | C++ 标准库：float 的最小非规格化数（C++ 标准库内部用） |
| 6999D0 | `_FEps` | `_Dconst` | 16 | C++ 标准库：float 的最小相对误差（C++ 标准库内部用） |
| 6999E0 | `_FInf` | `_Dconst` | 16 | C++ 标准库：float 的正无穷大（C++ 标准库内部用） |
| 6999F0 | `_FNan` | `_Dconst` | 16 | C++ 标准库：float 的非数（C++ 标准库内部用） |
| 699A00 | `_FSnan` | `_Dconst` | 16 | C++ 标准库：float 的会触发异常的非数（C++ 标准库内部用） |
| 699A10 | `_FRteps` | `_Dconst` | 16 | C++ 标准库：float 的误差的平方根（C++ 标准库内部用） |
| 699A20 | `_FXbig` | `float` | 4 | C++ 标准库：float 的sinh、cosh 只算 exp(x) 的界限（C++ 标准库内部用） |
| 699A28 | `_Denorm` | `_Dconst` | 16 | C++ 标准库：double 的最小非规格化数（C++ 标准库内部用） |
| 699A38 | `_Eps` | `_Dconst` | 16 | C++ 标准库：double 的最小相对误差（C++ 标准库内部用） |
| 699A48 | `_Hugeval` | `_Dconst` | 16 | C++ 标准库：double 的 HUGE_VAL（C++ 标准库内部用） |
| 699A58 | `_Inf` | `_Dconst` | 16 | C++ 标准库：double 的正无穷大（C++ 标准库内部用） |
| 699A68 | `_Nan` | `_Dconst` | 16 | C++ 标准库：double 的非数（C++ 标准库内部用） |
| 699A78 | `_Snan` | `_Dconst` | 16 | C++ 标准库：double 的会触发异常的非数（C++ 标准库内部用） |
| 699A88 | `_Rteps` | `_Dconst` | 16 | C++ 标准库：double 的误差的平方根（C++ 标准库内部用） |
| 699A98 | `_Xbig` | `double` | 8 | C++ 标准库：double 的sinh、cosh 只算 exp(x) 的界限（C++ 标准库内部用） |
| 699AA0 | `_LDenorm` | `_Dconst` | 16 | C++ 标准库：long double 的最小非规格化数（C++ 标准库内部用） |
| 699AB0 | `_LEps` | `_Dconst` | 16 | C++ 标准库：long double 的最小相对误差（C++ 标准库内部用） |
| 699AC0 | `_LInf` | `_Dconst` | 16 | C++ 标准库：long double 的正无穷大（C++ 标准库内部用） |
| 699AD0 | `_LNan` | `_Dconst` | 16 | C++ 标准库：long double 的非数（C++ 标准库内部用） |
| 699AE0 | `_LSnan` | `_Dconst` | 16 | C++ 标准库：long double 的会触发异常的非数（C++ 标准库内部用） |
| 699AF0 | `_LRteps` | `_Dconst` | 16 | C++ 标准库：long double 的误差的平方根（C++ 标准库内部用） |
| 699B00 | `_LXbig` | `double` | 8 | C++ 标准库：long double 的sinh、cosh 只算 exp(x) 的界限（C++ 标准库内部用） |
| 699B08 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699B50 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699B6C | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699B70 | `_aexit_rtn` | `function*` | 4 | C 运行库：运行库出错时调用的退出函数，指向 _exit |
| 699B80 | `__app_type` | `int` | 4 | C 运行库：程序类型：0 未知，1 控制台，2 窗口程序 |
| 699B84 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699B90 | `__lconv_static_decimal` | `char[2]` | 2 | C 运行库：预设的小数点字符串 "." |
| 699B94 | `__lconv_c` | `lconv` | 48 | C 运行库：C 区域设置的数字和货币格式 |
| 699BC4 | `__lconv` | `lconv*` | 4 | C 运行库：目前使用的数字和货币格式 |
| 699BD0 | `errtable` | `errentry[45]` | 360 | C 运行库：系统错误码和 errno 的对照表（`dosmap.obj`） |
| 699D38 | `ErrnoNoMem` | `int` | 4 | C 运行库：取不到线程数据时代用的 errno（`dosmap.obj`） |
| 699D3C | `DoserrorNoMem` | `unsigned long` | 4 | C 运行库：取不到线程数据时代用的 _doserrno（`dosmap.obj`） |
| 699D40 | `_iob` | `_iobuf[20]` | 640 | C 运行库：预设的 20 个文件流 |
| 699FC0 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 699FE4 | `_ctype_loc_style` | `const short*` | 4 | C 运行库：C 区域设置的字符分类表指针（`setlocal.obj`） |
| 699FE8 | `__security_cookie` | `unsigned int` | 4 | C 运行库：栈保护用的随机数 |
| 699FEC | `__security_cookie_complement` | `unsigned int` | 4 | C 运行库：栈保护随机数的反码 |
| 699FF0 | `_pctype` | `const unsigned short*` | 4 | C 运行库：字符分类表的指针 |
| 699FF4 | `_pwctype` | `const unsigned short*` | 4 | C 运行库：宽字符分类表的指针 |
| 69A000 | `_fltused` | `int` | 4 | C 运行库：程序使用浮点数的标记 |
| 69A004 | `_ldused` | `int` | 4 | C 运行库：程序使用 long double 的标记 |
| 69A008 | `__abort_behavior` | `unsigned int` | 4 | C 运行库：abort 的行为标志 |
| 69A010 | `__lc_time_c` | `__lc_time_data` | 184 | C 运行库：C 区域设置的星期、月份名和时间格式 |
| 69A0C8 | `__lc_time_curr` | `__lc_time_data*` | 4 | C 运行库：目前使用的星期、月份名和时间格式 |
| 69A0CC | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 69A0D0 | `__flsindex` | `unsigned long` | 4 | C 运行库：每个线程的运行库资料使用的 FLS 编号 |
| 69A0D4 | `__getvalueindex` | `unsigned long` | 4 | C 运行库：保存 FlsGetValue 地址的 TLS 编号 |
| 69A0E0 | `__initialmbcinfo` | `threadmbcinfostruct` | 544 | C 运行库：预设的多字节字符资料 |
| 69A300 | `_mbctype` | `unsigned char[257]` | 257 | C 运行库：多字节字符分类表 |
| 69A408 | `_mbcasemap` | `unsigned char[256]` | 256 | C 运行库：多字节字符大小写对照表 |
| 69A508 | `__ptmbcinfo` | `threadmbcinfostruct*` | 4 | C 运行库：目前的多字节字符资料 |
| 69A50C | `__rgctypeflag` | `char[4]` | 4 | C 运行库：多字节字符分类的标志位（`mbctype.obj`） |
| 69A510 | `__rgcode_page_info` | `code_page_info[5]` | 240 | C 运行库：五个东亚代码页（932、936、949、950、1361）的前导字节和尾随字节范围（`mbctype.obj`） |
| 69A600 | `__globallocalestatus` | `int` | 4 | C 运行库：各线程是否共用区域设置的标志 |
| 69A608 | `__clocalestr` | `char[2]` | 2 | C 运行库：C 区域设置的名字 "C" |
| 69A610 | `__initiallocinfo` | `threadlocaleinfostruct` | 216 | C 运行库：预设的区域设置资料 |
| 69A6E8 | `__ptlocinfo` | `threadlocaleinfostruct*` | 4 | C 运行库：目前的区域设置资料 |
| 69A6EC | `__lc_clike` | `int` | 4 | C 运行库：字符分类是否和 C 区域设置相同 |
| 69A6F0 | `__initiallocalestructinfo` | `localeinfo_struct` | 8 | C 运行库：预设的区域设置和多字节设置 |
| 69A6F8 | `_lookuptrailbytes` | `char[256]` | 256 | C 运行库：UTF-8 前导字节后面还有几个字节 |
| 69A7F8 | `__nullstring` | `char*` | 4 | C 运行库：printf 遇到空指针时输出的文字 "(null)" |
| 69A7FC | `__wnullstring` | `wchar_t*` | 4 | C 运行库：printf 遇到空指针时输出的文字 "(null)"（宽字符） |
| 69A800 | `__badioinfo` | `ioinfo` | 56 | C 运行库：无效句柄使用的占位资料 |
| 69A840 | `rterrs` | `rterrmsgs[23]` | 184 | C 运行库：运行库错误编号和文字的对照表（`crt0msg.obj`） |
| 69A8F8 | `_locktable` | `<unnamed-tag>[36]` | 288 | C 运行库：运行库的锁表，36 项（`mlock.obj`） |
| 69AA18 | `_cfltcvt_tab` | `function*[10]` | 40 | C 运行库：浮点数转文字的函数表 |
| 69AA40 | `_XcptActTab` | `_XCPT_ACTION[10]` | 120 | C 运行库：系统异常和 C 信号的对照表 |
| 69AAB8 | `_First_FPE_Indx` | `int` | 4 | C 运行库：对照表里第一个浮点异常的位置 |
| 69AABC | `_Num_FPE` | `int` | 4 | C 运行库：对照表里浮点异常的个数 |
| 69AAC0 | `_XcptActTabSize` | `int` | 4 | C 运行库：对照表的字节数 |
| 69AAC4 | `_XcptActTabCount` | `int` | 4 | C 运行库：对照表的项数 |
| 69AAC8 | `dststart` | `transitiondate` | 12 | C 运行库：夏令时间开始的时刻（`tzset.obj`） |
| 69AAD4 | `dstend` | `transitiondate` | 12 | C 运行库：夏令时间结束的时刻（`tzset.obj`） |
| 69AAE0 | `_timezone` | `long` | 4 | C 运行库：和 UTC 相差的秒数，初值是美国太平洋时间 |
| 69AAE4 | `_daylight` | `int` | 4 | C 运行库：是否有夏令时间 |
| 69AAE8 | `_dstbias` | `long` | 4 | C 运行库：夏令时间的偏移秒数 |
| 69AAF0 | `tzstd` | `char[64]` | 64 | C 运行库：标准时间的时区名缓冲，初值 PST（`timeset.obj`） |
| 69AB30 | `tzdst` | `char[64]` | 64 | C 运行库：夏令时间的时区名缓冲，初值 PDT（`timeset.obj`） |
| 69AB70 | `_tzname` | `char*[2]` | 8 | C 运行库：时区名：标准时间、夏令时间 |
| 69AB80 | `_amblksiz` | `unsigned int` | 4 | C 运行库：向系统要内存的单位 |
| 69AB84 | `newcw` | `unsigned int` | 4 | C 运行库：ceil 的 x87 版本用的常数或表（`ceil.obj`） |
| 69AB88 | `_lpdays` | `int[13]` | 52 | C 运行库：闰年每月之前的天数 |
| 69ABBC | `_days` | `int[13]` | 52 | C 运行库：平年每月之前的天数 |
| 69ABF0 | `__NLG_Destination` | `_NLG_INFO` | 16 | C 运行库：非局部跳转时给调试器的资料 |
| 69AC00 | `__mb_cur_max` | `int` | 4 | C 运行库：目前区域设置一个多字节字符的最大字节数 |
| 69AC04 | `__decimal_point` | `char[2]` | 2 | C 运行库：小数点字符串 |
| 69AC08 | `__decimal_point_length` | `unsigned int` | 4 | C 运行库：小数点字符串的长度 |
| 69AC10 | `_HUGE` | `double` | 8 | C 运行库：正无穷大（HUGE_VAL） |
| 69AC18 | `use_w` | `int` | 4 | C 运行库：控制台是否支持宽字符输出：2 未知，0 不支持（`putwch.obj`）；`_putwch_nolock` 内的静态变量 |
| 69AC1C | `_matherr_flag` | `int` | 4 | C 运行库：是否有自定义的数学出错处理函数 |
| 69AD08 | `_d_inf` | `_dbl` | 8 | C 运行库：double 的正无穷大 |
| 69AD10 | `_d_ind` | `_dbl` | 8 | C 运行库：double 的不确定值 |
| 69AD18 | `_d_max` | `_dbl` | 8 | C 运行库：double 的最大值 |
| 69AD20 | `_d_min` | `_dbl` | 8 | C 运行库：double 的最小值 |
| 69AD28 | `_d_mzero` | `_dbl` | 8 | C 运行库：double 的负零 |
| 69AD30 | `over` | `unsigned long[3]` | 12 | C 运行库：超出 double 范围的 80 位浮点数，用来故意引发无效和上溢异常 |
| 69AD3C | `under` | `unsigned long[3]` | 12 | C 运行库：小于 double 最小值的 80 位浮点数，用来故意引发下溢异常 |
| 69AD48 | `__DAZ_ENABLED` | `int` | 4 | C 运行库：处理器是否支持把非规格化数当作 0（`fpctrl.obj`）；`__set_fpsr_sse2` 内的静态变量 |
| 69AD50 | `DoubleFormat` | `FpFormatDescriptor` | 24 | C 运行库：double 的格式参数（文字转浮点数时用）（`intrncvt.obj`） |
| 69AD68 | `FloatFormat` | `FpFormatDescriptor` | 24 | C 运行库：float 的格式参数（文字转浮点数时用）（`intrncvt.obj`） |
| 69AD80 | `_coninpfh` | `int` | 4 | C 运行库：控制台输入的句柄 |
| 69AD84 | `_confh` | `int` | 4 | C 运行库：控制台输出的句柄 |
| 69AD88 | `_pow10pos` | `_LDBL12[29]` | 348 | C 运行库：10 的正次方表（文字转浮点数用） |
| 69AEE8 | `_pow10neg` | `_LDBL12[29]` | 348 | C 运行库：10 的负次方表（文字转浮点数用） |
| 69B048 | `vtMissing` | `_variant_t` | 16 | COM 调用时表示省略参数的值 |
| 69B058 | `__errorPfn` | `function*` | 4 | COM 调用失败时执行的函数，指向 _com_raise_error |
| 69D030 | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份）。原版里有三份内容相同，这里只是按顺序写，不能确定它属于哪个目标文件 |
| 69E6AC | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 69F26C | `_bad_alloc_Message` | `const char*` | 4 | 异常 `bad_alloc` 的文字指针（`<new>` 头文件里的静态变量，每个目标文件一份） |
| 6A6020 | `_half` | `unsigned __int64` | 8 | C 运行库：0.5 |
| 6A6028 | `POW_name` | `unsigned char` | 1 | C 运行库：pow 的 x87 版本用的常数或表（`pow.obj`） |
| 6A6030 | `LOG_name` | `unsigned char` | 1 | C 运行库：log10 的 x87 版本用的常数或表（`log10.obj`） |
| 6A6040 | `_OP_FMODjmptab` | `unsigned short` | 2 | C 运行库：fmod 依参数种类分派的表 |
| 6A6090 | `_NAME_` | `unsigned char` | 1 | C 运行库：cos 的 x87 版本用的常数或表（`cos.obj`） |
| 6A60A0 | `_NAME_` | `unsigned char` | 1 | C 运行库：sqrt用的常数或表（`sqrt.obj`） |
| 6A60B0 | `_NAME_` | `unsigned char` | 1 | C 运行库：sin 的 x87 版本用的常数或表（`sin.obj`） |
| 6A60C0 | `_infinity` | `real80` | 10 | C 运行库：正无穷大 |
| 6A60CA | `_minfinity` | `real80` | 10 | C 运行库：负无穷大 |
| 6A60D4 | `_logemax` | `real80` | 10 | C 运行库：自然指数不溢出的上限 |
| 6A60DE | `_log2max` | `real80` | 10 | C 运行库：x87 指数和对数用的常数或表（`87tran.obj`） |
| 6A60E8 | `_smallarg` | `real80` | 10 | C 运行库：x87 指数和对数用的常数或表（`87tran.obj`） |
| 6A60F2 | `_half` | `unsigned __int64` | 8 | C 运行库：x87 指数和对数用的常数或表（`87tran.obj`） |
| 6A60FA | `_OP_EXPjmptab` | `unsigned short` | 2 | C 运行库：exp、pow 依参数种类分派的表 |
| 6A6120 | `_indefinite` | `real80` | 10 | C 运行库：不确定值 |
| 6A612A | `_piby2` | `real80` | 10 | C 运行库：π/2 |
| 6A6134 | `One` | `unsigned __int64` | 8 | C 运行库处理浮点函数特殊参数的代码（87disp）用的常数 1（双精度） |
| 6A613C | `XAMtoTagTab` | `unsigned char` | 1 | C 运行库：x87 数学函数的分派用的常数或表（`87disp.obj`） |
| 6A6150 | `newcw` | `unsigned int` | 4 | C 运行库：floor 的 x87 版本用的常数或表（`floor.obj`） |
| 6A6160 | `_OP_ATAN2jmptab` | `unsigned short` | 2 | C 运行库：atan2 依参数种类分派的表 |
| 6A61B0 | `fdiv_risc_table` | `unsigned char` | 1 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A61C0 | `fdiv_scale_1` | `unsigned long` | 4 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A61C4 | `fdiv_scale_2` | `unsigned long` | 4 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A61C8 | `one_shl_63` | `unsigned long` | 4 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A61CC | `fprem_risc_table` | `unsigned char` | 1 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A61DC | `fprem_scale` | `unsigned char` | 1 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A61E4 | `one_shl_64` | `unsigned char` | 1 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A61EC | `one_shr_64` | `unsigned char` | 1 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A61F4 | `one` | `unsigned char` | 1 | C 运行库修正奔腾处理器除法错误的代码（adj_fdiv）用的常数 1.0，8 字节的 double；调试信息里符号的宽度是 1 字节；没有找到直接引用这个地址的指令 |
| 6A61FC | `half` | `unsigned char` | 1 | C 运行库修正奔腾处理器除法错误的代码（adj_fdiv）用的常数 0.5，8 字节的 double；调试信息里符号的宽度是 1 字节 |
| 6A6204 | `big_number` | `unsigned char` | 1 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A620E | `dispatch_table` | `unsigned long` | 4 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A630E | `fpcw` | `unsigned short` | 2 | C 运行库：早期 Pentium 除法错误的修正用的常数或表（`adj_fdiv.obj`） |
| 6A6320 | `_Fac_head` | `std::_Fac_node*` | 4 | C++ 标准库：已建立的 locale facet 的链表头（`locale0.obj`） |
| 6A6324 | `global_locale` | `std::locale::_Locimp*` | 4 | C++ 标准库：目前的全局 locale（`locale0.obj`） |
| 6A6328 | `std::locale::_Locimp::_Clocptr` | `std::locale::_Locimp*` | 4 | C++ 标准库：C locale 的内部指针 |
| 6A632C | `std::locale::id::_Id_cnt` | `int` | 4 | C++ 标准库：已分配的 facet 编号个数 |
| 6A6330 | `std::ctype<char>::id` | `std::locale::id` | 4 | C++ 标准库：字符分类的 facet ctype\<char> 在 locale 里的编号 |
| 6A6334 | `std::codecvt<unsigned short,char,int>::id` | `std::locale::id` | 4 | C++ 标准库：编码转换的 facet codecvt\<unsigned short> 在 locale 里的编号 |
| 6A6338 | `std::ctype<wchar_t>::id` | `std::locale::id` | 4 | C++ 标准库：字符分类的 facet ctype\<wchar_t> 在 locale 里的编号 |
| 6A633C | `std::codecvt<wchar_t,char,int>::id` | `std::locale::id` | 4 | C++ 标准库：编码转换的 facet codecvt\<wchar_t> 在 locale 里的编号 |
| 6A6340 | `classic_locale` | `std::locale` | 4 | C++ 标准库：C locale（`locale0.obj`） |
| 6A6344 | `std::ctype<unsigned short>::id` | `std::locale::id` | 4 | C++ 标准库：字符分类的 facet ctype\<unsigned short> 在 locale 里的编号 |
| 6A6384 | `stdopens` | `char[10]` | 10 | C++ 标准库：各标准流对象被初始化的次数（`ios.obj`） |
| 6A6390 | `mtx` | `_RTL_CRITICAL_SECTION[4]` | 96 | C++ 标准库：C++ 标准库的四个临界区（`xlock.obj`） |
| 6A63F0 | `initlocks` | `std::_Init_locks` | 1 | C++ 标准库：建立 C++ 标准库的锁的静态对象（`xlock.obj`） |
| 6A63F4 | `nomem` | `std::bad_alloc` | 12 | C++ 标准库：内存不足时抛出的 bad_alloc 对象（`locale.obj`）；`std::locale::_Locimp::_Locimp_Addfac` 内的静态变量 |
| 6A6400 | `$S2` | `unsigned int` | 4 | C++ 标准库：nomem 的「已初始化」标志（`locale.obj`） |
| 6A6404 | `std::_Facetptr<std::num_get<char,std::istreambuf_iterator<char,std::char_traits<char> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读数字的 facet num_get\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6408 | `std::num_get<char,std::istreambuf_iterator<char,std::char_traits<char> > >::id` | `std::locale::id` | 4 | C++ 标准库：读数字的 facet num_get\<char> 在 locale 里的编号 |
| 6A6428 | `std::_Ptr_wclog` | `std::basic_ostream<wchar_t>*` | 4 | C++ 标准库：标准流 wclog 的指针 |
| 6A642C | `atfuns_cdecl` | `function*[10]` | 40 | C++ 标准库：标准流结束时要调用的函数，10 个空位（`iosptrs.obj`） |
| 6A6454 | `initlocks` | `std::_Init_locks` | 1 | C++ 标准库：建立 C++ 标准库的锁的静态对象（`iosptrs.obj`） |
| 6A6455 | `init_atexit` | `_Init_atexit` | 1 | C++ 标准库：退出时调用 atfuns_cdecl 的静态对象（`iosptrs.obj`） |
| 6A6458 | `_CPLocHash` | `_CPLocEntry*[62]` | 248 | C++ 标准库：代码页和对应区域设置的散列表（`xmbtowc.obj`） |
| 6A6550 | `std::_Facetptr<std::ctype<wchar_t> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：字符分类的 facet ctype\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6554 | `std::_Facetptr<std::ctype<unsigned short> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：字符分类的 facet ctype\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6558 | `std::_Facetptr<std::codecvt<wchar_t,char,int> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：编码转换的 facet codecvt\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A655C | `std::_Facetptr<std::codecvt<unsigned short,char,int> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：编码转换的 facet codecvt\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6560 | `std::_Facetptr<std::num_get<wchar_t,std::istreambuf_iterator<wchar_t,std::char_traits<wchar_t> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读数字的 facet num_get\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6564 | `std::_Facetptr<std::num_put<wchar_t,std::ostreambuf_iterator<wchar_t,std::char_traits<wchar_t> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：写数字的 facet num_put\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6568 | `std::_Facetptr<std::numpunct<wchar_t> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：数字标点的 facet numpunct\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A656C | `std::_Facetptr<std::collate<wchar_t> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：字符串比较的 facet collate\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6570 | `std::_Facetptr<std::messages<wchar_t> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：信息目录的 facet messages\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6574 | `std::_Facetptr<std::money_get<wchar_t,std::istreambuf_iterator<wchar_t,std::char_traits<wchar_t> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读金额的 facet money_get\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6578 | `std::_Facetptr<std::money_put<wchar_t,std::ostreambuf_iterator<wchar_t,std::char_traits<wchar_t> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：写金额的 facet money_put\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A657C | `std::_Facetptr<std::time_put<wchar_t,std::ostreambuf_iterator<wchar_t,std::char_traits<wchar_t> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：写时间的 facet time_put\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6580 | `std::_Facetptr<std::num_get<unsigned short,std::istreambuf_iterator<unsigned short,std::char_traits<unsigned short> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读数字的 facet num_get\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6584 | `std::_Facetptr<std::num_put<unsigned short,std::ostreambuf_iterator<unsigned short,std::char_traits<unsigned short> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：写数字的 facet num_put\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6588 | `std::_Facetptr<std::numpunct<unsigned short> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：数字标点的 facet numpunct\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A658C | `std::_Facetptr<std::collate<unsigned short> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：字符串比较的 facet collate\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6590 | `std::_Facetptr<std::messages<unsigned short> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：信息目录的 facet messages\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6594 | `std::_Facetptr<std::money_get<unsigned short,std::istreambuf_iterator<unsigned short,std::char_traits<unsigned short> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读金额的 facet money_get\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6598 | `std::_Facetptr<std::money_put<unsigned short,std::ostreambuf_iterator<unsigned short,std::char_traits<unsigned short> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：写金额的 facet money_put\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A659C | `std::_Facetptr<std::time_put<unsigned short,std::ostreambuf_iterator<unsigned short,std::char_traits<unsigned short> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：写时间的 facet time_put\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A65A0 | `std::_Facetptr<std::moneypunct<wchar_t,0> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：金额标点的 facet moneypunct\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A65A4 | `std::_Facetptr<std::moneypunct<wchar_t,1> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：金额标点的 facet moneypunct\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A65A8 | `std::_Facetptr<std::time_get<wchar_t,std::istreambuf_iterator<wchar_t,std::char_traits<wchar_t> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读时间的 facet time_get\<wchar_t> 的缓存指针，use_facet 第一次取得时填写 |
| 6A65AC | `std::_Facetptr<std::moneypunct<unsigned short,0> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：金额标点的 facet moneypunct\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A65B0 | `std::_Facetptr<std::moneypunct<unsigned short,1> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：金额标点的 facet moneypunct\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A65B4 | `std::_Facetptr<std::time_get<unsigned short,std::istreambuf_iterator<unsigned short,std::char_traits<unsigned short> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读时间的 facet time_get\<unsigned short> 的缓存指针，use_facet 第一次取得时填写 |
| 6A65B8 | `std::money_get<unsigned short,std::istreambuf_iterator<unsigned short,std::char_traits<unsigned short> > >::id` | `std::locale::id` | 4 | C++ 标准库：读金额的 facet money_get\<unsigned short> 在 locale 里的编号 |
| 6A65BC | `std::time_get<unsigned short,std::istreambuf_iterator<unsigned short,std::char_traits<unsigned short> > >::id` | `std::locale::id` | 4 | C++ 标准库：读时间的 facet time_get\<unsigned short> 在 locale 里的编号 |
| 6A65C0 | `std::moneypunct<wchar_t,1>::id` | `std::locale::id` | 4 | C++ 标准库：金额标点的 facet moneypunct\<wchar_t> 在 locale 里的编号 |
| 6A65C4 | `std::time_get<wchar_t,std::istreambuf_iterator<wchar_t,std::char_traits<wchar_t> > >::id` | `std::locale::id` | 4 | C++ 标准库：读时间的 facet time_get\<wchar_t> 在 locale 里的编号 |
| 6A65C8 | `std::time_put<unsigned short,std::ostreambuf_iterator<unsigned short,std::char_traits<unsigned short> > >::id` | `std::locale::id` | 4 | C++ 标准库：写时间的 facet time_put\<unsigned short> 在 locale 里的编号 |
| 6A65CC | `std::collate<unsigned short>::id` | `std::locale::id` | 4 | C++ 标准库：字符串比较的 facet collate\<unsigned short> 在 locale 里的编号 |
| 6A65D0 | `std::messages<unsigned short>::id` | `std::locale::id` | 4 | C++ 标准库：信息目录的 facet messages\<unsigned short> 在 locale 里的编号 |
| 6A65D4 | `std::messages<wchar_t>::id` | `std::locale::id` | 4 | C++ 标准库：信息目录的 facet messages\<wchar_t> 在 locale 里的编号 |
| 6A65D8 | `std::num_get<wchar_t,std::istreambuf_iterator<wchar_t,std::char_traits<wchar_t> > >::id` | `std::locale::id` | 4 | C++ 标准库：读数字的 facet num_get\<wchar_t> 在 locale 里的编号 |
| 6A65DC | `std::moneypunct<wchar_t,0>::id` | `std::locale::id` | 4 | C++ 标准库：金额标点的 facet moneypunct\<wchar_t> 在 locale 里的编号 |
| 6A65E0 | `std::numpunct<unsigned short>::id` | `std::locale::id` | 4 | C++ 标准库：数字标点的 facet numpunct\<unsigned short> 在 locale 里的编号 |
| 6A65E4 | `std::time_put<wchar_t,std::ostreambuf_iterator<wchar_t,std::char_traits<wchar_t> > >::id` | `std::locale::id` | 4 | C++ 标准库：写时间的 facet time_put\<wchar_t> 在 locale 里的编号 |
| 6A65E8 | `std::collate<wchar_t>::id` | `std::locale::id` | 4 | C++ 标准库：字符串比较的 facet collate\<wchar_t> 在 locale 里的编号 |
| 6A65EC | `std::numpunct<wchar_t>::id` | `std::locale::id` | 4 | C++ 标准库：数字标点的 facet numpunct\<wchar_t> 在 locale 里的编号 |
| 6A65F0 | `std::num_put<unsigned short,std::ostreambuf_iterator<unsigned short,std::char_traits<unsigned short> > >::id` | `std::locale::id` | 4 | C++ 标准库：写数字的 facet num_put\<unsigned short> 在 locale 里的编号 |
| 6A65F4 | `std::moneypunct<unsigned short,0>::id` | `std::locale::id` | 4 | C++ 标准库：金额标点的 facet moneypunct\<unsigned short> 在 locale 里的编号 |
| 6A65F8 | `std::num_get<unsigned short,std::istreambuf_iterator<unsigned short,std::char_traits<unsigned short> > >::id` | `std::locale::id` | 4 | C++ 标准库：读数字的 facet num_get\<unsigned short> 在 locale 里的编号 |
| 6A65FC | `std::money_get<wchar_t,std::istreambuf_iterator<wchar_t,std::char_traits<wchar_t> > >::id` | `std::locale::id` | 4 | C++ 标准库：读金额的 facet money_get\<wchar_t> 在 locale 里的编号 |
| 6A6600 | `std::money_put<wchar_t,std::ostreambuf_iterator<wchar_t,std::char_traits<wchar_t> > >::id` | `std::locale::id` | 4 | C++ 标准库：写金额的 facet money_put\<wchar_t> 在 locale 里的编号 |
| 6A6604 | `std::money_put<unsigned short,std::ostreambuf_iterator<unsigned short,std::char_traits<unsigned short> > >::id` | `std::locale::id` | 4 | C++ 标准库：写金额的 facet money_put\<unsigned short> 在 locale 里的编号 |
| 6A6608 | `std::num_put<wchar_t,std::ostreambuf_iterator<wchar_t,std::char_traits<wchar_t> > >::id` | `std::locale::id` | 4 | C++ 标准库：写数字的 facet num_put\<wchar_t> 在 locale 里的编号 |
| 6A660C | `std::moneypunct<unsigned short,1>::id` | `std::locale::id` | 4 | C++ 标准库：金额标点的 facet moneypunct\<unsigned short> 在 locale 里的编号 |
| 6A6610 | `std::_Facetptr<std::collate<char> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：字符串比较的 facet collate\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6614 | `std::_Facetptr<std::messages<char> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：信息目录的 facet messages\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6618 | `std::_Facetptr<std::money_get<char,std::istreambuf_iterator<char,std::char_traits<char> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读金额的 facet money_get\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A661C | `std::_Facetptr<std::money_put<char,std::ostreambuf_iterator<char,std::char_traits<char> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：写金额的 facet money_put\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6620 | `std::_Facetptr<std::time_put<char,std::ostreambuf_iterator<char,std::char_traits<char> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：写时间的 facet time_put\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6624 | `std::_Facetptr<std::moneypunct<char,0> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：金额标点的 facet moneypunct\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6628 | `std::_Facetptr<std::moneypunct<char,1> >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：金额标点的 facet moneypunct\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A662C | `std::_Facetptr<std::time_get<char,std::istreambuf_iterator<char,std::char_traits<char> > > >::_Psave` | `const std::locale::facet*` | 4 | C++ 标准库：读时间的 facet time_get\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 6A6630 | `std::time_get<char,std::istreambuf_iterator<char,std::char_traits<char> > >::id` | `std::locale::id` | 4 | C++ 标准库：读时间的 facet time_get\<char> 在 locale 里的编号 |
| 6A6634 | `std::collate<char>::id` | `std::locale::id` | 4 | C++ 标准库：字符串比较的 facet collate\<char> 在 locale 里的编号 |
| 6A6638 | `std::money_put<char,std::ostreambuf_iterator<char,std::char_traits<char> > >::id` | `std::locale::id` | 4 | C++ 标准库：写金额的 facet money_put\<char> 在 locale 里的编号 |
| 6A663C | `std::money_get<char,std::istreambuf_iterator<char,std::char_traits<char> > >::id` | `std::locale::id` | 4 | C++ 标准库：读金额的 facet money_get\<char> 在 locale 里的编号 |
| 6A6640 | `std::time_put<char,std::ostreambuf_iterator<char,std::char_traits<char> > >::id` | `std::locale::id` | 4 | C++ 标准库：写时间的 facet time_put\<char> 在 locale 里的编号 |
| 6A6644 | `std::moneypunct<char,1>::id` | `std::locale::id` | 4 | C++ 标准库：金额标点的 facet moneypunct\<char> 在 locale 里的编号 |
| 6A6648 | `std::moneypunct<char,0>::id` | `std::locale::id` | 4 | C++ 标准库：金额标点的 facet moneypunct\<char> 在 locale 里的编号 |
| 6A664C | `std::messages<char>::id` | `std::locale::id` | 4 | C++ 标准库：信息目录的 facet messages\<char> 在 locale 里的编号 |
| 6A6668 | `nomem` | `std::bad_alloc` | 12 | C 运行库：operator new 失败时抛出的 bad_alloc 对象（`new.obj`）；`operator new` 内的静态变量 |
| 6A6674 | `$S1` | `unsigned int` | 4 | C 运行库：nomem 的「已初始化」标志（`new.obj`） |
| 6A6678 | `__pInvalidArgHandler` | `function*` | 4 | C 运行库：参数无效时的处理函数（编码后保存） |
| 6A667C | `_umaskval` | `int` | 4 | C 运行库：新文件的权限屏蔽 |
| 6A6680 | `_osplatform` | `unsigned int` | 4 | C 运行库：系统平台编号 |
| 6A6684 | `_osver` | `unsigned int` | 4 | C 运行库：系统构建编号 |
| 6A6688 | `_winver` | `unsigned int` | 4 | C 运行库：系统版本号 |
| 6A668C | `_winmajor` | `unsigned int` | 4 | C 运行库：系统主版本号 |
| 6A6690 | `_winminor` | `unsigned int` | 4 | C 运行库：系统次版本号 |
| 6A6694 | `__argc` | `int` | 4 | C 运行库：命令行参数个数 |
| 6A6698 | `__argv` | `char**` | 4 | C 运行库：命令行参数 |
| 6A66A0 | `_environ` | `char**` | 4 | C 运行库：环境变量表 |
| 6A66A4 | `__initenv` | `char**` | 4 | C 运行库：启动时的环境变量表 |
| 6A66A8 | `_wenviron` | `unsigned short**` | 4 | C 运行库：环境变量表（宽字符） |
| 6A66B0 | `_pgmptr` | `char*` | 4 | C 运行库：程序文件的路径 |
| 6A66B8 | `_exitflag` | `char` | 1 | C 运行库：0 表示结束程序，非 0 表示执行完结束处理后返回（_cexit、_c_exit） |
| 6A66BC | `_C_Termination_Done` | `int` | 4 | C 运行库：是否已执行过结束处理 |
| 6A66C0 | `_C_Exit_Done` | `int` | 4 | C 运行库：是否已执行过退出处理 |
| 6A66C4 | `_aenvptr` | `char*` | 4 | C 运行库：系统给的环境变量块 |
| 6A66CC | `__error_mode` | `int` | 4 | C 运行库：运行库错误信息的显示方式 |
| 6A66D0 | `__lconv_static_null` | `char[1]` | 1 | C 运行库：预设的空字符串 |
| 6A66D4 | `buf` | `char[26]` | 26 | C 运行库 asctime 的备用缓冲区（26 字节），取不到线程自己的缓冲区时才用 |
| 6A66F0 | `_cflush` | `int` | 4 | C 运行库：退出时是否需要写出文件缓冲 |
| 6A66F4 | `__locale_changed` | `int` | 4 | C 运行库：是否改过区域设置 |
| 6A66F8 | `f_use` | `int` | 4 | C 运行库：LCMapStringA 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`a_map.obj`）；`__crtLCMapStringA_stat` 内的静态变量 |
| 6A66FC | `_maxwait` | `unsigned long` | 4 | C 运行库：内存不足时等待重试的最长时间 |
| 6A6700 | `__fastflag` | `int` | 4 | C 运行库：是否关闭数学函数的精确异常 |
| 6A6704 | `_adjust_fdiv` | `int` | 4 | C 运行库：处理器是否有早期 Pentium 的除法错误 |
| 6A6708 | `f_use` | `int` | 4 | C 运行库：CompareStringA 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`a_cmp.obj`）；`__crtCompareStringA_stat` 内的静态变量 |
| 6A670C | `f_use` | `int` | 4 | C 运行库：GetStringTypeW 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`w_str.obj`）；`__crtGetStringTypeW_stat` 内的静态变量 |
| 6A6710 | `f_use` | `int` | 4 | C 运行库：LCMapStringW 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`w_map.obj`）；`__crtLCMapStringW_stat` 内的静态变量 |
| 6A6714 | `f_use` | `int` | 4 | C 运行库：CompareStringW 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`w_cmp.obj`）；`__crtCompareStringW_stat` 内的静态变量 |
| 6A6718 | `__type_info_root_node` | `__type_info_node` | 8 | C 运行库：type_info::name 分配的名字的链表头（`typname.obj`） |
| 6A6720 | `_pnhHeap` | `function*` | 4 | C 运行库：内存不足时的处理函数（编码后保存） |
| 6A6724 | `gpFlsAlloc` | `function*` | 4 | C 运行库：系统函数 FlsAlloc 的地址（编码后保存） |
| 6A6728 | `gpFlsGetValue` | `function*` | 4 | C 运行库：系统函数 FlsGetValue 的地址（编码后保存） |
| 6A672C | `gpFlsSetValue` | `function*` | 4 | C 运行库：系统函数 FlsSetValue 的地址（编码后保存） |
| 6A6730 | `gpFlsFree` | `function*` | 4 | C 运行库：系统函数 FlsFree 的地址（编码后保存） |
| 6A6734 | `fSystemSet` | `int` | 4 | C 运行库：是否使用系统的代码页（`mbctype.obj`） |
| 6A6738 | `__mbulinfo` | `unsigned short[6]` | 12 | C 运行库：多字节字符大小写转换的参数 |
| 6A6744 | `__mbcodepage` | `int` | 4 | C 运行库：目前的多字节代码页 |
| 6A6748 | `__ismbcodepage` | `int` | 4 | C 运行库：目前的代码页是否有双字节字符 |
| 6A674C | `__mblcid` | `int` | 4 | C 运行库：多字节代码页对应的区域编号 |
| 6A6750 | `__lc_handle` | `unsigned long[6]` | 24 | C 运行库：各类别目前的区域编号 |
| 6A6768 | `__lc_codepage` | `unsigned int` | 4 | C 运行库：目前的代码页 |
| 6A676C | `__lc_collate_cp` | `unsigned int` | 4 | C 运行库：字符串比较用的代码页 |
| 6A6770 | `outmsg` | `char[788]` | 788 | C 运行库：组成运行库错误信息的缓冲（`crt0msg.obj`）；`_NMSG_WRITE` 内的静态变量 |
| 6A6A88 | `lclcritsects` | `_RTL_CRITICAL_SECTION[14]` | 336 | C 运行库：启动时就建立的 14 个临界区（`mlock.obj`） |
| 6A6BD8 | `__pInconsistency` | `function*` | 4 | C 运行库：异常处理资料不一致时调用的函数（编码后保存） |
| 6A6BDC | `ctrlc_action` | `function*` | 4 | C 运行库：SIGINT 的处理函数（`winsig.obj`） |
| 6A6BE0 | `ctrlbreak_action` | `function*` | 4 | C 运行库：SIGBREAK 的处理函数（`winsig.obj`） |
| 6A6BE4 | `abort_action` | `function*` | 4 | C 运行库：SIGABRT 的处理函数（`winsig.obj`） |
| 6A6BE8 | `term_action` | `function*` | 4 | C 运行库：SIGTERM 的处理函数（`winsig.obj`） |
| 6A6BEC | `ConsoleCtrlHandler_Installed` | `int` | 4 | C 运行库：是否已安装控制台中断处理函数（`winsig.obj`） |
| 6A6BF0 | `g_pfnRtlGenRandom` | `function*` | 4 | C 运行库：系统函数 RtlGenRandom 的地址（rand_s 用，编码后保存）（`rand_s.obj`） |
| 6A6BF4 | `wcbuffer` | `wchar_t[4]` | 8 | C 运行库：__getlocaleinfo 转换单个字符用的宽字符缓冲（`inithelp.obj`）；`__getlocaleinfo` 内的静态变量 |
| 6A6BFC | `__pPurecall` | `function*` | 4 | C 运行库：调用纯虚函数时的处理函数（编码后保存） |
| 6A6C00 | `__pfnInitCritSecAndSpinCount` | `function*` | 4 | C 运行库：系统函数 InitializeCriticalSectionAndSpinCount 的地址（编码后保存）（`initcrit.obj`） |
| 6A6C08 | `tzinfo` | `_TIME_ZONE_INFORMATION` | 172 | C 运行库：系统的时区信息（`tzset.obj`） |
| 6A6CB4 | `tzapiused` | `int` | 4 | C 运行库：时区信息是否取自系统（`tzset.obj`） |
| 6A6CB8 | `lastTZ` | `char*` | 4 | C 运行库：上次读到的环境变量 TZ（`tzset.obj`） |
| 6A6CBC | `first_time` | `int` | 4 | C 运行库：是否已读过时区（`tzset.obj`）；`__tzset` 内的静态变量 |
| 6A6CC0 | `_stdbuf` | `void*[2]` | 8 | C 运行库：标准输出和标准错误的临时缓冲 |
| 6A6CC8 | `_pgmname` | `char[261]` | 261 | C 运行库：程序文件的完整路径（_setargv 填写）（`stdargv.obj`）；`_setargv` 内的静态变量 |
| 6A6DD0 | `f_use` | `int` | 4 | C 运行库：GetEnvironmentStrings 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`a_env.obj`）；`__crtGetEnvironmentStringsA` 内的静态变量 |
| 6A6DD4 | `_crtheap` | `void*` | 4 | C 运行库：运行库使用的堆句柄 |
| 6A6DD8 | `GS_ExceptionRecord` | `_EXCEPTION_RECORD` | 80 | C 运行库：栈保护检查失败时的异常记录（`gs_report.obj`） |
| 6A6E28 | `DebuggerWasPresent` | `int` | 4 | C 运行库：栈保护检查失败时是否有调试器（`gs_report.obj`） |
| 6A6E30 | `GS_ContextRecord` | `_CONTEXT` | 716 | C 运行库：栈保护检查失败时的寄存器内容（`gs_report.obj`） |
| 6A70FC | `_pmatherr_set` | `int` | 4 | C 运行库：是否设过自定义的数学出错处理函数（`libm_error.obj`） |
| 6A7100 | `__sbh_pHeaderDefer` | `tagHeader*` | 4 | C 运行库：小块堆：等待释放的区段 |
| 6A7104 | `_newmode` | `int` | 4 | C 运行库：malloc 失败时是否调用 new 的处理函数 |
| 6A7108 | `f_use` | `int` | 4 | C 运行库：GetStringTypeA 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`a_str.obj`）；`__crtGetStringTypeA_stat` 内的静态变量 |
| 6A710C | `heap` | `HeapManager` | 20 | C 运行库还原 C++ 修饰名的代码（undname）用的内存管理器 |
| 6A7148 | `_commode` | `int` | 4 | C 运行库：预设的提交模式 |
| 6A714C | `__enable_percent_n` | `unsigned int` | 4 | C 运行库：是否允许格式字符 %n；允许时存的是安全 cookie 加标志（`printf.obj`） |
| 6A7150 | `pfnMessageBox` | `function*` | 4 | C 运行库：运行时取得的系统函数地址 MessageBoxA（编码后保存）（`crtmbox.obj`）；`__crtMessageBoxA` 内的静态变量 |
| 6A7154 | `pfnGetActiveWindow` | `function*` | 4 | C 运行库：运行时取得的系统函数地址 GetActiveWindow（编码后保存）（`crtmbox.obj`）；`__crtMessageBoxA` 内的静态变量 |
| 6A7158 | `pfnGetLastActivePopup` | `function*` | 4 | C 运行库：运行时取得的系统函数地址 GetLastActivePopup（编码后保存）（`crtmbox.obj`）；`__crtMessageBoxA` 内的静态变量 |
| 6A715C | `pfnGetProcessWindowStation` | `function*` | 4 | C 运行库：运行时取得的系统函数地址 GetProcessWindowStation（编码后保存）（`crtmbox.obj`）；`__crtMessageBoxA` 内的静态变量 |
| 6A7160 | `pfnGetUserObjectInformation` | `function*` | 4 | C 运行库：运行时取得的系统函数地址 GetUserObjectInformationA（编码后保存）（`crtmbox.obj`）；`__crtMessageBoxA` 内的静态变量 |
| 6A7164 | `f_use` | `int` | 4 | C 运行库：GetLocaleInfoW 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`w_loc.obj`）；`__crtGetLocaleInfoW_stat` 内的静态变量 |
| 6A7168 | `f_use` | `int` | 4 | C 运行库：GetLocaleInfoA 的包装 用哪一个系统函数：0 未决定，1 宽字符版，2 窄字符版（`a_loc.obj`）；`__crtGetLocaleInfoA_stat` 内的静态变量 |
| 6A716C | `_outputformat` | `unsigned int` | 4 | C 运行库：printf 指数部分的位数设定 |
| 6A7170 | `_fmode` | `int` | 4 | C 运行库：预设的文件模式（文本或二进制） |
| 75B88C | `?_Psave@?$_Facetptr@V?$ctype@D@std@@@std@@2PBVfacet@locale@2@B` | `const std::locale::facet*` | 4 | C++ 标准库：字符分类的 facet ctype\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 75B890 | `?_Psave@?$_Facetptr@V?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@@std@@2PBVfacet@locale@2@B` | `const std::locale::facet*` | 4 | C++ 标准库：写数字的 facet num_put\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 75B894 | `?_Psave@?$_Facetptr@V?$codecvt@DDH@std@@@std@@2PBVfacet@locale@2@B` | `const std::locale::facet*` | 4 | C++ 标准库：编码转换的 facet codecvt\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 75B898 | `?_Psave@?$_Facetptr@V?$numpunct@D@std@@@std@@2PBVfacet@locale@2@B` | `const std::locale::facet*` | 4 | C++ 标准库：数字标点的 facet numpunct\<char> 的缓存指针，use_facet 第一次取得时填写 |
| 75C970 | `?id@?$num_put@DV?$ostreambuf_iterator@DU?$char_traits@D@std@@@std@@@std@@2V0locale@2@A` | `std::locale::id` | 4 | C++ 标准库：写数字的 facet num_put\<char> 在 locale 里的编号 |
| 75C974 | `?id@?$numpunct@D@std@@2V0locale@2@A` | `std::locale::id` | 4 | C++ 标准库：数字标点的 facet numpunct\<char> 在 locale 里的编号 |
| 75C978 | `?id@?$codecvt@DDH@std@@2V0locale@2@A` | `std::locale::id` | 4 | C++ 标准库：编码转换的 facet codecvt\<char> 在 locale 里的编号 |
| 75C980 | `nValidPages` | `int` | 4 | C 运行库：rgValidPages 里有效的项数（`eh3valid.obj`） |
| 75C984 | `fVersionCached` | `int` | 4 | C 运行库：是否已检查过异常表所在的映像（`eh3valid.obj`） |
| 75C988 | `rgValidPages` | `_VALID_PAGE_CACHE[16]` | 128 | C 运行库：检查过的异常表页面（最多 16 页）（`eh3valid.obj`） |
| 75CA08 | `lModifying` | `long` | 4 | C 运行库：修改 rgValidPages 时的锁（`eh3valid.obj`） |
| 75CA10 | `osvi` | `_OSVERSIONINFOA` | 148 | C 运行库检查异常处理登记是否有效的代码（eh3valid）里的 Windows 版本信息 |
| 75CAA4 | `__sbh_cntHeaderList` | `int` | 4 | C 运行库：小块堆：区段标头的个数 |
| 75CAA8 | `__sbh_pHeaderList` | `tagHeader*` | 4 | C 运行库：小块堆：区段标头表 |
| 75CAAC | `__sbh_threshold` | `unsigned int` | 4 | C 运行库：小块堆：小于这个大小的内存由小块堆分配 |
| 75CAB0 | `__sbh_pHeaderScan` | `tagHeader*` | 4 | C 运行库：小块堆：下次从哪个区段开始找 |
| 75CAB4 | `__sbh_sizeHeaderList` | `int` | 4 | C 运行库：小块堆：区段标头表可以放的个数 |
| 75CAB8 | `__sbh_indGroupDefer` | `int` | 4 | C 运行库：小块堆：等待释放的组编号 |
| 75CABC | `_pmatherr` | `function*` | 4 | C 运行库：自定义的数学出错处理函数（编码后保存） |
| 75CAC0 | `__active_heap` | `int` | 4 | C 运行库：目前使用哪一种堆：1 系统堆，2 旧版小块堆，3 小块堆 |
| 75CAC4 | `_nhandle` | `int` | 4 | C 运行库：已建立的低级文件句柄数 |
| 75CAE0 | `__pioinfo` | `ioinfo*[64]` | 256 | C 运行库：低级文件句柄的资料表（每组 32 个） |
| 75CBE0 | `_debugger_hook_dummy` | `int` | 4 | C 运行库：给调试器用的占位变量 |
| 75CBE4 | `__use_sse2_mathfcns` | `int` | 4 | C 运行库：数学函数是否使用 SSE2 版本 |
| 75CBE8 | `__sse2_available` | `int` | 4 | C 运行库：处理器是否支持 SSE2 |
| 75CBEC | `__piob` | `void**` | 4 | C 运行库：所有文件流的指针表 |
| 75CC00 | `_bufin` | `char[4096]` | 4096 | C 运行库：标准输入的缓冲 |
| 75DC00 | `_nstream` | `int` | 4 | C 运行库：文件流的个数上限 |
| 75DC04 | `_acmdln` | `char*` | 4 | C 运行库：命令行字符串 |
| 75DC08 | `__env_initialized` | `int` | 4 | C 运行库：环境变量表是否已建立 |
| 75DC0C | `__onexitend` | `function**` | 4 | C 运行库：atexit 函数表的结尾（编码后保存） |
| 75DC10 | `__onexitbegin` | `function**` | 4 | C 运行库：atexit 函数表的开头（编码后保存） |
| 75DC14 | `__mbctype_initialized` | `int` | 4 | C 运行库：多字节字符表是否已建立 |
| 75DC18 | `__dyn_tls_init_callback` | `function*` | 4 | C 运行库：线程局部变量初始化函数的指针；没有用到时为 0 |

#### 运行库的数据：原版里的位置只是推定（30 个）

没有找到指向下面这些数据的地址，所以没有直接的证据说明原版的这些位置是什么。这不表示程序一定没有用到它们。左栏是在 ML7 里的地址。内容也不能帮助确认：在原版的文件里，19 个的内容都是 0、11 个没有内容，要到程序启动时才设为 0。

| ML7 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 68329C | `__rtc_iaa` | `function*[1]` | 4 | C 运行库：运行时检查初始化函数表的开头 |
| 6832A4 | `__rtc_taa` | `function*[1]` | 4 | C 运行库：运行时检查结束函数表的开头 |
| 6A6350 | `std::_Fpz` | `__int64` | 8 | C++ 标准库：文件开头位置的初值（零） |
| 6A6358 | `std::ios_base::_Index` | `int` | 4 | C++ 标准库：ios_base::xalloc 已分配的编号 |
| 6A635C | `stdstr` | `std::ios_base*[10]` | 40 | C++ 标准库：标准流对象的指针表（`ios.obj`） |
| 6A640C | `std::_Ptr_cin` | `std::basic_istream<char>*` | 4 | C++ 标准库：标准流 cin 的指针 |
| 6A6410 | `std::_Ptr_cout` | `std::basic_ostream<char>*` | 4 | C++ 标准库：标准流 cout 的指针 |
| 6A6414 | `std::_Ptr_cerr` | `std::basic_ostream<char>*` | 4 | C++ 标准库：标准流 cerr 的指针 |
| 6A6418 | `std::_Ptr_clog` | `std::basic_ostream<char>*` | 4 | C++ 标准库：标准流 clog 的指针 |
| 6A641C | `std::_Ptr_wcin` | `std::basic_istream<wchar_t>*` | 4 | C++ 标准库：标准流 wcin 的指针 |
| 6A6420 | `std::_Ptr_wcout` | `std::basic_ostream<wchar_t>*` | 4 | C++ 标准库：标准流 wcout 的指针 |
| 6A6424 | `std::_Ptr_wcerr` | `std::basic_ostream<wchar_t>*` | 4 | C++ 标准库：标准流 wcerr 的指针 |
| 6A6650 | `_FZero` | `float` | 4 | C++ 标准库：float 的零（C++ 标准库内部用） |
| 6A6658 | `_Zero` | `double` | 8 | C++ 标准库：double 的零（C++ 标准库内部用） |
| 6A6660 | `_LZero` | `double` | 8 | C++ 标准库：long double 的零（C++ 标准库内部用） |
| 6A669C | `__wargv` | `unsigned short**` | 4 | C 运行库：命令行参数（宽字符） |
| 6A66AC | `__winitenv` | `unsigned short**` | 4 | C 运行库：启动时的环境变量表（宽字符） |
| 6A66B4 | `_wpgmptr` | `unsigned short*` | 4 | C 运行库：程序文件的路径（宽字符） |
| 6A66C8 | `_wenvptr` | `unsigned short*` | 4 | C 运行库：系统给的环境变量块（宽字符） |
| 6A7120 | `UnDecorator::pArgList` | `Replicator*` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A7124 | `UnDecorator::pZNameList` | `Replicator*` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A7128 | `UnDecorator::pTemplateArgList` | `Replicator*` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A712C | `UnDecorator::gName` | `const char*` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A7130 | `UnDecorator::name` | `const char*` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A7134 | `UnDecorator::outputString` | `char*` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A7138 | `UnDecorator::maxStringLength` | `int` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A713C | `UnDecorator::disableFlags` | `unsigned long` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A7140 | `UnDecorator::m_pGetParameter` | `function*` | 4 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A7144 | `UnDecorator::fExplicitTemplateParams` | `bool` | 1 | C 运行库：还原修饰名（__unDName）时的内部状态 |
| 6A7145 | `UnDecorator::fGetTemplateArgumentList` | `bool` | 1 | C 运行库：还原修饰名（__unDName）时的内部状态 |

### 导入表

从系统 DLL 导入的函数，程序启动时由系统填上地址。

| 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 652000 | `__imp__RegCloseKey@4` | `IAT slot` | 4 | ADVAPI32.dll 的函数 `RegCloseKey` 的地址（加载时由系统填写） |
| 652004 | `__imp__RegCreateKeyExA@36` | `IAT slot` | 4 | ADVAPI32.dll 的函数 `RegCreateKeyExA` 的地址（加载时由系统填写） |
| 652008 | `__imp__RegDeleteValueA@8` | `IAT slot` | 4 | ADVAPI32.dll 的函数 `RegDeleteValueA` 的地址（加载时由系统填写） |
| 65200C | `__imp__RegSetValueExA@24` | `IAT slot` | 4 | ADVAPI32.dll 的函数 `RegSetValueExA` 的地址（加载时由系统填写） |
| 652010 | `__imp__RegOpenKeyA@12` | `IAT slot` | 4 | ADVAPI32.dll 的函数 `RegOpenKeyA` 的地址（加载时由系统填写） |
| 652014 | `__imp__RegOpenKeyExA@20` | `IAT slot` | 4 | ADVAPI32.dll 的函数 `RegOpenKeyExA` 的地址（加载时由系统填写） |
| 652018 | `__imp__RegQueryValueExA@24` | `IAT slot` | 4 | ADVAPI32.dll 的函数 `RegQueryValueExA` 的地址（加载时由系统填写） |
| 652020 | `__imp__CreateCompatibleDC@4` | `IAT slot` | 4 | GDI32.dll 的函数 `CreateCompatibleDC` 的地址（加载时由系统填写） |
| 652024 | `__imp__GetObjectA@12` | `IAT slot` | 4 | GDI32.dll 的函数 `GetObjectA` 的地址（加载时由系统填写） |
| 652028 | `__imp__GetStockObject@4` | `IAT slot` | 4 | GDI32.dll 的函数 `GetStockObject` 的地址（加载时由系统填写） |
| 65202C | `__imp__GetTextExtentPoint32A@16` | `IAT slot` | 4 | GDI32.dll 的函数 `GetTextExtentPoint32A` 的地址（加载时由系统填写） |
| 652030 | `__imp__GetTextMetricsA@8` | `IAT slot` | 4 | GDI32.dll 的函数 `GetTextMetricsA` 的地址（加载时由系统填写） |
| 652034 | `__imp__SelectObject@8` | `IAT slot` | 4 | GDI32.dll 的函数 `SelectObject` 的地址（加载时由系统填写） |
| 652038 | `__imp__DeleteObject@4` | `IAT slot` | 4 | GDI32.dll 的函数 `DeleteObject` 的地址（加载时由系统填写） |
| 65203C | `__imp__IntersectClipRect@20` | `IAT slot` | 4 | GDI32.dll 的函数 `IntersectClipRect` 的地址（加载时由系统填写） |
| 652040 | `__imp__CreateSolidBrush@4` | `IAT slot` | 4 | GDI32.dll 的函数 `CreateSolidBrush` 的地址（加载时由系统填写） |
| 652044 | `__imp__TextOutA@20` | `IAT slot` | 4 | GDI32.dll 的函数 `TextOutA` 的地址（加载时由系统填写） |
| 652048 | `__imp__SetBkMode@8` | `IAT slot` | 4 | GDI32.dll 的函数 `SetBkMode` 的地址（加载时由系统填写） |
| 65204C | `__imp__SetTextColor@8` | `IAT slot` | 4 | GDI32.dll 的函数 `SetTextColor` 的地址（加载时由系统填写） |
| 652050 | `__imp__DeleteDC@4` | `IAT slot` | 4 | GDI32.dll 的函数 `DeleteDC` 的地址（加载时由系统填写） |
| 652054 | `__imp__CreateDIBSection@24` | `IAT slot` | 4 | GDI32.dll 的函数 `CreateDIBSection` 的地址（加载时由系统填写） |
| 652058 | `__imp__CreateFontA@56` | `IAT slot` | 4 | GDI32.dll 的函数 `CreateFontA` 的地址（加载时由系统填写） |
| 65205C | `__imp__GetDeviceCaps@8` | `IAT slot` | 4 | GDI32.dll 的函数 `GetDeviceCaps` 的地址（加载时由系统填写） |
| 652060 | `__imp__CreateFontIndirectA@4` | `IAT slot` | 4 | GDI32.dll 的函数 `CreateFontIndirectA` 的地址（加载时由系统填写） |
| 652068 | `__imp__OutputDebugStringA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `OutputDebugStringA` 的地址（加载时由系统填写） |
| 65206C | `__imp__GetModuleFileNameA@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetModuleFileNameA` 的地址（加载时由系统填写） |
| 652070 | `__imp__GetModuleHandleA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetModuleHandleA` 的地址（加载时由系统填写） |
| 652074 | `__imp__WinExec@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `WinExec` 的地址（加载时由系统填写） |
| 652078 | `__imp__MapViewOfFile@20` | `IAT slot` | 4 | KERNEL32.dll 的函数 `MapViewOfFile` 的地址（加载时由系统填写） |
| 65207C | `__imp__CreateFileMappingA@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CreateFileMappingA` 的地址（加载时由系统填写） |
| 652080 | `__imp__GetCurrentProcessId@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetCurrentProcessId` 的地址（加载时由系统填写） |
| 652084 | `__imp__QueryPerformanceFrequency@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `QueryPerformanceFrequency` 的地址（加载时由系统填写） |
| 652088 | `__imp__QueryPerformanceCounter@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `QueryPerformanceCounter` 的地址（加载时由系统填写） |
| 65208C | `__imp__GetTickCount@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetTickCount` 的地址（加载时由系统填写） |
| 652090 | `__imp__SetEndOfFile@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetEndOfFile` 的地址（加载时由系统填写） |
| 652094 | `__imp__SetEnvironmentVariableA@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetEnvironmentVariableA` 的地址（加载时由系统填写） |
| 652098 | `__imp__CreateFileW@28` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CreateFileW` 的地址（加载时由系统填写） |
| 65209C | `__imp__GetLocaleInfoW@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetLocaleInfoW` 的地址（加载时由系统填写） |
| 6520A0 | `__imp__WriteConsoleW@20` | `IAT slot` | 4 | KERNEL32.dll 的函数 `WriteConsoleW` 的地址（加载时由系统填写） |
| 6520A4 | `__imp__LoadLibraryA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `LoadLibraryA` 的地址（加载时由系统填写） |
| 6520A8 | `__imp__FreeLibrary@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FreeLibrary` 的地址（加载时由系统填写） |
| 6520AC | `__imp__GetProcAddress@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetProcAddress` 的地址（加载时由系统填写） |
| 6520B0 | `__imp__InterlockedDecrement@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `InterlockedDecrement` 的地址（加载时由系统填写） |
| 6520B4 | `__imp__GetLastError@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetLastError` 的地址（加载时由系统填写） |
| 6520B8 | `__imp__CloseHandle@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CloseHandle` 的地址（加载时由系统填写） |
| 6520BC | `__imp__FindNextFileA@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FindNextFileA` 的地址（加载时由系统填写） |
| 6520C0 | `__imp__Sleep@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `Sleep` 的地址（加载时由系统填写） |
| 6520C4 | `__imp__SetThreadPriority@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetThreadPriority` 的地址（加载时由系统填写） |
| 6520C8 | `__imp__GlobalFree@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GlobalFree` 的地址（加载时由系统填写） |
| 6520CC | `__imp__GetCurrentThread@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetCurrentThread` 的地址（加载时由系统填写） |
| 6520D0 | `__imp__GlobalLock@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GlobalLock` 的地址（加载时由系统填写） |
| 6520D4 | `__imp__WaitForSingleObject@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `WaitForSingleObject` 的地址（加载时由系统填写） |
| 6520D8 | `__imp__FindClose@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FindClose` 的地址（加载时由系统填写） |
| 6520DC | `__imp__GlobalUnlock@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GlobalUnlock` 的地址（加载时由系统填写） |
| 6520E0 | `__imp__CreateMutexA@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CreateMutexA` 的地址（加载时由系统填写） |
| 6520E4 | `__imp__GlobalAlloc@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GlobalAlloc` 的地址（加载时由系统填写） |
| 6520E8 | `__imp__GetCurrentThreadId@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetCurrentThreadId` 的地址（加载时由系统填写） |
| 6520EC | `__imp__LeaveCriticalSection@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `LeaveCriticalSection` 的地址（加载时由系统填写） |
| 6520F0 | `__imp__GetVersionExA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetVersionExA` 的地址（加载时由系统填写） |
| 6520F4 | `__imp__FindFirstFileA@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FindFirstFileA` 的地址（加载时由系统填写） |
| 6520F8 | `__imp__EnterCriticalSection@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `EnterCriticalSection` 的地址（加载时由系统填写） |
| 6520FC | `__imp__GetCommandLineA@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetCommandLineA` 的地址（加载时由系统填写） |
| 652100 | `__imp__MultiByteToWideChar@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `MultiByteToWideChar` 的地址（加载时由系统填写） |
| 652104 | `__imp__DeleteFileA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `DeleteFileA` 的地址（加载时由系统填写） |
| 652108 | `__imp__FileTimeToSystemTime@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FileTimeToSystemTime` 的地址（加载时由系统填写） |
| 65210C | `__imp__GetFileTime@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetFileTime` 的地址（加载时由系统填写） |
| 652110 | `__imp__GetSystemDirectoryA@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetSystemDirectoryA` 的地址（加载时由系统填写） |
| 652114 | `__imp__CreateFileA@28` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CreateFileA` 的地址（加载时由系统填写） |
| 652118 | `__imp__MulDiv@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `MulDiv` 的地址（加载时由系统填写） |
| 65211C | `__imp__SetUnhandledExceptionFilter@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetUnhandledExceptionFilter` 的地址（加载时由系统填写） |
| 652120 | `__imp__GetCurrentProcess@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetCurrentProcess` 的地址（加载时由系统填写） |
| 652124 | `__imp__OpenFileMappingA@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `OpenFileMappingA` 的地址（加载时由系统填写） |
| 652128 | `__imp__IsBadWritePtr@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `IsBadWritePtr` 的地址（加载时由系统填写） |
| 65212C | `__imp__UnmapViewOfFile@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `UnmapViewOfFile` 的地址（加载时由系统填写） |
| 652130 | `__imp__DeleteCriticalSection@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `DeleteCriticalSection` 的地址（加载时由系统填写） |
| 652134 | `__imp__CreateThread@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CreateThread` 的地址（加载时由系统填写） |
| 652138 | `__imp__GetThreadPriority@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetThreadPriority` 的地址（加载时由系统填写） |
| 65213C | `__imp__VirtualQuery@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `VirtualQuery` 的地址（加载时由系统填写） |
| 652140 | `__imp__SetErrorMode@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetErrorMode` 的地址（加载时由系统填写） |
| 652144 | `__imp__InitializeCriticalSection@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `InitializeCriticalSection` 的地址（加载时由系统填写） |
| 652148 | `__imp__InterlockedIncrement@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `InterlockedIncrement` 的地址（加载时由系统填写） |
| 65214C | `__imp__GetCurrentDirectoryW@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetCurrentDirectoryW` 的地址（加载时由系统填写） |
| 652150 | `__imp__LoadLibraryW@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `LoadLibraryW` 的地址（加载时由系统填写） |
| 652154 | `__imp__GetWindowsDirectoryA@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetWindowsDirectoryA` 的地址（加载时由系统填写） |
| 652158 | `__imp__SetEvent@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetEvent` 的地址（加载时由系统填写） |
| 65215C | `__imp__CreateEventA@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CreateEventA` 的地址（加载时由系统填写） |
| 652160 | `__imp__LockResource@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `LockResource` 的地址（加载时由系统填写） |
| 652164 | `__imp__SizeofResource@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SizeofResource` 的地址（加载时由系统填写） |
| 652168 | `__imp__LoadResource@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `LoadResource` 的地址（加载时由系统填写） |
| 65216C | `__imp__GetFileSize@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetFileSize` 的地址（加载时由系统填写） |
| 652170 | `__imp__FindResourceA@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FindResourceA` 的地址（加载时由系统填写） |
| 652174 | `__imp__WideCharToMultiByte@32` | `IAT slot` | 4 | KERNEL32.dll 的函数 `WideCharToMultiByte` 的地址（加载时由系统填写） |
| 652178 | `__imp__InterlockedExchange@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `InterlockedExchange` 的地址（加载时由系统填写） |
| 65217C | `__imp__InterlockedCompareExchange@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `InterlockedCompareExchange` 的地址（加载时由系统填写） |
| 652180 | `__imp__GetLocaleInfoA@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetLocaleInfoA` 的地址（加载时由系统填写） |
| 652184 | `__imp__TerminateProcess@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `TerminateProcess` 的地址（加载时由系统填写） |
| 652188 | `__imp__UnhandledExceptionFilter@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `UnhandledExceptionFilter` 的地址（加载时由系统填写） |
| 65218C | `__imp__IsDebuggerPresent@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `IsDebuggerPresent` 的地址（加载时由系统填写） |
| 652190 | `__imp__GetSystemTimeAsFileTime@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetSystemTimeAsFileTime` 的地址（加载时由系统填写） |
| 652194 | `__imp__ExitProcess@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `ExitProcess` 的地址（加载时由系统填写） |
| 652198 | `__imp__HeapFree@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `HeapFree` 的地址（加载时由系统填写） |
| 65219C | `__imp__HeapAlloc@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `HeapAlloc` 的地址（加载时由系统填写） |
| 6521A0 | `__imp__GetProcessHeap@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetProcessHeap` 的地址（加载时由系统填写） |
| 6521A4 | `__imp__GetStartupInfoA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetStartupInfoA` 的地址（加载时由系统填写） |
| 6521A8 | `__imp__GetLocalTime@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetLocalTime` 的地址（加载时由系统填写） |
| 6521AC | `__imp__ExitThread@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `ExitThread` 的地址（加载时由系统填写） |
| 6521B0 | `__imp__ResumeThread@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `ResumeThread` 的地址（加载时由系统填写） |
| 6521B4 | `__imp__GetDriveTypeA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetDriveTypeA` 的地址（加载时由系统填写） |
| 6521B8 | `__imp__GetFullPathNameA@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetFullPathNameA` 的地址（加载时由系统填写） |
| 6521BC | `__imp__CreateDirectoryA@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CreateDirectoryA` 的地址（加载时由系统填写） |
| 6521C0 | `__imp__HeapReAlloc@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `HeapReAlloc` 的地址（加载时由系统填写） |
| 6521C4 | `__imp__RtlUnwind@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `RtlUnwind` 的地址（加载时由系统填写） |
| 6521C8 | `__imp__RaiseException@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `RaiseException` 的地址（加载时由系统填写） |
| 6521CC | `__imp__LCMapStringA@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `LCMapStringA` 的地址（加载时由系统填写） |
| 6521D0 | `__imp__LCMapStringW@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `LCMapStringW` 的地址（加载时由系统填写） |
| 6521D4 | `__imp__GetCPInfo@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetCPInfo` 的地址（加载时由系统填写） |
| 6521D8 | `__imp__GetTimeFormatA@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetTimeFormatA` 的地址（加载时由系统填写） |
| 6521DC | `__imp__GetDateFormatA@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetDateFormatA` 的地址（加载时由系统填写） |
| 6521E0 | `__imp__CompareStringA@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CompareStringA` 的地址（加载时由系统填写） |
| 6521E4 | `__imp__CompareStringW@24` | `IAT slot` | 4 | KERNEL32.dll 的函数 `CompareStringW` 的地址（加载时由系统填写） |
| 6521E8 | `__imp__GetStringTypeA@20` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetStringTypeA` 的地址（加载时由系统填写） |
| 6521EC | `__imp__GetStringTypeW@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetStringTypeW` 的地址（加载时由系统填写） |
| 6521F0 | `__imp__TlsGetValue@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `TlsGetValue` 的地址（加载时由系统填写） |
| 6521F4 | `__imp__TlsAlloc@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `TlsAlloc` 的地址（加载时由系统填写） |
| 6521F8 | `__imp__TlsSetValue@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `TlsSetValue` 的地址（加载时由系统填写） |
| 6521FC | `__imp__TlsFree@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `TlsFree` 的地址（加载时由系统填写） |
| 652200 | `__imp__SetLastError@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetLastError` 的地址（加载时由系统填写） |
| 652204 | `__imp__GetACP@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetACP` 的地址（加载时由系统填写） |
| 652208 | `__imp__GetOEMCP@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetOEMCP` 的地址（加载时由系统填写） |
| 65220C | `__imp__IsValidCodePage@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `IsValidCodePage` 的地址（加载时由系统填写） |
| 652210 | `__imp__ReadFile@20` | `IAT slot` | 4 | KERNEL32.dll 的函数 `ReadFile` 的地址（加载时由系统填写） |
| 652214 | `__imp__WriteFile@20` | `IAT slot` | 4 | KERNEL32.dll 的函数 `WriteFile` 的地址（加载时由系统填写） |
| 652218 | `__imp__GetConsoleCP@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetConsoleCP` 的地址（加载时由系统填写） |
| 65221C | `__imp__GetConsoleMode@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetConsoleMode` 的地址（加载时由系统填写） |
| 652220 | `__imp__SetFilePointer@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetFilePointer` 的地址（加载时由系统填写） |
| 652224 | `__imp__SetHandleCount@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetHandleCount` 的地址（加载时由系统填写） |
| 652228 | `__imp__GetStdHandle@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetStdHandle` 的地址（加载时由系统填写） |
| 65222C | `__imp__GetFileType@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetFileType` 的地址（加载时由系统填写） |
| 652230 | `__imp__HeapSize@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `HeapSize` 的地址（加载时由系统填写） |
| 652234 | `__imp__GetTimeZoneInformation@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetTimeZoneInformation` 的地址（加载时由系统填写） |
| 652238 | `__imp__FreeEnvironmentStringsA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FreeEnvironmentStringsA` 的地址（加载时由系统填写） |
| 65223C | `__imp__GetEnvironmentStrings@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetEnvironmentStrings` 的地址（加载时由系统填写） |
| 652240 | `__imp__FreeEnvironmentStringsW@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FreeEnvironmentStringsW` 的地址（加载时由系统填写） |
| 652244 | `__imp__GetEnvironmentStringsW@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetEnvironmentStringsW` 的地址（加载时由系统填写） |
| 652248 | `__imp__HeapDestroy@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `HeapDestroy` 的地址（加载时由系统填写） |
| 65224C | `__imp__HeapCreate@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `HeapCreate` 的地址（加载时由系统填写） |
| 652250 | `__imp__VirtualFree@12` | `IAT slot` | 4 | KERNEL32.dll 的函数 `VirtualFree` 的地址（加载时由系统填写） |
| 652254 | `__imp__VirtualAlloc@16` | `IAT slot` | 4 | KERNEL32.dll 的函数 `VirtualAlloc` 的地址（加载时由系统填写） |
| 652258 | `__imp__FlushFileBuffers@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `FlushFileBuffers` 的地址（加载时由系统填写） |
| 65225C | `__imp__GetCurrentDirectoryA@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetCurrentDirectoryA` 的地址（加载时由系统填写） |
| 652260 | `__imp__SetCurrentDirectoryA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetCurrentDirectoryA` 的地址（加载时由系统填写） |
| 652264 | `__imp__GetUserDefaultLCID@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetUserDefaultLCID` 的地址（加载时由系统填写） |
| 652268 | `__imp__EnumSystemLocalesA@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `EnumSystemLocalesA` 的地址（加载时由系统填写） |
| 65226C | `__imp__IsValidLocale@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `IsValidLocale` 的地址（加载时由系统填写） |
| 652270 | `__imp__SetStdHandle@8` | `IAT slot` | 4 | KERNEL32.dll 的函数 `SetStdHandle` 的地址（加载时由系统填写） |
| 652274 | `__imp__WriteConsoleA@20` | `IAT slot` | 4 | KERNEL32.dll 的函数 `WriteConsoleA` 的地址（加载时由系统填写） |
| 652278 | `__imp__GetConsoleOutputCP@0` | `IAT slot` | 4 | KERNEL32.dll 的函数 `GetConsoleOutputCP` 的地址（加载时由系统填写） |
| 65227C | `__imp__RemoveDirectoryA@4` | `IAT slot` | 4 | KERNEL32.dll 的函数 `RemoveDirectoryA` 的地址（加载时由系统填写） |
| 652284 | `__imp__SysFreeString@4` | `IAT slot` | 4 | OLEAUT32.dll 的函数 `SysFreeString` 的地址（加载时由系统填写） |
| 652288 | `__imp__SysAllocString@4` | `IAT slot` | 4 | OLEAUT32.dll 的函数 `SysAllocString` 的地址（加载时由系统填写） |
| 65228C | `__imp__VariantClear@4` | `IAT slot` | 4 | OLEAUT32.dll 的函数 `VariantClear` 的地址（加载时由系统填写） |
| 652294 | `__imp__ShellExecuteA@24` | `IAT slot` | 4 | SHELL32.dll 的函数 `ShellExecuteA` 的地址（加载时由系统填写） |
| 65229C | `__imp__ShowCaret@4` | `IAT slot` | 4 | USER32.dll 的函数 `ShowCaret` 的地址（加载时由系统填写） |
| 6522A0 | `__imp__CloseClipboard@0` | `IAT slot` | 4 | USER32.dll 的函数 `CloseClipboard` 的地址（加载时由系统填写） |
| 6522A4 | `__imp__TranslateMessage@4` | `IAT slot` | 4 | USER32.dll 的函数 `TranslateMessage` 的地址（加载时由系统填写） |
| 6522A8 | `__imp__DialogBoxIndirectParamA@20` | `IAT slot` | 4 | USER32.dll 的函数 `DialogBoxIndirectParamA` 的地址（加载时由系统填写） |
| 6522AC | `__imp__RegisterWindowMessageA@4` | `IAT slot` | 4 | USER32.dll 的函数 `RegisterWindowMessageA` 的地址（加载时由系统填写） |
| 6522B0 | `__imp__DefWindowProcA@16` | `IAT slot` | 4 | USER32.dll 的函数 `DefWindowProcA` 的地址（加载时由系统填写） |
| 6522B4 | `__imp__AdjustWindowRect@12` | `IAT slot` | 4 | USER32.dll 的函数 `AdjustWindowRect` 的地址（加载时由系统填写） |
| 6522B8 | `__imp__ShowWindow@8` | `IAT slot` | 4 | USER32.dll 的函数 `ShowWindow` 的地址（加载时由系统填写） |
| 6522BC | `__imp__EndDialog@8` | `IAT slot` | 4 | USER32.dll 的函数 `EndDialog` 的地址（加载时由系统填写） |
| 6522C0 | `__imp__GetDC@4` | `IAT slot` | 4 | USER32.dll 的函数 `GetDC` 的地址（加载时由系统填写） |
| 6522C4 | `__imp__IsWindowEnabled@4` | `IAT slot` | 4 | USER32.dll 的函数 `IsWindowEnabled` 的地址（加载时由系统填写） |
| 6522C8 | `__imp__GetClipboardData@4` | `IAT slot` | 4 | USER32.dll 的函数 `GetClipboardData` 的地址（加载时由系统填写） |
| 6522CC | `__imp__SetClipboardData@8` | `IAT slot` | 4 | USER32.dll 的函数 `SetClipboardData` 的地址（加载时由系统填写） |
| 6522D0 | `__imp__DispatchMessageA@4` | `IAT slot` | 4 | USER32.dll 的函数 `DispatchMessageA` 的地址（加载时由系统填写） |
| 6522D4 | `__imp__EnumDisplaySettingsA@12` | `IAT slot` | 4 | USER32.dll 的函数 `EnumDisplaySettingsA` 的地址（加载时由系统填写） |
| 6522D8 | `__imp__SetForegroundWindow@4` | `IAT slot` | 4 | USER32.dll 的函数 `SetForegroundWindow` 的地址（加载时由系统填写） |
| 6522DC | `__imp__GetWindowTextA@12` | `IAT slot` | 4 | USER32.dll 的函数 `GetWindowTextA` 的地址（加载时由系统填写） |
| 6522E0 | `__imp__IsIconic@4` | `IAT slot` | 4 | USER32.dll 的函数 `IsIconic` 的地址（加载时由系统填写） |
| 6522E4 | `__imp__GetWindowLongA@8` | `IAT slot` | 4 | USER32.dll 的函数 `GetWindowLongA` 的地址（加载时由系统填写） |
| 6522E8 | `__imp__GetDlgItem@8` | `IAT slot` | 4 | USER32.dll 的函数 `GetDlgItem` 的地址（加载时由系统填写） |
| 6522EC | `__imp__SetFocus@4` | `IAT slot` | 4 | USER32.dll 的函数 `SetFocus` 的地址（加载时由系统填写） |
| 6522F0 | `__imp__ChangeDisplaySettingsA@8` | `IAT slot` | 4 | USER32.dll 的函数 `ChangeDisplaySettingsA` 的地址（加载时由系统填写） |
| 6522F4 | `__imp__GetClientRect@8` | `IAT slot` | 4 | USER32.dll 的函数 `GetClientRect` 的地址（加载时由系统填写） |
| 6522F8 | `__imp__GetWindowPlacement@8` | `IAT slot` | 4 | USER32.dll 的函数 `GetWindowPlacement` 的地址（加载时由系统填写） |
| 6522FC | `__imp__SetWindowTextA@8` | `IAT slot` | 4 | USER32.dll 的函数 `SetWindowTextA` 的地址（加载时由系统填写） |
| 652300 | `__imp__GetWindowRect@8` | `IAT slot` | 4 | USER32.dll 的函数 `GetWindowRect` 的地址（加载时由系统填写） |
| 652304 | `__imp__ScreenToClient@8` | `IAT slot` | 4 | USER32.dll 的函数 `ScreenToClient` 的地址（加载时由系统填写） |
| 652308 | `__imp__GetCursorPos@4` | `IAT slot` | 4 | USER32.dll 的函数 `GetCursorPos` 的地址（加载时由系统填写） |
| 65230C | `__imp__PostMessageA@16` | `IAT slot` | 4 | USER32.dll 的函数 `PostMessageA` 的地址（加载时由系统填写） |
| 652310 | `__imp__EmptyClipboard@0` | `IAT slot` | 4 | USER32.dll 的函数 `EmptyClipboard` 的地址（加载时由系统填写） |
| 652314 | `__imp__SetTimer@16` | `IAT slot` | 4 | USER32.dll 的函数 `SetTimer` 的地址（加载时由系统填写） |
| 652318 | `__imp__DestroyWindow@4` | `IAT slot` | 4 | USER32.dll 的函数 `DestroyWindow` 的地址（加载时由系统填写） |
| 65231C | `__imp__SetCaretPos@8` | `IAT slot` | 4 | USER32.dll 的函数 `SetCaretPos` 的地址（加载时由系统填写） |
| 652320 | `__imp__ReleaseDC@8` | `IAT slot` | 4 | USER32.dll 的函数 `ReleaseDC` 的地址（加载时由系统填写） |
| 652324 | `__imp__GetSystemMetrics@4` | `IAT slot` | 4 | USER32.dll 的函数 `GetSystemMetrics` 的地址（加载时由系统填写） |
| 652328 | `__imp__PeekMessageA@20` | `IAT slot` | 4 | USER32.dll 的函数 `PeekMessageA` 的地址（加载时由系统填写） |
| 65232C | `__imp__InvalidateRect@12` | `IAT slot` | 4 | USER32.dll 的函数 `InvalidateRect` 的地址（加载时由系统填写） |
| 652330 | `__imp__DefWindowProcW@16` | `IAT slot` | 4 | USER32.dll 的函数 `DefWindowProcW` 的地址（加载时由系统填写） |
| 652334 | `__imp__CreateWindowExA@48` | `IAT slot` | 4 | USER32.dll 的函数 `CreateWindowExA` 的地址（加载时由系统填写） |
| 652338 | `__imp__LoadIconA@8` | `IAT slot` | 4 | USER32.dll 的函数 `LoadIconA` 的地址（加载时由系统填写） |
| 65233C | `__imp__CreateCursor@28` | `IAT slot` | 4 | USER32.dll 的函数 `CreateCursor` 的地址（加载时由系统填写） |
| 652340 | `__imp__ReleaseCapture@0` | `IAT slot` | 4 | USER32.dll 的函数 `ReleaseCapture` 的地址（加载时由系统填写） |
| 652344 | `__imp__WindowFromPoint@8` | `IAT slot` | 4 | USER32.dll 的函数 `WindowFromPoint` 的地址（加载时由系统填写） |
| 652348 | `__imp__ClientToScreen@8` | `IAT slot` | 4 | USER32.dll 的函数 `ClientToScreen` 的地址（加载时由系统填写） |
| 65234C | `__imp__MoveWindow@24` | `IAT slot` | 4 | USER32.dll 的函数 `MoveWindow` 的地址（加载时由系统填写） |
| 652350 | `__imp__EnumWindows@8` | `IAT slot` | 4 | USER32.dll 的函数 `EnumWindows` 的地址（加载时由系统填写） |
| 652354 | `__imp__SystemParametersInfoA@16` | `IAT slot` | 4 | USER32.dll 的函数 `SystemParametersInfoA` 的地址（加载时由系统填写） |
| 652358 | `__imp__MessageBoxW@16` | `IAT slot` | 4 | USER32.dll 的函数 `MessageBoxW` 的地址（加载时由系统填写） |
| 65235C | `__imp__SetWindowLongA@12` | `IAT slot` | 4 | USER32.dll 的函数 `SetWindowLongA` 的地址（加载时由系统填写） |
| 652360 | `__imp__BeginPaint@8` | `IAT slot` | 4 | USER32.dll 的函数 `BeginPaint` 的地址（加载时由系统填写） |
| 652364 | `__imp__EndPaint@8` | `IAT slot` | 4 | USER32.dll 的函数 `EndPaint` 的地址（加载时由系统填写） |
| 652368 | `__imp__OpenClipboard@4` | `IAT slot` | 4 | USER32.dll 的函数 `OpenClipboard` 的地址（加载时由系统填写） |
| 65236C | `__imp__RegisterClassA@4` | `IAT slot` | 4 | USER32.dll 的函数 `RegisterClassA` 的地址（加载时由系统填写） |
| 652370 | `__imp__DestroyCursor@4` | `IAT slot` | 4 | USER32.dll 的函数 `DestroyCursor` 的地址（加载时由系统填写） |
| 652374 | `__imp__SetCapture@4` | `IAT slot` | 4 | USER32.dll 的函数 `SetCapture` 的地址（加载时由系统填写） |
| 652378 | `__imp__SetActiveWindow@4` | `IAT slot` | 4 | USER32.dll 的函数 `SetActiveWindow` 的地址（加载时由系统填写） |
| 65237C | `__imp__AdjustWindowRectEx@16` | `IAT slot` | 4 | USER32.dll 的函数 `AdjustWindowRectEx` 的地址（加载时由系统填写） |
| 652380 | `__imp__OffsetRect@12` | `IAT slot` | 4 | USER32.dll 的函数 `OffsetRect` 的地址（加载时由系统填写） |
| 652384 | `__imp__GetWindowInfo@8` | `IAT slot` | 4 | USER32.dll 的函数 `GetWindowInfo` 的地址（加载时由系统填写） |
| 652388 | `__imp__FillRect@12` | `IAT slot` | 4 | USER32.dll 的函数 `FillRect` 的地址（加载时由系统填写） |
| 65238C | `__imp__DrawTextExA@24` | `IAT slot` | 4 | USER32.dll 的函数 `DrawTextExA` 的地址（加载时由系统填写） |
| 652390 | `__imp__GetSysColorBrush@4` | `IAT slot` | 4 | USER32.dll 的函数 `GetSysColorBrush` 的地址（加载时由系统填写） |
| 652394 | `__imp__DrawTextA@20` | `IAT slot` | 4 | USER32.dll 的函数 `DrawTextA` 的地址（加载时由系统填写） |
| 652398 | `__imp__GetMessageA@16` | `IAT slot` | 4 | USER32.dll 的函数 `GetMessageA` 的地址（加载时由系统填写） |
| 65239C | `__imp__IsDialogMessageA@8` | `IAT slot` | 4 | USER32.dll 的函数 `IsDialogMessageA` 的地址（加载时由系统填写） |
| 6523A0 | `__imp__GetFocus@0` | `IAT slot` | 4 | USER32.dll 的函数 `GetFocus` 的地址（加载时由系统填写） |
| 6523A4 | `__imp__GetSysColor@4` | `IAT slot` | 4 | USER32.dll 的函数 `GetSysColor` 的地址（加载时由系统填写） |
| 6523A8 | `__imp__CreateWindowExW@48` | `IAT slot` | 4 | USER32.dll 的函数 `CreateWindowExW` 的地址（加载时由系统填写） |
| 6523AC | `__imp__GetDesktopWindow@0` | `IAT slot` | 4 | USER32.dll 的函数 `GetDesktopWindow` 的地址（加载时由系统填写） |
| 6523B0 | `__imp__IsWindow@4` | `IAT slot` | 4 | USER32.dll 的函数 `IsWindow` 的地址（加载时由系统填写） |
| 6523B4 | `__imp__PostThreadMessageA@16` | `IAT slot` | 4 | USER32.dll 的函数 `PostThreadMessageA` 的地址（加载时由系统填写） |
| 6523B8 | `__imp__HideCaret@4` | `IAT slot` | 4 | USER32.dll 的函数 `HideCaret` 的地址（加载时由系统填写） |
| 6523BC | `__imp__CreateCaret@16` | `IAT slot` | 4 | USER32.dll 的函数 `CreateCaret` 的地址（加载时由系统填写） |
| 6523C0 | `__imp__DestroyCaret@0` | `IAT slot` | 4 | USER32.dll 的函数 `DestroyCaret` 的地址（加载时由系统填写） |
| 6523C4 | `__imp__IsWindowVisible@4` | `IAT slot` | 4 | USER32.dll 的函数 `IsWindowVisible` 的地址（加载时由系统填写） |
| 6523C8 | `__imp__SetCursor@4` | `IAT slot` | 4 | USER32.dll 的函数 `SetCursor` 的地址（加载时由系统填写） |
| 6523CC | `__imp__MessageBoxA@16` | `IAT slot` | 4 | USER32.dll 的函数 `MessageBoxA` 的地址（加载时由系统填写） |
| 6523D0 | `__imp__SendMessageA@16` | `IAT slot` | 4 | USER32.dll 的函数 `SendMessageA` 的地址（加载时由系统填写） |
| 6523D4 | `__imp__LoadCursorA@8` | `IAT slot` | 4 | USER32.dll 的函数 `LoadCursorA` 的地址（加载时由系统填写） |
| 6523D8 | `__imp__GetActiveWindow@0` | `IAT slot` | 4 | USER32.dll 的函数 `GetActiveWindow` 的地址（加载时由系统填写） |
| 6523E0 | `__imp__InternetCloseHandle@4` | `IAT slot` | 4 | WININET.dll 的函数 `InternetCloseHandle` 的地址（加载时由系统填写） |
| 6523E4 | `__imp__InternetConnectA@32` | `IAT slot` | 4 | WININET.dll 的函数 `InternetConnectA` 的地址（加载时由系统填写） |
| 6523E8 | `__imp__HttpOpenRequestA@32` | `IAT slot` | 4 | WININET.dll 的函数 `HttpOpenRequestA` 的地址（加载时由系统填写） |
| 6523EC | `__imp__HttpQueryInfoA@20` | `IAT slot` | 4 | WININET.dll 的函数 `HttpQueryInfoA` 的地址（加载时由系统填写） |
| 6523F0 | `__imp__InternetReadFile@16` | `IAT slot` | 4 | WININET.dll 的函数 `InternetReadFile` 的地址（加载时由系统填写） |
| 6523F4 | `__imp__HttpSendRequestA@20` | `IAT slot` | 4 | WININET.dll 的函数 `HttpSendRequestA` 的地址（加载时由系统填写） |
| 6523F8 | `__imp__InternetOpenA@20` | `IAT slot` | 4 | WININET.dll 的函数 `InternetOpenA` 的地址（加载时由系统填写） |
| 652400 | `__imp__timeGetTime@0` | `IAT slot` | 4 | WINMM.dll 的函数 `timeGetTime` 的地址（加载时由系统填写） |
| 652404 | `__imp__timeBeginPeriod@4` | `IAT slot` | 4 | WINMM.dll 的函数 `timeBeginPeriod` 的地址（加载时由系统填写） |
| 652408 | `__imp__mixerGetLineControlsA@12` | `IAT slot` | 4 | WINMM.dll 的函数 `mixerGetLineControlsA` 的地址（加载时由系统填写） |
| 65240C | `__imp__mixerOpen@20` | `IAT slot` | 4 | WINMM.dll 的函数 `mixerOpen` 的地址（加载时由系统填写） |
| 652410 | `__imp__mixerGetControlDetailsA@12` | `IAT slot` | 4 | WINMM.dll 的函数 `mixerGetControlDetailsA` 的地址（加载时由系统填写） |
| 652414 | `__imp__mixerSetControlDetails@12` | `IAT slot` | 4 | WINMM.dll 的函数 `mixerSetControlDetails` 的地址（加载时由系统填写） |
| 652418 | `__imp__timeEndPeriod@4` | `IAT slot` | 4 | WINMM.dll 的函数 `timeEndPeriod` 的地址（加载时由系统填写） |
| 65241C | `__imp__PlaySoundA@12` | `IAT slot` | 4 | WINMM.dll 的函数 `PlaySoundA` 的地址（加载时由系统填写） |
| 652420 | `__imp__mixerGetDevCapsA@12` | `IAT slot` | 4 | WINMM.dll 的函数 `mixerGetDevCapsA` 的地址（加载时由系统填写） |
| 652424 | `__imp__mixerGetLineInfoA@12` | `IAT slot` | 4 | WINMM.dll 的函数 `mixerGetLineInfoA` 的地址（加载时由系统填写） |
| 652428 | `__imp__mixerClose@4` | `IAT slot` | 4 | WINMM.dll 的函数 `mixerClose` 的地址（加载时由系统填写） |
| 652430 | `__imp__ioctlsocket@12` | `IAT slot` | 4 | WSOCK32.dll 的函数 `ioctlsocket` 的地址（加载时由系统填写） |
| 652434 | `__imp__recv@16` | `IAT slot` | 4 | WSOCK32.dll 的函数 `recv` 的地址（加载时由系统填写） |
| 652438 | `__imp__WSACleanup@0` | `IAT slot` | 4 | WSOCK32.dll 的函数 `WSACleanup` 的地址（加载时由系统填写） |
| 65243C | `__imp__select@20` | `IAT slot` | 4 | WSOCK32.dll 的函数 `select` 的地址（加载时由系统填写） |
| 652440 | `__imp__htons@4` | `IAT slot` | 4 | WSOCK32.dll 的函数 `htons` 的地址（加载时由系统填写） |
| 652444 | `__imp__WSAGetLastError@0` | `IAT slot` | 4 | WSOCK32.dll 的函数 `WSAGetLastError` 的地址（加载时由系统填写） |
| 652448 | `__imp__socket@12` | `IAT slot` | 4 | WSOCK32.dll 的函数 `socket` 的地址（加载时由系统填写） |
| 65244C | `__imp__gethostbyname@4` | `IAT slot` | 4 | WSOCK32.dll 的函数 `gethostbyname` 的地址（加载时由系统填写） |
| 652450 | `__imp__inet_addr@4` | `IAT slot` | 4 | WSOCK32.dll 的函数 `inet_addr` 的地址（加载时由系统填写） |
| 652454 | `__imp__closesocket@4` | `IAT slot` | 4 | WSOCK32.dll 的函数 `closesocket` 的地址（加载时由系统填写） |
| 652458 | `__imp__send@16` | `IAT slot` | 4 | WSOCK32.dll 的函数 `send` 的地址（加载时由系统填写） |
| 65245C | `__imp__WSAStartup@8` | `IAT slot` | 4 | WSOCK32.dll 的函数 `WSAStartup` 的地址（加载时由系统填写） |
| 652460 | `__imp____WSAFDIsSet@8` | `IAT slot` | 4 | WSOCK32.dll 的函数 `__WSAFDIsSet` 的地址（加载时由系统填写） |
| 652464 | `__imp__connect@12` | `IAT slot` | 4 | WSOCK32.dll 的函数 `connect` 的地址（加载时由系统填写） |
| 65246C | `__imp__CoInitialize@4` | `IAT slot` | 4 | ole32.dll 的函数 `CoInitialize` 的地址（加载时由系统填写） |
| 652470 | `__imp__CoCreateInstance@20` | `IAT slot` | 4 | ole32.dll 的函数 `CoCreateInstance` 的地址（加载时由系统填写） |

### 浮点常数

编译器放进只读段的浮点常数。

| 地址 | 名字 | 类型 | 字节 | 说明 |
|---|---|---|---|---|
| 652EC8 | `__real@3ff0000000000000` | `double` | 8 | 值 1.0 |
| 654B40 | `__real@4150017ec0000000` | `double` | 8 | 值 4195835.0 |
| 654B48 | `__real@4147ffff80000000` | `double` | 8 | 值 3145727.0 |
| 679248 | `__real@4004e7aea0000000` | `double` | 8 | 值 2.613126039505005 |
| 679250 | `__real@3ff1517a80000000` | `double` | 8 | 值 1.0823922157287598 |
| 679258 | `__real@3ffd906bc0000000` | `double` | 8 | 值 1.8477590084075928 |
| 679260 | `__real@3ff6a09e60000000` | `double` | 8 | 值 1.4142135381698608 |
| 679268 | `__real@3ff4e7aea0000000` | `double` | 8 | 值 1.3065630197525024 |
| 679270 | `__real@3fe1517a80000000` | `double` | 8 | 值 0.5411961078643799 |
| 679278 | `__real@3fd87de2a0000000` | `double` | 8 | 值 0.3826834261417389 |
| 679280 | `__real@3fe6a09e60000000` | `double` | 8 | 值 0.7071067690849304 |
| 679288 | `__real@40d0002000000000` | `double` | 8 | 值 16384.5 |
| 679290 | `__real@4020000000000000` | `double` | 8 | 值 8.0 |
| 679298 | `__real@0000000000000000` | `double` | 8 | 值 0.0 |
| 6792A0 | `__real@4059000000000000` | `double` | 8 | 值 100.0 |
| 6792A8 | `__real@40f86a0000000000` | `double` | 8 | 值 100000.0 |
| 6792B0 | `__real@41f0000000000000` | `double` | 8 | 值 4294967296.0 |
| 6792B8 | `__real@3ff0f38f92d97963` | `double` | 8 | 值 1.0594630943592953 |
| 6792C0 | `__real@40efffe000000000` | `double` | 8 | 值 65535.0 |
| 6792C8 | `__real@40a23a0000000000` | `double` | 8 | 值 2333.0 |
| 6792D0 | `__real@4022000000000000` | `double` | 8 | 值 9.0 |
| 6792D8 | `__real@bfd872b020c49ba6` | `double` | 8 | 值 -0.382 |
| 6792E0 | `__real@00000000` | `float` | 4 | 值 0 |
| 6792E4 | `__real@4f800000` | `float` | 4 | 值 4.2949673e+09 |
| 6792E8 | `__real@406fe00000000000` | `double` | 8 | 值 255.0 |
| 6792F0 | `__real@4069000000000000` | `double` | 8 | 值 200.0 |
| 6792F8 | `__real@4014000000000000` | `double` | 8 | 值 5.0 |
| 679300 | `__real@3fe0000000000000` | `double` | 8 | 值 0.5 |
| 679308 | `__real@4096cbe4` | `float` | 4 | 值 4.712389 |
| 679310 | `__real@3ff921fb60000000` | `double` | 8 | 值 1.5707963705062866 |
| 679318 | `__real@403e000000000000` | `double` | 8 | 值 30.0 |
| 679320 | `__real@40c00000` | `float` | 4 | 值 6 |
| 679328 | `__real@402a000000000000` | `double` | 8 | 值 13.0 |
| 679330 | `__real@4008000000000000` | `double` | 8 | 值 3.0 |
| 679338 | `__real@4034000000000000` | `double` | 8 | 值 20.0 |
| 679340 | `__real@4032000000000000` | `double` | 8 | 值 18.0 |
| 679348 | `__real@4031000000000000` | `double` | 8 | 值 17.0 |
| 679350 | `__real@4038000000000000` | `double` | 8 | 值 24.0 |
| 679358 | `__real@4024000000000000` | `double` | 8 | 值 10.0 |
| 679360 | `__real@402e000000000000` | `double` | 8 | 值 15.0 |
| 679368 | `__real@4049000000000000` | `double` | 8 | 值 50.0 |
| 679370 | `__real@3eb0c6f7a0000000` | `double` | 8 | 值 9.999999974752427e-07 |
| 679378 | `__real@bf800000` | `float` | 4 | 值 -1 |
| 679380 | `__real@4066800000000000` | `double` | 8 | 值 180.0 |
| 679388 | `__real@41400000` | `float` | 4 | 值 12 |
| 679390 | `__real@4030000000000000` | `double` | 8 | 值 16.0 |
| 679398 | `__real@4010000000000000` | `double` | 8 | 值 4.0 |
| 6793A0 | `__real@c014000000000000` | `double` | 8 | 值 -5.0 |
| 6793A8 | `__real@404ca5dc00000000` | `double` | 8 | 值 57.2957763671875 |
| 6793B0 | `__real@3f91df46a0000000` | `double` | 8 | 值 0.01745329238474369 |
| 6793B8 | `__real@4018000000000000` | `double` | 8 | 值 6.0 |
| 6793C0 | `__real@3f000000` | `float` | 4 | 值 0.5 |
| 6793C8 | `__real@4000000000000000` | `double` | 8 | 值 2.0 |
| 6793D0 | `__real@4088880000000000` | `double` | 8 | 值 785.0 |
| 6793D8 | `__real@4079000000000000` | `double` | 8 | 值 400.0 |
| 6793E0 | `__real@40000000` | `float` | 4 | 值 2 |
| 6793E8 | `__real@3fc99999a0000000` | `double` | 8 | 值 0.20000000298023224 |
| 6793F0 | `__real@3f70000000000000` | `double` | 8 | 值 0.00390625 |
| 6793F8 | `__real@3eb0c6f7a0b5ed8d` | `double` | 8 | 值 1e-06 |
| 679400 | `__real@3fa999999999999a` | `double` | 8 | 值 0.05 |
| 679408 | `__real@3fd40346e0000000` | `double` | 8 | 值 0.3127000033855438 |
| 679410 | `__real@3fd50e5600000000` | `double` | 8 | 值 0.32899999618530273 |
| 679418 | `__real@3fe47ae140000000` | `double` | 8 | 值 0.6399999856948853 |
| 679420 | `__real@3fd51eb860000000` | `double` | 8 | 值 0.33000001311302185 |
| 679428 | `__real@3fd3333340000000` | `double` | 8 | 值 0.30000001192092896 |
| 679430 | `__real@3fe3333340000000` | `double` | 8 | 值 0.6000000238418579 |
| 679438 | `__real@3fc3333340000000` | `double` | 8 | 值 0.15000000596046448 |
| 679440 | `__real@3faeb851e0000000` | `double` | 8 | 值 0.05999999865889549 |
| 679448 | `__real@3fdd1758e0000000` | `double` | 8 | 值 0.45454999804496765 |
| 679450 | `__real@3f8eb851e0000000` | `double` | 8 | 值 0.014999999664723873 |
| 679458 | `__real@41dfffffffc00000` | `double` | 8 | 值 2147483647.0 |
| 679460 | `__real@4070000000000000` | `double` | 8 | 值 256.0 |
| 679468 | `__real@4070100000000000` | `double` | 8 | 值 257.0 |
| 679470 | `__real@cb189680` | `float` | 4 | 值 -10000000.0 |
| 679474 | `__real@4b189680` | `float` | 4 | 值 10000000.0 |
| 679478 | `__real@40f0000000000000` | `double` | 8 | 值 65536.0 |
| 679480 | `__real@c059000000000000` | `double` | 8 | 值 -100.0 |
| 679488 | `__real@4033000000000000` | `double` | 8 | 值 19.0 |
| 679490 | `__real@405e000000000000` | `double` | 8 | 值 120.0 |
| 679498 | `__real@42c80000` | `float` | 4 | 值 100.0 |
| 67949C | `__real@3c23d70a` | `float` | 4 | 值 0.01 |
| 6794A0 | `__real@3fe8000000000000` | `double` | 8 | 值 0.75 |
| 6794A8 | `__real@3fd0000000000000` | `double` | 8 | 值 0.25 |
| 6794B0 | `__real@358637bd` | `float` | 4 | 值 1e-06 |
| 6794B4 | `__real@447a0000` | `float` | 4 | 值 1000.0 |
| 6794B8 | `__real@bf91df46a0000000` | `double` | 8 | 值 -0.01745329238474369 |
| 6794C0 | `__real@4028000000000000` | `double` | 8 | 值 12.0 |
| 6794C8 | `__real@4044000000000000` | `double` | 8 | 值 40.0 |
| 6794D0 | `__real@402c000000000000` | `double` | 8 | 值 14.0 |
| 6794D8 | `__real@403c000000000000` | `double` | 8 | 值 28.0 |
| 6794E0 | `__real@4039000000000000` | `double` | 8 | 值 25.0 |
| 6794E8 | `__real@403a000000000000` | `double` | 8 | 值 26.0 |
| 6794F0 | `__real@401921fb60000000` | `double` | 8 | 值 6.2831854820251465 |
| 6794F8 | `__real@400921fb60000000` | `double` | 8 | 值 3.1415927410125732 |
| 679500 | `__real@3fe921fb60000000` | `double` | 8 | 值 0.7853981852531433 |
| 679508 | `__real@41a00000` | `float` | 4 | 值 20.0 |
| 679510 | `__real@3fe4ccccc0000000` | `double` | 8 | 值 0.6499999761581421 |
| 679518 | `__real@4082c00000000000` | `double` | 8 | 值 600.0 |
| 679520 | `__real@407b800000000000` | `double` | 8 | 值 440.0 |
| 679528 | `__real@3f400000` | `float` | 4 | 值 0.75 |
| 67952C | `__real@3e800000` | `float` | 4 | 值 0.25 |
| 679530 | `__real@3f847ae140000000` | `double` | 8 | 值 0.009999999776482582 |
| 679538 | `__real@3f7ffffe` | `float` | 4 | 值 0.9999999 |
| 67953C | `__real@3e4ccccd` | `float` | 4 | 值 0.2 |
| 679540 | `__real@3fe999999999999a` | `double` | 8 | 值 0.8 |
| 679548 | `__real@3fb999999999999a` | `double` | 8 | 值 0.1 |
| 679550 | `__real@4047800000000000` | `double` | 8 | 值 47.0 |
| 679558 | `__real@42100000` | `float` | 4 | 值 36 |
| 679560 | `__real@401c000000000000` | `double` | 8 | 值 7.0 |
| 679568 | `__real@c1200000` | `float` | 4 | 值 -10.0 |
| 679570 | `__real@3fe99999a0000000` | `double` | 8 | 值 0.800000011920929 |
| 679578 | `__real@4042000000000000` | `double` | 8 | 值 36.0 |
| 679580 | `__real@4046000000000000` | `double` | 8 | 值 44.0 |
| 679588 | `__real@c1500000` | `float` | 4 | 值 -13 |
| 67958C | `__real@3f428f5c` | `float` | 4 | 值 0.76 |
| 679590 | `__real@4051800000000000` | `double` | 8 | 值 70.0 |
| 679598 | `__real@3f0f5c29` | `float` | 4 | 值 0.56 |
| 67959C | `__real@42200000` | `float` | 4 | 值 40.0 |
| 6795A0 | `__real@4037000000000000` | `double` | 8 | 值 23.0 |
| 6795A8 | `__real@4051000000000000` | `double` | 8 | 值 68.0 |
| 6795B0 | `__real@4026000000000000` | `double` | 8 | 值 11.0 |
| 6795B8 | `__real@42f00000` | `float` | 4 | 值 120.0 |
| 6795BC | `__real@42b40000` | `float` | 4 | 值 90.0 |
| 6795C0 | `__real@3fd9999a` | `float` | 4 | 值 1.7 |
| 6795C4 | `__real@41900000` | `float` | 4 | 值 18 |
| 6795C8 | `__real@3f99999a` | `float` | 4 | 值 1.2 |
| 6795CC | `__real@3e99999a` | `float` | 4 | 值 0.3 |
| 6795D0 | `__real@3fe66666` | `float` | 4 | 值 1.8 |
| 6795D8 | `__real@3ff8000000000000` | `double` | 8 | 值 1.5 |
| 6795E0 | `__real@407f400000000000` | `double` | 8 | 值 500.0 |
| 6795E8 | `__real@408c200000000000` | `double` | 8 | 值 900.0 |
| 6795F0 | `__real@41c80000` | `float` | 4 | 值 25 |
| 6795F8 | `__real@3f50624de0000000` | `double` | 8 | 值 0.0010000000474974513 |
| 679600 | `__real@40e631e000000000` | `double` | 8 | 值 45455.0 |
| 679608 | `__real@3d75c28f` | `float` | 4 | 值 0.06 |
| 67960C | `__real@3e19999a` | `float` | 4 | 值 0.15 |
| 679610 | `__real@3f19999a` | `float` | 4 | 值 0.6 |
| 679614 | `__real@3ea8f5c3` | `float` | 4 | 值 0.33 |
| 679618 | `__real@3f23d70a` | `float` | 4 | 值 0.64 |
| 67961C | `__real@3ea874c9` | `float` | 4 | 值 0.329016 |
| 679620 | `__real@3ea01beb` | `float` | 4 | 值 0.312713 |
| 679628 | `__real@408f400000000000` | `double` | 8 | 值 1000.0 |
| 679630 | `__real@3fd99999a0000000` | `double` | 8 | 值 0.4000000059604645 |
| 679638 | `__real@41c00000` | `float` | 4 | 值 24 |
| 67963C | `__real@3ee66666` | `float` | 4 | 值 0.45 |
| 679640 | `__real@3f28f5c3` | `float` | 4 | 值 0.66 |
| 679644 | `__real@3f2e147b` | `float` | 4 | 值 0.68 |
| 679648 | `__real@3f4a3d71` | `float` | 4 | 值 0.79 |
| 67964C | `__real@3f4f5c29` | `float` | 4 | 值 0.81 |
| 679650 | `__real@3f63d70a` | `float` | 4 | 值 0.89 |
| 679654 | `__real@3f68f5c3` | `float` | 4 | 值 0.91 |
| 679658 | `__real@3fd3333333333333` | `double` | 8 | 值 0.3 |
| 679660 | `__real@3ebd70a4` | `float` | 4 | 值 0.37 |
| 679664 | `__real@3f4ccccd` | `float` | 4 | 值 0.8 |
| 679668 | `__real@3f666666` | `float` | 4 | 值 0.9 |
| 67966C | `__real@3df5c28f` | `float` | 4 | 值 0.12 |
| 679670 | `__real@3e6b851f` | `float` | 4 | 值 0.23 |
| 679674 | `__real@40a00000` | `float` | 4 | 值 5 |
| 679678 | `__real@41200000` | `float` | 4 | 值 10.0 |
| 67967C | `__real@41700000` | `float` | 4 | 值 15 |
| 679680 | `__real@42340000` | `float` | 4 | 值 45 |
| 679684 | `__real@c2180000` | `float` | 4 | 值 -38 |
| 679688 | `__real@c03c000000000000` | `double` | 8 | 值 -28.0 |
| 679690 | `__real@420c0000` | `float` | 4 | 值 35 |
| 679694 | `__real@c2340000` | `float` | 4 | 值 -45 |
| 679698 | `__real@c039000000000000` | `double` | 8 | 值 -25.0 |
| 6796A0 | `__real@400aa3d700000000` | `double` | 8 | 值 3.3299999237060547 |
| 6796A8 | `__real@4043af5ec0000000` | `double` | 8 | 值 39.370079040527344 |
| 6796B0 | `__real@4050000000000000` | `double` | 8 | 值 64.0 |
| 6796B8 | `__real@38aa95a5b7f87a0f` | `double` | 8 | 值 1e-35 |
| 6796C0 | `__real@4202a05f20000000` | `double` | 8 | 值 10000000000.0 |
| 6796C8 | `__real@4733426172c74d82` | `double` | 8 | 值 1e+35 |
| 6796D0 | `__real@c2200000` | `float` | 4 | 值 -40.0 |
| 6796D8 | `__real@3fa99999a0000000` | `double` | 8 | 值 0.05000000074505806 |
| 6796E0 | `__real@3f00002000000000` | `double` | 8 | 值 3.0518509447574615e-05 |
| 6796E8 | `__real@c034000000000000` | `double` | 8 | 值 -20.0 |
| 6796F0 | `__real@41e00000` | `float` | 4 | 值 28 |
| 6796F4 | `__real@41000000` | `float` | 4 | 值 8 |
| 6796F8 | `__real@3feb333333333333` | `double` | 8 | 值 0.85 |
| 679700 | `__real@c4160000` | `float` | 4 | 值 -600.0 |
| 679708 | `__real@404e000000000000` | `double` | 8 | 值 60.0 |
| 679710 | `__real@405d800000000000` | `double` | 8 | 值 118.0 |
| 679718 | `__real@3f40624de0000000` | `double` | 8 | 值 0.0005000000237487257 |
| 679720 | `__real@3a03126f` | `float` | 4 | 值 0.0005 |
| 679728 | `__real@bfc9999998000000` | `double` | 8 | 值 -0.19999999925494194 |
| 679730 | `__real@c079000000000000` | `double` | 8 | 值 -400.0 |
| 679738 | `__real@4089000000000000` | `double` | 8 | 值 800.0 |
| 679740 | `__real@40c90fdb` | `float` | 4 | 值 6.2831855 |
| 679744 | `__real@439d0000` | `float` | 4 | 值 314 |
| 679748 | `__real@41600000` | `float` | 4 | 值 14 |
| 679750 | `__real@3f947ae140000000` | `double` | 8 | 值 0.019999999552965164 |
| 679758 | `__real@3f9eb85200000000` | `double` | 8 | 值 0.030000001192092896 |
| 679760 | `__real@3ca3d70a` | `float` | 4 | 值 0.02 |
| 679768 | `__real@4072c00000000000` | `double` | 8 | 值 300.0 |
| 679770 | `__real@3ef5c28f` | `float` | 4 | 值 0.48 |
| 679774 | `__real@41b80000` | `float` | 4 | 值 23 |
| 679778 | `__real@42820000` | `float` | 4 | 值 65 |
| 67977C | `__real@c1300000` | `float` | 4 | 值 -11 |
| 679780 | `__real@3e6147ae` | `float` | 4 | 值 0.22 |
| 679784 | `__real@3f59999a` | `float` | 4 | 值 0.85 |
| 679788 | `__real@428c0000` | `float` | 4 | 值 70.0 |
| 679790 | `__real@c048000000000000` | `double` | 8 | 值 -48.0 |
| 679798 | `__real@41800000` | `float` | 4 | 值 16 |
| 67979C | `__real@42800000` | `float` | 4 | 值 64 |
| 6797A0 | `__real@4080080000000000` | `double` | 8 | 值 513.0 |
| 6797A8 | `__real@4060200000000000` | `double` | 8 | 值 129.0 |
| 6797B0 | `__real@407f800000000000` | `double` | 8 | 值 504.0 |
| 6797B8 | `__real@4060000000000000` | `double` | 8 | 值 128.0 |
| 6797C0 | `__real@407e600000000000` | `double` | 8 | 值 486.0 |
| 6797C8 | `__real@405f400000000000` | `double` | 8 | 值 125.0 |
| 6797D0 | `__real@3eb33333` | `float` | 4 | 值 0.35 |
| 6797D8 | `__real@3fa1eb8520000000` | `double` | 8 | 值 0.03500000014901161 |
| 6797E0 | `__real@4004000000000000` | `double` | 8 | 值 2.5 |
| 6797E8 | `__real@bff0000000000000` | `double` | 8 | 值 -1.0 |
| 6797F0 | `__real@42180000` | `float` | 4 | 值 38 |
| 6797F8 | `__real@c052c00000000000` | `double` | 8 | 值 -75.0 |
| 679800 | `__real@42480000` | `float` | 4 | 值 50.0 |
| 679808 | `__real@c062c00000000000` | `double` | 8 | 值 -150.0 |
| 679810 | `__real@4053000000000000` | `double` | 8 | 值 76.0 |
| 679818 | `__real@44fa0000` | `float` | 4 | 值 2000.0 |
| 679820 | `__real@4054000000000000` | `double` | 8 | 值 80.0 |
| 679828 | `__real@40800000` | `float` | 4 | 值 4 |
| 679830 | `__real@3fe0083126e978d5` | `double` | 8 | 值 0.501 |
| 679838 | `__real@4072000000000000` | `double` | 8 | 值 288.0 |
| 679840 | `__real@4046800000000000` | `double` | 8 | 值 45.0 |
| 679848 | `__real@4047777780000000` | `double` | 8 | 值 46.93333435058594 |
| 679850 | `__real@4071700000000000` | `double` | 8 | 值 279.0 |
| 679858 | `__real@4041800000000000` | `double` | 8 | 值 35.0 |
| 679860 | `__real@3fa47ae140000000` | `double` | 8 | 值 0.03999999910593033 |
| 679868 | `__real@3f70624de0000000` | `double` | 8 | 值 0.004000000189989805 |
| 679870 | `__real@3f889374c0000000` | `double` | 8 | 值 0.012000000104308128 |
| 679878 | `__real@3f60624de0000000` | `double` | 8 | 值 0.0020000000949949026 |
| 679880 | `__real@3f747ae140000000` | `double` | 8 | 值 0.004999999888241291 |
| 679888 | `__real@405b800000000000` | `double` | 8 | 值 110.0 |
| 679890 | `__real@4062c00000000000` | `double` | 8 | 值 150.0 |
| 679898 | `__real@3fb1111120000000` | `double` | 8 | 值 0.06666667014360428 |
| 6798A0 | `__real@407a900000000000` | `double` | 8 | 值 425.0 |
| 6798A8 | `__real@3fc00000` | `float` | 4 | 值 1.5 |
| 6798AC | `__real@40400000` | `float` | 4 | 值 3 |
| 6798B0 | `__real@3f600000` | `float` | 4 | 值 0.875 |
| 6798B4 | `__real@43a00000` | `float` | 4 | 值 320.0 |
| 6798B8 | `__real@43988000` | `float` | 4 | 值 305 |
| 6798BC | `__real@43910000` | `float` | 4 | 值 290.0 |
| 6798C0 | `__real@437f0000` | `float` | 4 | 值 255 |
| 6798C4 | `__real@c3500000` | `float` | 4 | 值 -208 |
| 6798C8 | `__real@c3420000` | `float` | 4 | 值 -194 |
| 6798CC | `__real@437a0000` | `float` | 4 | 值 250.0 |
| 6798D0 | `__real@c3340000` | `float` | 4 | 值 -180.0 |
| 6798D8 | `__real@3fe1ae1470000000` | `double` | 8 | 值 0.5524999797344208 |
| 6798E0 | `__real@4043800000000000` | `double` | 8 | 值 39.0 |
| 6798E8 | `__real@42aa0000` | `float` | 4 | 值 85 |
| 6798EC | `__real@43be0000` | `float` | 4 | 值 380.0 |
| 6798F0 | `__real@43410000` | `float` | 4 | 值 193 |
| 6798F4 | `__real@41d80000` | `float` | 4 | 值 27 |
| 6798F8 | `__real@434d0000` | `float` | 4 | 值 205 |
| 6798FC | `__real@42680000` | `float` | 4 | 值 58 |
| 679900 | `__real@43340000` | `float` | 4 | 值 180.0 |
| 679908 | `__real@4042800000000000` | `double` | 8 | 值 37.0 |
| 679910 | `__real@3f2b851f` | `float` | 4 | 值 0.67 |
| 679914 | `__real@3e23d70a` | `float` | 4 | 值 0.16 |
| 679918 | `__real@3f1c28f6` | `float` | 4 | 值 0.61 |
| 67991C | `__real@3cf5c28f` | `float` | 4 | 值 0.03 |
| 679920 | `__real@4053800000000000` | `double` | 8 | 值 78.0 |
| 679928 | `__real@3f333333` | `float` | 4 | 值 0.7 |
| 67992C | `__real@bf61307a` | `float` | 4 | 值 -0.87964594 |
| 679930 | `__real@3fb47ae140000000` | `double` | 8 | 值 0.07999999821186066 |
| 679938 | `__real@bfa0d97c` | `float` | 4 | 值 -1.2566371 |
| 67993C | `__real@3dcccccd` | `float` | 4 | 值 0.1 |
| 679940 | `__real@3fc90fdb` | `float` | 4 | 值 1.5707964 |
| 679944 | `__real@41500000` | `float` | 4 | 值 13 |
| 679948 | `__real@be4ccccd` | `float` | 4 | 值 -0.2 |
| 67994C | `__real@bda3d70a` | `float` | 4 | 值 -0.08 |
| 679950 | `__real@407e000000000000` | `double` | 8 | 值 480.0 |
| 679958 | `__real@4050c00000000000` | `double` | 8 | 值 67.0 |
| 679960 | `__real@4055000000000000` | `double` | 8 | 值 84.0 |
| 679968 | `__real@403f000000000000` | `double` | 8 | 值 31.0 |
| 679970 | `__real@4035000000000000` | `double` | 8 | 值 21.0 |
| 679978 | `__real@3deb851f` | `float` | 4 | 值 0.115 |
| 679980 | `__real@405c400000000000` | `double` | 8 | 值 113.0 |
| 679988 | `__real@41100000` | `float` | 4 | 值 9 |
| 67998C | `__real@432a0000` | `float` | 4 | 值 170.0 |
| 679990 | `__real@40551eb8` | `float` | 4 | 值 3.33 |
| 679994 | `__real@c0551eb8` | `float` | 4 | 值 -3.33 |
| 679998 | `__real@3fe0c15240000000` | `double` | 8 | 值 0.5235987901687622 |
| 6799A0 | `__real@3f0b851f` | `float` | 4 | 值 0.545 |
| 6799A4 | `__real@44228000` | `float` | 4 | 值 650.0 |
| 6799A8 | `__real@bf000000` | `float` | 4 | 值 -0.5 |
| 6799B0 | `__real@406f600000000000` | `double` | 8 | 值 251.0 |
| 6799B8 | `__real@3fee147ae0000000` | `double` | 8 | 值 0.9399999976158142 |
| 6799C0 | `__real@43480000` | `float` | 4 | 值 200.0 |
| 6799C4 | `__real@3fcccccd` | `float` | 4 | 值 1.6 |
| 6799C8 | `__real@3fb33333` | `float` | 4 | 值 1.4 |
| 6799D0 | `__real@404c800000000000` | `double` | 8 | 值 57.0 |
| 6799D8 | `__real@3fa66666` | `float` | 4 | 值 1.3 |
| 6799DC | `__real@42600000` | `float` | 4 | 值 56 |
| 6799E0 | `__real@c2040000` | `float` | 4 | 值 -33 |
| 6799E4 | `__real@428e0000` | `float` | 4 | 值 71 |
| 6799E8 | `__real@c1000000` | `float` | 4 | 值 -8 |
| 6799EC | `__real@42580000` | `float` | 4 | 值 54 |
| 6799F0 | `__real@42380000` | `float` | 4 | 值 46 |
| 6799F4 | `__real@c0800000` | `float` | 4 | 值 -4 |
| 6799F8 | `__real@42640000` | `float` | 4 | 值 57 |
| 6799FC | `__real@c1a80000` | `float` | 4 | 值 -21 |
| 679A00 | `__real@425c0000` | `float` | 4 | 值 55 |
| 679A04 | `__real@c1100000` | `float` | 4 | 值 -9 |
| 679A08 | `__real@423c0000` | `float` | 4 | 值 47 |
| 679A0C | `__real@42500000` | `float` | 4 | 值 52 |
| 679A10 | `__real@c0e00000` | `float` | 4 | 值 -7 |
| 679A14 | `__real@42280000` | `float` | 4 | 值 42 |
| 679A18 | `__real@4049800000000000` | `double` | 8 | 值 51.0 |
| 679A20 | `__real@424c0000` | `float` | 4 | 值 51 |
| 679A24 | `__real@c0400000` | `float` | 4 | 值 -3 |
| 679A28 | `__real@404f800000000000` | `double` | 8 | 值 63.0 |
| 679A30 | `__real@3ee147ae` | `float` | 4 | 值 0.44 |
| 679A38 | `__real@4052c00000000000` | `double` | 8 | 值 75.0 |
| 679A40 | `__real@c010000000000000` | `double` | 8 | 值 -4.0 |
| 679A48 | `__real@440d4000` | `float` | 4 | 值 565 |
| 679A4C | `__real@43b40000` | `float` | 4 | 值 360.0 |
| 679A50 | `__real@4040800000000000` | `double` | 8 | 值 33.0 |
| 679A58 | `__real@4064200000000000` | `double` | 8 | 值 161.0 |
| 679A60 | `__real@4057000000000000` | `double` | 8 | 值 92.0 |
| 679A68 | `__real@3fb99999a0000000` | `double` | 8 | 值 0.10000000149011612 |
| 679A70 | `__real@3ff6666666000000` | `double` | 8 | 值 1.3999999985098839 |
| 679A78 | `__real@c09db00000000000` | `double` | 8 | 值 -1900.0 |
| 679A80 | `__real@403b000000000000` | `double` | 8 | 值 27.0 |
| 679A88 | `__real@403d000000000000` | `double` | 8 | 值 29.0 |
| 679A90 | `__real@41d00000` | `float` | 4 | 值 26 |
| 679A94 | `__real@42140000` | `float` | 4 | 值 37 |
| 679A98 | `__real@429c0000` | `float` | 4 | 值 78 |
| 679A9C | `__real@41980000` | `float` | 4 | 值 19 |
| 679AA0 | `__real@404e800000000000` | `double` | 8 | 值 61.0 |
| 679AA8 | `__real@42700000` | `float` | 4 | 值 60.0 |
| 679AAC | `__real@41b00000` | `float` | 4 | 值 22 |
| 679AB0 | `__real@c4030000` | `float` | 4 | 值 -524 |
| 679AB4 | `__real@c2b00000` | `float` | 4 | 值 -88 |
| 679AB8 | `__real@42900000` | `float` | 4 | 值 72 |
| 679AC0 | `__real@4050400000000000` | `double` | 8 | 值 65.0 |
| 679AC8 | `__real@c28c0000` | `float` | 4 | 值 -70.0 |
| 679AD0 | `__real@40b7700000000000` | `double` | 8 | 值 6000.0 |
| 679AD8 | `__real@42f80000` | `float` | 4 | 值 124 |
| 679ADC | `__real@43808000` | `float` | 4 | 值 257 |
| 679AE0 | `__real@42780000` | `float` | 4 | 值 62 |
| 679AE4 | `__real@43858000` | `float` | 4 | 值 267 |
| 679AE8 | `__real@42f20000` | `float` | 4 | 值 121 |
| 679AEC | `__real@43860000` | `float` | 4 | 值 268 |
| 679AF0 | `__real@438c8000` | `float` | 4 | 值 281 |
| 679AF4 | `__real@429a0000` | `float` | 4 | 值 77 |
| 679AF8 | `__real@43020000` | `float` | 4 | 值 130.0 |
| 679AFC | `__real@43940000` | `float` | 4 | 值 296 |
| 679B00 | `__real@439c0000` | `float` | 4 | 值 312 |
| 679B04 | `__real@42fa0000` | `float` | 4 | 值 125 |
| 679B08 | `__real@43a40000` | `float` | 4 | 值 328 |
| 679B0C | `__real@40e00000` | `float` | 4 | 值 7 |
| 679B10 | `__real@c35c0000` | `float` | 4 | 值 -220.0 |
| 679B14 | `__real@c1c80000` | `float` | 4 | 值 -25 |
| 679B18 | `__real@44338000` | `float` | 4 | 值 718 |
| 679B1C | `__real@3f7d70a4` | `float` | 4 | 值 0.99 |
| 679B20 | `__real@407c200000000000` | `double` | 8 | 值 450.0 |
| 679B28 | `__real@3eccccce` | `float` | 4 | 值 0.40000004 |
| 679B30 | `__real@4072200000000000` | `double` | 8 | 值 290.0 |
| 679B38 | `__real@3fe6666660000000` | `double` | 8 | 值 0.699999988079071 |
| 679B40 | `__real@3f000001` | `float` | 4 | 值 0.50000006 |
| 679B48 | `__real@4056800000000000` | `double` | 8 | 值 90.0 |
| 679B50 | `__real@43160000` | `float` | 4 | 值 150.0 |
| 679B54 | `__real@442f0000` | `float` | 4 | 值 700.0 |
| 679B58 | `__real@4077900000000000` | `double` | 8 | 值 377.0 |
| 679B60 | `__real@3fecccccc0000000` | `double` | 8 | 值 0.8999999761581421 |
| 679B68 | `__real@3e4cccd0` | `float` | 4 | 值 0.20000005 |
| 679B6C | `__real@3f199999` | `float` | 4 | 值 0.59999996 |
| 679B70 | `__real@4087700000000000` | `double` | 8 | 值 750.0 |
| 679B78 | `__real@c2a80000` | `float` | 4 | 值 -84 |
| 679B7C | `__real@43e38000` | `float` | 4 | 值 455 |
| 679B80 | `__real@44098000` | `float` | 4 | 值 550.0 |
| 679B88 | `__real@4045000000000000` | `double` | 8 | 值 42.0 |
| 679B90 | `__real@c1600000` | `float` | 4 | 值 -14 |
| 679B98 | `__real@4058400000000000` | `double` | 8 | 值 97.0 |
| 679BA0 | `__real@c2f00000` | `float` | 4 | 值 -120.0 |
| 679BA8 | `__real@4057800000000000` | `double` | 8 | 值 94.0 |
| 679BB0 | `__real@3efae148` | `float` | 4 | 值 0.49 |
| 679BB8 | `__real@404a800000000000` | `double` | 8 | 值 53.0 |
| 679BC0 | `__real@404c000000000000` | `double` | 8 | 值 56.0 |
| 679BC8 | `__real@3ff6666660000000` | `double` | 8 | 值 1.399999976158142 |
| 679BD0 | `__real@c1a00000` | `float` | 4 | 值 -20.0 |
| 679BD8 | `__real@bfc9999980000000` | `double` | 8 | 值 -0.19999998807907104 |
| 679BE0 | `__real@c051800000000000` | `double` | 8 | 值 -70.0 |
| 679BE8 | `__real@4060800000000000` | `double` | 8 | 值 132.0 |
| 679BF0 | `__real@c1e00000` | `float` | 4 | 值 -28 |
| 679BF4 | `__real@44250000` | `float` | 4 | 值 660.0 |
| 679BF8 | `__real@c3200000` | `float` | 4 | 值 -160.0 |
| 679BFC | `__real@43ca8000` | `float` | 4 | 值 405 |
| 679C00 | `__real@42cc0000` | `float` | 4 | 值 102 |
| 679C04 | `__real@43ce0000` | `float` | 4 | 值 412 |
| 679C08 | `__real@43de8000` | `float` | 4 | 值 445 |
| 679C0C | `__real@43c48000` | `float` | 4 | 值 393 |
| 679C10 | `__real@4162d0d440000000` | `double` | 8 | 值 9864866.0 |
| 679C18 | `__real@4165cf35c0000000` | `double` | 8 | 值 11434414.0 |
| 679C20 | `__real@416805a9c0000000` | `double` | 8 | 值 12594510.0 |
| 679C28 | `__real@406b000000000000` | `double` | 8 | 值 216.0 |
| 679C30 | `__real@416899c3c0000000` | `double` | 8 | 值 12897822.0 |
| 679C38 | `__real@406e000000000000` | `double` | 8 | 值 240.0 |
| 679C40 | `__real@41532c9080000000` | `double` | 8 | 值 5026370.0 |
| 679C48 | `__real@4159270300000000` | `double` | 8 | 值 6593548.0 |
| 679C50 | `__real@405f000000000000` | `double` | 8 | 值 124.0 |
| 679C58 | `__real@415c3bfb80000000` | `double` | 8 | 值 7401454.0 |
| 679C60 | `__real@4067800000000000` | `double` | 8 | 值 188.0 |
| 679C68 | `__real@433c0000` | `float` | 4 | 值 188 |
| 679C70 | `__real@415f209a80000000` | `double` | 8 | 值 8159850.0 |
| 679C78 | `__real@406f000000000000` | `double` | 8 | 值 248.0 |
| 679C80 | `__real@41614c47c0000000` | `double` | 8 | 值 9069118.0 |
| 679C88 | `__real@4074000000000000` | `double` | 8 | 值 320.0 |
| 679C90 | `__real@4138784e00000000` | `double` | 8 | 值 1603662.0 |
| 679C98 | `__real@43000000` | `float` | 4 | 值 128 |
| 679CA0 | `__real@413b8d7800000000` | `double` | 8 | 值 1805688.0 |
| 679CA8 | `__real@4062000000000000` | `double` | 8 | 值 144.0 |
| 679CB0 | `__real@43100000` | `float` | 4 | 值 144 |
| 679CB8 | `__real@414a1b2200000000` | `double` | 8 | 值 3421764.0 |
| 679CC0 | `__real@4071000000000000` | `double` | 8 | 值 272.0 |
| 679CC8 | `__real@43880000` | `float` | 4 | 值 272 |
| 679CD0 | `__real@414d301700000000` | `double` | 8 | 值 3825710.0 |
| 679CD8 | `__real@4073000000000000` | `double` | 8 | 值 304.0 |
| 679CE0 | `__real@43980000` | `float` | 4 | 值 304 |
| 679CE8 | `__real@4150546880000000` | `double` | 8 | 值 4280738.0 |
| 679CF0 | `__real@4075400000000000` | `double` | 8 | 值 340.0 |
| 679CF8 | `__real@43aa0000` | `float` | 4 | 值 340.0 |
| 679D00 | `__real@4151adda80000000` | `double` | 8 | 值 4634474.0 |
| 679D08 | `__real@4077000000000000` | `double` | 8 | 值 368.0 |
| 679D10 | `__real@43b80000` | `float` | 4 | 值 368 |
| 679D18 | `__real@40c7b70000000000` | `double` | 8 | 值 12142.0 |
| 679D20 | `__real@44548000` | `float` | 4 | 值 850.0 |
| 679D24 | `__real@43f28000` | `float` | 4 | 值 485 |
| 679D28 | `__real@43fc8000` | `float` | 4 | 值 505 |
| 679D2C | `__real@c2480000` | `float` | 4 | 值 -50.0 |
| 679D30 | `__real@406ee00000000000` | `double` | 8 | 值 247.0 |
| 679D38 | `__real@406e600000000000` | `double` | 8 | 值 243.0 |
| 679D40 | `__real@406de00000000000` | `double` | 8 | 值 239.0 |
| 679D48 | `__real@406d600000000000` | `double` | 8 | 值 235.0 |
| 679D50 | `__real@406ce00000000000` | `double` | 8 | 值 231.0 |
| 679D58 | `__real@406c600000000000` | `double` | 8 | 值 227.0 |
| 679D60 | `__real@406be00000000000` | `double` | 8 | 值 223.0 |
| 679D68 | `__real@406b600000000000` | `double` | 8 | 值 219.0 |
| 679D70 | `__real@405ec00000000000` | `double` | 8 | 值 123.0 |
| 679D78 | `__real@405e400000000000` | `double` | 8 | 值 121.0 |
| 679D80 | `__real@405dc00000000000` | `double` | 8 | 值 119.0 |
| 679D88 | `__real@405cc00000000000` | `double` | 8 | 值 115.0 |
| 679D90 | `__real@405bc00000000000` | `double` | 8 | 值 111.0 |
| 679D98 | `__real@43660000` | `float` | 4 | 值 230.0 |
| 679DA0 | `__real@408ac00000000000` | `double` | 8 | 值 856.0 |
| 679DA8 | `__real@4075600000000000` | `double` | 8 | 值 342.0 |
| 679DB0 | `__real@44298000` | `float` | 4 | 值 678 |
| 679DB4 | `__real@43b00000` | `float` | 4 | 值 352 |
| 679DB8 | `__real@4074cc0000000000` | `double` | 8 | 值 332.75 |
| 679DC0 | `__real@406e700000000000` | `double` | 8 | 值 243.5 |
| 679DC8 | `__real@406df00000000000` | `double` | 8 | 值 239.5 |
| 679DD0 | `__real@406d700000000000` | `double` | 8 | 值 235.5 |
| 679DD8 | `__real@406cf00000000000` | `double` | 8 | 值 231.5 |
| 679DE0 | `__real@406c700000000000` | `double` | 8 | 值 227.5 |
| 679DE8 | `__real@406bf00000000000` | `double` | 8 | 值 223.5 |
| 679DF0 | `__real@406b700000000000` | `double` | 8 | 值 219.5 |
| 679DF8 | `__real@406af00000000000` | `double` | 8 | 值 215.5 |
| 679E00 | `__real@406a700000000000` | `double` | 8 | 值 211.5 |
| 679E08 | `__real@4069f00000000000` | `double` | 8 | 值 207.5 |
| 679E10 | `__real@4069700000000000` | `double` | 8 | 值 203.5 |
| 679E18 | `__real@4068f00000000000` | `double` | 8 | 值 199.5 |
| 679E20 | `__real@4068700000000000` | `double` | 8 | 值 195.5 |
| 679E28 | `__real@4067f00000000000` | `double` | 8 | 值 191.5 |
| 679E30 | `__real@4067700000000000` | `double` | 8 | 值 187.5 |
| 679E38 | `__real@4066f00000000000` | `double` | 8 | 值 183.5 |
| 679E40 | `__real@4066700000000000` | `double` | 8 | 值 179.5 |
| 679E48 | `__real@4065f00000000000` | `double` | 8 | 值 175.5 |
| 679E50 | `__real@4065700000000000` | `double` | 8 | 值 171.5 |
| 679E58 | `__real@4064f00000000000` | `double` | 8 | 值 167.5 |
| 679E60 | `__real@4064700000000000` | `double` | 8 | 值 163.5 |
| 679E68 | `__real@4063f00000000000` | `double` | 8 | 值 159.5 |
| 679E70 | `__real@4063700000000000` | `double` | 8 | 值 155.5 |
| 679E78 | `__real@4062f00000000000` | `double` | 8 | 值 151.5 |
| 679E80 | `__real@4062700000000000` | `double` | 8 | 值 147.5 |
| 679E88 | `__real@4061f00000000000` | `double` | 8 | 值 143.5 |
| 679E90 | `__real@4061700000000000` | `double` | 8 | 值 139.5 |
| 679E98 | `__real@4060f00000000000` | `double` | 8 | 值 135.5 |
| 679EA0 | `__real@4060700000000000` | `double` | 8 | 值 131.5 |
| 679EA8 | `__real@405fe00000000000` | `double` | 8 | 值 127.5 |
| 679EB0 | `__real@405f600000000000` | `double` | 8 | 值 125.5 |
| 679EB8 | `__real@405ee00000000000` | `double` | 8 | 值 123.5 |
| 679EC0 | `__real@405e600000000000` | `double` | 8 | 值 121.5 |
| 679EC8 | `__real@405de00000000000` | `double` | 8 | 值 119.5 |
| 679ED0 | `__real@405ce00000000000` | `double` | 8 | 值 115.5 |
| 679ED8 | `__real@405be00000000000` | `double` | 8 | 值 111.5 |
| 679EE0 | `__real@405c000000000000` | `double` | 8 | 值 112.0 |
| 679EE8 | `__real@4075000000000000` | `double` | 8 | 值 336.0 |
| 679EF0 | `__real@4074a00000000000` | `double` | 8 | 值 330.0 |
| 679EF8 | `__real@4061100000000000` | `double` | 8 | 值 136.5 |
| 679F00 | `__real@43c80000` | `float` | 4 | 值 400.0 |
| 679F04 | `__real@43960000` | `float` | 4 | 值 300.0 |
| 679F08 | `__real@4061c00000000000` | `double` | 8 | 值 142.0 |
| 679F10 | `__real@4061800000000000` | `double` | 8 | 值 140.0 |
| 679F18 | `__real@4061400000000000` | `double` | 8 | 值 138.0 |
| 679F20 | `__real@4061000000000000` | `double` | 8 | 值 136.0 |
| 679F28 | `__real@4060c00000000000` | `double` | 8 | 值 134.0 |
| 679F30 | `__real@4060400000000000` | `double` | 8 | 值 130.0 |
| 679F38 | `__real@c3160000` | `float` | 4 | 值 -150.0 |
| 679F3C | `__real@42080000` | `float` | 4 | 值 34 |
| 679F40 | `__real@421c0000` | `float` | 4 | 值 39 |
| 679F44 | `__real@43e68000` | `float` | 4 | 值 461 |
| 679F48 | `__real@4055400000000000` | `double` | 8 | 值 85.0 |
| 679F50 | `__real@c2440000` | `float` | 4 | 值 -49 |
| 679F54 | `__real@c2820000` | `float` | 4 | 值 -65 |
| 679F58 | `__real@c1b00000` | `float` | 4 | 值 -22 |
| 679F5C | `__real@41a80000` | `float` | 4 | 值 21 |
| 679F60 | `__real@c1700000` | `float` | 4 | 值 -15 |
| 679F64 | `__real@c20c0000` | `float` | 4 | 值 -35 |
| 679F68 | `__real@4075e00000000000` | `double` | 8 | 值 350.0 |
| 679F70 | `__real@3ff028f5c0000000` | `double` | 8 | 值 1.0099999904632568 |
| 679F78 | `__real@3fefae1480000000` | `double` | 8 | 值 0.9900000095367432 |
| 679F80 | `__real@3f8147ae` | `float` | 4 | 值 1.01 |
| 679F88 | `__real@3ffcccccc0000000` | `double` | 8 | 值 1.7999999523162842 |
| 679F90 | `__real@c1880000` | `float` | 4 | 值 -17 |
| 679F94 | `__real@c0a00000` | `float` | 4 | 值 -5 |
| 679F98 | `__real@c1400000` | `float` | 4 | 值 -12 |
| 679F9C | `__real@41880000` | `float` | 4 | 值 17 |
| 679FA0 | `__real@3e851eb8` | `float` | 4 | 值 0.26 |
| 679FA4 | `__real@3f0ccccd` | `float` | 4 | 值 0.55 |
| 679FA8 | `__real@42400000` | `float` | 4 | 值 48 |
| 679FB0 | `__real@4052000000000000` | `double` | 8 | 值 72.0 |
| 679FB8 | `__real@4090a40000000000` | `double` | 8 | 值 1065.0 |
| 679FC0 | `__real@43af0000` | `float` | 4 | 值 350.0 |
| 679FC4 | `__real@43010000` | `float` | 4 | 值 129 |
| 679FC8 | `__real@3f733333` | `float` | 4 | 值 0.95 |
| 679FCC | `__real@3f8ccccd` | `float` | 4 | 值 1.1 |
| 679FD0 | `__real@4078600000000000` | `double` | 8 | 值 390.0 |
| 679FD8 | `__real@4065500000000000` | `double` | 8 | 值 170.5 |
| 679FE0 | `__real@42cd0000` | `float` | 4 | 值 102.5 |
| 679FE4 | `__real@44160000` | `float` | 4 | 值 600.0 |
| 679FE8 | `__real@43e10000` | `float` | 4 | 值 450.0 |
| 679FF0 | `__real@406b800000000000` | `double` | 8 | 值 220.0 |
| 679FF8 | `__real@406b200000000000` | `double` | 8 | 值 217.0 |
| 67A000 | `__real@406b400000000000` | `double` | 8 | 值 218.0 |
| 67A008 | `__real@4067600000000000` | `double` | 8 | 值 187.0 |
| 67A010 | `__real@4067a00000000000` | `double` | 8 | 值 189.0 |
| 67A018 | `__real@406f200000000000` | `double` | 8 | 值 249.0 |
| 67A020 | `__real@4075300000000000` | `double` | 8 | 值 339.0 |
| 67A028 | `__real@4073100000000000` | `double` | 8 | 值 305.0 |
| 67A030 | `__real@4070c00000000000` | `double` | 8 | 值 268.0 |
| 67A038 | `__real@4069600000000000` | `double` | 8 | 值 203.0 |
| 67A040 | `__real@438b0000` | `float` | 4 | 值 278 |
| 67A048 | `__real@4070400000000000` | `double` | 8 | 值 260.0 |
| 67A050 | `__real@4076800000000000` | `double` | 8 | 值 360.0 |
| 67A058 | `__real@4050800000000000` | `double` | 8 | 值 66.0 |
| 67A060 | `__real@3fc9999a00000000` | `double` | 8 | 值 0.20000004768371582 |
| 67A068 | `__real@c041800000000000` | `double` | 8 | 值 -35.0 |
| 67A070 | `__real@43a28000` | `float` | 4 | 值 325 |
| 67A074 | `__real@c3f00000` | `float` | 4 | 值 -480.0 |
| 67A078 | `__real@c1f00000` | `float` | 4 | 值 -30.0 |
| 67A080 | `__real@3f9eb851e0000000` | `double` | 8 | 值 0.029999999329447746 |
| 67A088 | `__real@bfd99999a0000000` | `double` | 8 | 值 -0.4000000059604645 |
| 67A090 | `__real@3fb70a3d80000000` | `double` | 8 | 值 0.09000000357627869 |
| 67A098 | `__real@3fee666660000000` | `double` | 8 | 值 0.949999988079071 |
| 67A0A0 | `__real@43750000` | `float` | 4 | 值 245 |
| 67A0A4 | `__real@443b8000` | `float` | 4 | 值 750.0 |
| 67A0A8 | `__real@c008000000000000` | `double` | 8 | 值 -3.0 |
| 67A0B0 | `__real@bffb333340000000` | `double` | 8 | 值 -1.7000000476837158 |
| 67A0B8 | `__real@42a00000` | `float` | 4 | 值 80.0 |
| 67A0BC | `__real@3ecccccc` | `float` | 4 | 值 0.39999998 |
| 67A0C0 | `__real@4062200000000000` | `double` | 8 | 值 145.0 |
| 67A0C8 | `__real@4041000000000000` | `double` | 8 | 值 34.0 |
| 67A0D0 | `__real@4051400000000000` | `double` | 8 | 值 69.0 |
| 67A0D8 | `__real@bf4ccccd` | `float` | 4 | 值 -0.8 |
| 67A0DC | `__real@43eb8000` | `float` | 4 | 值 471 |
| 67A0E0 | `__real@407cd00000000000` | `double` | 8 | 值 461.0 |
| 67A0E8 | `__real@c028000000000000` | `double` | 8 | 值 -12.0 |
| 67A0F0 | `__real@4051c00000000000` | `double` | 8 | 值 71.0 |
| 67A0F8 | `__real@3e2e147b` | `float` | 4 | 值 0.17 |
| 67A0FC | `__real@3ed70a3d` | `float` | 4 | 值 0.42 |
| 67A100 | `__real@3f547ae1` | `float` | 4 | 值 0.83 |
| 67A104 | `__real@3f07ae14` | `float` | 4 | 值 0.53 |
| 67A108 | `__real@3ec28f5c` | `float` | 4 | 值 0.38 |
| 67A10C | `__real@3e0f5c29` | `float` | 4 | 值 0.14 |
| 67A110 | `__real@bf400000` | `float` | 4 | 值 -0.75 |
| 67A114 | `__real@44480000` | `float` | 4 | 值 800.0 |
| 67A118 | `__real@445c0000` | `float` | 4 | 值 880.0 |
| 67A11C | `__real@40b00000` | `float` | 4 | 值 5.5 |
| 67A120 | `__real@430c0000` | `float` | 4 | 值 140.0 |
| 67A128 | `__real@c049000000000000` | `double` | 8 | 值 -50.0 |
| 67A130 | `__real@44340000` | `float` | 4 | 值 720.0 |
| 67A138 | `__real@4065e00000000000` | `double` | 8 | 值 175.0 |
| 67A140 | `__real@4080e00000000000` | `double` | 8 | 值 540.0 |
| 67A148 | `__real@405c800000000000` | `double` | 8 | 值 114.0 |
| 67A150 | `__real@c22c0000` | `float` | 4 | 值 -43 |
| 67A154 | `__real@43f00000` | `float` | 4 | 值 480.0 |
| 67A158 | `__real@448a2000` | `float` | 4 | 值 1105 |
| 67A160 | `__real@408db00000000000` | `double` | 8 | 值 950.0 |
| 67A168 | `__real@c061800000000000` | `double` | 8 | 值 -140.0 |
| 67A170 | `__real@432f0000` | `float` | 4 | 值 175 |
| 67A174 | `__real@440bc000` | `float` | 4 | 值 559 |
| 67A178 | `__real@404b800000000000` | `double` | 8 | 值 55.0 |
| 67A180 | `__real@44068000` | `float` | 4 | 值 538 |
| 67A184 | `__real@431e0000` | `float` | 4 | 值 158 |
| 67A188 | `__real@44108000` | `float` | 4 | 值 578 |
| 67A18C | `__real@3f6e147b` | `float` | 4 | 值 0.93 |
| 67A190 | `__real@3f147ae1` | `float` | 4 | 值 0.58 |
| 67A194 | `__real@3e428f5c` | `float` | 4 | 值 0.19 |
| 67A198 | `__real@3f451eb8` | `float` | 4 | 值 0.77 |
| 67A19C | `__real@3f35c28f` | `float` | 4 | 值 0.71 |
| 67A1A0 | `__real@3f49ba5e` | `float` | 4 | 值 0.788 |
| 67A1A4 | `__real@3f5c28f6` | `float` | 4 | 值 0.86 |
| 67A1A8 | `__real@3f1eb852` | `float` | 4 | 值 0.62 |
| 67A1AC | `__real@3f570a3d` | `float` | 4 | 值 0.84 |
| 67A1B0 | `__real@3f2147ae` | `float` | 4 | 值 0.63 |
| 67A1B4 | `__real@3f051eb8` | `float` | 4 | 值 0.52 |
| 67A1B8 | `__real@3f7ae148` | `float` | 4 | 值 0.98 |
| 67A1C0 | `__real@4052400000000000` | `double` | 8 | 值 73.0 |
| 67A1C8 | `__real@44138000` | `float` | 4 | 值 590.0 |
| 67A1CC | `__real@442c8000` | `float` | 4 | 值 690.0 |
| 67A1D0 | `__real@44300000` | `float` | 4 | 值 704 |
| 67A1D4 | `__real@44200000` | `float` | 4 | 值 640.0 |
| 67A1D8 | `__real@43fa0000` | `float` | 4 | 值 500.0 |
| 67A1DC | `__real@44070000` | `float` | 4 | 值 540.0 |
| 67A1E0 | `__real@44110000` | `float` | 4 | 值 580.0 |
| 67A1E4 | `__real@44278000` | `float` | 4 | 值 670.0 |
| 67A1E8 | `__real@44430000` | `float` | 4 | 值 780.0 |
| 67A1EC | `__real@442a0000` | `float` | 4 | 值 680.0 |
| 67A1F0 | `__real@43e60000` | `float` | 4 | 值 460.0 |
| 67A1F4 | `__real@44390000` | `float` | 4 | 值 740.0 |
| 67A1F8 | `__real@44368000` | `float` | 4 | 值 730.0 |
| 67A1FC | `__real@44170000` | `float` | 4 | 值 604 |
| 67A200 | `__real@444a8000` | `float` | 4 | 值 810.0 |
| 67A204 | `__real@43a20000` | `float` | 4 | 值 324 |
| 67A208 | `__real@4409c000` | `float` | 4 | 值 551 |
| 67A20C | `__real@42000000` | `float` | 4 | 值 32 |
| 67A210 | `__real@434b0000` | `float` | 4 | 值 203 |
| 67A214 | `__real@c3460000` | `float` | 4 | 值 -198 |
| 67A218 | `__real@43e58000` | `float` | 4 | 值 459 |
| 67A21C | `__real@43760000` | `float` | 4 | 值 246 |
| 67A220 | `__real@42de0000` | `float` | 4 | 值 111 |
| 67A224 | `__real@c2cc0000` | `float` | 4 | 值 -102 |
| 67A228 | `__real@43ae0000` | `float` | 4 | 值 348 |
| 67A22C | `__real@43570000` | `float` | 4 | 值 215 |
| 67A230 | `__real@4405c000` | `float` | 4 | 值 535 |
| 67A234 | `__real@44408000` | `float` | 4 | 值 770.0 |
| 67A238 | `__real@43820000` | `float` | 4 | 值 260.0 |
| 67A23C | `__real@40200000` | `float` | 4 | 值 2.5 |
| 67A240 | `__real@4064000000000000` | `double` | 8 | 值 160.0 |
| 67A248 | `__real@4061600000000000` | `double` | 8 | 值 139.0 |
| 67A250 | `__real@44140000` | `float` | 4 | 值 592 |
| 67A254 | `__real@43700000` | `float` | 4 | 值 240.0 |
| 67A258 | `__real@42440000` | `float` | 4 | 值 49 |
| 67A25C | `__real@42b80000` | `float` | 4 | 值 92 |
| 67A260 | `__real@43c18000` | `float` | 4 | 值 387 |
| 67A268 | `__real@408a900000000000` | `double` | 8 | 值 850.0 |
| 67A270 | `__real@40490fdb` | `float` | 4 | 值 3.1415927 |
| 67A274 | `__real@c1c00000` | `float` | 4 | 值 -24 |
| 67A278 | `__real@4036000000000000` | `double` | 8 | 值 22.0 |
| 67A280 | `__real@404a000000000000` | `double` | 8 | 值 52.0 |
| 67A288 | `__real@4043000000000000` | `double` | 8 | 值 38.0 |
| 67A290 | `__real@4085e00000000000` | `double` | 8 | 值 700.0 |
| 67A298 | `__real@3a83126f` | `float` | 4 | 值 0.001 |
| 67A29C | `__real@428a0000` | `float` | 4 | 值 69 |
| 67A2A0 | `__real@3fef0a3d80000000` | `double` | 8 | 值 0.9700000286102295 |
| 67A2A8 | `__real@bfe6666680000000` | `double` | 8 | 值 -0.7000000476837158 |
| 67A2B0 | `__real@42b00000` | `float` | 4 | 值 88 |
| 67A2B8 | `__real@4060a00000000000` | `double` | 8 | 值 133.0 |
| 67A2C0 | `__real@c30c0000` | `float` | 4 | 值 -140.0 |
| 67A2C4 | `__real@3f3d70a4` | `float` | 4 | 值 0.74 |
| 67A2C8 | `__real@44bb8000` | `float` | 4 | 值 1500.0 |
| 67A2CC | `__real@c2700000` | `float` | 4 | 值 -60.0 |
| 67A2D0 | `__real@c2000000` | `float` | 4 | 值 -32 |
| 67A2D4 | `__real@bfc90fdb` | `float` | 4 | 值 -1.5707964 |
| 67A2D8 | `__real@c42f0000` | `float` | 4 | 值 -700.0 |
| 67A2DC | `__real@45224000` | `float` | 4 | 值 2596 |
| 67A2E0 | `__real@3e75c28f` | `float` | 4 | 值 0.24 |
| 67A2E4 | `__real@43a70000` | `float` | 4 | 值 334 |
| 67A2E8 | `__real@43dc8000` | `float` | 4 | 值 441 |
| 67A2EC | `__real@43800000` | `float` | 4 | 值 256 |
| 67A2F0 | `__real@44100000` | `float` | 4 | 值 576 |
| 67A2F4 | `__real@43e50000` | `float` | 4 | 值 458 |
| 67A2F8 | `__real@44210000` | `float` | 4 | 值 644 |
| 67A2FC | `__real@43ea8000` | `float` | 4 | 值 469 |
| 67A300 | `__real@43f70000` | `float` | 4 | 值 494 |
| 67A304 | `__real@43d90000` | `float` | 4 | 值 434 |
| 67A308 | `__real@4044800000000000` | `double` | 8 | 值 41.0 |
| 67A310 | `__real@43fd0000` | `float` | 4 | 值 506 |
| 67A314 | `__real@43ff8000` | `float` | 4 | 值 511 |
| 67A318 | `__real@406c200000000000` | `double` | 8 | 值 225.0 |
| 67A320 | `__real@3fecfdf3c0000000` | `double` | 8 | 值 0.906000018119812 |
| 67A328 | `__real@3fe70a3d80000000` | `double` | 8 | 值 0.7200000286102295 |
| 67A330 | `__real@3fe147ae20000000` | `double` | 8 | 值 0.5400000214576721 |
| 67A338 | `__real@3fd47ae140000000` | `double` | 8 | 值 0.3199999928474426 |
| 67A340 | `__real@3fbc28f5c0000000` | `double` | 8 | 值 0.10999999940395355 |
| 67A348 | `__real@38d1b717` | `float` | 4 | 值 0.0001 |
| 67A34C | `__real@3727c5ac` | `float` | 4 | 值 1e-05 |
| 67A350 | `__real@453b8000` | `float` | 4 | 值 3000.0 |
| 67A358 | `__real@3ff19999a0000000` | `double` | 8 | 值 1.100000023841858 |
| 67A360 | `__real@c069000000000000` | `double` | 8 | 值 -200.0 |
| 67A368 | `__real@43938000` | `float` | 4 | 值 295 |
