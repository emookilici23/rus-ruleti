import random
import time

def rus_ruleti():
    ad = input("Adınızı Girin: ")
    yas = int(input("Yaşınızı Girin: "))
    

    if yas >= 18:
        print("Merhaba", ad, ",", yas, "yaşındasınız ve oynayabilirsiniz.")
        print("------------------------------------------------------------")
        print("Rus Ruleti Oyununa Hoş Geldiniz")
        print("------------------------------------------------------------")
        print("Tabancada 6 mermi haznesi var. 1 tanesinde ise mermi.")
    else:
        print("Merhaba", ad, "18 yaşından küçükler oynayamaz")
        return  

rus_ruleti()       