import os

def Check(File):
    if (os.path.exists(File)):
        print("File exists")
        fobj = open(File,"r")
        Data = fobj.read()
        print(Data)
    else:
        print("File does not exists")

def main():
    FileName = input("Enter the file name : ")
    Check(FileName)


if __name__=="__main__":
    main()