# coding=utf-8
import math
# import binascii
import serial
import re
import sys
import os

#保留本地log ，上一次测量的log
def print_victory_log(log_detail):
    victory_comread_log = os.getcwd() + "\com_port_data_read.txt"
    f_log = open(victory_comread_log, 'w')
    f_log.write(log_detail)
    f_log.close()

#com口读取，这里 com_port ?, bps = 2400
def com_read(com_port):
    try:
        # 端口：CNU； Linux上的/dev /ttyUSB0等； windows上的COM3等
        portx = com_port
        # 波特率，标准值有：50,75,110,134,150,200,300,600,1200,1800,2400,4800,9600,19200,38400,57600,115200
        bps = 2400

        # 超时设置，None：永远等待操作；
        #         0：立即返回请求结果；
        #        其他：等待超时时间（单位为秒）
        timex = None

        # 打开串口，获取串口对象
        ser = serial.Serial(portx, bps, timeout=timex)
        # print("串口详细参数:", ser)

        # # 十六进制的发送
        # result = ser.write(chr(0x06).encode("utf-8")) # 写数据
        # print("写总字节数：", result)

        # 十六进制的读取
        # print(ser.read(24).hex())  # 读取一个字节

        read_data = ser.read(30).hex()
        # print("-------------")
        ser.close()  # 关闭串口

    except Exception as e:
        print("error", e)

    return read_data


# 计算数值
def calc_voltage(carry_bit, data):
    temp = int(data[0]) * 10 ** (int(carry_bit) - 1) + \
           int(data[1]) * 10 ** (int(carry_bit) - 2) + \
           int(data[2]) * 10 ** (int(carry_bit) - 3) + \
           int(data[3]) * 10 ** (int(carry_bit) - 4)
    #    print(temp)
    return temp


# 遍历后反馈显示数字, -1 就是非 0-9
def display_data(commond_revice, positive_number_list):
    display_data = -1
    for index, hex_value in enumerate(positive_number_list):
        #    print(hex_value , index)
        if commond_revice == hex(positive_number_list[index]):
            display_data = index
            # print(index)
    return display_data


# 17 2F 3D 47 5D 67 7D 88 95 A0 B8 C0 D4 E8
# 共阳 0-9, a-f
positive_number_list = [0x7d, 0x05, 0x5b, 0x1f, \
                        0x27, 0x3e, 0x7e, 0x15, \
                        0x7f, 0x3F]

# 共阴 0-9, a-f
nagative_number_list = []

# 小数点的状态位 初始状态位 0无小数点
radix_point = 4
# 正负的判断位 0为正
plus_minus = 0

com_port_set = sys.argv[1]
#com_port_set = "COM4"

# 读取万用表里面的数据
str = com_read(com_port_set)
#str = "8895a0b8c0d4e8172f3d475d677d8895a0b8c0d4e8172f3d475d677d8895"
#str = "172f3d435f6975879da0b0c0d4e8172f3d435f6975879da0b0c0d4e8172f"
#str = "172f3d475d60758b9fa0b8c0d4e817"
#print(str)


#LB 第一个正则表达式：172+.{25}17+   => 匹配172开头+ 任意字符25个 + 17结尾的字符串
#str = re.findall(r'172+.{25}17+', str)[0]
str = re.findall(r'172+.{25}17+', str)[0]
com_read_data = str
#print(com_read_data)

if str == None:
    print("is NONE")
    exit()

# 截取反馈的字符
# 2X3X 千 最高位表正负
# 4X5X 百 最高位是百位前的小数
# 6X7X 个 最高位是十位前的小数
# 8X9X 个 最高位是个位前的小数
#a,b,c,d 是表示显示的符号的
commond_revice_23 = str[2:4][1] + str[4:6][1]
commond_revice_45 = str[6:8][1] + str[8:10][1]
commond_revice_67 = str[10:12][1] + str[12:14][1]
commond_revice_89 = str[14:16][1] + str[16:18][1]
commond_revice_a = str[18:20][1]
commond_revice_b = str[20:22][1]
commond_revice_c = str[22:24][1]
commond_revice_d = str[24:26][1]
#判断尾号是V还是mv

#print(commond_revice_89)
#print(commond_revice_b)
#print(commond_revice_d)
if commond_revice_b == '8' and commond_revice_d == '4':
    symbol = 'mv'
else:
    symbol = 'v'


# 判断符号位 外加 转换为hex类型
if commond_revice_23 >= "80":
    #    print("最高位是负")
    commond_revice_23 = (hex(int(commond_revice_23, 16) - int("80", 16)))
# print(commond_revice_23)
else:
    #    print("最高位是正")
    commond_revice_23 = hex(int(commond_revice_23, 16))

if commond_revice_45 >= "80":
    #    print("百位前的小数点")
    commond_revice_45 = (hex(int(commond_revice_45, 16) - int("80", 16)))
    radix_point = 1
else:
    commond_revice_45 = hex(int(commond_revice_45, 16))
#    print("无")

if commond_revice_67 >= "80":
    #    print("十位前的小数点")
    commond_revice_67 = (hex(int(commond_revice_67, 16) - int("80", 16)))
    radix_point = 2
else:
    commond_revice_67 = hex(int(commond_revice_67, 16))
#    print("无")

if commond_revice_89 >= "8":
    #    print("个位前的小数点")
    commond_revice_89 = (hex(int(commond_revice_89, 16) - int("80", 16)))
    radix_point = 3
else:
    commond_revice_89 = hex(int(commond_revice_89, 16))
#    print("无")



radix_0 = display_data(commond_revice_23, positive_number_list)
radix_1 = display_data(commond_revice_45, positive_number_list)
radix_2 = display_data(commond_revice_67, positive_number_list)
radix_3 = display_data(commond_revice_89, positive_number_list)

radix_all = ('%d' % radix_0) + ('%d' % radix_1) + ('%d' % radix_2) + ('%d' % radix_3)


'''
print(radix_0)
print(radix_1)
print(radix_2)
print(radix_3)
'''

measure_voltage = calc_voltage(radix_point, radix_all)
#str 被我上面定义成变量了，这次就算了
del str
print(str(measure_voltage) + symbol)

detail_log = com_read_data + '\n' + str(measure_voltage) + symbol
print_victory_log(detail_log)


