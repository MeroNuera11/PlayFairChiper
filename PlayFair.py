def temizle(metin):
    return "".join(c for c in metin.upper() if c.isalpha()).replace("J", "I")

key= input("Anahtar Giriniz:")

def kare_olustur(anahtar):
    anahtar = temizle(anahtar)
    alfabe = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    kare = []
    for c in anahtar + alfabe:
        if c not in kare:
            kare.append(c)
    return [kare[i:i+5] for i in range(0,25,5)]

def harf_konum(kare, h):
    for i in range(5):
        for j in range(5):
            if kare[i][j] == h:
                return i, j

def sifrele(metin, anahtar, cozum=False):
    kare = kare_olustur(anahtar)
    metin = temizle(metin)
    if len(metin) % 2 != 0: metin += "X"
    sonuc = ""
    for i in range(0, len(metin), 2):
        a, b = metin[i], metin[i+1]
        if a == b: b = "X"
        ra, ca = harf_konum(kare, a)
        rb, cb = harf_konum(kare, b)
        if ra == rb:
            ca = (ca - 1) % 5 if cozum else (ca + 1) % 5
            cb = (cb - 1) % 5 if cozum else (cb + 1) % 5
        elif ca == cb:
            ra = (ra - 1) % 5 if cozum else (ra + 1) % 5
            rb = (rb - 1) % 5 if cozum else (rb + 1) % 5
        else:
            ca, cb = cb, ca
        sonuc += kare[ra][ca] + kare[rb][cb]
    return sonuc

# sabit bir anahtar
ANAHTAR = key

#
metin = input("Şifrelenecek metin: ")
sifreli = sifrele(metin, ANAHTAR)
print("Şifreli metin:", sifreli)

cozulecek = input("Çözülecek metin: ")
cozulmus = sifrele(cozulecek, ANAHTAR, cozum=True)
print("Çözülmüş metin:", cozulmus)
