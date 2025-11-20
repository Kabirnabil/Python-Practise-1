a=5
b=6
def even_odd():
    global a,b
    if a%2==0:
        print("even")
    else:
        print("odd")
    if b%2==0:
        print("even")
    else:
        print("odd")
even_odd()