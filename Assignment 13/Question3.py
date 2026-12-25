def perfect(a):
    sum=0
    for i in range(1,a):
     if a%i==0:
      sum= i+sum

    if sum==a:
        print("Perfect Number:")
    else:
        print("not perfect Number:")   

def main():
    a = int(input("Enter your Number: "))
    perfect(a)

if __name__ == "__main__":
    main()