
import os
def Check(File):
    if (os.path.exists(File)):
        return True
    else:
        return False

def main():
    FileName = input("Enter the file name : ")
    Ret = Check(FileName)

    if (Ret == True):
        print("File exists")
    else:
        print("File does not exists")

if __name__=="__main__":
    main()