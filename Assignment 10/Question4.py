def Even_number(a):
    
    for i in range(1,a+1):
            if i % 2==0:
                print(i)
    return i           

def main():
    a = int(input("enter your number: "))
    total= Even_number(a)

if __name__ =="__main__":
    main()