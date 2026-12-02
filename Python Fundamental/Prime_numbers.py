# Prime Numbers
for i in range(2, 51):
    prime_number = True
    for j in range(2, i):
        if i % j == 0:
            prime_number = False
    if prime_number:
        print(i)   

# Fibonacci Sequence
a = 0
b = 1
for i in range(5):
    print(a)
    c = a + b
    a = b
    b = c
