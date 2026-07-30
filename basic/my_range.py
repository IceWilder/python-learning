def my_range(num):
    n = 0
    while n < num:
        yield n
        n += 1


for i in my_range(5):
    print(i)
