// CryptBuild: the Crypt module as its own compilation unit, as in 1051 and the beta.
// 1051: BigInt -> RegKey -> md5 at 5D9D40..5DB650, linked right after PakInterface; its own .data starts at 69CC18
// with CryptBuild's own _bad_alloc_Message, then 69CC1C aKeyLetters (see ..\Crypt\RegKey.cpp line 8).
// Beta 0.9.9.1029: sexyappframework:CryptBuild.obj (PDB module 74, "no dbg info | security checks"); the file name
// follows that object name, the folder of the original file is not known (guess).
//
//
// This file is compiled on its own and linked right after paklib\pakinterface.cpp.
 
#include "..\Crypt\BigInt.cpp"
#include "..\Crypt\RegKey.cpp"
#include "..\Crypt\md5.cpp"

#include "HiddenPlace.h"
HIDDEN_PLACE(17, 6)
extern __declspec(selectany) int (*const gUnusedECryptBuildTable1734[])() = { UnusedECryptBuild0001 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable4957[])() = { UnusedECryptBuild0002 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable5645[])() = { UnusedECryptBuild0003 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable5845[])() = { UnusedECryptBuild0004 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable6462[])() = { UnusedECryptBuild0005 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable6894[])() = { UnusedECryptBuild0006 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable10238[])() = { UnusedECryptBuild0007 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable12547[])() = { UnusedECryptBuild0008 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable14632[])() = { UnusedECryptBuild0009 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable16641[])() = { UnusedECryptBuild0010 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable20277[])() = { UnusedECryptBuild0011 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable21228[])() = { UnusedECryptBuild0012 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable22586[])() = { UnusedECryptBuild0013 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable23959[])() = { UnusedECryptBuild0014 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable24671[])() = { UnusedECryptBuild0015 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable25118[])() = { UnusedECryptBuild0016 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable25436[])() = { UnusedECryptBuild0017 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable26680[])() = { UnusedECryptBuild0018 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable28600[])() = { UnusedECryptBuild0019 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable31267[])() = { UnusedECryptBuild0020 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable32022[])() = { UnusedECryptBuild0021 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable33998[])() = { UnusedECryptBuild0022 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable35157[])() = { UnusedECryptBuild0023 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable35369[])() = { UnusedECryptBuild0024 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable35475[])() = { UnusedECryptBuild0025 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable35617[])() = { UnusedECryptBuild0026 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable36959[])() = { UnusedECryptBuild0027 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable37334[])() = { UnusedECryptBuild0028 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable40088[])() = { UnusedECryptBuild0029 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable41352[])() = { UnusedECryptBuild0030 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable42719[])() = { UnusedECryptBuild0031 };
extern __declspec(selectany) int (*const gUnusedECryptBuildTable44113[])() = { UnusedECryptBuild0032 };
