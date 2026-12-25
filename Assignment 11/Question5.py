def palindrome(a):
    temp = a
    rev = 0

    while a>0:
        digit=a%10
        rev = rev*10+digit
        a=a//10

    if temp ==rev:
        print("palindrome number")
    else:
        print("not palindrome number")         

def main():
    a =int(input("enter your Number : "))
    palindrome(a)

if __name__=="__main__":
    main()