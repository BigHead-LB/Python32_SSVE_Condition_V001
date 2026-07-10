#coding=utf-8
# re.finditer(pattern, string, flags=0)
#这个找到的内容，返回后是一个迭代器

import re

it = re.finditer(r"\d+", "123a32bc43")

for match in it:
    print(match.group())
