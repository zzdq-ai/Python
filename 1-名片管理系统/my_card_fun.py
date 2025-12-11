from random import choice

my_card_list = []

def show_card_menu():
    print("欢迎来到名片管理系统")
    print("*" * 30)
    print("")
    print("1、新建名片")
    print("2、全部名片")
    print("3、搜索名片")
    print("4、退出名片")
    print("")
    print("*" * 30)

def new_my_card():
    print("开始新增名片")  #将名片保存到一个列表中
    input_name_str=input("请输入名字：")
    input_old_str = input("请输入年龄：")
    input_per_str = input("请输入性别：")

    new_card_dict = {"name":input_name_str,
                     "old":input_old_str,
                     "per":input_per_str}

    my_card_list.append(new_card_dict)
    print(my_card_list)

def show_my_card():
    print("当前仓库的名片有")
    print("=" * 30)
    print("名字\t\t年龄\t\t性别")
    for my_card_dict in my_card_list:
        print("%s\t\t%s\t\t%s" % (my_card_dict["name"], my_card_dict["old"],my_card_dict["per"]))
    print("=" * 30)

def search_my_card():
    print("显示所有名片")
    find_name = input("请输入你要查找的名字：")

    for my_card_dict in my_card_list:
        if my_card_dict["name"] == find_name:
            print("恭喜你找到了该名字")
            print("%s\t\t%s\t\t%s" % (my_card_dict["name"], my_card_dict["old"], my_card_dict["per"]))
            deal_my_card(my_card_dict)
            break
        else:
            print("抱歉，没有找到你输入%s名字，请重新输入 " % find_name)

def deal_my_card(card_dict):
    print(card_dict)
    print("1、删除名片")
    print("2、修改名片")
    choice_operation = input("你想要对该名字做那些操作：")
    if choice_operation == "1":
        my_card_list.remove(card_dict)
    elif choice_operation == "2":
        print("请输入你要修改的内容：")
        card_dict["name"] = deal_modify_para(card_dict["name"],"姓名")
        card_dict["old"] = deal_modify_para(card_dict["old"], "年龄")
        card_dict["per"] = deal_modify_para(card_dict["per"], "性别")

    else:
        print("你输入有误，请重新输入")

def deal_modify_para(search_card_value, modify_value):
    input_str = input(modify_value)

    if len(input_str) > 0:
        return input_str
    else:
        return search_card_value