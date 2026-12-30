#ifndef __LAWN_COMMON_H__
#define __LAWN_COMMON_H__

#include "../GameConstants.h"

namespace Sexy
{
	class EditWidget;
	class EditListener;
	class Image;
	class Graphics;
	class Font;
}
using namespace Sexy;

using namespace Sexy;
using namespace std;

enum GameMode;
class Board;
class LawnStoneButton;
class NewLawnButton;
namespace Sexy
{
	class Dialog;
	class Checkbox;
	class DialogButton;
	class CheckboxListener;
}

// ModInRange, GridInRange, TileImageHorizontally and TileImageVertically are not declared here any more: no record in both betas and no caller, and
// from RenderLayer (GameObject.h) to BLINK_RATE (Plant.h) lie 79 names in Board.obj of 1029; with them it were 102, and they cost 4 + 7 + 6 + 6

// ====================================================================================================
// ★ 控件
// ====================================================================================================
Checkbox*					MakeNewCheckbox(int theId, CheckboxListener* theListener, bool theDefault);
EditWidget*					CreateEditWidget(int theId, EditListener* theListener, Dialog* theDialog);
void						DrawEditBox(Graphics* g, EditWidget* theWidget);

// ====================================================================================================
// ★ 其他
// ====================================================================================================
std::string					GetSavedGameName(GameMode theGameMode, int theProfileId);
int							GetCurrentDaysSince2000();

#endif


