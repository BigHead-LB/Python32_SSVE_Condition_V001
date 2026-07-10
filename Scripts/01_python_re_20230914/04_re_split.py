#coding=utf-8

import re

#re.split(pattern, string, maxsplit=0, flags=0)
#按照能够匹配的子串将字符串分割后返回list

result = re.split(r'[\s\,\;]+', 'a,b,;; c d')
print(result)
