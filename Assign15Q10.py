from functools import reduce

Add = lambda NO1,NO2 : NO1+NO2

ChkEven = lambda NO : NO%2 == 0

def main():     
     Data = []
     size = int(input("Enter number of elements in a list : "))

     print("Enter the elements: ")    
     for i in range(size):
        NO = int(input())
        Data.append(NO)
    
     print("User entered list",Data)

     FData = list(filter(ChkEven,Data))
     print("Even numbers in list",FData)

     Ans = reduce(Add,FData)
     print("Sum of even numbers in list is ",Ans)

if __name__ =="__main__":
    main()
