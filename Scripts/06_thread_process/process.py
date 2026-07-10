#coding=utf-8

import multiprocessing
import  time

def func(msg):
    time.sleep(2)
    print(multiprocessing.current_process().name + msg)

if __name__ == '__main__':
    pool = multiprocessing.Pool(processes=4)#在进程池中创建4个进程

    for i in range(10):
        msg = (" hello %d" %(i))
        pool.apply_async(func, (msg, ))

    pool.close()#关闭进程池，表示不能在进程池中添加进程
    pool.join() #等待进程池中所有进程执行完毕，但是必须在close后面执行

    print("sub-process(es) done")
