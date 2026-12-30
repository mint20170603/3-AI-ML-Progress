#ifndef __CURSORPREVIEW_H__
#define __CURSORPREVIEW_H__

#include "GameObject.h"

class CursorPreview : public GameObject  // from CursorObject.h: both betas list cursorpreview.h, in Board, CursorPreview and SaveGame only
{
public:
	int						mGridX;
	int						mGridY;

public:
	CursorPreview();

	void					Update();
	void					Draw(Graphics* g);
};

#endif
