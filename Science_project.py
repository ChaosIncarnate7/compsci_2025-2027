import csv

from io import StringIO
data = "x,y\nx,y\nx, y"
r = csv.reader(StringIO(data))
for row in r:
  print(row) 

#function name: proces_data()
#inputs: external
#outputs: list of lists 




def BinToDec(strBin: str) -> int:
    strLen = len(strBin)
    intDec = 0
    for x in range(strLen):
        intDec += int(strBin[x]) * 2**(strLen - 1 - x)
    return intDec

def StrToDec(strDec: str) -> int:
    strLen = len(strDec)
    intDec = 0
    for x in range(strLen):
        intDec += int(strDec[x]) * 10**(strLen - 1 - x)
    return intDec

def HexToDec(strHex: str) -> int:
    strLen = len(strHex)
    intDec = 0
    cHex:str = "0123456789ABCDEF"

    for x in range(strLen):
        intDec += cHex.index(strHex[x].upper()) * 16**(strLen - 1 - x)
    return intDec

file = None

try:
    file = open("binary.txt", "r")
    file_content = file.read()
    file.close

    tabBin = file_content.splitlines()

    file = open("decimal.txt", "r")
    file_content = file.read()
    file.close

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


    file = open("compare.txt", "w")
    for x in tabCompare:
        file.write(str(x) + "\n")

 #   print(HexToDec("F0"))


except FileNotFoundError as e:
    print("File not found")
except Exception as e:
    print(str(e))
finally:
    file.close










#tab = ["1010","11","1100","11000000001",""]

#for y in tab:
#    print(y,"b = ", BinToDec(y),"d")




