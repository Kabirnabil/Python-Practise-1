a = 5
b = 6

def swap():
    global a, b
    a,b = b,a
    print(a,b)
swap()