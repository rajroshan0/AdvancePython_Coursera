varInput = input("Enter the text")
lineCount = 0
with open (varInput, 'r') as i:
    for varline in i:
        lineCount+=1
    print("Total lines is : ",lineCount)