#coding=utf-8

import threading
import time
import serial
import string

class SerThread:
    def __init__(self, Port=0):
        self.my_serial = serial.Serial()
        self.my_serial.port = Port
        self.my_serial.baudrate = 9600
        self.my_serial.timeout = 1
        self.alive = False
        self.waitEnd = None
        fname = time.strftime("%Y%m%d")#当前时间
        self.rfname = 'r' + fname #接受名字
        self.sfname = 's' + fname #发送的变量
        self.thread_read = None
        self.thread_send = None

    def waiting(self):
        #等待event 停止标志
        if not self.waitEnd is None:
            self.waitEnd.wait()

    def start(self):
        #开串口以及读取文件
        self.rfile = open(self.rfname)


