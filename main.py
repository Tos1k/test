import typing
from typing import List


def main_foo():
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    print(sum(lst))
    print(lst[:])

    print("_________________________________________________")

    print(id(lst))
    print(id(lst[:]))

    print("_________________________________________________")
    a = (1, 2, 3, [], 5)

    def foo(number: int, my_list):
        my_list.append(number)
        return my_list

    print(foo(22, lst[:]))

    print(foo(33, lst[:]))

    print(lst)
    try:
        if hash(a):
            print('hashable')
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main_foo()
    print("main_foo working")
