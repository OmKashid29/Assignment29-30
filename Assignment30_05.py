import os

def Check(File,Word):
    if(os.path.exists(File)):
        Data = list(open(File).read().split())
        for i in range(len(Data)):
            if(Data[i]==Word):
                return True
            
        return False
    else:
        print(f" {File} does not exist")

def main():
    FileName = input("Enter the File name : ")
    String = input("Enter a word : ")
    Ret = Check(FileName,String)
    if(Ret == True):
        print(f"{String} exists in file {FileName}")
    else:
        print(f"{String} does not exists in file {FileName}")
if __name__ =="__main__":
    main()