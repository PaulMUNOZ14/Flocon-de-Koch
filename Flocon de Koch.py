from turtle import *
def flocon(n, d):
    if n ==1:
        forward(d)
    else:
        flocon(n-1, d/3)
        left(60)
        flocon(n-1, d/3)
        right(120)
        flocon(n-1, d/3)
        left(60)
        flocon(n-1, d/3)

def replic(n, d):
    for k in range(3):
        flocon(n, d)
        right(120)

replic(5, 500)
