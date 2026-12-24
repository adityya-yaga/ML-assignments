def cube(C):
    Value =None
    Value= C*C*C
    return Value


def main():
    A = int(input("enter your number :"))
    ANS = cube(A)
    print("cube is :",ANS)


if __name__ == "__main__":
    main()