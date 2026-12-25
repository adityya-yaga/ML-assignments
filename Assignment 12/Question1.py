def vowel_consonant(A):
    if A in ("a,e,i,o,u,A,E,I,O,U"):
        print("vowel")
    else:
        print("consonant") 
    return A         

    
def main():
    A = str(input("Enter your Character : "))
    vawel=vowel_consonant(A)
    print(vawel)
    
if __name__ == "__main__":
    main()