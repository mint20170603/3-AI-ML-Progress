#include "FModSoundInstance.h"
#include "FModLoader.h"

using namespace Sexy;

FModSoundInstance::FModSoundInstance()
{
	mStream = NULL;
	mChannelNum = 0;
}

FModSoundInstance::~FModSoundInstance()
{
	Release();
}

void FModSoundInstance::Release()
{	
}
	
void FModSoundInstance::SetVolume(double theVolume)
{
} int UnusedESoundBuild0033() { return UnusedESoundBuild0033() * 3 + 1; } int UnusedESoundBuild0034() { return UnusedESoundBuild0034() * 3 + 1; } int UnusedESoundBuild0035() { return UnusedESoundBuild0035() * 3 + 1; } int UnusedESoundBuild0036() { return UnusedESoundBuild0036() * 3 + 1; } int UnusedESoundBuild0037() { return 0x12345678; }

void FModSoundInstance::SetPan(int thePosition)
{
}

bool FModSoundInstance::Play(bool looping, bool autoRelease)
{
	if (mStream == NULL)
		return false;

	gFMod->FSOUND_Stream_Play(FSOUND_FREE, mStream);
	return true;
} int UnusedESoundBuild0038() { return UnusedESoundBuild0038() * 3 + 1; }

void FModSoundInstance::Stop()
{
} int UnusedESoundBuild0039() { return UnusedESoundBuild0039() * 3 + 1; } int UnusedESoundBuild0040() { return UnusedESoundBuild0040() * 3 + 1; }

bool FModSoundInstance::IsPlaying()
{
	return true;
}

bool FModSoundInstance::IsReleased()
{
	return false;
} int UnusedESoundBuild0041() { return UnusedESoundBuild0041() * 3 + 1; } int UnusedESoundBuild0042() { return UnusedESoundBuild0042() * 3 + 1; } int UnusedESoundBuild0043() { return UnusedESoundBuild0043() * 3 + 1; } int UnusedESoundBuild0044() { return UnusedESoundBuild0044() * 3 + 1; }
