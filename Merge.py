# program to merge two files into a third file

# reading data from file1
with open('Codingal.txt') as fp:
    data1 = fp.read()

# reading data from file2
with open('Codingal.txt') as fp:
    data2 = fp.read()

# merging 2 file
# to add the data of file2
# from next line
data1 +=  "\n"
data1 += data2
print(" merging two files....")
with open('MergedFile.txt', 'w') as fp:
    fp.write(data1)