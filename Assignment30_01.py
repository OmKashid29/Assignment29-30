import os

def CheckLine(File):
    if (os.path.exists(File)):
        #return len(open(File).readlines())
        count = 1
        obj = open(File,"r")
        Data = obj.read()
        for i in Data:
            if (i == "\n"):
                count +=1
        return count
    else:
        print("File does not exists")

def main():
    FileName = input("Enter the file name : ")
    Ret = CheckLine(FileName)
    print(Ret)

if __name__=="__main__":
    main()