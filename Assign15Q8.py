ChkDiv = lambda NO : NO % 3 == 0 and NO % 5 == 0

def main():
    Data = []
    size = int(input("Enter number of elements:"))

    for i in range(size):
        NO = int(input())
        Data.append(NO)

    print("User entered numbers: ",Data)

    FData = list(filter(ChkDiv,Data))

    print("Filtered list numbers with divisible by 3 and 5:",FData)


if __name__ == "__main__":
    main()

    