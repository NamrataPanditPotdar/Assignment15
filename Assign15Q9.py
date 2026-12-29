from functools import reduce

Product = lambda A,B : A * B

def main():
    Data = []
    size = int(input("Enter number of elements in a list"))
    print("Enter the elements: ")

    for i in range(size):
        NO = int(input())
        Data.append(NO)

    print("User entered list",Data)

    Ans = reduce(Product,Data)

    print("Product of all elements in list is:",Ans)



if __name__ == "__main__":
    main()