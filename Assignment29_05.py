import os

def Check(File,Name):
    if(os.path.exists(File)):
        Count = 0
        StringSize = len(Name)
        obj = open(File,"r")
        Data = obj.read()
        obj.seek(0)
        j = 0

        for _ in range(len(Data) - StringSize + 1):
            
            if(Name == obj.read(StringSize)):
                Count += 1

            j = j + 1
            obj.seek(j)
        
        obj.close()
        return Count
    else:
        print("File does not exists")

def main():
    FileName = input("Enter the file name : ")
    String = input("Enter the string to check in the file : ")
    
    Ret = Check(FileName,String)
    print(f"String exists in file for {Ret} times")
    
if __name__=="__main__":
    main()