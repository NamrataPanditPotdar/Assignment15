Square = lambda NO1 : NO1 * NO1        


def main():
    Data = []

    Size = int(input("Enter number of elements: "))

    print("Enter the elements:")

    for i in range(Size):
        NO = int(input())
        Data.append(NO)

    MData = list(map(Square,Data))

    print("Squares of numbers in list")
    print(MData)



if __name__ == "__main__":
    main()