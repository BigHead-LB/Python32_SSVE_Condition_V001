#20240715 之前在搞的时间
#20240911 最近接入连接，继续弄好它
#20240920 需要给执行程序添加点功能，保证执行过程中，窗口界面不卡死
#20241008 back again
#20241024 solve this problem, I must
#20241028 之前执行两边的bug 就好了， 但是执行时间还需要弄一下就好了，小问题
#20241101 执行的问题和未响应的问题都解决了，追加了个Qthread, 但是注意Qthread 自带的哪个run是一定不能带参数的
#20241104 功能基本全部完成了，
          # 解决问题:
          #   1.未响应问题  Qthread
          #   2.显示问题    信号传送一下状态
          #   3.基础状态显示问题 直接用append 就行

          #但是有个问题，如果抓取图片执行失败的话，哪个失败的进程还在里面运行，这个是有问题的，一定需要解决
#20241111 #解决一下线程后台没关闭问题
#20241121 #今天这个程序就结束掉了，今后应该不弄
#coding=utf-8
import sys
from PyQt5 import QtCore, QtGui, QtWidgets



if __name__ == "__main__":
    import sys
    from MyMainWindows import MyMainWindows

    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = MyMainWindows(MainWindow)
    # ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())


#grab_html_picture(1, 'grab_html_test', 'https://wallpaperscraft.com/catalog/food/page', 5, 5)
