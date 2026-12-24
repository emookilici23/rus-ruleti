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
    
     

        hazne = [0, 0, 0, 0, 0, 1]
       
        for i in range(6):
            random.shuffle(hazne) 
            input(f"[{i+1}] Tetiği çekmek için enter bas!:")
            print("Tetik çekiliyor!!!")
            print("___________________________________________")
            time.sleep(1.5)

            if hazne[i] == 1:
                print("Vuruldun")
                print("-------")
                print("OYUN SONA ERDİ, KAYBETTİN")
                break
                
            elif hazne[i]==0:
                print("Mermi çıkmadı, paçayi yırttin.")
                print("<<><><><><><><><><><><><><><><><><><><><>>")
                
            
        else:
             print("OYUNU KAZANDIN, TEBRİKLERR")

    else:
         print("Merhaba",ad,",","18 yaşından kücükler oynayamaz.")

rus_ruleti()        
 

