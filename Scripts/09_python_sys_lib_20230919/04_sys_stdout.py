#codint=utf-8

#这里stdout 的和 print 区别， print 多一个\n, 其实就是调用stdout
#print的传出来的种类多一点

import sys
print("这是print 的输出")

sys.stdout.write("这是sys.stdout 的输出")

taskID = 2
percentage = 98

print("任务 %d 进度百分比: %.2f %%" % (taskID, percentage))
print("任务{} 进度百分比:{:.2f} %" .format(taskID, percentage))
