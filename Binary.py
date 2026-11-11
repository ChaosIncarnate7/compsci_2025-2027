def BinToDec(strBin: str) -> int:
    BinLen = len(strBin)
    intDec = 0
    for x in range(BinLen):
        intDec += int(strBin[x]) * 2**(BinLen - 1 - x)
    return intDec

file = None

try:
    file = open("binary.txt", "r")
    file_content = file.read()
    file.close

    tabBin = file_content.splitlines()

    file = open("decimal.txt", "r")
    file_content = file.read()

    tabDec = file_content.splitlines()


    tabBinLen = len(tabBin)
    tabDecLen = len(tabDec)

    if tabBinLen != tabDecLen:
        print("Number of lines in Bin [",tabBinLen,"] and Dec [",tabDecLen,"] files is unequal, considering the smaller one.")
    else:
        print("There is equal number of lines Bin and Dec files = ",tabDecLen)
        

    tabCompare = []
    for x in range(min(tabBinLen, tabDecLen)):
        if BinToDec(tabBin[x]) != int(tabDec[x]):
            tabCompare.append(x+1)
            print(tabBin[x],"!=", tabDec[x], "at line:",x+1 )
        else:
            print(tabBin[x],"==", tabDec[x])
            


except FileNotFoundError as e:
    print("File not found")
except Exception as e:
    print(str(e))
finally:
    file.close










#tab = ["1010","11","1100","11000000001",""]

#for y in tab:
#    print(y,"b = ", BinToDec(y),"d")



