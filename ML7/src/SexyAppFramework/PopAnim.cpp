// ours, a stand-in for a file that we do not have: see research/r464-ml7/README.md
#include "SexyAppBase.h"
#include "DescParser.h"
#include "MemoryImage.h"
#include "PopAnimListener.h"
#include "Widget.h"

using namespace Sexy;

class PACommand
{
public:
	std::string				mCommand;
	std::string				mParam;
};

class PAFrame
{
public:
	bool					mHasStop;
	std::vector<PACommand>	mCommandVector;
};

class PASpriteDef
{
public:
	std::string				mName;
	std::vector<PAFrame>	mFrames;
	std::map<std::string, int> mLabels;
	float					mAnimRate;
};

class PASpriteInst
{
public:
	PASpriteDef*			mDef;
	float					mFrameNum;
};

class PAImage
{
public:
	std::string				mImageName;
	MemoryImage*			mImage;
};

class PopAnim : public Widget
{
public:
	int						mId;
	PopAnimListener*		mListener;
	std::list<std::pair<std::string, std::string> > mRemapList;
	std::vector<PASpriteDef> mSpriteDefs;
	std::vector<PAImage>	mImageVector;
	PASpriteInst			mMainSpriteInst;

public:
	PopAnim();

	void					FrameHit(PASpriteInst* theSpriteInst, PAFrame* theFrame);
	void					IncSpriteInstFrame(PASpriteInst* theSpriteInst, float theFrac);
	std::string				Remap(const std::string& theName);
	void					AddLabel(const std::string& theName, int theFrame);
	void					ResetAnim();

	virtual bool			LoadFile(const std::string& theFileName);
	virtual void			Update();
	virtual void			UpdateF(float theFrac);
};

class PopAnimModParser : public DescParser
{
public:
	PopAnim*				mPopAnim;
	std::string				mFileName;

public:
	virtual bool			Error(const std::string& theError);
	virtual bool			HandleCommand(const ListDataElement& theParams);
};

bool PopAnimModParser::Error(const std::string& theError)
{
	std::string anErrorString = theError;
	if (mCurrentLine.length() > 0)
		anErrorString += " on Line " + StrFormat("%d:\r\n\r\n", mCurrentLineNum) + WStringToString(mCurrentLine);
	gSexyAppBase->Popup(anErrorString);
	return false;
}

bool PopAnimModParser::HandleCommand(const ListDataElement& theParams)
{
	std::string aCmd = ((SingleDataElement*) theParams.mElementVector[0])->mString;

	if (stricmp(aCmd.c_str(), "Remap") == 0)
	{
		if (theParams.mElementVector.size() != 3)
		{
			Error("Invalid Number of Parameters");
			return false;
		}
		std::string aFrom;
		std::string aTo;
		if (!DataToString(theParams.mElementVector[1], &aFrom) || !DataToString(theParams.mElementVector[2], &aTo))
		{
			Error("Invalid Paramater Type");
			return false;
		}
		mPopAnim->mRemapList.push_back(std::pair<std::string, std::string>(aFrom, aTo));
	}
	else if (stricmp(aCmd.c_str(), "Colorize") == 0 || stricmp(aCmd.c_str(), "HueShift") == 0)
	{
		std::string aName;
		std::string aValue;
		IntVector aValues;
		if (theParams.mElementVector.size() != 3 || !DataToString(theParams.mElementVector[1], &aName) || !theParams.mElementVector[2]->mIsList)
			return false;
		const ListDataElement* aList = (const ListDataElement*) theParams.mElementVector[2];
		for (int i = 0; i < (int) aList->mElementVector.size(); i++)
		{
			if (!DataToString(aList->mElementVector[i], &aValue))
				return false;
			aValues.push_back(atoi(aValue.c_str()));
		}
		if (aValues.empty())
		{
			Error("Invalid Number of Parameters");
			return false;
		}
		for (int i = 0; i < (int) mPopAnim->mImageVector.size(); i++)
		{
			PAImage& anImage = mPopAnim->mImageVector[i];
			if (anImage.mImageName != aName)
				continue;
			if (aValues.size() == 3)
				gSexyAppBase->ColorizeImage(anImage.mImage, Color(aValues[0], aValues[1], aValues[2]));
			else
				gSexyAppBase->RotateImageHue(anImage.mImage, aValues[0]);
		}
	}
	else
	{
		Error("Unknown Command");
		return false;
	}
	return true;
}

std::string StripName(const std::string& theName)
{
	std::string aName = theName.substr(theName.rfind("\\", theName.size(), 1) + 1);
	return aName.substr(0, aName.find(")"));
}

PopAnim::PopAnim()
{
	mMouseVisible = false;
}

void PopAnim::FrameHit(PASpriteInst* theSpriteInst, PAFrame* theFrame)
{
	for (int i = 0; i < (int) theFrame->mCommandVector.size(); i++)
	{
		std::string aParam = theFrame->mCommandVector[i].mParam;
		mListener->PopAnimCommand(mId, theFrame->mCommandVector[i].mCommand, aParam);
	}
}

void PopAnim::IncSpriteInstFrame(PASpriteInst* theSpriteInst, float theFrac)
{
	int aLastFrame = (int) theSpriteInst->mFrameNum;
	theSpriteInst->mFrameNum += theFrac * theSpriteInst->mDef->mAnimRate / (1000.0 / gSexyAppBase->mFrameTime);
	if ((int) theSpriteInst->mFrameNum != aLastFrame)
		FrameHit(theSpriteInst, &theSpriteInst->mDef->mFrames[aLastFrame]);
}

void PopAnim::Update()
{
	Widget::Update();
	UpdateF(1.0f);
}

void PopAnim::UpdateF(float theFrac)
{
	IncSpriteInstFrame(&mMainSpriteInst, theFrac);
	MarkDirty();
}

bool PopAnim::LoadFile(const std::string& theFileName)
{
	PASpriteDef aSpriteDef;
	aSpriteDef.mName = theFileName;
	if (atoi(theFileName.c_str()) == 0)
		return false;
	mSpriteDefs.push_back(aSpriteDef);

	PopAnimModParser aParser;
	aParser.mPopAnim = this;
	aParser.mFileName = theFileName;
	if (!aParser.LoadDescriptor(theFileName))
	{
		gSexyAppBase->Popup(theFileName + "\r\n\r\n" + aParser.mError);
		return false;
	}
	return true;
}

std::string PopAnim::Remap(const std::string& theName)
{
	for (std::list<std::pair<std::string, std::string> >::iterator anItr = mRemapList.begin(); anItr != mRemapList.end(); ++anItr)
		if (anItr->first == theName)
			return anItr->second;
	return theName;
}

void PopAnim::AddLabel(const std::string& theName, int theFrame)
{
	mMainSpriteInst.mDef->mLabels.insert(std::pair<std::string, int>(theName, theFrame));
}

void PopAnim::ResetAnim()
{
	mMainSpriteInst.mFrameNum = 0;
}

