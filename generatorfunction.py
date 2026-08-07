# lot of data - lot of memory

# 1GB - 1GB is occupied


def numbers():
    yield 1
    yield 2
    yield 3


# result = numbers()
# print(result)
# print(next(result))
# print(next(result))
# print(next(result))


for i in numbers():
    print(i)