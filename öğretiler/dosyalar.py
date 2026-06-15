

# try:
#     dosya=open("yazılım2.txt","r")
# except FileNotFoundError:
#     print("böyle bir dosya yok")



# dosya=open("yazılım.txt","r")
# print(dosya.read())



# dosya=open("yazılım.txt","a")
# dosya.write("""aaaaaaaaaaaaaaaaaaaaayyyyyyyyyyyyyyyyyyyyyyyyyy
# anammmmmmmmm
# Yağmur yağıyordu. Adı yağmur ormanları zaten. Hamakta yatıp onu seyretmek keyifliydi, 
# her gün olsa bile. Bunu yaparken kahve içmekse harika. Tek kötülüğü bitene kadar elinde tutmalıydın. 
# Bittikten sonra yan yana yatılabiliyordu cam kavanozla. Kahve fincanı olarak 
# kullandığım bir kavanozdu bu ama bazen çorba da koyuyordum içine ve bazen siyah fasulye. 
# Hamakta yemek güzel oluyordu. Bitince, içinde ne varsa artık, kolunu dışarı uzatıp yağmurda yıkayabiliyordun.
#  Deterjan kullanmadığım için temiz oluyordu. Sadece bazen biraz yağ kalıyordu galiba. 
# Kahvenin üstünde sırt üstü yüzüyordu yağ… Bazen ama…

# Yağmur bitince boa yılanı gölüne gidiyorduk yüzmek için. Göl filan değildi aslında. Sadece üç
#  metreye dört metre, boyu aşmayan bir suydu. İsmini de ben koymuştum zaten. İki gün önce 
# yüzmeye gittiğimizde bizden önce bir boa yılanı çıkmıştı içinden. Hayatımda gördüğüm en büyük yılandı.
#  Çok iddialı değilim aslında çok yılan gördüğüm filan yok. Üç-beş defadır en fazla. 
# Yavaşça süzüldü önce suda, sonra yaprakların arasında. Biraz bekleyip suyun yanına gittik.
#  Su çok berraktı ve başka bir yılan yoktu. Dedim ya çok berrak oluyordu su, yanılmamıza imkan yoktu.
#  Yüzdük yine, bir iki kulaç ama yağmurun içinde olmak bu, istersen içebiliyorsun da…""")

# dosya.close()


# with open("yazılım.txt","r") as dosya:
#     dosya.seek(30)
#     print(dosya.read())
#     print("------------------------------------------------------------------------------------------------------")
#     dosya.seek(120)
#     print(dosya.read())
#     print("------------------------------------------------------------------------------------------------------")
#     dosya.seek(120)
#     print(dosya.read(5))




# with open("yazılım.txt","r") as dosya:
#     dosya.seek(10)
#     str1=dosya.read(5)
#     dosya.seek(25)
#     str2=dosya.read(15)
#     print(str1,str2)



# with open ("yazılım.txt","r+") as dosya:
#     data= dosya.read()
#     dosya.seek(0)
#     data= "muharrem emmi " +data
#     dosya.write(data)



with open ("yazılım.txt","r+",encoding="utf-8") as dosya:
    data=dosya.readlines()
    kelime=data[2].split()
    kelime.insert(3,"(hey)")
    data[2]=" ".join(kelime)+"\n"
    dosya.seek(0)
    dosya.writelines(data)



