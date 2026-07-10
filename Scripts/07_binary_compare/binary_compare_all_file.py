#coding=utf-8
#comparelog:0 OK file all same
#comparelog:1 ng file numbers not correct
#comparelog:2 ng some file is different, show in log_different_file.txt
import os
import sys

# ----------------- PyInstaller temporary directory setting -----------------
if getattr(sys, 'frozen', False):  # exe mode
    exe_dir = os.path.dirname(sys.executable)  # directory of exe
    temp_dir = os.path.join(exe_dir, "_temp")  # create sub-folder _temp
    os.makedirs(temp_dir, exist_ok=True)
    os.environ['TMP'] = temp_dir
    os.environ['TEMP'] = temp_dir

# ----------------- Keep original functions -----------------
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

# ================= Added ignore_list parameter =================
def compare_folder(dir1, dir2, ignore_list=None):
    if ignore_list is None:
        ignore_list = []

    files1 = [f for f in os.listdir(dir1) if f not in ignore_list]
    files2 = [f for f in os.listdir(dir2) if f not in ignore_list]

    # compare number of files
    if len(files1) != len(files2):
        print_red("file number not same:\n[%s] %d\n[%s] %d"%(dir1, len(files1), dir2, len(files2)),endl="\n")
        print_log('1')
        return

    hash = set()
    # here files1 and files2 have the same file names, so one list is enough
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

                # compare each character
                for i in range(min(len(line1), len(line2))):
                    if line1[i] == line2[i]:
                        print_black(line1[i])
                    else:
                        print_red(line1[i])
                if len(line1) > len(line2):
                    print_red(line1[len(line2):])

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

# ================= Main program, support third parameter =================
if __name__ == "__main__":

    dir1 = sys.argv[1]
    dir2 = sys.argv[2]
    ignore_arg = sys.argv[3] if len(sys.argv) > 3 else "[]"
    ignore_list = []

    # ----------------- Parse ignore list without quotes -----------------
    if ignore_arg.startswith("[") and ignore_arg.endswith("]"):
        ignore_content = ignore_arg[1:-1].strip()
        if ignore_content:
            ignore_list = [x.strip() for x in ignore_content.split(",")]

    compare_folder(dir1, dir2, ignore_list)
