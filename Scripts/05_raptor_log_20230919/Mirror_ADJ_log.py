# -*- coding: utf-8 -*-
import re
import time
#from System.IO import *
#存放路径
path = "C:/LaserAxisAdjustment/log"
path_date = "C:/PHOENIX/SEQUENCE/temp/last_number_date.txt"
result = []
text = ''
last_Number_date = ''
#组合获取文件夹路径
R7 = time.strftime('%Y%m%d', time.localtime(time.time()))
R6 = path = path + '/' + R7 +  '.txt'


#读取上一个的时间日期
file_date = open(path_date)
for line in file_date:
    text = text + line
file_date.close()
text = text.strip()
#这里的text 是str类型，所以正则来处理获得状态
temp_list = re.split(r'[,]', text)
last_Number_date = temp_list[0]
'''
#判断是存在文件
if File.Exists(path) == True:
    print("存在" + path)
    pass
else:
    R9 = -1
    print("不存在" + path)
    NotifyInspectionFailed(path + "不存在 : NG")
'''
#读取log的内容，然后处理
file = open(path)
for line in file:
    result.append(list(line.strip('\n').split(',')))
file.close()

print(result[0])
