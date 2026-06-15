
# x_values =  [0, 1, 2, 3, 4, 5] 
# squares =  [0, 1, 4, 9, 16, 25]

# chart = pygal.Line() 
# chart.force_uri_protocol = 'http' 
# chart.title = "Squares" 
# chart.x_labels = x_values 
# chart.x_title = "Value" 
# chart.y_title = "Square of Value" 
# chart.add('x^2', squares) 
# chart.render_to_file('squares.svg') 



# squares=[
#      (0, 0), (1, 1), (2, 4), (3, 9), 
#     (4, 16), (5, 25),
# ]

# chart = pygal.XY(stroke=False)
# chart.force_uri_protocol= "http"
# chart.add("x^2",squares)
# chart.render_to_file("küpler.svg")




# x_values = list(range(11))
# squares = [x**2 for x in x_values]
# cubes = [x**3 for x in x_values]

# # LightGreenStyle baz alınarak çizim
# chart_style = LightGreenStyle()
# chart = pygal.Line(style=chart_style)

# chart.title = "küpler ve kareler"
# chart.add("küpler", cubes, stroke_style={"color": "green"})
# chart.add("kareler", squares, stroke_style={"color": "pink"})

# chart.x_labels = x_values
# chart.render_to_file("küpler_ve_kareler_3.svg")


# print("kullanıcı bilgilerini giriniz")

# KA="deniz.trk"
# KŞ="1234"



# while True:
#     kullanıcı_adı = input("kullanıcı adı giriniz: ")
#     kullanıcı_şifresi = input("kullanıcı şifresi giriniz: ")
    
#     if (kullanıcı_adı==KA) and (kullanıcı_şifresi==KŞ):
#         print("hoş geldiniz")
#         break
#     else:
#         print("tekrar deneyiniz")
        

# print(*range(10))

# def faktoriel(numara):
#     faktoryel=1
#     for i in range(1,numara+1):
#         faktoryel*=i
#     return f"sayı: {sayı}\nfaktoryel: {faktoryel}"

# sayı= int(input("sayı giriniz: "))

# print(faktoriel(sayı))


# def kökbul(a,b,c):
#     delta=(b*b -4*a*c)
#     if delta<0:
#         print("hatalı")
#         return
#     x1=(-b-delta**0.5)/(2*a)
#     x2=(-b+delta**0.5)/(2*a)
#     return x1,x2

#     if kökbul(a,b,c) ==None:
#         print("")

# a=int(input("a sayı giriniz: "))
# b=int(input("b sayı giriniz: "))
# c=int(input("c sayı giriniz: "))

# print(kökbul(a,b,c))




# def kişi_oluştur(ad,soyad,meslek,no):

#     if ad == "":
#         ad= "bilgi yok"
#     if soyad == "":
#         soyad="bilgi yok"
#     if meslek == "":
#         meslek=  "bilgi yok"
#     if no == "":
#         no= "bilgi yok"
#     print(f"ad: {ad}\nsoyad: {soyad}\nmeslek: {meslek}\nno: {no}")

# ad=input("ad giriniz: ")
# soyad=input("soyad giriniz: ")
# meslek=input("meslek giriniz: ")
# no=input("no giriniz: ")
# print("---------------------------------------------")
# kişi_oluştur(ad,soyad,meslek,no)






# def geometri(şekil):
#     if len(şekil)==3:
#         a=şekil[0]
#         b=şekil[1]
#         c=şekil[2]

#         if (a+b)>c and (b+c)>a and (a+c)>b:
#             if (a==b) and (b==c):
#                 print("eşkenar üçgen")
#             elif a==b and a==c:
#                 print("ikizkenar üçgen")
#             else:
#                 print("çeşit kenarüçgen")

#         else:
#             print("geçersiz")

#     elif len(şekil)==4:
#         a=şekil[0]
#         b=şekil[1]
#         c=şekil[2]
#         d=şekil[3]

#         if a==b and b==c and c==d and d==a:
#             print("karedir")
#         elif a==b and c==d and a>0 and b>0:
#             print("dikdörtgendir")

#     else:
#         print("herhangi bir şekil değil")

# while True:
#     eleman_sayısı=int(input("elaman sayısı giriniz: "))
#     if eleman_sayısı==3:
#         a=int(input("a: "))
#         b=int(input("b: "))
#         c=int(input("c: "))
#         geometri([a,b,c])
#     elif eleman_sayısı==4:
#         a=int(input("a: "))
#         b=int(input("b: "))
#         c=int(input("c: "))
#         d=int(input("d: "))
#         geometri([a,b,c,d])

#     else:
#         print("tekrar deneyin")

# def topla(liste):
#     toplam=0
#     for i in liste:
#         toplam+=i
#     return toplam
# print(topla([1,2,3,4,5]))





# def topla(liste):
#     if len(liste)==0:
#         return 0
#     else:
#         return liste[0]+(topla(liste[1:]))
    
# [1,2,3,4,5]

# print(topla([1,2,3,4]))


# sözlük={"python":"güzel bir dil","java":"compile edilen dil","php":"script dili"}
# for i in sözlük.items():
#     print(i[0]+" "+i[1])


dersler={"ahmet": {"veri tabanları","işletim sistemleri"},"oğuz":{"script dersleri","nesne yönelimli programlama dersleri"},"mehmet":{"linear algebra"}}

isim= input("isim giriniz: ")

print(f"{isim} aldığı dersler")
for i in dersler[isim]:
    print(i)

