from functools import reduce

Add = lambda A,B : A + B

def main():
    list = []
    size = int(input("Enter number of elements:"))

    for i in range(size):
        NO = int(input())
        list.append(NO)

    print("User entered numbers are",list)

    Tot = reduce(Add,list)

    print("Addition of all elements in list are: ",Tot)


if __name__ == "__main__":
    main()
