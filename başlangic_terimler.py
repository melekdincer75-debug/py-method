""#müsteri ad, soyad, mail, şifre, telefon no ve cinsiyet değerlrini içeren değişken atamalarını yapın
name="melek"
surname="dinçer"
mail="melekdincer75@gmiail.com"
password="123456"
phone_number="05461132472"
gender="kız"
print(name, surname,mail,password,phone_number,gender)
#kullanıcıdan isim soyisim al fatura numarası ve hesap numarası iste eğer 
#fatura numarası doğru ise ödemek istediği tutarı seçtir hesap bakiyesi yeterli ise fatura ödendi yazdır 
name="melek"
surname="dincer"
fatura_no="123456"
hesap_no="000"
hesap_bakiyesi="5000"
fatura_tutari="2000"
g_isim=input("lütfen isim giriniz")
print(name)
g_soyisim=input("lütfen soyisim giriniz")
print(surname)
g_fatura_no=int(input("fatura numarasını giriniz"))
g_hesap_no=int(input("lütfem hesap numarasını giriniz"))
if g_fatura_no == fatura_no and hesap_no == g_hesap_no:
    print("ödeyeceğiniz tutarı seçiniz")
else:
    print("fatura numarası ve ya hesap numarası yanlış lütfen tekrar deneyiniz")
if fatura_tutari > hesap_bakiyesi:
    print("hesap bakiyesi yetersiz")"""
sayi1=5
sayi2=15
print((sayi1+sayi2)/2)

