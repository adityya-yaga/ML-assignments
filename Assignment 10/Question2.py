def N_number(a):

    sum = 0
    for i in range(1,a+1):
        sum = sum + i
    return sum
  
def main():
    a = int(input("Enter your Number: "))
    total_sum = N_number(a) 
    print(total_sum)

if __name__ =="__main__":
    main()