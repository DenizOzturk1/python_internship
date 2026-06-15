class Öğrenci():
    def dersçalış(self):
        print("öğrenci şuan ders çalışıyor")

class Çalışan():
    def çalış(self):
        print("personel çalışıyor")

class Yazılımcı(Öğrenci,Çalışan):
    pass

yazılımcı=Yazılımcı()

yazılımcı.dersçalış()
yazılımcı.çalış()

