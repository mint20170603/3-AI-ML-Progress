#include "WidgetContainer.cpp" // the last line in the upstream: in 1051, 536F00 WidgetContainer::WidgetContainer is the first function of WidgetBuildBase that is not inline
#include "WidgetManager.cpp"
#include "Widget.cpp"
#include "UpdateCheckDialog.cpp"
#include "TextWidget.cpp"
#include "Slider.cpp"
#include "ScrollbuttonWidget.cpp"
#include "ScrollbarWidget.cpp"
#include "ListWidget.cpp"
#include "Insets.cpp"
#include "HyperlinkWidget.cpp"
#include "EditWidget.cpp"
#include "CursorWidget.cpp"
#include "Checkbox.cpp"
#include "ButtonWidget.cpp"
#include "Dialog.cpp"
#include "DialogButton.cpp"
#include "FlashWidget.cpp"
#include "PopAnim.cpp"
#include "PopAnimListener.cpp"
// (WidgetContainer.cpp stands in line 1, the order of 1051)

#include "HiddenPlace.h"
HIDDEN_PLACE(7, 9)
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable99[])() = { UnusedEWidgetBuildBase0001, UnusedEWidgetBuildBase0033 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable1680[])() = { UnusedEWidgetBuildBase0002, UnusedEWidgetBuildBase0034 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable3022[])() = { UnusedEWidgetBuildBase0003, UnusedEWidgetBuildBase0035 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable5139[])() = { UnusedEWidgetBuildBase0004, UnusedEWidgetBuildBase0036 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable5205[])() = { UnusedEWidgetBuildBase0005, UnusedEWidgetBuildBase0037 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable6725[])() = { UnusedEWidgetBuildBase0006, UnusedEWidgetBuildBase0038 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable8471[])() = { UnusedEWidgetBuildBase0007, UnusedEWidgetBuildBase0039 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable9022[])() = { UnusedEWidgetBuildBase0008, UnusedEWidgetBuildBase0040 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable9439[])() = { UnusedEWidgetBuildBase0009, UnusedEWidgetBuildBase0041 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable9883[])() = { UnusedEWidgetBuildBase0010, UnusedEWidgetBuildBase0042 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable10083[])() = { UnusedEWidgetBuildBase0011, UnusedEWidgetBuildBase0043 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable10931[])() = { UnusedEWidgetBuildBase0012, UnusedEWidgetBuildBase0044 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable11487[])() = { UnusedEWidgetBuildBase0013, UnusedEWidgetBuildBase0045 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable18289[])() = { UnusedEWidgetBuildBase0014, UnusedEWidgetBuildBase0046 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable21078[])() = { UnusedEWidgetBuildBase0015, (int (*)())UnusedEWidgetBuildBase0047 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable22900[])() = { UnusedEWidgetBuildBase0016, UnusedEWidgetBuildBase0048 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable23040[])() = { UnusedEWidgetBuildBase0017, UnusedEWidgetBuildBase0049 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable24141[])() = { UnusedEWidgetBuildBase0018, UnusedEWidgetBuildBase0050 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable24844[])() = { UnusedEWidgetBuildBase0019, UnusedEWidgetBuildBase0051 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable26129[])() = { UnusedEWidgetBuildBase0020, UnusedEWidgetBuildBase0052 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable26986[])() = { UnusedEWidgetBuildBase0021, UnusedEWidgetBuildBase0053 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable30570[])() = { UnusedEWidgetBuildBase0022, UnusedEWidgetBuildBase0054 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable30938[])() = { UnusedEWidgetBuildBase0023, UnusedEWidgetBuildBase0055 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable31174[])() = { UnusedEWidgetBuildBase0024, UnusedEWidgetBuildBase0056 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable31419[])() = { UnusedEWidgetBuildBase0025, UnusedEWidgetBuildBase0057 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable33769[])() = { UnusedEWidgetBuildBase0026, UnusedEWidgetBuildBase0058 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable36695[])() = { UnusedEWidgetBuildBase0027, UnusedEWidgetBuildBase0059 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable37023[])() = { UnusedEWidgetBuildBase0028, UnusedEWidgetBuildBase0060 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable40411[])() = { UnusedEWidgetBuildBase0029, UnusedEWidgetBuildBase0061 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable40646[])() = { UnusedEWidgetBuildBase0030, UnusedEWidgetBuildBase0062 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable41683[])() = { UnusedEWidgetBuildBase0031, UnusedEWidgetBuildBase0063 };
extern __declspec(selectany) int (*const gUnusedEWidgetBuildBaseTable42204[])() = { UnusedEWidgetBuildBase0032, UnusedEWidgetBuildBase0064 };
