'''
初始状态： A2218873A 0015000,DW4149,Start

判断前工位： A2218873A 0015000,DW4149,Pre_State_Check

前工位判断结果： A2218873A 0015000,DW4149,Pre_State_OK
	             A2218873A 0015000,DW4149,Pre_State_NG
工程OK或者NG:    A2218873A 0015000,DW4149,Finish
'''


import re

#存放路径
path = "C:/PHOENIX/SEQUENCE/temp/start.txt"

text = ''

file = open(path)
for line in file:
    text = text + line
file.close()

text = text.strip()

#这里的text 是str类型，所以正则来处理获得状态
temp_list = re.split(r'[,]', text)

R0 = temp_list[0]
R1 = temp_list[1]
R2 = temp_list[2]

#开始指令
send_write = R0 + ',' + R1 + ',' + 'Pre_State_Check'

file_send = open(path, 'w')
file_send.write(send_write)
file_send.close()

