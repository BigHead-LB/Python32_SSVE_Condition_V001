import csv
import glob

# 指定路径和文件
path = "C:/__共享/28_uf auto/*.csv"
csv_files = glob.glob(path)

# 打开输出文件，并写入数据
with open("combined_output.csv", "w", newline="") as output_file:
    writer = None
    for file in csv_files:
        with open(file, "r") as input_file:
            reader = csv.reader(input_file)
            header = next(reader)  # 读取并跳过头行

            # 仅写入一次头行
            if writer is None:
                writer = csv.writer(output_file)
                writer.writerow(header)

            # 写入数据
            writer.writerows(reader)
