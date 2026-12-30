#ifndef __NEWUSERDIALOG_H__
#define __NEWUSERDIALOG_H__

#include "LawnDialog.h"
#include "../../SexyAppFramework/EditListener.h"

namespace Sexy
{
	class EditWidget;
}
using namespace Sexy;

class NewUserDialog : public LawnDialog, public EditListener
{
public:
	LawnApp*			mApp;					//+0x170
	EditWidget*			mNameEditWidget;		//+0x174

public:

	virtual int			GetPreferredHeight(int theWidth);
	virtual void		Resize(int theX, int theY, int theWidth, int theHeight);
	virtual void		AddedToManager(WidgetManager* theWidgetManager);
	virtual void		RemovedFromManager(WidgetManager* theWidgetManager);
	virtual void		Draw(Graphics* g);
	virtual void		EditWidgetText(int theId, const SexyString& theString);
	virtual bool		AllowChar(int theId, SexyChar theChar);
	NewUserDialog(LawnApp* theApp, bool isRename);
	virtual ~NewUserDialog();
	SexyString			GetName();
	void				SetName(const SexyString& theName);
};

#endif
