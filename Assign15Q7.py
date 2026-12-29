def ChkStr(Data):
    if len(Data) > 5:
        return Data

def main():
    Names = []
    size = int(input("Enter number of strings in a list: "))
    print("Enter list of strings")

    for i in range(size):
        chars = input()
        Names.append(chars)

    print("User enteredlist of strings",Names)

    FData = list(filter(ChkStr,Names))

    print("Filtered list with length greater than 5",FData)



if __name__ == "__main__":
    main()
