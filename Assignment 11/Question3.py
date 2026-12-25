def sum(a):
   value = 0
   for i in str(a):
       value=value+int(i)
   return   value

def main():
    a =int(input("enter your Number : "))
    total = sum(a)
    print(total)

if __name__ =="__main__":
    main()