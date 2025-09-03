with open("week4.txt","w") as f:
    f.write("Lynn\n")
    f.write("Ted\n")
    f.write("Ribe\n")
    f.write("Hope\n")
    f.write("James")
    f.close()

with open("week4.txt","r") as f:
    result = f.read()
    print(result)

with open("modified_week4.txt","w") as g:
    g.write(result.upper())
    g.close()

with open("modified_week4.txt","r") as g:
    modify = g.read()
    print(modify)
    g.close()

filename = input("Please, enter the name of the file:")

try:
    with open(filename,"r") as y:
        content = y.read()
except:
    print("This file does not exist at all. TRY AGAIN ")