def factors(A):
    for i in range(1,A+1): 
        if (A%i==0):
            print(i)

    return i           

def main():
    A = int(input("Enter your Character : "))
    ANS=factors(A)
    print(ANS)
    
if __name__ == "__main__":
    main()