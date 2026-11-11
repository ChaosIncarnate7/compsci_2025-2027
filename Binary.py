

file = None

#try:
#    file = open("filename.txt", "r") 
#    content = file.read()
#    print(content)
#except FileNotFoundError as e:
#    print("File not found")
#except Exception as e:
#    print(str(e))
#finally:
#    file.close

def BinToDec(strBin: str) -> int:
    BinLen = len(strBin)
    intDec = 0
    for x in range(BinLen):
        intDec += int(strBin[x]) * 2**(BinLen - 1 - x)
    return intDec


tab = ["1010","11","1100","11000000001"]

for y in tab:
    print(y,"b = ", BinToDec(y),"d")



