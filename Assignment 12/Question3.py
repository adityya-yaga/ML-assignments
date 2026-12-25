def Addition(A,B):
    result = 0
    result = A + B

    return A+B

def Subtraction(A,B):
    result = 0
    result = A - B
    
    return A-B

def Multiplication(A,B):
    result = 0
    result = A * B
     
    return A*B   

def Division(A,B):
    result = 0
    result = A / B
        
    return A/B

def main():
    A = int(input("Enter your Character : "))

    B = int(input("Enter your Character : "))

    print("Addition is: ",Addition(A,B))
    print("Subtraction is: ", Subtraction(A,B))
    print("Multiplication is : ",  Multiplication(A,B))
    print("Division is: ",   Division(A,B))

    
    
if __name__ == "__main__":
    main()