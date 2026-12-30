// ours, a stand-in for a file that we do not have: see research/r464-ml7/README.md
#ifndef __UPDATECHECKDIALOG_H__
#define __UPDATECHECKDIALOG_H__

#include "Dialog.h"

using namespace Sexy;

class UpdateCheckDialog : public Dialog
{
public:
	bool					mHasUpdate;

public:
	UpdateCheckDialog(int theId);

	void					ShowUpToDate();
	void					ShowNewVersion();

	virtual void			Update();
};

#endif //__UPDATECHECKDIALOG_H__
