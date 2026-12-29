ChkEven = lambda NO1 : (NO1 % 2 == 0)     


def main():
    Data = []

    Size = int(input("Enter number of elements: "))

    print("Enter the elements:")

    for i in range(Size):
        NO = int(input())
        Data.append(NO)

    print("User enterd numbers",Data)

    FData = list(filter(ChkEven,Data))

    print("Even numbers in list")
    print(FData)



if __name__ == "__main__":
    main()