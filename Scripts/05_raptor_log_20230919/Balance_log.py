# -*- coding: utf-8 -*-
import re
#存放路径
path = "C:/Users/Administrator/Desktop/balance_log/07-22.txt"
text = ''


file = open(path)
for line in file:
    text = text + line
file.close()
text = text.strip()

#根据号码找出是哪一行,没找到的话直接NG
temp_index = text.rfind('A2218872A 0015000,DW4149', 0, len(text))

if temp_index == -1:
    NotifyInspectionFailed("状态 : NG")

temp_list = text[temp_index:len(text)]


#正则表达式 以'/n' 来分割，选择第一个内容 str
data_str = re.split(r'[\n]', temp_list)[0]
data_list = re.split(r'[,]', data_str)
#获取倒数五个数据
data_list = data_list[-6:-1]

R1 = data_list[0]
R2 = data_list[1]
R3 = data_list[2]
R4 = data_list[3]
R5 = data_list[4]


