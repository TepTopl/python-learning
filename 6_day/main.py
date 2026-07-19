import time
def make_multiplier(n):
    def new_func(x):
        return x*n
    return new_func

times_two = make_multiplier(2)
print(times_two(5))  # 10
print(times_two(10))  # 20

def repet(n):
    def uppercase(func):
        def wrapping(*args, **kwargs):
            # start = time.time()
            func(*args, **kwargs)
            # stop = time.time()
            # dt = start - stop
            # print(dt)
            print ([(func(*args, **kwargs)+' ') * n])
        return wrapping
    return uppercase


@repet(3)
def write(x):
    return x

a = 'Привет мир'
write(a)