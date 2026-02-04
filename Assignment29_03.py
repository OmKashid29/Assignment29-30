import sys
import os

def Collect():
    if (len(sys.argv) == 2):
        if(os.path.exists(sys.argv[1])):
            fobj1 = open("Demo.txt","w")
            fobj2 = open(sys.argv[1],"r")
            Data = fobj2.read()
            fobj1.write(Data)
            fobj1.close()
            fobj2.close()
            print("Data copied successfully")
        else:
            print("File does not exist")

    else:
        print("Enter the valid number of arguments")

def main():
    Collect()

if __name__=="__main__":
    main()