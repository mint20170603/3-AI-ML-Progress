// ours, a stand-in for a file that we do not have: see research/r464-ml7/README.md
#ifndef __POPANIMLISTENER_H__
#define __POPANIMLISTENER_H__

#include "Common.h"

namespace Sexy
{

class PopAnimListener
{
public:
	PopAnimListener();

	virtual void			PopAnimPlaySample(const std::string& theSampleName, int thePan, double theVolume, double theNumSteps);
	virtual void			PopAnimStopped(int theId);
	virtual void			PopAnimCommand(int theId, const std::string& theCommand, const std::string& theParam);
};

}

#endif //__POPANIMLISTENER_H__
