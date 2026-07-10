#coding=utf-8

class Master():
    def __int__(self):
        self.wugong = "太极"
        self.__name = "xiaolaoban"

    def func(self):
        print("身怀绝技:" + self.wugong)

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name


class Appretice(Master):
    def __int__(self):
        self.wugong = "闪电五连鞭"

    def func(self):
        print("绝技:" + self.wugong)

    def func1(self):
        Master.__int__(self)
        Master.func(self)

    def func2(self):
        print(super().__name)


xiaosan = Appretice()
xiaosan.func1()
xiaosan.func2()
