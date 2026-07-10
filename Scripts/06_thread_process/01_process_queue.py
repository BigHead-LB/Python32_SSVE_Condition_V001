# coding=utf-8
import os
import time


def write_to_queue(queue):
    for index in range(5):
        # 这里的format 是标准格式的用法，很好用，{} 代替了 %
        print("write {} to {}".format(str(index), queue))
        queue.put(index)
        time.sleep(1)


def read_from_queue(queue):
    while True:
        result = queue.get(True)
        print("get {} from {}".format(str(result), queue))


if __name__ == "__main__":
    from multiprocessing import Process, cpu_count, pool

    print("main process is {}".format(os.getpid()))
    print("core number is {}".format(cpu_count()))
    start_time = time.time()

    from multiprocessing import Queue

    queue = Queue()
    pw = Process(target=write_to_queue, args=(queue,))
    pr = Process(target=read_from_queue, args=(queue,))
    pw.start()
    pr.start()
    pw.join()
    pr.terminate()
    end_time = time.time()
    print("total time is {}".format(str(end_time - start_time)))
