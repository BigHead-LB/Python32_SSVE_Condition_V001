import configparser


def get_ini_configure():
    config = configparser.ConfigParser()
    config.read("ini.ini", encoding="utf8")

    #获取【】中的节点
    # sections = config.sections()
    # print(sections[0])

    #获全部一个section下的数据
    # value = config.items("line_edit")
    # print(value)

    #获取具体的数据
    return config['line_edit']['cpu'],\
           config['line_edit']['download_file'],\
           config['line_edit']['aim_url'],\
           config['line_edit']['url_index_begin'],\
           config['line_edit']['url_index_end']




def set_ini_configure(temp_cpu, temp_download_path, temp_URL, temp_begin, temp_end):
    config = configparser.ConfigParser()
    config.read("ini.ini", encoding="utf8")

    config.remove_section("line_edit")
    config.add_section("line_edit")

    config.set("line_edit", "cpu", str(temp_cpu))
    config.set("line_edit", "download_file", str(temp_download_path))
    config.set("line_edit", "aim_url", str(temp_URL))
    config.set("line_edit", "url_index_begin", str(temp_begin))
    config.set("line_edit", "url_index_end", str(temp_end))

    config.write(open("ini.ini", "w"))
    print("配置文件保存成功")


#debug
#set_ini_configure(1, 'grab_html_test', 'https://wallpaperscraft.com/catalog/food/page', 5, 5)

