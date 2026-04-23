def print_seq(n):
    a,b = 0,1
    print(a,b,end=",")
    for i in range(n-2):
        temp = a
        a = b
        b = temp+b
        print(b,end=",")

if __name__ == "__main__":
    print_seq(int(input("Enter Number: ")))