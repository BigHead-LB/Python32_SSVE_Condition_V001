# coding = utf-8

# 功能：抓取网页上的jpg图片,【多级网页的话，根据网页链接的规格来抓取】
# 时间：20231010
# 作者：LB

import urllib.request
import re
import os


# 保留本地log ，上一次测量的log
def print_log(log_detail):
    victory_comread_log = os.getcwd() + "\HTML_TEMP.txt"
    f_log = open(victory_comread_log, 'w', encoding="utf-8")
    f_log.write(log_detail)
    f_log.close()


url = "https://movie.douban.com/top250?start=0&filter="

path = "C:/Users/Administrator/PycharmProjects/LB_Project/venv/Scripts/12_grab_HTML/grab_html_test/"


# 传输网页的路径， 返回时一个网页的picture的list, 这个只是一个网页的内容
def get_html_picture(url):
    # 获取接口
    request = urllib.request.Request(url)
    #add_header 就是反爬，模拟一个用户而已,一般直接用F12 network 里面查看useragent的信息就好了
    # Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Mobile Safari/537.36
    request.add_header("User-Agent",
                       "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Mobile Safari/537.36")
    # request.add_header("User-Agent",
    #                    "Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebkit/537.36 (KHTML, like Gecko) Chrome/70.0.3538.77 Safari/537.36")
    response = urllib.request.urlopen(request)
    buf = response.read()

    # 网页是utf-8的，所以解码一下
    buf = str(buf, encoding="utf-8")

    print_log(buf)

    # 获取所有图片url地址列表
    listurl = re.findall(r"http.+\.jpg", buf)
    # print(listurl)

    return listurl




temp_index = 0
list_all_list_url_picture = []
while temp_index <= 0:
    url = "https://movie.douban.com/top250?start=" + str(temp_index) + "&filter="
    print(url)
    get_one_list_url_picture = get_html_picture(url)
    list_all_list_url_picture.append(get_one_list_url_picture)
    temp_index += 25

print("----------------")
# 使用列表解析转换为一维List
flatten = [num for row in list_all_list_url_picture for num in row]

listurl = flatten


i = 1
for url in listurl:
    f = open(path + str(i) + ".jpg", "wb+")
    req = urllib.request.urlopen(url)
    buf = req.read()

    f.write(buf)
    i += 1
