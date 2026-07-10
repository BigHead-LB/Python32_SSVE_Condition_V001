# -*- coding: utf-8 -*-
import re
import time
from System.IO import *
#存放路径
path = "C:/LaserAxisAdjustment/log"
path_date = "C:/PHOENIX/SEQUENCE/temp/Mirror_ADJ_last_number_date.txt"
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

#判断是存在文件
if File.Exists(path) == True:
    print("存在" + path)
    pass
else:
    R9 = -1
    print("不存在" + path)
    NotifyInspectionFailed(path + "不存在 : NG")

#读取log的内容，然后处理
file = open(path)
for line in file:
    result.append(list(line.strip('\n').split(',')))
file.close()


#log 格式 AT024546A,0000001,0.16,2.35,0.80,7183,2369,2422,2100,2040,1440,3150,3210,2070,2100,1430,68.788,63.083,67.503,116.005,65.40,35.00,179.578,2.000,179.440,1.999,88.326,1.899,48.453,48.397,32.50,100.214,1.699,47.600,-1.871,65.500,-2.885,NG,11:19:00
#判断最后一行log的时间，是否和上一个log的一样，并且一定要保证OK
if result[len(result)-1][len(result[(len(result)-1)])-2] == 'OK' and result[len(result)-1][len(result[(len(result)-1)])-1] != last_Number_date:
    #制番号,Snumber
    R0 = result[len(result) - 1][0]
    R1 = result[len(result) - 1][1]
    #last set time
    R7 = result[len(result)-1][len(result[(len(result)-1)])-1]

    #data
    R8 = result[len(result) - 1]
    R9 = 0
    print("记录log")
else:
    R9 = -1
    print("log不上传")

