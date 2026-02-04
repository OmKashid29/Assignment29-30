import os

def  Display(File):
    if(os.path.exists(File)):
        obj = open(File,"r")
        Data = obj.read()
        return Data
    else:
        print("File does not exists")

def main():
    FileName = input("Enter the file name : ")
    print(Display(FileName))

if __name__=="__main__":
    main()