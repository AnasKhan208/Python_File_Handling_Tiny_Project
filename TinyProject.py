from pathlib import Path
import os

def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
    try:
        readfileandfolder()
        name = input("Enter your file name: ")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("What you want to write in this file: ")
                fs.write(data)
            print(f"File created successfully")
        else:
            print("This file already exist")
        
    except Exception as err:
        print(f"An error occured as {err}")

def readfile():
    try:
        readfileandfolder()
        name =  input("which file you want to read: ")
        p= Path(name)
        if p.exists() and p.is_file():
            with open(p,'r') as fs:
                data = fs.read()
                print (data)
            print("Readed successfully")
        else:
            print("The file doesn't exist")
    except Exception as err:
        print(f"An error occured as {err}")

def updatefile():
    try:
        readfileandfolder()
        name = input("Which file you want to update? -->")
        p = Path(name)

        if p.exists() and p.is_file:
            print("PLease\nPress 1 for changing the name of your file")
            print("Press 2 for overwriting the data of your file")
            print("Press 3 for appending some content in your file")
            print("Press 4 for delete your file")

            response = int(input("Give your response: "))

            if response == 1:
                name2 = input("Give your file name: ")
                p2= Path(name2)
                p.rename(p2)
                print(f"Your file renamed succcessfully as {p2}")

            if response == 2:
                with open (p,'w') as fs:
                    data = input("Enter what you want to write this willl ovwewrite the data")
                    fs.write(data)

            if  response == 3:
                with open as fs:
                    data = input("Enter what you want to append in this file: ")
                    fs.write(" "+ data)

    except Exception as err:
        print(f"An error occured as {err}")
        
def deletefile():
    try:
        readfileandfolder()
        name = input("Enter the file name you want to delete: ")
        p = Path(name)
        if p.exists() and p.is_file:
            os.remove(name)
            print("File deleted successfully")
        else: 
            print("No such file exist")
    except Exception as err:
        print(f"An error has occured as {err}")
        

print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for delete a file")

check = int(input("Please Give your response: "))

if check == 1:
    createfile()
if check == 2:
    readfile()
if check == 3:
    updatefile()
if check == 4:
    deletefile()