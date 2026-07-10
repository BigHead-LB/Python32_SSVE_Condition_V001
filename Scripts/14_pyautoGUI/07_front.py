#楠兄的软件

import win32gui
import win32con
import win32com.client
import time
import keyboard
import sys


def get_all_hwnd(hwnd, mouse):
    if (win32gui.IsWindow(hwnd) and win32gui.IsWindowEnabled(hwnd) and win32gui.IsWindowVisible(hwnd)):
        hwnd_map.update({hwnd: win32gui.GetWindowText(hwnd)})


def setFront(fileName):
    win32gui.EnumWindows(get_all_hwnd, 0)
    for h, t in hwnd_map.items():
        if t:
            if t == fileName:
                # if t == "*" :
                # h为想要放到最前面的窗口句柄
                print(h)
                print(t)
                # cname = win32gui.GetClassName(h)
                # print(cname)

                win32gui.BringWindowToTop(h)
                shell = win32com.client.Dispatch("WScript.Shell")
                shell.SendKeys('%')

                # 被其他窗口遮挡，调用后放在最前面
                win32gui.SetForegroundWindow(h)

                # 解决最小化的情况
                win32gui.ShowWindow(h, win32con.SW_RESTORE)
                win32gui.ShowWindow(h, win32con.SW_MAXIMIZE)

                # 清空字典
                hwnd_map.clear()

                return h


if __name__ == '__main__':
    hwnd_map = {}
    curWin = ""
    # 第一个参数是目标程序名
    # exeFile = 'PhoenixRuntime'
    exeFile = str(sys.argv[1])
    # 第二个参数是间隔时间
    interval = int(sys.argv[2])
    # print(exeFile)
    # 执行一次得到目标的句柄
    set1 = setFront(exeFile)
    # 检测是否切在目前界面，如果在就不执行
    while True:
        # 检测是否退出
        if keyboard.is_pressed('esc'):
            break
        # 等待时间设置
        time.sleep(interval)
        # 获取目前的句柄
        curWin = win32gui.GetForegroundWindow()
        if curWin != set1:
            # 执行切换目标
            setFront(exeFile)
