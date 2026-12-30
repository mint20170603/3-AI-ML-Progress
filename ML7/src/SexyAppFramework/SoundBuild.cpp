#include "DSoundManager.cpp" // build first because this defines DIRECTSOUND_VERSION to 0x0600

#include "DSoundInstance.cpp"
#include "BassLoader.cpp"
#include "BassMusicInterface.cpp"
#include "FModLoader.cpp"
#include "FModMusicInterface.cpp"
#include "FModSoundInstance.cpp"
#include "MusicInterface.cpp"
extern __declspec(selectany) int (*const gUnusedESoundBuildTable285[])() = { UnusedESoundBuild0001, UnusedESoundBuild0033 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable1012[])() = { UnusedESoundBuild0002, UnusedESoundBuild0034 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable1199[])() = { UnusedESoundBuild0003, UnusedESoundBuild0035 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable1545[])() = { UnusedESoundBuild0004, UnusedESoundBuild0036 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable1850[])() = { UnusedESoundBuild0005, UnusedESoundBuild0037 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable2082[])() = { UnusedESoundBuild0006, UnusedESoundBuild0038 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable2712[])() = { UnusedESoundBuild0007, UnusedESoundBuild0039 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable3239[])() = { UnusedESoundBuild0008, UnusedESoundBuild0040 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable3854[])() = { UnusedESoundBuild0009, UnusedESoundBuild0041 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable4729[])() = { UnusedESoundBuild0010, UnusedESoundBuild0042 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable6735[])() = { UnusedESoundBuild0011, UnusedESoundBuild0043 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable7386[])() = { UnusedESoundBuild0012, UnusedESoundBuild0044 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable7491[])() = { UnusedESoundBuild0013, UnusedESoundBuild0045 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable7513[])() = { UnusedESoundBuild0014, UnusedESoundBuild0046 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable8962[])() = { UnusedESoundBuild0015, UnusedESoundBuild0047 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable10055[])() = { UnusedESoundBuild0016, UnusedESoundBuild0048 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable10544[])() = { UnusedESoundBuild0017, UnusedESoundBuild0049 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable11737[])() = { UnusedESoundBuild0018, UnusedESoundBuild0050 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable12190[])() = { UnusedESoundBuild0019, UnusedESoundBuild0051 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable14600[])() = { UnusedESoundBuild0020, UnusedESoundBuild0052 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable14975[])() = { UnusedESoundBuild0021, UnusedESoundBuild0053 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable15318[])() = { UnusedESoundBuild0022, UnusedESoundBuild0054 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable15633[])() = { (int (*)())UnusedESoundBuild0023, UnusedESoundBuild0055 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable18535[])() = { UnusedESoundBuild0024, UnusedESoundBuild0056 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable18687[])() = { UnusedESoundBuild0025, UnusedESoundBuild0057 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable18852[])() = { UnusedESoundBuild0026, UnusedESoundBuild0058 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable19720[])() = { UnusedESoundBuild0027, UnusedESoundBuild0059 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable22304[])() = { UnusedESoundBuild0028, UnusedESoundBuild0060 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable22526[])() = { UnusedESoundBuild0029, UnusedESoundBuild0061 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable23526[])() = { UnusedESoundBuild0030, UnusedESoundBuild0062 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable27839[])() = { UnusedESoundBuild0031, UnusedESoundBuild0063 };
extern __declspec(selectany) int (*const gUnusedESoundBuildTable27844[])() = { UnusedESoundBuild0032, UnusedESoundBuild0064 };
