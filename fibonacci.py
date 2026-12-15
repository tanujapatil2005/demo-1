x = int(input("Enter the num1 :"))
first = 0
sec = 1
print(" ", first)
print(" ", sec)
for i in range(3,x+1):
    fibo = first + sec
    first = sec
    sec = fibo
    print(" ", fibo)
    

    