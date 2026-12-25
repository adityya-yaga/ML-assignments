def count(a):
    value = len(str(a))
    return value
   
def main():
    a =int(input("enter your Number : "))
    result = count(a)
    print(result)
    
if __name__ =="__main__":
    main()