from functools import reduce

Min = lambda A,B : A if A < B else B

def main():
    list = []
    size = int(input("Enter number of elements:"))

    for i in range(size):
        NO = int(input())
        list.append(NO)

    print("User entered numbers are",list)

    Res = reduce(Min,list)

    print("Minimum element in list is: ",Res)


if __name__ == "__main__":
    main()
