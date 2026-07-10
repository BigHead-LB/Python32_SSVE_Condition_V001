import re

# 定义解码表
decode_table = {
    "1X": {0: "RS232", 1: "AUTD", 2: "DC", 3: "AC"},
    "2X": {0: "千位数码管 a", 1: "千位数码管 f", 2: "千位数码管 e", 3: "正负号字符"},
    "3X": {0: "千位数码管 b", 1: "千位数码管 g", 2: "千位数码管 c", 3: "千位数码管 d"},
    "4X": {0: "百位数码管 a", 1: "百位数码管 f", 2: "百位数码管 e", 3: "百位数码管前的小数点"},
    "5X": {0: "百位数码管 b", 1: "百位数码管 g", 2: "百位数码管 c", 3: "百位数码管 d"},
    "6X": {0: "十位数码管 a", 1: "十位数码管 f", 2: "十位数码管 e", 3: "十位数码管前的小数点"},
    "7X": {0: "十位数码管 b", 1: "十位数码管 g", 2: "十位数码管 c", 3: "十位数码管 d"},
    "8X": {0: "个位数码管 a", 1: "个位数码管 f", 2: "个位数码管 e", 3: "个位数码管前的小数点"},
    "9X": {0: "个位数码管 b", 1: "个位数码管 g", 2: "个位数码管 c", 3: "个位数码管 d"},
    "AX": {0: "二极管显示字符", 1: "k", 2: "n", 3: "u"},
    "BX": {0: "BEEP", 1: "M", 2: "%", 3: "m"},
    "CX": {0: "HOLD", 1: "REL", 2: "Ω", 3: "F"},
    "DX": {0: "电池显示符", 1: "Hz", 2: "V", 3: "A"},
    "EX": {0: None, 1: "℃", 2: "mV", 3: None},
}

# 解码函数
def decode_byte(hex_byte):
    # 将字节拆分成类别和子类型
    try:
        byte_str = hex_byte.upper()  # 确保是大写
        category = byte_str[0] + "X"  # 例如 '1X'
        subtype = int(byte_str[1], 16)  # 解析子类型（0-F）

        # 根据解码表获取对应的描述
        description = decode_table.get(category, {}).get(subtype, "未知")
        return description
    except (IndexError, ValueError):
        return "解码错误"



# 读取万用表里面的数据
#str = com_read(com_port_set)
str = "8895a0b8c0d4e8172f3d475d677d8895a0b8c0d4e8172f3d475d677d8895"
#str = "172f3d435f6975879da0b0c0d4e8172f3d435f6975879da0b0c0d4e8172f"
#str = "172f3d475d60758b9fa0b8c0d4e817"
#print(str)


#LB 第一个正则表达式：172+.{25}17+   => 匹配172开头+ 任意字符25个 + 17结尾的字符串
#str = re.findall(r'172+.{25}17+', str)[0]
str = re.findall(r'172+.{25}17+', str)[0]
com_read_data = str
print(com_read_data)


'''
# 示例输入
hex_data = ["10", "21", "32", "43", "A1", "B3", "C2", "E1", "FF"]

# 解码数据
decoded_data = [decode_byte(byte) for byte in hex_data]

# 输出结果
for original, decoded in zip(hex_data, decoded_data):
    print(f"原始数据: {original} -> 解码结果: {decoded}")

'''
