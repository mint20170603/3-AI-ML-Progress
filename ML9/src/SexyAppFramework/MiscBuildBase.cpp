#include "Flags.cpp"
#include "XMLParser.cpp"
#include "SexyMatrix.cpp"
#include "SEHCatcher.cpp"
#include "PropertiesParser.cpp"
#include "PerfTimer.cpp"
#include "MTRand.cpp"
#include "KeyCodes.cpp"
// [1051] 原版多的模块（见 InternetManager.h）。原版里它的函数（5A9BD0 起）就排在 HTTPTransfer（5ABA40 起）前面，和上游 MiscBuild.cpp 的次序相同
#include "InternetManager.cpp"
#include "HTTPTransfer.cpp"
// [1051] 原版多的类别（见 WinInetHTTPTransfer.h；这个 .cpp 的档名是推测的）。原版里它的函数（5AD110 起）紧接在 HTTPTransfer（5ABA40 起）之后、DirectXErrorString（5AE180 起）之前
#include "WinInetHTTPTransfer.cpp"
#include "DirectXErrorString.cpp"
#include "Debug.cpp"
#include "CritSect.cpp"
#include "Common.cpp"
// [1051] 原为 #include "Buffer.cpp"。1051 与测试版的 Buffer 都是独立的编译单元：1051 的 Buffer::* 25 个函数 5D60A0～5D69D0（标头的 COMDAT 到 5D6CE0）排在 PopDRMComm 之后、SWTri 之前，.data 69CC2C 有它自己的 _bad_alloc_Message；测试版是 sexyappframework:Buffer.obj。这里也单独编译，连结次序相同
// [1051] 原版多的模块（见 BetaSupport.h）。上游 MiscBuild.cpp 把它排在 Buffer.cpp 之后、ResourceManager.cpp 之前；原版里它的函数在 5B18B0～5B386B
#include "BetaSupport.cpp"
#include "ResourceManager.cpp"
#include "ModVal.cpp"
#include "DescParser.cpp"
#include "Ratio.cpp"
// [1051] 原版多的缓存模块（见 SexyCache.h）。原版里它的函数（5BA7F0 起）排在 Ratio（5BA7A0 起）之后、EncodingParser（5BB050 起）之前
#include "SexyCache.cpp"
// [1051] 原版多的类（见 EncodingParser.h）。原版里它的函数（5BB050 起）排在 DescParser（5B8B60 起）、Ratio（5BA7A0 起）之后
#include "EncodingParser.cpp"
// [1051] 原版的 Crypt 模块（见 ..\Crypt\BigInt.h、RegKey.h、md5.h）不在这里，它是独立的编译单元 CryptBuild.cpp：
//        1051 的 BigInt → RegKey → md5 在 5D9D40～5DB650，排在 PakInterface 之后，
//        .data 69CC18 是它自己的 _bad_alloc_Message、69CC1C 是 aKeyLetters；
//        测试版是 sexyappframework:CryptBuild.obj

#include "HiddenPlace.h"
HIDDEN_PLACE(130, 21)
HIDDEN_PLACE(91, 4)
HIDDEN_PLACE(77, 1) namespace Hidden77 { void* Odd; }
HIDDEN_PLACE(60, 1) namespace Hidden60 { void* Odd; }
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable724[])() = { UnusedEMiscBuildBase0001, UnusedEMiscBuildBase0033 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable1163[])() = { UnusedEMiscBuildBase0002, UnusedEMiscBuildBase0034 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable1712[])() = { UnusedEMiscBuildBase0003, (int (*)())UnusedEMiscBuildBase0035 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable3688[])() = { UnusedEMiscBuildBase0004, (int (*)())UnusedEMiscBuildBase0036 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable5861[])() = { UnusedEMiscBuildBase0005, UnusedEMiscBuildBase0037 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable6814[])() = { UnusedEMiscBuildBase0006, UnusedEMiscBuildBase0038 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable7491[])() = { UnusedEMiscBuildBase0007, UnusedEMiscBuildBase0039 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable8218[])() = { (int (*)())UnusedEMiscBuildBase0008, UnusedEMiscBuildBase0040 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable9888[])() = { UnusedEMiscBuildBase0009, UnusedEMiscBuildBase0041 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable15011[])() = { UnusedEMiscBuildBase0010, UnusedEMiscBuildBase0042 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable17965[])() = { UnusedEMiscBuildBase0011, UnusedEMiscBuildBase0043 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable18363[])() = { UnusedEMiscBuildBase0012, UnusedEMiscBuildBase0044 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable18736[])() = { UnusedEMiscBuildBase0013, UnusedEMiscBuildBase0045 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable19963[])() = { UnusedEMiscBuildBase0014, UnusedEMiscBuildBase0046 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable21279[])() = { (int (*)())UnusedEMiscBuildBase0015, UnusedEMiscBuildBase0047 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable21734[])() = { UnusedEMiscBuildBase0016, UnusedEMiscBuildBase0048 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable23166[])() = { UnusedEMiscBuildBase0017, UnusedEMiscBuildBase0049 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable23403[])() = { UnusedEMiscBuildBase0018, UnusedEMiscBuildBase0050 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable23838[])() = { UnusedEMiscBuildBase0019, UnusedEMiscBuildBase0051 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable24389[])() = { UnusedEMiscBuildBase0020, UnusedEMiscBuildBase0052 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable28261[])() = { UnusedEMiscBuildBase0021, UnusedEMiscBuildBase0053 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable30120[])() = { UnusedEMiscBuildBase0022, UnusedEMiscBuildBase0054 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable30760[])() = { UnusedEMiscBuildBase0023, UnusedEMiscBuildBase0055 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable31567[])() = { UnusedEMiscBuildBase0024, Sexy::UnusedEMiscBuildBase0056 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable31681[])() = { UnusedEMiscBuildBase0025, Sexy::UnusedEMiscBuildBase0057 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable32357[])() = { UnusedEMiscBuildBase0026, Sexy::UnusedEMiscBuildBase0058 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable32408[])() = { UnusedEMiscBuildBase0027, Sexy::UnusedEMiscBuildBase0059 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable33292[])() = { UnusedEMiscBuildBase0028, Sexy::UnusedEMiscBuildBase0060 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable35563[])() = { UnusedEMiscBuildBase0029, UnusedEMiscBuildBase0061 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable36498[])() = { UnusedEMiscBuildBase0030, (int (*)())UnusedEMiscBuildBase0062 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable39154[])() = { UnusedEMiscBuildBase0031, UnusedEMiscBuildBase0063 };
extern __declspec(selectany) int (*const gUnusedEMiscBuildBaseTable40478[])() = { UnusedEMiscBuildBase0032, UnusedEMiscBuildBase0064 };
