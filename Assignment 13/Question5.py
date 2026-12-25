def Display(a):
    if(a>=75):
        print("Distincation")
    elif(a>=60):
        print("first class")
    elif(a>=50):
        print("Secand Class")
    else:
        print("Fail")

    return a

def main():
    a = float(input("enter your marks: "))

    Display(a)
    
if __name__ =="__main__":
    main()