# coding = utf-8

import requests
import re
import os
from multiprocessing.pool import Pool


# 保留本地log ，上一次测量的log，这个是在print_log.txt
def print_log(log_detail):
    victory_comread_log = os.getcwd() + "\print_log.txt"
    f_log = open(victory_comread_log, 'w', encoding="utf-8")
    f_log.write(log_detail)
    f_log.close()


# 把读取的jpg 全部创建到本地文件上去
def write_jpg_to_path(listurl, path):
    if not os.path.isdir(path):
        os.makedirs(path)
    i = 1
    for url in listurl:
        with open(path + "//" + str(i) + ".jpg", "wb+") as f:
            temp_picture = requests.get(url)
            # 实际上图片本质上就是二进制
            f.write(temp_picture.content)
        i += 16


# 传递图片地址的一个list ，然后下载这里的图片到本地, 参数1是下载路径，保存的路径
def get_one_html_picture_jpg(url_path_args):
    url = url_path_args[0]
    path = url_path_args[1]

    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Mobile Safari/537.36'}
    response = requests.get(url, headers=headers)
    # 这句话是来解决下载下来的中文乱码情况
    response.encoding = response.apparent_encoding
    print('status:' + str(response.status_code))
    buf = response.text
    # print(buf)
    print_log(buf)

    # buf = 'src="http://img.daimg.com/uploads/allimg/231025/3-2310251510300-L.jpg" alt="'
    # 获取所有图片url地址列表，jpg 格式
    #/(?<=(img[^>]*src="))[^"]*/g
#src="https://dg-fd.zol-img.com.cn/t_s208x130/g6/M00/0D/0E/ChMkKWEcb1KIZYfEAABuJdxANt8AAS4WgKr7MwAAG49573.jpg
#https://dg-fd.zol-img.com.cn/t_s208x130/g6/M00/0D/0E/ChMkKWEcb1KIZYfEAABuJdxANt8AAS4WgKr7MwAAG49573.jpg
    #buf = "https://dg-fd.zol-img.com.cn/t_s208x130/g6/M00/0D/0E/ChMkKWEcb1KIZYfEAABuJdxANt8AAS4WgKr7MwAAG49573.jpg"
    listurl = re.findall(r"https:\/\/[\S]+\.jpg", buf)
    print("----------截取的内容------------")
    print(listurl)
    print(type(listurl))
    # #直接将list 转成str
    # listurl = "".join(listurl)
    # print_log(listurl)
    write_jpg_to_path(listurl, path)


#temp_cpu_work_num = 1
#temp_grab_html_file_name = 'grab_html_test'
#temp_url = 'https://wallpaperscraft.com/catalog/food/page'
#temp_index_begin = 5
#temp_index_end = 5
#grab_html_picture(1, 'grab_html_test', 'https://wallpaperscraft.com/catalog/food/page', 5, 5)
#
def grab_html_picture(temp_cpu_work_num, temp_grab_html_file_name, temp_url, temp_index_begin, temp_index_end):

    # process pool
    cpu_worker_num = temp_cpu_work_num
    # 地址 （download 图片的）
    get_local_path = os.getcwd().replace("\\", "/")
    path = get_local_path + '/' + temp_grab_html_file_name + '/'

    # 目标网页
    # url = 'https://desk.zol.com.cn/1920x1080/'
    url = temp_url
    process_args = []  #(url,path)
    index_i = temp_index_begin
    while index_i <= temp_index_end:
        temp_path = path + str(index_i)
        # temp_url = url + str(index_i) + '.html'
        temp_url = url + str(index_i)
        index_i = index_i + 1
        process_args.append((temp_url,temp_path))
    # 多进程程的线程池
    p = Pool(cpu_worker_num)

    outputs = p.map(get_one_html_picture_jpg, process_args)
    p.close()
    p.join()


if __name__ == '__main__':
    grab_html_picture(1, 'grab_html_test', 'https://wallpaperscraft.com/catalog/food/page', 5, 5)


'''

if __name__ == '__main__':
    # process pool
    cpu_worker_num = 1

    # 地址 （download 图片的）
    get_local_path = os.getcwd().replace("\\", "/")
    path = get_local_path + '/grab_html_test/'
    # 目标网页
    # url = 'https://desk.zol.com.cn/1920x1080/'
    url = 'https://wallpaperscraft.com/catalog/food/page'
    process_args = []
    index_i = 2
    while index_i <= 5:
        temp_path = path + str(index_i)
        # temp_url = url + str(index_i) + '.html'
        temp_url = url + str(index_i)
        index_i = index_i + 1

        process_args.append((temp_url,temp_path))
        #get_one_html_picture_jpg([temp_url, temp_path])

    #
    # process_args = [("http://www.daimg.com/photo/list_4_2.html",\
    #                  "C:/Users/Administrator/PycharmProjects/LB_Project/venv/Scripts/12_grab_HTML/grab_html_test/2"),\
    #                 ("http://www.daimg.com/photo/list_4_3.html",\
    #                  "C:/Users/Administrator/PycharmProjects/LB_Project/venv/Scripts/12_grab_HTML/grab_html_test/3")]

    # get_one_html_picture_jpg(process_args[0])

# 多进程程的线程池

    p = Pool(cpu_worker_num)

    outputs = p.map(get_one_html_picture_jpg, process_args)
    p.close()
    p.join()
'''
