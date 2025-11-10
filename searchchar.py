varfname = input("Enter the file name: ")
varword = input("Enter the character to search: ")

varcnt = 0
with open(varfname, 'r') as varf:
    for varline in varf:
        varwords = varline.split()
        for j in varwords:
            if (j == varword):
                varcnt += 1
print("The character '{}' occurred {} times in the file.".format(varword, varcnt))