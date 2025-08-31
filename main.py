import typing
from typing import List
from fastapi import FastAPI, Path, Body
from fastapi.responses import HTMLResponse, FileResponse

# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# print(sum(lst))
# print(lst[:])
#
# print("_________________________________________________")
#
# print(id(lst))
# print(id(lst[:]))
#
# print("_________________________________________________")
# a = (1, 2, 3, [], 5)
#
# def foo(number: int, my_list):
#     my_list.append(number)
#     return my_list
#
# print(foo(22, lst[:]))
#
# print(foo(33, lst[:]))
#
# print(lst)
# try:
#     if hash(a):
#         print('hashable')
# except Exception as e:
#     print(e)
# my_tuple = (1, 2, 3, 4, 5, 6)
# print(type(my_tuple))
#
# my_set = {1: "dsf"}
# print(type(my_set))
#
# numb = 1
# print(id(numb))
#
# numb = 2
# print(id(numb))

app = FastAPI()

@app.get("/")
async def root():
    return FileResponse("index.html")


@app.post("/calculate")
async def calculate(data: dict = Body(...)):
    num1 = data["num1"]
    num2 = data["num2"]
    return {"result": num1 + num2}
