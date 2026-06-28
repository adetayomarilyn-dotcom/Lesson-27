lis_t = [1, 2, 3, 4]
def square(n):
    return n * n

squared = map(square, lis_t)
print(list(squared))