def Funcation(A):
    for i in range(1,A+1):
        print(i,end=",")

    return i

def main():
    A = int(input("Enter your Character : "))
    String=Funcation(A)
    print(String)
    
if __name__ == "__main__":
    main()