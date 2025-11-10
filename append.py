varFname = input("Enter your file name: ")

# Open file in append mode
with open(varFname, 'a') as varf3:
    varStr1 = input("Enter the string to append:\n")
    varf3.write("\n" + varStr1)

# Display file contents
print("The content of the file is:")
with open(varFname, 'r') as varf4:
    for line in varf4:
        print(line, end='')