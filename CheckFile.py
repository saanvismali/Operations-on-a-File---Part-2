# create  a new file 
new_file = open('New_File.txt', 'x')
new_file.close()

# check if file is Exists
import os
print("Checking if New_File.txt exists...")
if os.path.exists("New_File.txt"):
    print("New_File.txt exists.")
else:
    print("New_File.txt does not exist.")

    # create a new file if it does not exist
    my_file = open("my_file.txt", "w")
    my_file.write("Hi! I am penguin and I am 1 yr old")
    my_file.close()

    # delete file name codingal.txt
    os.remove("Codingal.txt")

    #delete the folder
    os.rmdir("Folder")