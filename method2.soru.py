kitaplar = []


def Kitap_Ekleme():
    kitap_id = input("Kitap id'sini giriniz: ").strip()
    kitap_adi = input("Kitap adını giriniz: ").strip()

    yayin_yili = input("Kitabın yayın yılını giriniz: ").strip()
    sayfa_sayisi = input("Sayfa sayısını giriniz: ").strip()
    kategori = input("Kitabın kategorisini giriniz (roman, şiir vb.): ").strip()

    if not all([kitap_id, kitap_adi, yayin_yili, sayfa_sayisi, kategori]):
        print("Tüm bilgileri doldurmalısınız.")
        return

    if any(kitap["kitap_id"] == kitap_id for kitap in kitaplar):
        print("Bu kitap id'si zaten kayıtlı.")
        return

    try:
        yayin_yili = int(yayin_yili)
        sayfa_sayisi = int(sayfa_sayisi)
    except ValueError:
        print("Yayın yılı ve sayfa sayısı sayı olmalıdır.")
        return

    if yayin_yili <= 0 or sayfa_sayisi <= 0:
        print("Yayın yılı ve sayfa sayısı sıfırdan büyük olmalıdır.")
        return

    kitap = {
        "kitap_id": kitap_id,
        "kitap_adi": kitap_adi,
        "yayin_yili": yayin_yili,
        "sayfa_sayisi": sayfa_sayisi,
        "kategori": kategori,
    }
    kitaplar.append(kitap)
    print("Kitap başarıyla eklendi.")


def Kitap_Listele():
    if not kitaplar:
        print("Listelenecek kitap bulunmuyor.")
        return

    print("\nKayıtlı kitaplar:")
    for kitap in kitaplar:
        print(
            f"ID: {kitap['kitap_id']} | "
            f"Ad: {kitap['kitap_adi']} | "
            f"Yayın Yılı: {kitap['yayin_yili']} | "
            f"Sayfa Sayısı: {kitap['sayfa_sayisi']} | "
            f"Kategori: {kitap['kategori']}"
        )


def Kitap_Ara():
    aranan = input("Aranacak kitap adını veya id'sini giriniz: ").strip().lower()
    bulunanlar = [
        kitap
        for kitap in kitaplar
        if aranan in kitap["kitap_adi"].lower() or aranan in kitap["kitap_id"].lower()
    ]

    if not bulunanlar:
        print("Kitap bulunamadı.")
        return

    for kitap in bulunanlar:
        print(
            f"ID: {kitap['kitap_id']} | "
            f"Ad: {kitap['kitap_adi']} | "
            f"Yayın Yılı: {kitap['yayin_yili']} | "
            f"Sayfa Sayısı: {kitap['sayfa_sayisi']} | "
            f"Kategori: {kitap['kategori']}"
        )


def Menu():
    while True:
        print("\n1 - Kitap ekle")
        print("2 - Kitapları listele")
        print("3 - Kitap ara")
        print("4 - Çıkış")

        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            Kitap_Ekleme()
        elif secim == "2":
            Kitap_Listele()
        elif secim == "3":
            Kitap_Ara()
        elif secim == "4":
            print("Programdan çıkılıyor.")
            break
        else:
            print("Geçersiz seçim. 1-4 arasında bir değer giriniz.")


if __name__ == "__main__":
    Menu()


