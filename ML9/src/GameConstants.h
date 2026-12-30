#pragma once

// 用巨集：1051 只有 67A270 一份 40490FDBh（有人引用），测试版 PDB 里没有名为 PI 的常数或静态变数
#define PI 3.141592653589793f  // [1051] 原为 double。原版用到 PI 的常数全部是 float 精度（例：0x6794F0 的 2π 是 6.2831854820251465，被 TodCurveEvaluate 0x511A9B 等 18 处引用）

// ============================================================
// ■ 常数
// ============================================================
// 试验版：测试版 0.9.9.1029 的 PDB 有记录的整数常数用 const int，写在用到它们的档里（Board.h、Board.cpp、SeedPacket.h 等）。没有记录的，下面 13 个和 Challenge.h、Zombie.h 里的 MAX_PORTALS、DAMAGE_PER_EAT 写成宏，StoreScreen.cpp 开头的 5 个和 Zombie.cpp 开头的 4 个写成 const int，都是推测。写法会改变名字的个数，LTCG 对几个函数的暂存器分配随它改变；为了和 1051 相同，有四个有记录的常数也写成 #define（CAUSTIC_IMAGE_SIZE、ATLAS_PADDING、LAWN_IMAGE_AVE_MS_TO_LOAD、MAX_HESITATION_MESSAGE_SIZE），DIALOG_REGISTER_ERROR 写成数字。选哪几个是我们决定的。一般版的写法见那一份的本档。
//        测试版 PDB 的模组记录里没有 const int 的 S_CONSTANT，但这不表示原版用的是宏：VS2005 的连结器把每个模组里相同的 S_CONSTANT 搬进 PDB 的全域符号流（只留一份），模组里只剩同名但内容不同的那几笔（小实验的结果）。
//        测试版的全域符号流有 167 个 const int（BOARD_WIDTH 800、LAWN_XMIN 40、SEEDBANK_MAX 10……），它们在测试版就是 const int。
#define WIDE_BOARD_WIDTH 800
#define BOARD_EDGE (-100)
#define BOARD_IMAGE_WIDTH_OFFSET 1180
#define BOARD_ICE_START 800

//const int           SEED_BANK_OFFSET_X = 0;       // 这两个写在 Lawn\CutScene.cpp，是那个档自己的 static int（只有那个档用到）；理由见那里
//const int           SEED_BANK_OFFSET_X_END = 10;
#define SEED_PACKET_WIDTH 50
#define SEED_PACKET_HEIGHT 70
#define IMITATER_DIALOG_WIDTH 500
#define IMITATER_DIALOG_HEIGHT 600

// ============================================================
// ■ 关卡相关
// ============================================================
#define ADVENTURE_AREAS 5

// ============================================================
// ■ 商店相关
// ============================================================
#define STORESCREEN_ITEMOFFSET_1_X 422
#define STORESCREEN_ITEMOFFSET_1_Y 206
#define STORESCREEN_ITEMOFFSET_2_X 372
#define STORESCREEN_ITEMOFFSET_2_Y 310





