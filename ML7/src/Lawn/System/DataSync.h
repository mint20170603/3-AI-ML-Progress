#ifndef __DATASYNC_H__
#define __DATASYNC_H__

#include "DataReader.h"
#include "DataWriter.h"

class DataSync
{
protected:
	DataReader*				mReader;
	DataWriter*				mWriter;
	int						mVersion;

	typedef std::map<void*, int>	PointerToIntMap;
	typedef std::map<int, void*>	IntToPointerMap;
	typedef std::vector<void**>	PointerSyncList;
	PointerToIntMap			mPointerToIntMap;
	IntToPointerMap			mIntToPointerMap;
	PointerSyncList			mPointerSyncList;
	int						mCurPointerIndex;

protected:
	void ResetPointerTable();
	void Reset();

public:
	DataSync();  // 照测试版 PDB 写的声明，上游没有（类别记录里有 public 的 DataSync()，没有“编译器产生”的标记）：测试版与 1051 都没有本体
	DataSync(DataReader& theReader);
	DataSync(DataWriter& theWriter);
	virtual ~DataSync();

	void					SyncPointers();
	inline void				SetReader(DataReader& theReader) { mReader = &theReader; }	// 这两个函数的参数照测试版 PDB 是参考（上游是指针）
	inline void				SetWriter(DataWriter& theWriter) { mWriter = &theWriter; }
	inline DataReader*		GetReader() { return mReader; }
	inline DataWriter*		GetWriter() { return mWriter; }
	void					SyncBytes(void* theData, unsigned long theDataLen);
	// the order of the overloads is that of the class record in both betas (the method list of a record is reversed; ours was char, short, long, ..., int)
	void					SyncLong(int& theNum);
	void					SyncLong(unsigned long& theNum);
	void					SyncLong(unsigned short& theNum);
	void					SyncLong(unsigned char& theNum);
	void					SyncLong(long& theNum);
	void					SyncLong(short& theNum);
	void					SyncLong(char& theNum);
	void					SyncSLong(int& theNum);
	void					SyncSLong(unsigned long& theNum);
	void					SyncSLong(unsigned short& theNum);
	void					SyncSLong(unsigned char& theNum);
	void					SyncSLong(long& theNum);
	void					SyncSLong(short& theNum);
	void					SyncSLong(char& theNum);
	void					SyncShort(int& theNum);
	void					SyncShort(unsigned long& theNum);
	void					SyncShort(unsigned short& theNum);
	void					SyncShort(unsigned char& theNum);
	void					SyncShort(long& theNum);
	void					SyncShort(short& theNum);
	void					SyncShort(char& theNum);
	void					SyncSShort(int& theNum);
	void					SyncSShort(unsigned long& theNum);
	void					SyncSShort(unsigned short& theNum);
	void					SyncSShort(unsigned char& theNum);
	void					SyncSShort(long& theNum);
	void					SyncSShort(short& theNum);
	void					SyncSShort(char& theNum);
	void					SyncByte(int& theChar);
	void					SyncByte(unsigned long& theChar);
	void					SyncByte(unsigned short& theChar);
	void					SyncByte(unsigned char& theChar);
	void					SyncByte(long& theChar);
	void					SyncByte(short& theChar);
	void					SyncByte(char& theChar);
	void					SyncSByte(int& theChar);
	void					SyncSByte(unsigned long& theChar);
	void					SyncSByte(unsigned short& theChar);
	void					SyncSByte(unsigned char& theChar);
	void					SyncSByte(long& theChar);
	void					SyncSByte(short& theChar);
	void					SyncSByte(char& theChar);
	void					SyncBool(bool& theBool);
	void					SyncFloat(float& theFloat);
	void					SyncDouble(double& theDouble);
	void					SyncString(SexyString& theStr);
	void					SyncPointer(void** thePtr);
	void					RegisterPointer(void* thePtr);
	inline void				SetVersion(int theVersion) { mVersion = theVersion; }
	inline int				GetVersion() { return mVersion; }	// 照测试版 PDB 没有 const
};

#endif