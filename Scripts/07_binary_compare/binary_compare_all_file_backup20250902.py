#coding=utf-8
#comparelog:0 OK file all same
#comparelog:1 ng file numbers not correct
#comparelog:2 ng some file is different, show in log_different_file.txt
import os
import sys

def print_red(s, endl=""):
    print("\033[31;1m%s\033[0m"%s, end=endl)

def print_black(s, endl=""):
    print(s, end=endl)

def print_log(log_number):
    compare_log = os.getcwd() + "\compare_log.txt"
    f_log = open(compare_log, 'w')
    f_log.write(log_number)
    f_log.close()

def print_different_file(log_different_file):
    log_different_file_path = os.getcwd() + "\log_different_file.txt"
    f_log1 = open(log_different_file_path, 'w')
    f_log1.write(str(log_different_file))
    f_log1.close()

def compare_folder(dir1, dir2):
    files1 = os.listdir(dir1)
    files2 = os.listdir(dir2)
#compare file numbers
    if len(files1) != len(files2):
        print_red("file number not same:\n[%s] %d\n[%s] %d"%(dir1, len(files1), dir2, len(files2)),endl="\n")
        print_log('1')
        return

    hash = set()
    #here files1 and files2 's file name is same, so one list is enough
    for file in files1:
        f1 = open(dir1 + "/" + file, 'r', encoding='utf-8', errors='ignore')
        f2 = open(dir2 + "/" + file, 'r', encoding='utf-8', errors='ignore')
        line1 = f1.readline()
        line2 = f2.readline()
        num = 0

        while line1 and line2:
            num += 1
            if line1 != line2:
                line1 = dir1 + "/" + file + "[" + str(num) + "]: " + line1
                line2 = dir2 + "/" + file + "[" + str(num) + "]: " + line2
                hash.add(file)

                #compare eyery line len is same or not?
                #2 codition: 1. line1 len long, print(line1[len(line2):])
                #            2. line2 len long, print(line2[len(line1):])
                for i in range(min(len(line1), len(line2))):
                    if line1[i] == line2[i]:
                        print_black(line1[i])
                    else:
                        print_red(line1[i])
                if len(line1) > len(line2):
                    print_red(line1[len(line2):])

                #print("")
                for i in range(min(len(line1), len(line2))):
                    if line1[i] == line2[i]:
                        print_black(line2[i])
                    else:
                        print_red(line2[i])
                if len(line2) > len(line1):
                    print_red(line2[len(line1):])
                print("")
            line1 = f1.readline()
            line2 = f2.readline()
        f1.close()
        f2.close()
    print("file differennt num:", len(hash))
    print("different file:", hash)
    if len(hash) == 0:
        print_log('0')
        print_different_file(hash)
    else:
        print_log('2')
        print_different_file(hash)
#    print("")

if __name__ == "__main__":

    dir1 = sys.argv[1]
    dir2 = sys.argv[2]
#    dir1 = r"C:\Users\Administrator\Desktop\NG_log\Harrier_OK\Harrier_OK"
#    dir2 = r"C:\Users\Administrator\Desktop\NG_log\Harrier_NG\Harrier_NG"
    compare_folder(dir1, dir2)
