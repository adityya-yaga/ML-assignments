def odd_Number(a):
    for i in range(1,a+1):
        if(i%2!=0):
            print(i)
           
    return i

def main():
    a = int(input("enter your number: "))
    total_odd_number =odd_Number(a)

    print(total_odd_number)


if __name__ == "__main__":
    main()