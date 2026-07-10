#coding=utf-8
import re
import os
import shutil


def str_change(str):
    if not 'bin' in str:
        return str
    else:
        return str
        # aa, bb = str.split('bin')
        # return aa + bb


#把源文件文件夹和文件按照同样的名字copy到目标文件
def func_copy(primary_dir, target_dir):

    if os.path.isdir(primary_dir):  # 如果是文件夹
#        print(primary_dir[-10:])
#        print(target_dir)
        if not os.path.exists(target_dir+'\\' + primary_dir[-10:]):  # 如果没新建过 新建同名目标文件夹
             os.makedirs(target_dir+'\\' + primary_dir[-10:])
 #            print(target_dir+'\\' + primary_dir[-10:])

    #所有文件遍历
    files = os.listdir(primary_dir)
    print(files)
    #i是目录下的文件或者文件夹
    print(primary_dir)
    print(target_dir)

    for i in files:
        #字符串拼接，目标和源字符串
        print('------------------')
        print(i)
        i_old = os.path.join(primary_dir,i).replace('\\', '/')
        i_new = os.path.join(target_dir+'\\' + primary_dir[-10:], i).replace('\\', '/')
        print(i_old)
        print(i_new)
        shutil.copyfile(i_old, i_new)

arr_receive_id = []
path_name_receiveid = []
path = 'C:/Users/Administrator/Desktop/temp_HDCP/'
count = 0
primary_dir = r'原始文件夹'
target_dir = r'C:\Users\Administrator\Desktop\target_dir'

#获取文件夹下面的路径字符串
for root, dirs, files in os.walk(path):
    # print(root)
    path_name_receiveid.append(root.replace('\\', '/'))322dd123zxczxc123
    # print(dirs)
    # print(files)
#print(len(path_name_receiveid))
print(path_name_receiveid[9])

#把excel 全部读取了一遍
fp = open('C:/Users/Administrator/Desktop/data (2).csv', 'r')
ALL_list = fp.readlines()
fp.close()

#获取了所有receiveid
for x in (ALL_list):
#    print(i.split(','))
    arr_receive_id.append(x.split(',')[1])
#print(len(arr_receive_id))
#print(arr_receive_id[1])

#func_copy('C:/Users/Administrator/Desktop/temp_HDCP/pj2/HDCP_WRITE/HDCP_WRITE/023E58BAFA',  target_dir)

for temp_receiveid in arr_receive_id:
    for temp_path_name_receiveid in path_name_receiveid:
       # print(temp_receiveid + '::' + temp_path_name_receiveid)
        if temp_receiveid in temp_path_name_receiveid:
            func_copy(temp_path_name_receiveid, target_dir)
            count = count + 1


print(count)
