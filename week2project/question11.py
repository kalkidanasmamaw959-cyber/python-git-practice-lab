x=int(input("Enter non negative integer: "))
def sqrt(x):
    result=0
    while (result + 1)*(result + 1) <= x:
        result+=1

    return result
print(f"Square root: {sqrt(x)}")