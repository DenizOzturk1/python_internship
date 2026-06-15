# a=input("a için sayı giriniz: ")
# b=input("b için sayı giriniz: ")

# try:
#     print(int(a)/int(b))
# except ValueError:
#     print("integer giriniz string değil")
# except ZeroDivisionError:
#     print("b 0 olamaz")



try:
    dosya= open=("yazılım bilimi.txt","r")
except IOError:
    print("dosya bulunamadı")
finally:
    dosya.close()
    
