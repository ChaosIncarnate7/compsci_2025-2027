def BinToDec(strBin: str) -> int:
    BinLen = len(strBin)
    intDec = 0
    for x in range(BinLen):
        intDec += int(strBin[x]) * 2**(BinLen - 1 - x)
    return intDec

file = None

try:
    file = open("binary.txt", "r")

    for line in file:
        strLine = line.strip()
        print(strLine, BinToDec(strLine))

except FileNotFoundError as e:
    print("File not found")
except Exception as e:
    print(str(e))
finally:
    file.close

try:
    file = open("decimal.txt", "r")

    for line in file:
        strLine = line.strip()
        print(strLine)

except FileNotFoundError as e:
    print("File not found")
except Exception as e:
    print(str(e))
finally:
    file.close









#tab = ["1010","11","1100","11000000001",""]

#for y in tab:
#    print(y,"b = ", BinToDec(y),"d")



