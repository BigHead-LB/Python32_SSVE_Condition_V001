#coding=utf-8
import pyautogui
import time
import os
import re

#报错log
def print_error_log(log_detail):
    local_log = os.getcwd() + "\capture_picture_pos_error.txt"
    f_log = open(local_log, 'w', encoding="utf-8")
    f_log.write(log_detail)
    f_log.close()

#创建全部未创建的路径
def create_aim_folder(aim_folder_path):

    #这里是防止路径传过来的时候带上了文件，所以强制处理了一下
    temp_save_folder = re.findall(r'.+(?=\\)',aim_folder_path)
    temp_save_folder = temp_save_folder[0]

    if not os.path.exists(temp_save_folder):
        os.makedirs(temp_save_folder)
    else:
        print("folder already exists")

#读取本地配置文件
def get_local_ini(local_ini_file):

    try:
        fp = open(local_ini_file)
    except IOError:
        print_error_log("ErrorID 0:配置文件不存在")

    with open (local_ini_file, "r", encoding="utf-8") as f:
            local_ini_data = f.readlines()
            local_ini_data = "".join(local_ini_data)

            #截取每一行等号后面的字符
            list_value = re.findall(r'(?<==).+?(?=\n)', local_ini_data)
            return list_value


#这里就直接定死把
local_ini = os.getcwd() + "\capture_picture_pos.txt"
#读取配置出来
listurl = get_local_ini(local_ini)

#试着处理一下
try:
    capture_x = int(listurl[0])
    capture_y = int(listurl[1])
    capture_width = int(listurl[2])
    capture_height = int(listurl[3])

    save_path = listurl[4]
    create_aim_folder(save_path)
except:
    print_error_log("ErrorID 1:配置文件格式不对")

time.sleep(2) # 准备时间

# 不截全屏，截取区域图片。截取区域region参数为：左上角XY坐标值、宽度和高度
pyautogui.screenshot(save_path, region=(capture_x, capture_y, capture_width, capture_height))
#pyautogui.screenshot(r'C:\Users\Administrator\Pictures\temp\region_screenshot2.png', region=(0, 180, 200, 30))
#pyautogui.screenshot(r'C:\Users\Administrator\Pictures\temp\region_screenshot3.png', region=(0, 210, 200, 30))

