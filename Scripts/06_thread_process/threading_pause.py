
# -*- coding: utf-8 -*-

import urllib
import urllib.request
import re
import time
import socket
import random
from multiprocessing.dummy import Pool as ThreadPool
from multiprocessing import cpu_count
import multiprocessing
import time
png_count = 0 #标记爬了多少张图片
def get_url_list():
    #在网页中提取所有的图片链接
    opener = urllib.request.build_opener()
    header = get_header()
    opener.addheaders = [header]
    urllib.request.install_opener(opener)
    #图片链接提取表达式
    pat = '&quot;murl&quot;:&quot;(.*?)&quot;,&quot;turl&quot;:&quot'
    urls = []
    urls_list = []
    for i in range(1, 5):
        url = "https://cn.bing.com/images/async?q=certificate+of+origin&first=" + str(i * 35) + "&count=35&relp=" + str(i * 35) + "&scenario=ImageBasicHover&datsrc=N_I"
        data = opener.open(url, timeout=5).read().decode("utf-8")
        urls = re.compile(pat).findall(data)
        for url_in_urls in urls:
            urls_list.append(url_in_urls)
    return urls_list
 
def get_header():
    #随机返回一个header
    headerUserAgentList = (
              "Mozilla/5.0 (compatible; WOW64; MSIE 10.0; Windows NT 6.2)",
              "Mozilla/5.0 (Windows NT 6.2; WOW64; rv:21.0) Gecko/20100101 Firefox/21.0",
              "Mozilla/5.0 (Windows NT 6.2; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/27.0.1453.94 Safari/537.36",
              "Opera/9.80 (Windows NT 6.1; WOW64; U; en) Presto/2.10.229 Version/11.62",
              "Mozilla/5.0 (Windows; U; Windows NT 6.1; en-US) AppleWebKit/533.20.25 (KHTML, like Gecko) Version/5.0.4 Safari/533.20.27",
              )
    header = ('User-Agent',random.choice(headerUserAgentList))
    return header
 
def get_info(urls_list):
 
    #将图片下载到本地
    opener = urllib.request.build_opener()
    header = get_header()
    opener.addheaders = [header]
    urllib.request.install_opener(opener)
    print(urls_list)
 
    try:
        global png_count
        print(png_count)
        file = 'C:/Users/Administrator/Desktop/test_download/' + str(random.randint(0,10000)) + '.png'
        tests = opener.open(urls_list, timeout=10)
        urllib.request.urlretrieve(urls_list, file)
        print('**************第 %s 张图片爬取成功******************'% png_count)
        print("-------成功-------")
        png_count += 1
 
    except urllib.request.URLError as e:
        if hasattr(e, "code"):
            print(e.code)
        if hasattr(e, "reason"):
            print(e.reason)
            # 若为异常，延时10s执行
            time.sleep(1)
            print("-------下载失败-------")
    except Exception as e:
        print("exception:", str(e))
        # 若为Exception异常，延时1s执行
        time.sleep(1)
 
    # 防止下载时间过长，需<=60s
    except socket.timeout:
        count = 1
        while count <= 2:
            try:
                urllib.request.urlretrieve(urls[j], file)
                break
            except socket.timeout:
                err_info = 'Reloading for %d time' % count if count == 1 else 'Reloading for %d times' % count
                print(err_info)
                count += 1
        if count > 2:
            print("下载超时")
 
def method(method):
    #传参选择多进程还是多线程爬取
    url_list = get_url_list()
    if method == "threading":
        pool = ThreadPool(cpu_count())  # 4进程
        time1 = time.time()
        results = pool.map(get_info, url_list)  # 需要执行的方法和执行列表
        pool.close()
        pool.join()  # 等待线程都结束再执行主模块
        time2 = time.time()
    if method == "progress":
        pool = multiprocessing.Pool(processes=cpu_count())
        time1 = time.time()
        # resluts = pool.map(get_info, url_list)
        resluts = pool.map(get_info, url_list)
        pool.close()
        pool.join()
        time2 = time.time()
    return time2 - time1
if __name__ == "__main__":
    print("--------------start-----------")
    socket.setdefaulttimeout(60)
    # time_use = method("threading")
    time_use = method("progress")
    print("多线程耗时："+str(time_use))
