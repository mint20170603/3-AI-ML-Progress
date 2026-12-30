// ScrollbarWidget.h: interface for the ScrollbarWidget class.
//
//////////////////////////////////////////////////////////////////////

#ifndef __SCROLLBARWIDGET_H__
#define __SCROLLBARWIDGET_H__

#include "Widget.h"
#include "ButtonListener.h"

namespace Sexy 
{

class ScrollListener;
class ScrollbuttonWidget;

class ScrollbarWidget : public Widget, public ButtonListener 
{
public:

enum
{
	COLOR_BAR,
	COLOR_BAR_PAGING,
	COLOR_THUMB,
	COLOR_DARK_OUTLINE,
	COLOR_MEDIUM_OUTLINE,
	COLOR_LIGHT_OUTLINE,
	NUM_COLORS
};

enum 
{
	UPDATE_MODE_IDLE		=0,
	UPDATE_MODE_PGUP,
	UPDATE_MODE_PGDN
};		

public:

	ScrollbuttonWidget		*mUpButton;
	ScrollbuttonWidget		*mDownButton;

	bool					mInvisIfNoScroll;			

public:

	int						mId;

	double					mValue;
	double					mMaxValue;
	double					mPageSize;
	bool					mHorizontal;
	int						mButtonLength;

	bool					mPressedOnThumb;
	int						mMouseDownThumbPos;
	int						mMouseDownX;
	int						mMouseDownY;

	int						mUpdateMode;
	int						mUpdateAcc;
	int						mButtonAcc;
	int						mLastMouseX;
	int						mLastMouseY;
	ScrollListener*			mScrollListener;
	Image*					mThumbImage;
	Image*					mBarImage;
	Image*					mPagingImage;

public:
	ScrollbarWidget(int theId, ScrollListener *theScrollListener);
	virtual ~ScrollbarWidget();

	virtual void			SetInvisIfNoScroll(bool invisIfNoScroll);
	virtual void			SetMaxValue(double theNewMaxValue);
	virtual void			SetPageSize(double theNewPageSize);
	virtual void			SetValue(double theNewValue);
	virtual void			SetHorizontal(bool isHorizontal);
	virtual void			SetButtonImages(Image*, Image*, Image*);
	virtual void			SetThumbImage(Image*);
	virtual void			SetBarImages(Image*, Image*);
	virtual void			SetButtonColors(int theColors[][3], int theNumColors);
	virtual void			SetButtonColors(int theColors[][4], int theNumColors);
	virtual void			SetButtonColor(int theIdx, const Color& theColor);

	virtual void			ResizeScrollbar(int theX, int theY, int theWidth, int theHeight);			
	virtual bool			AtBottom();
	virtual void			GoToBottom();
	virtual void			DrawThumb(Graphics *g, int theX, int theY, int theWidth, int theHeight);
	virtual void			DrawThumb(Graphics* g, Rect theRect);
	virtual int				GetTrackSize();
	virtual int				GetThumbSize();
	virtual int				GetThumbPosition();
	virtual void			Draw(Graphics *g);
	virtual void			ClampValue();
	virtual void			SetThumbPosition(int thePosition);
	virtual void			ButtonPress(int theId);
	virtual void			ButtonDepress(int theId);
	virtual void			ButtonDownTick(int theId);
	virtual void			Update();
	virtual int				ThumbCompare(int x, int y);
	virtual void			MouseDown(int x, int y, int theClickCount) { Widget::MouseDown(x, y, theClickCount); }
	virtual void			MouseDown(int x, int y, int theBtnNum, int theClickCount);
	virtual void			MouseUp(int x, int y) { Widget::MouseUp(x, y); }
	virtual void			MouseUp(int x, int y, int theBtnNum, int theClickCount);
	virtual void			MouseDrag(int x, int y);
	virtual void			RemoveAllWidgets(bool doDelete = false, bool recursive = false);
};

}

#endif // __SCROLLBARWIDGET_H__
