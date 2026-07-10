# coding=utf-8

import urllib.request
import re
import os

#保留本地log ，上一次测量的log
def print_log(log_detail):
    victory_comread_log = os.getcwd() + "\HTML_TEMP.txt"
    f_log = open(victory_comread_log, 'w')
    f_log.write(log_detail)
    f_log.close()


url = "http://www.baidu.com"

response = urllib.request.urlopen(url, timeout=1)

#print(response.read().decode('utf-8'))

# 这个是判断是否成功的状态码，200是成功
print(response.getcode())

print(response.getheader('server'))

content = response.read()
print(content)
print_log(str(content))
