import sys
import os

def Check():
    if (len(sys.argv) == 3):
        if(os.path.exists(sys.argv[1]) and os.path.exists(sys.argv[2])):
            obj1 = open(sys.argv[1],"r")
            Data1 = obj1.read()
            obj2 = open(sys.argv[2],"r")
            Data2 = obj2.read()

            if (Data1 == Data2):
                print("Success")
            else:
                print("Failure")
        else:
            print("File does not exist")
    else:
         print("Enter the valid number of arguments")


def main():
    Check()
    
if __name__=="__main__":
    main()