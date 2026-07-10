import win32gui
import win32con
import win32com.client
import pyautogui
from time import sleep

def get_all_hwnd(hwnd, mouse):
    if (win32gui.IsWindow(hwnd) and win32gui.IsWindowEnabled(hwnd) and win32gui.IsWindowVisible(hwnd)):
        hwnd_map.update({hwnd: win32gui.GetWindowText(hwnd)})



while True:

    sleep(5)

    hwnd_map = {}
    win32gui.EnumWindows(get_all_hwnd, 0)

    for h, t in hwnd_map.items():
        if t :
            if t == 'PhoenixRuntime' :
            #if t == "*" :
                # h为想要放到最前面的窗口句柄
                print(h)
                print(t)


                win32gui.BringWindowToTop(h)
                shell = win32com.client.Dispatch("WScript.Shell")
                shell.SendKeys('%')

                # 被其他窗口遮挡，调用后放在最前面
                win32gui.SetForegroundWindow(h)

                # 解决最小化的情况
                # win32gui.ShowWindow(h, win32con.SW_RESTORE)
                # win32gui.ShowWindow(h, win32con.SW_MAXIMIZE)


