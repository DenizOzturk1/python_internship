import sqlite3
import random
import time
import datetime

con=sqlite3.connect("dersler_1.db")

cursor=con.cursor()

# def tablo_oluştur():
#     cursor.execute("CREATE TABLE IF NOT EXISTS öğrenciler(ad TEXT, soyad TEXT, numara INT, öğrencinotu INT)")
    
# def değerekle():
#     cursor.execute("INSERT INTO öğrenciler VALUES('murat','peker',1235,80)")
#     con.commit()
#     con.close()

# tablo_oluştur()
# değerekle()

def tablooluştur():
    cursor.execute("CREATE TABLE IF NOT EXISTS Tablo(zaman REAl,tarih TEXT, anahtarkelime TEXT, değer REAL)")

def rastgeledeğerekle():
    zaman=time.time()
    tarih=str(datetime.datetime.fromtimestamp(zaman).strftime('%Y-%m-%d %H:%M:%S'))
    anahtarkelime= "python sqlite"
    değer= random.randrange(0,10)
    cursor.execute("INSERT INTO Tablo (zaman,tarih,anahtarkelime,değer) VALUES(?,?,?,?) ",(zaman,tarih,anahtarkelime,değer))
    con.commit()
def değerlerial():
    cursor.execute("SELECT * FROM Tablo WHERE değer =9.0")
    data =cursor.fetchall()
    for i in data:
        print(i)

def silvegüncelle():
    cursor.execute("SELECT * FROM Tablo")
    
    data=cursor.fetchall()
    print("ILK Değerler ----------------------------------------------------")
    for i in data:
        print(i)
    # cursor.execute("UPDATE Tablo SET değer=55 WHERE değer=7.0")

    # cursor.execute("SELECT * FROM Tablo")

    # data=cursor.fetchall()
    # print("GÜNCELLEDİKTEN SONRA----------------------------------------------------")
    # for i in data:
    #     print(i)

    cursor.execute("DELETE FROM Tablo WHERE değer=9.0")
    cursor.execute("SELECT * FROM Tablo")
    
    data=cursor.fetchall()
    print("GÜNCELLENDİKTEN SONRA ----------------------------------------------------")
    for i in data:
        print(i)
    



silvegüncelle()
con.close()

# tablooluştur()
# i=0
# while i<10:
#     rastgeledeğerekle()
#     time.sleep(1)
#     i+=1

# con.close()
