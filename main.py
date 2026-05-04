# 11-misol
class Kompyuter:
    def __init__(self, nomi, xotira):
        self.nomi = nomi
        self.xotira = xotira

    def yuklash(self, gb):
        self.xotira -= gb

    def ochirish(self, gb):
        self.xotira += gb

    def info(self):
        print(self.nomi, self.xotira)
