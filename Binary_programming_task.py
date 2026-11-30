def BinaryToDec():                          #wrote a function that converts binary to decimal
    for num in [8, 18]:
        n = num
        b = ""
    while n > 0:
        b = str(n % 2) + b
        n //= 2
    print(b)


def HexadecimalToDec():                  #wrote a function that converts hexadecimal to decimal
    cHex:str = "0123456789ABCDEF"
    integer = int(cHex, 16)
    return integer
    

file = None   #I had to set the file to none because otherwise python would not recognise 'file' for me (I don't know why)

try:
    file = open("decimal.txt", "r")  #the file is opened and read
    file_content = file.read()
    file.close

    tabBinDec = file_content.splitlines()  
    tabHexDec = file_content.splitlines()

    tabBinaryToDec = len(tabBinDec)
    tabHexadecimalToDec = len(tabHexDec)
    TabBinDecLen = len(tabBinaryToDec)
    TabHexDecLen = len(tabHexadecimalToDec)

    Results = []   #created a list for the conversions
    for x in range(min(TabHexDecLen, TabHexDecLen)):
        if x == None:
            print("N/A")
        if x > 0:
            print("N/A")
        else:
            if BinaryToDec(tabBinDec[x]) == HexadecimalToDec(int(tabHexDec[x])):
                Results.append(x+1)

        file = open("results.txt", "a")   #this will create a 'results' file and add the variables that fit the criteria into it
        for x in Results:
            file.write(str(x) + "\n")  


except FileNotFoundError as e:
    print("File not found")
except Exception as e:
    print(str(e))
finally:
    file.close


