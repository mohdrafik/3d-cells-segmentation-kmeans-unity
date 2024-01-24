# def greet(name):
#     # print("hello my friend")
#     return f"hello my friend! {name} "

# def hello(name2):
#     str1 = input("enter a name:")
#     dtr2 = greet(name2)
#     print((dtr2) + str1)

# hello("jaka")
# import garbage2
# # name1=input("enter any name:")
# print(garbage2.greet("name1"))
# def fact(x):
#     if x == 0 or x == 1:
#         return 1
#     # elif x ==2:
#     #     return x*(x-1)
#     else:
#         return x*fact(x-1)


def fact(x):
    if x == 0 or x == 1:
        return 1
    else:
        return x*fact(x-1)
    
    
if __name__ =="__main__":
    no = int(input("enter the no:"))
    result = fact(no)
    print(f"Fcatorial value of {no} is:{result}")




    
    