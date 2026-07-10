import pyautogui
import time

time.sleep(1) # 准备时间

def get_target_pos(aim_picture):
    for pos in pyautogui.locateAllOnScreen(aim_picture):
     print(pos)
     #这里直接返回目标图片的坐标轴中心了 Point(x=100, y=165)
     pos = pyautogui.center(pos)
     return pos

def move_target_picture_center(open_aim_picture, close_aim_picture):
    try:
        temp_pos = get_target_pos(open_aim_picture)
    except:
        temp_pos = get_target_pos(close_aim_picture)
    finally:
        pyautogui.click(x=temp_pos.x, y=temp_pos.y, duration=2) # 先移动到(100, 200)再单击
        time.sleep(0.5) # 准备时间

def move_target_picture_center_click_left(click_aim_picture):
    temp_pos = get_target_pos(click_aim_picture)
    pyautogui.doubleClick(x=temp_pos.x, y=temp_pos.y, button="left") # 鼠标在（100，150）位置左击两下
    time.sleep(0.5) # 准备时间

# 不截全屏，截取区域图片。截取区域region参数为：左上角XY坐标值、宽度和高度
#pyautogui.screenshot(r'C:\Users\Administrator\Pictures\temp\region_screenshot1.png', region=(10, 40, 80, 40))
#pyautogui.screenshot(r'C:\Users\Administrator\Pictures\temp\region_screenshot2.png', region=(0, 180, 200, 30))
#pyautogui.screenshot(r'C:\Users\Administrator\Pictures\temp\region_screenshot3.png', region=(0, 210, 200, 30))


aim_picture1 = r'C:\Users\Administrator\Pictures\temp\close\region_screenshot1.png'
aim_picture2 = r'C:\Users\Administrator\Pictures\temp\open\region_screenshot1.png'

aim_picture3 = r'C:\Users\Administrator\Pictures\temp\close\region_screenshot4.png'

#move to target pos center
move_target_picture_center(aim_picture1,aim_picture2)
move_target_picture_center_click_left(aim_picture3)


pyautogui.press('enter') # 按下并松开（轻敲）回车键




# for pos in pyautogui.locateAllOnScreen(r'C:\Users\Administrator\Pictures\temp\close\region_screenshot1.png'):
#      print(pos)
# 打印结果为Box(left=0, top=0, width=300, height=400)


#pyautogui.press('enter') # 按下并松开（轻敲）回车键




'''

pyautogui.FAILSAFE = True # 启用自动防故障功能，左上角的坐标为（0，0），将鼠标移到屏幕的左上角，来抛出failSafeException异常

# 判断(x,y)是否在屏幕上
x, y = 122, 244
pyautogui.onScreen(x, y) # 结果为true
print(pyautogui.onScreen(x, y))

width, height = pyautogui.size() # 屏幕的宽度和高度
print(width, height)


currentMouseX, currentMouseY = pyautogui.position() # 鼠标当前位置
print(currentMouseX, currentMouseY)


# # 控制鼠标移动,duration为持续时间
# for i in range(2):
#     pyautogui.moveTo(100, 100, duration=0.25) # 移动到 (100,100)
#     pyautogui.moveTo(200, 100, duration=0.25)
#     pyautogui.moveTo(200, 200, duration=0.25)
#     pyautogui.moveTo(100, 200, duration=0.25)
#
# for i in range(2):
#     pyautogui.moveRel(50, 0, duration=0.25) # 从当前位置右移100像素
#     pyautogui.moveRel(0, 50, duration=0.25) # 向下
#     pyautogui.moveRel(-50, 0, duration=0.25) # 向左
#     pyautogui.moveRel(0, -50, duration=0.25) # 向上

pyautogui.click(x=100, y=200, duration=2) # 先移动到(100, 200)再单击
pyautogui.doubleClick() # 鼠标当前位置左击两下
pyautogui.doubleClick(x=100, y=150, button="left") # 鼠标在（100，150）位置左击两下


'''
