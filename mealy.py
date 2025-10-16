import os
sonluDurumlar=[]
girdiDizisi=[]
olasiCikti=[0,1]

def yeniGiris(elemanSayisi): #kullanıcıdan sonlu durumlar küme sayısı giriş değeri olarak alındı
    sonluDurumlar.clear()
    girdiDizisi.clear()
    girisCikis= [[0 for x in range(5)] for y in range(elemanSayisi)]
    for i in range(elemanSayisi): #sonlu durumlar kümesi oluşturuldu
        ek="q"+str(i)
        sonluDurumlar.append(ek)
    while True: #Girdi Dizisi seçimi yapıldı
        clear()
        print("Girdi dizisi seçiniz: \n1 >> 1 - 0\n2 >> a - b")    
        try:
            girdi=int(input("\nSeçiminiz: "))
            if girdi==1:
                girdiDizisi.append("0")
                girdiDizisi.append("1")
                break
            elif girdi==2:
                girdiDizisi.append("a")
                girdiDizisi.append("b")
                break
            else:
                input("Yanlış değer girdiniz")
                clear()
        except ValueError:
            input("Hatalı değer girdiniz")
            clear()
            continue
    for i in range(elemanSayisi):
        clear()
        index=0
        girisCikis[i][index]=sonluDurumlar[i]
        for j in girdiDizisi: #Durumlar arası geçiş alındı
            clear()
            index+=1
            while True:
                if i!=0:
                    tablo(girisCikis,girdiDizisi,i)
                kontrol=0
                print("\n",sonluDurumlar[i]," Durum Geçişi:")
                say=1
                for k in sonluDurumlar:
                    print(say,"- ",sonluDurumlar[i],">>",k)
                    say+=1
                try:
                    giris=int(input("\n"+j+" girişindeki geçiş: "))
                    for l in range(1,say):
                        if giris==l:
                            kontrol=1
                            break
                    if kontrol==1:
                        girisCikis[i][index]=sonluDurumlar[giris-1]
                        index+=1
                        break
                    else:
                        input("Yanlış değer girdiniz\n")
                        clear()
                except ValueError:
                    input("Hatalı değer girdiniz\n")
                    clear()
                    continue
        index=2
        for j in girdiDizisi: #Olası çıktı verileri alındı
            clear()
            kontrol=0
            while True:
                if i!=0:
                    tablo(girisCikis,girdiDizisi,i)
                print("  Girdi / Çıktı")
                say=1
                for k in olasiCikti:
                    print(say,">> ",j,"/",k)
                    say+=1
                try:
                    cikis=int(input("\n"+sonluDurumlar[i]+" durumu için "+j+" çıkışı: "))
                    for k in range(1,say):
                        if cikis==k:
                            kontrol=1
                            break
                    if kontrol==1:
                        girisCikis[i][index]=cikis-1
                        index+=2
                        break
                    elif cikis!=1 or cikis!=2:
                        input("Yanlış değer girdiniz\n")
                        clear()
                except ValueError:
                    input("Hatalı değer girdiniz\n")
                    clear()
                    continue
    tablo(girisCikis,girdiDizisi,i+1)
    return girisCikis
            
def tablo(giris, girdi,elemanSayisi):
    clear()
    print("______________________________________________________________")
    print("|           ",end="")
    for i in girdi:
        print("|      After input",i,end="     ")
    print("|\n|-----------|------------------------|------------------------|")
    print("| Old State",end=" ")
    for i in range(2):
        print("|  New State",end="  ")
        print("|  Output",end="  ")
    print("|\n|-----------|-------------|----------|-------------|----------|")
    for i in range(elemanSayisi): #Sonlu durumlar kümesinin eleman sayısı kadar satır oluşturuldu ve veriler tabloda gösterildi
        print("|",end="    ")
        for j in range(5):
            if j==0:
                print(giris[i][j],end="     |     ")
            elif j==1:
                print(giris[i][j],end="      |    ")
            elif j==2:
                print(giris[i][j],end="     |     ")
            elif j==3:
                print(giris[i][j],end="      |    ")
            else:
                print(giris[i][j],"    |")
    print("|___________|_____________|__________|_____________|__________|")

def mealey(inputString,girisCikis,elemanSayisi): #bilgilerini tablo halinde ekrana göstermesi için oluşturuldu
    inputCount=len(inputString)
    aktifDurum="q0"
    durum=[]
    output=[]
    durum.append(aktifDurum)
    for i in range(inputCount): #alınan string'e göre makineden kontrol ve düzenleme işlemi
        kontrol=0
        for j in range(len(girdiDizisi)):
            if inputString[i]==girdiDizisi[j]:
                if j==0:
                    ind=j+1
                elif j==1:
                    ind=j+2
                for k in range(elemanSayisi):
                    if girisCikis[k][0]==aktifDurum:
                        aktifDurum=girisCikis[k][ind]
                        durum.append(aktifDurum)
                        output.append(girisCikis[k][ind+1])
                        kontrol=1
                        break
            if kontrol==1:
                break
    print("________________________",end="") #tablolama işleminde girilen stringde girdi dizisinde bulunmayan karakterler yok sayıldı
    for i in range(inputCount):
        for j in girdiDizisi:
            if inputString[i]==j:
                print("_______",end="")
    print("\n|Input String  ",end="|        ")
    for i in range(inputCount):
        for j in girdiDizisi:
            if inputString[i]==j:
                print(inputString[i],end="      ")
    print("|\n|State         ",end="|")
    for i in durum:
        print(i,end="     ")
    print(" |\n|Output        ",end="|        ")
    for i in output:
        print(i,end="      ")
    print("|\n|Transition    ",end="|  ")
    say=0
    for i in range(inputCount):
        for j in girdiDizisi:
            kontrol=0
            if inputString[i]==j:
                kontrol=1
                break
        if kontrol==1:
            print(inputString[i],"/",output[i-say],end="  ")
        else:
            say+=1           
    print("      |\n|_______________________",end="")
    for i in range(inputCount):
        for j in girdiDizisi:
            if inputString[i]==j:
                print("_______",end="")
    print("|")

def clear():
    if os.name == 'nt':
        _ = os.system('cls')
    else:
        _ = os.system('clear')

clear()
while True:
    clear()
    print("1. Yeni Mealey Makinesi")
    print("0. Çıkış")
    try:
        secim= int(input("\nMenüden seçim yapın: "))
        if secim==0:
            clear()
            input("Program sonlandırıldı")
            break
        elif secim==1:
            clear()
            elemanSayisi=int(input("Sonlu durumlar kümesinin eleman sayısını giriniz: "))
            giris=yeniGiris(elemanSayisi)
            while True:
                try:
                    inputStr=input("\nGiriş stringi: ")
                    mealey(inputStr,giris,elemanSayisi)
                    cevap=input("Oluşturulan Mealey makinesi için yeni giriş stringi girmek için 'e' tuşuna basın\nÇıkmak için herhangi bir tuşa basın.. ")
                    if cevap!='e':
                        break
                except ValueError:
                    continue
            input("\n\nAna menüye dönmek için Enter'a basınız")
        else:
            clear()
            input("\nHatalı Seçim yaptınız. Ana menüye dönmek için Enter'a basınız")
    except ValueError:
        clear()
        input("\nHatalı Seçim yaptınız. Ana menüye dönmek için Enter'a basınız")
        continue