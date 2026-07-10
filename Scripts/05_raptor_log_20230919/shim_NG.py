# -*- coding: utf-8 -*-
'''
get_from_phoenix.txt格式：
初始等待状态：空文件
发送：A5028950A,5999999,Start
'''
import re

#存放路径
path = "C:/PHOENIX/SEQUENCE/temp/send_to_Phoenix.txt"
text = ''



R0 = 'A5028950A'
R1 = '5999999'


#开始指令
send_write ='NG' + ',' + R0 + ',' + R1

file_send = open(path, 'w')
file_send.write(send_write)
file_send.close()
