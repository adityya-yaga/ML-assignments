def prime(a):
   if a<=1:
      print("not a prime number")
   count=0
   
   for i in range(1,a+1):
       if a%i ==0:
           count+=1

   if count==2:
        print("prime number")
   else:
        print("not prime number")    

def main():
    a =int(input("enter your Number : "))
    prime(a)

if __name__=="__main__":
    main()