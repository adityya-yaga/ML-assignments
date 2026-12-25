def reverse(a):
    value = 0
    while a>0:
        digit =a%10
        value = value*10 + digit
        a=a//10

    return value    

def main():
    a =int(input("enter your Number : "))
    total = reverse(a)
    print(total)

if __name__ =="__main__":
    main()