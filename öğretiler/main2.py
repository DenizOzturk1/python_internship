class Çalışan():
    def __init__(self,isim,maaş,departman):
        print("çalışan sınıfının yapıcı fonksiyonu")
        self.isim=isim
        self.maaş=maaş
        self.departman=departman

    def bilgileri_göster(self):
        print("çalışanların bilgileri gösteriliyor......")
        print(f"isim: {self.isim}\nmaaş: {self.maaş}\ndepartman: {self.departman}")
    
    def maaş_zam_yap(self,zam_miktarı):
        print("mmaaşa zam yapılıyor")
        self.maaş+=zam_miktarı
    
    def departman_değiştir(self,yeni_departman):
        print("departman değiştiriliyor")
        self.departman=yeni_departman

#çalışan1=Çalışan("mehmet baltacı",55000,"insan kaynakları")
#çalışan1.bilgileri_göster()



class Yönetici(Çalışan):
    def __init__(self, isim, maaş, departman,kişi_sayısı):
        print("")
        print("yönetici sınıfının yapıcı fonksiyonu")
        super().__init__(isim,maaş,departman)
        self.kişi_sayısı=kişi_sayısı

    def y_bilgileri_göster(self):
        print("")
        print("yönetici bilgileri gösteriyor......")
        print(f"isim: {self.isim}\nmaaş: {self.maaş}\ndepartman: {self.departman}")
        print(f"kişi sayısı: {self.kişi_sayısı}")

    def kişi_sayısı_artır(self,artır):
        print("kişi sayısı artırılıyor")
        self.kişi_sayısı+= artır


yönetici1=Yönetici("mehmet kalyacı",75000,"insan kaynakları",10)
yönetici1.y_bilgileri_göster()
yönetici1.kişi_sayısı_artır(4)
yönetici1.y_bilgileri_göster()



        
