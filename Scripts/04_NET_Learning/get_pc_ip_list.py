# coding = utf-8

import os, os.path
import threading
import time
import socket

lock = threading.RLock()


def action(ip):
    result = "ip.txt"
    return1 = os.system('ping -n 2 -w 1 %s' % ip)

    # 每个ip ping2次，等待时间为1s

    # 线程加锁

    lock.acquire()
    with open(result, 'a+') as f:
        if not return1:
            HOSTNAME = socket.gethostbyaddr(ip)
            f.write("result:%d %s\n" % (return1, HOSTNAME))

    lock.release()
    return return1


# 多线程代码
def pingfuncthread(ip1, ip2):
    thread_list = []
    for j in range(64, 65):
        for i in range(1, 255):
            ip = "%s.%s.%d.%d" % (ip1, ip2, j, i)
            t = threading.Thread(target=action, args=(ip,))
            # t.setDaemon(True)
            thread_list.append(t)

    for t in thread_list:
        t.start()

    for t in thread_list:
        t.join()


def pingfunc():
    for i in range(1, 255):
        ip = "192.168.31.%d" % (i)
        action(ip)


if __name__ == '__main__':
    ip1 = input("输入IP第一段")
    ip2 = input("输入IP第二段")
    pingfuncthread(ip1, ip2)
