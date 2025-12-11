"""
1、主界面
    【欢迎来到名片管理系统】
**************************
1、新增名片
2、全部名片
3、搜索名片
4、退出系统
**************************


"""
from ctypes.wintypes import tagPOINT

import my_card_fun

while True:

    my_card_fun.show_card_menu()
    my_choice_num =input("请输入你选择功能")
    print("type is:",type(my_choice_num))
    print("my_choice_num:",my_choice_num)
    if my_choice_num in ["1","2","3","4"]:  #不能用[1,2,3,4]这个代表整形int，不是字符串
        if my_choice_num == "1":
            #新增名片
            my_card_fun.new_my_card()
        elif my_choice_num == "2":
            #全部名片
            my_card_fun.show_my_card()
        elif my_choice_num == "3":
            #搜索名片
            my_card_fun.search_my_card()
        elif my_choice_num == "4":
            #退出系统
            break
    else:
        print("你输入的数字不对，请重新输入")
