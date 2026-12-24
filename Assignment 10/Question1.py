def table(NO):
    for i in range(1,11):
        print(NO*i)


def main():
    a =int(input("enter your table number: "))
    ANS = table(a)

    
if __name__=="__main__":
    main()