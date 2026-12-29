x=int(input("Enter a number: "))
def is_palindrome(num):
    original_num = str(num)
    reversed_num = original_num[::-1]
    return original_num == reversed_num
print(is_palindrome(x))