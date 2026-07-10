# coding=utf-8

# 这里面是感受一下异常的传递使用，
# 主要是主动抛出异常


def input_password():
    pwd = input("请输入密码:")

    if len(pwd) >= 8:
        return pwd

    print("主动抛出异常")
    #穿件异常对象，然后raise
    ex = Exception("密码长度不够")
    raise ex

#提示用户输入密码

try:
    print(input_password())
except Exception as result:
    print(result)
