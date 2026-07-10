#Version2 #20240311
#1.improve every time to search aim picture, retry 3 times
#2.debug improve , add the "pyautogui.alert" can show a windows for others



import pyautogui
import time
import sys
import os

# 报错log
def print_error_log(log_detail):
    local_log = os.getcwd() + "\capture_picture_pos_error.txt"
    f_log = open(local_log, 'w', encoding="utf-8")
    f_log.write(log_detail)
    f_log.close()


# 读取本地配置文件，这个就不用了，这个程序入参比较方便
def get_local_ini(local_ini_file):
    try:
        fp = open(local_ini_file)
    except IOError:
        print_error_log("ErrorID 0:配置文件不存在")

    with open(local_ini_file, "r", encoding="utf-8") as f:
        local_ini_data = f.readlines()
        local_ini_data = "".join(local_ini_data)

        # 截取每一行等号后面的字符
        list_value = re.findall(r'(?<==).+?(?=\n)', local_ini_data)
        return list_value


# 获取目标图片的的位置,模糊匹配
def get_target_pos(aim_picture):
    pos = 0
    #注意，使用confidence 是需要安装opencv的
    for pos in pyautogui.locateAllOnScreen(aim_picture, confidence=0.9, grayscale=True):
        #         # print(pos)
        # 这里直接返回目标图片的坐标轴中心了 Point(x=100, y=165)
        pos = pyautogui.center(pos)
        return pos


# 移动到目标图片的中心，然后左边点一下
def move_target_picture_center(close_aim_picture1):
    # 这里比较特俗，需要时1个情况,但是我不会处理，先用两个try 用一下，现在只有一个情况了 20240307
    try:
        try:
            temp_pos = get_target_pos(close_aim_picture1)
            pyautogui.click(x=temp_pos.x, y=temp_pos.y, duration=2)  # 先移动到(100, 200)再单击
        except:
            print("find the aim picture fail, or opencv not be installed")
    finally:
        time.sleep(0.5)  # 准备时间


# 移动到目标中心，然后左键按一下
def move_target_picture_center_click_left(click_aim_picture):
    temp_pos = get_target_pos(click_aim_picture)
    pyautogui.doubleClick(x=temp_pos.x, y=temp_pos.y, button="left")  # 鼠标在（100，150）位置左击两下
    time.sleep(0.5)  # 准备时间

# 移动到目标中心，然后右键按一下
def move_target_picture_center_click_right(click_aim_picture):
    temp_pos = get_target_pos(click_aim_picture)
    pyautogui.doubleClick(x=temp_pos.x, y=temp_pos.y, button="right")  # 鼠标在（100，150）位置左击两下
    time.sleep(0.5)  # 准备时间



# 不截全屏，截取区域图片。截取区域region参数为：左上角XY坐标值、宽度和高度
# pyautogui.screenshot(r'C:\Users\Administrator\Pictures\temp\region_screenshot1.png', region=(10, 40, 80, 40))
# pyautogui.screenshot(r'C:\Users\Administrator\Pictures\temp\region_screenshot2.png', region=(0, 180, 200, 30))
# pyautogui.screenshot(r'C:\Users\Administrator\Pictures\temp\region_screenshot3.png', region=(0, 210, 200, 30))

#INIT DATA
RETRY_TIME = 3


# 程序位置
# aim_picture1 = r'C:\Users\Administrator\Pictures\temp\5000\close1.png'

aim_picture1 = sys.argv[1].replace("\\", "/")

# Run按钮的位置
# aim_picture2 = r'C:\Users\Administrator\Pictures\temp\run\close_run.png'
aim_picture2 = sys.argv[2].replace("\\", "/")

#Runtime里面的位置，转圈+start
aim_picture3 = sys.argv[3].replace("\\", "/")
aim_picture4 = sys.argv[4].replace("\\", "/")

#Phoenix 打开的等待时间
Phoenix_wait_time = int(sys.argv[5])

time.sleep(5)  # 准备时间

#调用打开Phoenix
while RETRY_TIME > 0:
    try:
        # move to target pos center
        move_target_picture_center(aim_picture1)
        move_target_picture_center_click_left(aim_picture2)
        pyautogui.press('enter')  # 按下并松开（轻敲）回车键
        print(str(RETRY_TIME))
        RETRY_TIME = 0
        break
    except:
        print_error_log("ErrorID 0:获取不到目标的图片位置，switch可能没有打开")
        #fail wait 5s ,than retry 3 time3
        # 显示一个简单的带文字和OK按钮的消息弹窗。用户点击后返回button的文字。
        #pyautogui.alert(text='是否打开Phoenix 失败,还剩' + str(RETRY_TIME) + '次机会', title="报错提醒", button='OK')
        time.sleep(5)
        RETRY_TIME -= 1



time.sleep(Phoenix_wait_time)  # 准备时间
#RETRY_TIME reset
RETRY_TIME = 3

print("------------Phoenix Work-----------------------")
#Phoenix 模拟按右键打开
while RETRY_TIME > 0:
    try:
        # move to target pos center
        move_target_picture_center_click_right(aim_picture3)
        move_target_picture_center_click_left(aim_picture4)
        print(str(RETRY_TIME))
        RETRY_TIME = 0
        break
    except:
        print_error_log("ErrorID 1:获取不到目标的图片位置，有可能Phoenix 没有打开成功")
        #fail wait 5s ,than retry 3 time3
        #pyautogui.alert(text='是运行开Phoenix 失败,还剩' + str(RETRY_TIME) + '次机会', title="报错提醒", button='OK')
        time.sleep(5)
        RETRY_TIME -= 1
