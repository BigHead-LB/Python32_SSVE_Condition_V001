#coding=utf-8

import serial
import serial.tools.list_ports
import time

class myserial:

#com 的变量
    COMM = None
    delay = 0.08

    def __init__(self):
        pass


    def list_ports(self,OS = 0):
        # OS is 0 mean os is windows,OS is 1 mean os is linux
        # return now search comm port name
        list_p = list(serial.tools.list_ports.comports())
        if OS:
            list_ports_name = [str(i.name) for i in list_p]
        else:
            list_ports_name = [str(i.device) for i in list_p]
        return list_ports_name

    def open_serial(self,port=None, baudrate=9600, bytesize=serial.EIGHTBITS, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE,
                    timeout=None, xonxoff=False, rtscts=False, write_timeout=None,
                    dsrdtr=False, inter_byte_timeout=None, exclusive=None):
        # open serial
        self.COMM = serial.Serial(port,baudrate,bytesize,parity,stopbits,timeout,xonxoff,rtscts,write_timeout,dsrdtr,inter_byte_timeout,exclusive)
        return self.COMM

    def write_ascii(self,value):
        # wtite cmd to serial
        write_data = bytearray.fromhex(value.encode('hex'))
        try:
            self.COMM.write(write_data)
            return True
        except BaseException as e:
            print(e)
            return False

    def read_ascii(self):
        # read data from serail
        try:
            data = self.COMM.read(self.COMM.in_waiting)
            return data
        except BaseException as e:
            print(e)
            return None

    def query_ascii(self,value):
        # query mechine
        write_data = bytearray.fromhex(value.encode('hex'))
        try:
            self.COMM.write(write_data)
            time.sleep(self.delay)
            data = self.COMM.read(self.COMM.in_waiting)
            return data
        except BaseException as e:
            print(e)
            return None

    def write_hex(self,value):
        # wtite cmd to serial
        write_data = value.decode('hex')
        try:
            self.COMM.write(write_data)
            return True
        except BaseException as e:
            print(e)
            return False

    def read_hex(self):
        # read data from serail
        try:
            data = self.COMM.read(self.COMM.in_waiting).encode('hex')
            return data
        except BaseException as e:
            print(e)
            return None

    def query_hex(self,value):
        # query mechine
        write_data = value.decode('hex')
        try:
            self.COMM.write(write_data)
            time.sleep(self.delay)
            data = self.COMM.read(self.COMM.in_waiting).encode('hex')
            return data
        except BaseException as e:
            print(e)
            return None


    def close(self):
        self.COMM.close()




if __name__ == "__main__":
    s = myserial()
    a = s.list_ports()
    print(a)
