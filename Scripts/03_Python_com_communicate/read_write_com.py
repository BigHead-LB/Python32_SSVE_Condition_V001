#coding=utf-8

import serial
import threading

#读取的数据
DATA = ""
#判断是否读取结束
NOEND = True

#读取数据的本体

def read_data(ser):
    global DATA, NOEND

    #循环接受数据(这个是死循环，可用线程实现)
    while NOEND:
        if ser.in_waiting:
            DATA = ser.read(ser.)
