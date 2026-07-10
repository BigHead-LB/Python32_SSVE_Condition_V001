import sys
import time
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QVBoxLayout, QWidget
from PyQt5.QtCore import QThread, pyqtSignal

# 定义一个工作线程类
class Worker(QThread):
    # 定义一个信号，用于传递结果
    result_signal = pyqtSignal(str)

    def run(self):
        # 模拟耗时的操作
        time.sleep(5)  # 假设这里是耗时操作
        self.result_signal.emit("任务完成！")

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PyQt5 多线程示例")

        self.layout = QVBoxLayout()
        self.button = QPushButton("开始任务")
        self.label = QLabel("状态: 等待中...")

        self.layout.addWidget(self.button)
        self.layout.addWidget(self.label)

        container = QWidget()
        container.setLayout(self.layout)
        self.setCentralWidget(container)

        # 连接信号
        self.button.clicked.connect(self.start_task)

    def start_task(self):
        self.label.setText("状态: 任务进行中...")
        self.thread = Worker()
        self.thread.result_signal.connect(self.update_label)
        self.thread.start()  # 启动线程

    def update_label(self, result):
        self.label.setText(f"状态: {result}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
