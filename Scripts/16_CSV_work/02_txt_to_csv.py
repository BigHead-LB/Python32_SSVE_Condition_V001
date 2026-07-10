import csv

with open("C:/__共享/28_uf auto/datalog/rdeltdata.txt", "r") as txt_file, open("output_rdeltdata.csv", "w", newline="") as csv_file:
    reader = txt_file.readlines()
    writer = csv.writer(csv_file)

    for line in reader:
        # 假设每行是以空格分隔的字段
        row = line.strip().split(" ")  # 选择分隔符，例如空格、逗号等
        writer.writerow(row)
