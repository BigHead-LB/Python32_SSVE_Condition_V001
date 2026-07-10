# coding = utf-8

import re

s = '="湖泊与积雪覆盖的群山摄影高清图片" src="http://img.daimg.com/uploads/allimg/231120/3-231120224Z10-L.jpg" \
alt="湖泊与积雪覆盖的群山摄影高清图片">湖泊与积雪覆盖的群山摄影高清图片</a></li><li><a target="_blank" h\
ref="http://www.daimg.com/photo/202311/photo_267078.html" title="大雪过后的山间树林等风光摄影图片"><img t\
itle="大雪过后的山间树林等风光摄影图片" src="http://img.daimg.com/uploads/allimg/231120/3-2311202239410-L.jpg" '

# s = "abcdefg"
ret = re.findall(r'src=\"[\S]*.',s)
print(ret)

