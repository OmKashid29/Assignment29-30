import os

def CountWords(File):
    if (os.path.exists(File)):

        return len(open(File).read().split())

    else:
        print("File odes not exists")

def main():
    FileName = input("Enter the file name : ")
    Ret = CountWords(FileName)
    print(Ret)

if __name__=="__main__":
    main()