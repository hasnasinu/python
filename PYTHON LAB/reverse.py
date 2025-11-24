def read_num():
    num=int(input("enter a  number with atleast 4 digits"))
    if num < 1000: 
        print("Please enter a number with at least 4 digits.")
    else:

        reversed_num = reverse(num)
        print("Original number:", num)
        print("Reversed number:", reversed_num)


def reverse(num):
    reverse = 0
    while num > 0:
        digit = num % 10
        reverse= reverse  * 10 + digit
        num //= 10
    return reverse
read_num()
