import pyautogui
import time
import os


#保留本地log ，上一次测量的log
def print_log(log_detail):
    local_log = os.getcwd() + "\pos_trace.txt"
    f_log = open(local_log, 'w', encoding="utf-8")
    f_log.write(log_detail)
    f_log.close()



# 获取鼠标位置
def get_mouse_positon():
    time.sleep(5) # 准备时间
    print('开始获取鼠标位置')

    temp_local_log = ""
    try:

        for i in range(10):
            # Get and print the mouse coordinates.
            x, y = pyautogui.position()
            positionStr = '鼠标坐标点（X,Y）为：{},{}'.format(str(x).rjust(4), str(y).rjust(4))
            pix = pyautogui.screenshot().getpixel((x, y)) # 获取鼠标所在屏幕点的RGB颜色
            positionStr += ' RGB:(' + str(pix[0]).rjust(3) + ',' + str(pix[1]).rjust(3) + ',' + str(pix[2]).rjust(
            3) + ')'
            print(positionStr)
            temp_local_log = temp_local_log + "\n" + positionStr
            time.sleep(0.5) # 停顿时间
    except:
        print('获取鼠标位置失败')

    print_log(temp_local_log)

get_mouse_positon()

