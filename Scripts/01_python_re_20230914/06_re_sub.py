#coding=utf-8

import re

# re.sub(pattern, repl, string, count=0, flags=0)
#替换目标的字符的, repl 也是可以是一个函数

phone = "2004-959-559 # 这是一个电话号码"

num = re.sub(r'#.*$', "", phone)
print("电话号码:", num)

