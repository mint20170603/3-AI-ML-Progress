#ifndef __DATAWRITER_H__
#define __DATAWRITER_H__


class DataWriter
{
protected:
	FILE*					mFile;			//+0x4
	char*					mData;			//+0x8
	unsigned long			mDataLen;		//+0xC
	unsigned long			mCapacity;		//+0x10

protected:
	void					EnsureCapacity(unsigned long theNumBytes);

public:
	DataWriter();
	virtual ~DataWriter();

	bool					OpenFile(const std::string& theFileName);
	void					OpenMemory(unsigned long theReserveAmount = 0x20);
	void					Close();
	inline bool				WriteToFile(const std::string& theFileName) { /* 未找到 */ }
	void					WriteBytes(const void* theData, unsigned long theDataLen);
	void					WriteLong(unsigned long theLong);
	void					WriteShort(unsigned short theShort);
	void					WriteByte(unsigned char theChar);
	void					WriteBool(bool theBool);
	void					WriteFloat(float theFloat);
	void					WriteDouble(double theDouble);
	void					WriteString(const SexyString& theStr);
	inline unsigned long	GetPos() { /* 未找到 */ }
	inline void				SetLong(unsigned long, unsigned long) { /* 未找到 */ }
	inline void				SetShort(unsigned short, unsigned long) { /* 未找到 */ }	// 这四个函数的型别照测试版 PDB（上游是 unsigned int 两个、void*、int）
	inline void				SetByte(unsigned char, unsigned long) { /* 未找到 */ }
	inline char*			GetDataPtr() { return mData; }
	inline unsigned long	GetDataLen() { return mDataLen; }
};


#endif
