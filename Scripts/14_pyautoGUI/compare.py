#coding = utf-8
from difflib import  Differ
import chardet

d = Differ()

str_ng = "‪C:/Users/Administrator/Pictures/get.png"
str_ok = "C:/Users/Administrator/Pictures/get.png"

diff = d.compare(str_ng.splitlines(), str_ok.splitlines())
print('\n'.join(list(diff)))

# print(chardet.detect(str_ok))
