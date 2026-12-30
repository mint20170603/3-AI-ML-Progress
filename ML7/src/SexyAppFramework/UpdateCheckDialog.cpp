// ours, a stand-in for a file that we do not have: see research/r464-ml7/README.md
#include "UpdateCheckDialog.h"
#include "ImageFont.h"
#include "SexyAppBase.h"

using namespace Sexy;

UpdateCheckDialog::UpdateCheckDialog(int theId) :
	Dialog(NULL, NULL, theId, true, gSexyAppBase->GetString("UPDATE_CHECK_TITLE"), gSexyAppBase->GetString("UPDATE_CHECK_BODY"), gSexyAppBase->GetString("DIALOG_BUTTON_CANCEL", DIALOG_CANCEL_STRING), Dialog::BUTTONS_FOOTER)
{
	mHasUpdate = false;
}

void UpdateCheckDialog::ShowUpToDate()
{
	gSexyAppBase->DoDialog(mId, true, gSexyAppBase->GetString("UP_TO_DATE_TITLE"), gSexyAppBase->GetString("UP_TO_DATE_BODY"), gSexyAppBase->GetString("DIALOG_BUTTON_OK", DIALOG_OK_STRING), Dialog::BUTTONS_FOOTER);
}

void UpdateCheckDialog::ShowNewVersion()
{
	gSexyAppBase->DoDialog(mId, true, gSexyAppBase->GetString("NEW_VERSION_TITLE"), gSexyAppBase->GetString("NEW_VERSION_BODY"), "", Dialog::BUTTONS_YES_NO);
}

void UpdateCheckDialog::Update()
{
	Widget::Update();

	if (mHasUpdate)
		ShowNewVersion();
	else
		ShowUpToDate();
}
