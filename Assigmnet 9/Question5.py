def calculation(A):
    if (A%3==0):
        print("Divisible by 3 and 5")
    elif(A%5==0):
        print("Divisible by 3 and 5")    
    else:
        print("not divisible (reminder)")    

    return A    


def main():
    a=int(input("Enter your number : "))
    value = calculation(a)


if __name__ == "__main__":
    main()
