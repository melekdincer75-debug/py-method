kitaplar = []

def Kitap_Ekleme():
    kitap_id = input("Kitap id'sini giriniz: ")
    kitap_adi = input("Kitap adını giriniz: ")
    yazari = input("Kitabın yazarını giriniz: ")
    yayin_yili = input("Kitabın yayın yılını giriniz: ")
    kitap_evi = input("Kitap evini giriniz: ")
    sayfa_sayisi = input("Sayfa sayısını giriniz: ")
    kategori = input("Kitabınız hangi kategoride (roman, şiir vs.): ")

    kitap = {
        "kitap_id": kitap_id,
        "kitap_adi": kitap_adi,
        "yazari": yazari,
        "yayin_yili": yayin_yili,
        "kitap_evi": kitap_evi,
        "sayfa_sayisi": sayfa_sayisi,
        "kategori": kategori
    }

    kitaplar.append(kitap)
    print("Kitap eklendi!")
def Kitap_Arama():
    print("1. yazar adına göre arama")
    print("2. kategoriye göre arama")
    print("3. kitapevine göre arama ")
    secim= input("lütfen seçim yapınız")
    if secim == 1:
        girilen_yazar_adi:input("yazar adını giriniz")
        bulundu = False
