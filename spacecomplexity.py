def sum(n):
    return n*(n+1)/2
print("the sum is:", sum(10))


print("the result when providing N elements is:" )
def sum2(n):
    total=0
    for i in n :
        total=total+i
    return total
n=[2,6,8,10]
print("the sum is:", sum2(n))
print("the result of N elements is O(n))")

