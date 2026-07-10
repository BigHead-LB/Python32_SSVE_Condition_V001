import re

str = "2f3d475d677d8895a0b8c0d4e8172f3d475d677d8d9ba0b8c0d4e8172f3d"

list_target = re.findall(r'.{12}', str)

for index , value in enumerate(list_target):
    print("index:%d , value:%s" %(index, value))
