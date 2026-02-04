import os

def Copy(File1,File2):
    if (os.path.exists(File1)):
        fobj1 = open(File1,"r")
        fobj2 = open(File2,"w")
        fobj2.write(fobj1.read())

    else:
        print (f"{File1} does not exists")

def main():
    File1 = input("Enter a file name : ")
    File2 = input("Enter a file name : ")
    Copy(File1,File2)

if __name__=="__main__":
    main()