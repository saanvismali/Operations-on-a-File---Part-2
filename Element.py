# Program to eliminate repeated lines from a file 

# creating the output file
outputFile = open("UpdatedFile.txt", "w")

# reading the input file
inputFile = open("Repeated.txt", "r")

# hold lines already seen
lines_seen_so_far = set()
print("Eliminating duplicate lines...")
# iterating each line in the file 
for line in inputFile:
    
# checking if line is unique
  if line not in lines_seen_so_far:

    # write unique lines to lines_seen_so_far
    lines_seen_so_far.add(line)
    
# closing all files
inputFile.close()
outputFile.close()