import pandas as pd
import re

# 读取Excel文件，假设文件名为"data.xlsx"，且数据位于第一个工作表
file_path = 'C:/Users/Administrator/Desktop/UF_AUTO LOG/xlsx/output_bdata.xlsx'
df = pd.read_excel(file_path)

# 定义一个函数，从字符串中提取等号右边的数据
def extract_value(cell_value):
    # 使用正则表达式匹配等号右边的数值
    match = re.search(r'=(\d+\.?\d*)', str(cell_value))
    if match:
        return float(match.group(1))  # 提取的数值转换为浮点数
    return None  # 如果没有匹配到，返回None

# 对整个DataFrame应用提取函数
# 假设数据在第一列，这里可以根据实际情况调整
df['Extracted Value'] = df.iloc[:, 0].apply(extract_value)

# 查看提取的结果b
print(df[['Extracted Value']])

# 保存结果到新的Excel文件
df.to_excel('output_bdata_extracted_data.xlsx', index=False)
