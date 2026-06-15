import random
# class Düşman:
#     kalan_can=3
#     def saldır(self):
#         print("hücuuum")
#         self.kalan_can -= 1
#     def hayatta_mı(self):
#         if self.kalan_can <=0:
#             print("öldün")
#         else:
#             print(str(self.kalan_can)+" canın kaldı")

# düşman1=Düşman()
# düşman2=Düşman()

# düşman1.saldır()
# düşman1.saldır()
# düşman1.hayatta_mı()



class Düşman():
    def __init__(self,isim,kalan_can,saldırı_gücü,mermi_sayısı):
        self.isim= isim
        self.kalan_can= kalan_can
        self.saldırı_gücü= saldırı_gücü
        self.mermi_sayısı= mermi_sayısı

    def saldır(self):
        print(self.isim+" saldırıyor")
        harcanan_mermi=random.randrange(11)
        print(str(harcanan_mermi)," mermi harcandı")
        self.mermi_sayısı -= harcanan_mermi
        return(harcanan_mermi,self.saldırı_gücü)
    
    def saldırıya_uğra(self,harcanan_mermi, saldırı_gücü):
        print(self.isim+" vuruldum")
        self.kalan_can -= (harcanan_mermi*saldırı_gücü)

    def mermi_bitti_mi(self):
        if self.mermi_sayısı <=0:
            print(self.isim + "konuşuyor: mermim bitti")
            return True
        return False
    
    def hayattamı(self):
        if self.kalan_can<=0:
            print("ölüyorummmm!!")
        

    def print(self):
        print("")
        print("Basılıyor..............")
        print(f"isim: {self.isim}\nkalan can: {self.kalan_can}\nsaldırı gücü: {self.saldırı_gücü}\nmermi sayısı: {self.mermi_sayısı}")

düşmanlar=[]
i=0
while i<10:
    rastgele_can=random.randrange(100,201)
    rastgele_saldırı_gücü=random.randrange(5,11)
    rastgele_mermi=random.randrange(20,30)
    yeni_düşman= Düşman("Düşman "+ str(i+1),rastgele_can,rastgele_saldırı_gücü,rastgele_mermi)
    düşmanlar.append(yeni_düşman)
    i+=1

i=0
while i<3:
    print("")
    random_düşman1=random.randrange(0,10)
    random_düşman2=random.randrange(0,10)
    dönen_değer= düşmanlar[random_düşman1].saldır()
    düşmanlar[random_düşman2].saldırıya_uğra(dönen_değer[0],dönen_değer[1])

    print("raund bitti.....")
    i+=1

