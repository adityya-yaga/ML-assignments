def factorial(n):

    sum = 1
    for i in range(1,n+1):
        sum = sum * i

    return sum


def main():
    n = (int(input("enter your number: ")))
    total = factorial(n)
    print(total)

if __name__=="__main__":
    main()