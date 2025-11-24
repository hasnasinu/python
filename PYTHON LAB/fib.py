
import math
def fibonacci(n):
    series = []
    a, b = 0, 1
    for i in range(n):
        series.append(a)
        a, b = b, a + b
    return series

def area_rectangle(length, width):
    return length * width

def area_circle(radius):
    return math.pi * radius * radius
