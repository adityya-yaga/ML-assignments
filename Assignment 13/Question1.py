def area(a,b):
    ANS = a*b
    print("area is: ",ANS)
    
def main():
    a = float(input("Enter your Length of Rectangle: "))

    b = float(input("Enter your width of Rectangle: "))
    area(a,b)

if __name__ == "__main__":
    main()