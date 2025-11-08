lines_to_write=["First line","Second line","third line"]

with open("my_file.txt","w") as f:
    for line in lines_to_write:
        f.write(line+"\n")

with open("my_file.txt","a") as f:
    f.write("New line was appended")

with open("my_file.txt","r") as f:
    print(f.read())