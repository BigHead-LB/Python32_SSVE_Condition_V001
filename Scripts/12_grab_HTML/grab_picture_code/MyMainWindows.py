# coding=utf-8

import sys

sys.path.append('../')
from basic_grab_jpg import Ui_MainWindow
from threading import Thread
import threading
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import QMessageBox   #直接弹出来的提示框
import time

lock = threading.Lock()


class WorkerThread(QThread):

    update_signal = pyqtSignal(str) # 定义一个信号， 用于传递数据
    finished = pyqtSignal()

    def __init__(self, temp_cpu_work_num, temp_grab_html_file_name, temp_url, temp_index_begin, temp_index_end):
        super().__init__()
        self.setObjectName("Long_work_Thread")

        #数据给run使用
        self.temp_cpu_work_num = temp_cpu_work_num
        self.temp_grab_html_file_name = temp_grab_html_file_name
        self.temp_url = temp_url
        self.temp_index_begin = temp_index_begin
        self.temp_index_end = temp_index_end

        #状态信号
        update_signal = pyqtSignal(str)


    # run函数是不能带参数的
    def run(self):
        # print("str--------子程序开始了--------:")
        # print(self.temp_cpu_work_num)
        # print(self.temp_grab_html_file_name)
        # print(self.temp_url)
        # print(self.temp_index_begin)
        # print(self.temp_index_end)
        # print("str--------子程序开始了--------:")

        from grab_html_picture_fun import grab_html_picture
        try:
            #grab_html_picture(1, 'Picture_path', 'https://wallpaperscraft.com/catalog/food/page', 5, 5)
            grab_html_picture(int(self.temp_cpu_work_num), str(self.temp_grab_html_file_name), str(self.temp_url), int(self.temp_index_begin), int(self.temp_index_end))
            self.update_signal_emit("working status:" + "sub抓取图片结束")
            self.finished.emit()
        except:

            # print("sub报错：抓取函数执行失败")
            self.update_signal_emit("working status:" + "sub抓取图片函数失败")
            self.finished.emit()

    def update_signal_emit(self, status):
        self.update_signal.emit(f"sub{status}")


class MyMainWindows(Ui_MainWindow):  # 继承basic_grab_jpg
    def __init__(self, MainWindow):
        super().setupUi(MainWindow)  # 调用父类的setupUI函数

        # Button->solt
        self.pushButton_6.clicked.connect(lambda: self.execute(6))  # signal->solt begin grab picture
        self.pushButton_7.clicked.connect(lambda: self.read_configure_ini(7))  # signal->solt read ini configure
        self.pushButton_8.clicked.connect(lambda: self.save_configue_ini(8))  # signal->solt save configure ini
        self.pushButton_9.clicked.connect(self.show_active_thread_status)  # signal->solt show_active_thread_status
        self.work = None  # sub thread ,woking the long time things

    #quit all the thread
    def closeEvent(self, event):
        # 退出时关闭所有线程
        print("Closing application, stopping all threads...")
        for thread in self.threads:
            if thread.isRunning():
                print("Stopping thread...")
                thread.quit()  # 请求线程退出
                thread.wait()  # 等待线程退出
        event.accept()


    # solt execute the long time fun
    def execute(self, n):


        if self.work is None or not self.work.isRunning():
            self.work = WorkerThread(self.lineEdit.text(), self.lineEdit_2.text(), \
                              self.lineEdit_3.text(), self.lineEdit_4.text(), self.lineEdit_5.text())
            #直接调用测试

            self.work.start()
            self.update_display_status("working status: " + "准备开始sub程序抓取图片")

            self.work.update_signal.connect(self.update_display_status)
            self.work.finished.connect(self.grab_picture_finished)  # 连接 finished 信号




    # solt update display status
    def update_display_status(self, status):
        # self.textEdit.setPlainText("working status: " + status)
        self.textEdit.append(status)

    # solt grab finished
    def grab_picture_finished(self):
        self.work.quit()
        self.work.wait()  # 等待线程结束
        print("子线程已结束，继续执行其他任务")
        print("main:grab picture finished")

    # solt read ini configure Button7
    def read_configure_ini(self, n):
        from __init__ import get_ini_configure

        self.lineEdit.setText(str(get_ini_configure()[0]))
        self.lineEdit_2.setText(str(get_ini_configure()[1]))
        self.lineEdit_3.setText(str(get_ini_configure()[2]))
        self.lineEdit_4.setText(str(get_ini_configure()[3]))
        self.lineEdit_5.setText(str(get_ini_configure()[4]))

        print("Button {0} 被按下了,配置文件读取结束".format(n))
        # QMessageBox.information(self, "信息提示框", "Button {0} clicked".format(n)) #函数用法说明

    # solt save ini configure Button8
    def save_configue_ini(self, n):
        print("Button {0} 被按下了,配置文件保存开始".format(n))

        from __init__ import set_ini_configure
        # CPU download_path URL page_begin page_end
        try:
            set_ini_configure(str(self.lineEdit.text()), str(self.lineEdit_2.text()), str(self.lineEdit_3.text()), \
                              str(self.lineEdit_4.text()), str(self.lineEdit_5.text()))
        except:
            print("配置文件保存失败")

    #solt show active thread
    def show_active_thread_status(self):
        # 查看当前活动线程
        active_threads = threading.enumerate()
        # print("当前活动的线程:")
        self.update_display_status("当前活动的线程:")
        for thread in active_threads:
            # print(f"线程名称: {thread.name}, 线程状态: {'活动' if thread.is_alive() else '已结束'}")
            self.update_display_status(f"线程名称: {thread.name}, 线程状态: {'活动' if thread.is_alive() else '已结束'}")


