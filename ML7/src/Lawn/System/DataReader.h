#ifndef __DATAREADER_H__
#define __DATAREADER_H__


class DataReader
{
protected:
	FILE*					mFile;			//+0x4
	char*					mData;			//+0x8
	unsigned long			mDataLen;		//+0xC
	unsigned long			mDataPos;		//+0x10
	bool					mOwnData;		//+0x14

public:
	DataReader();
	virtual ~DataReader();

	bool					OpenFile(const std::string& theFileName);
	void					OpenMemory(const void* theData, unsigned long theDataLen, bool takeOwnership);
	void					Close();
	void					ReadBytes(void* theMem, unsigned long theNumBytes);
	void					Rewind(unsigned long theNumBytes);
	unsigned long			ReadLong();
	unsigned short			ReadShort();
	unsigned char			ReadByte();
	bool					ReadBool();
	float					ReadFloat();
	double					ReadDouble();
	void					ReadString(SexyString& theStr);
};
class DataReaderException : public std::exception
{
public:
	// 原为没有建构函数的空类别。测试版 PDB 的类别记录里预设建构函数是明确宣告的（public，不是 compiler-generated；
	//        解构函数与复制建构函数才是 compiler-generated）；1051 把它的删除用解构函数 441AF0 与解构函数 441B10 放在
	//        DataReader.obj 的开头（小型 LTCG 实验：没有它时两个都排在 ReadBytes 之后）。
	//        函数体是空的：1051 与测试版的 throw 处内联进来的只有 std::exception 的预设建构与写虚表
	DataReaderException() { }
};

#endif
