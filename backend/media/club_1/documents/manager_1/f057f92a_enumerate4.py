# Enumerates the values from start in steps of size step that are less than stop
def myrange(start, stop=None, step=1):
    assert step>0, f"only positive steps implemented in myrange: {step}"
    i = start
    while i<stop:
        yield i
        i += step

print("list(myrange(2,30,3)):",list(myrange(0,30,3)))