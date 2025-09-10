# Python'un popüler resim işleme kütüphanesi Pillow'dan Image modülünü içe aktarıyoruz.
from PIL import Image
import os

# --- AYARLAR ---
# Dönüştürmek istediğiniz kaynak resim dosyasının adını buraya yazın.
# Bu dosyanın, Python script'i ile aynı klasörde olduğundan emin olun.
kaynak_resim_yolu = '/home/murat/Pictures/orioninsist-logo-5.png'

# Oluşturulacak .ico dosyasının adını buraya yazın.
hedef_ico_yolu = 'favicon.ico'
# ---------------

# Kaynak resim dosyasının var olup olmadığını kontrol edelim.
if not os.path.exists(kaynak_resim_yolu):
    print(f"HATA: '{kaynak_resim_yolu}' adında bir kaynak resim bulunamadı.")
    print("Lütfen dosya adını kontrol edin veya dosyayı script ile aynı klasöre taşıyın.")
else:
    try:
        # Kaynak resmi açıyoruz.
        img = Image.open(kaynak_resim_yolu)

        # .ico dosyasının içinde olmasını istediğimiz boyutları belirliyoruz.
        # Tarayıcılar ve sistemler bu boyutlardan uygun olanı seçer.
        # En yaygın boyutlar 16x16, 32x32, 48x48 ve 64x64'tür.
        icon_sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]

        # Resmi, belirlediğimiz tüm boyutları içerecek şekilde .ico formatında kaydediyoruz.
        img.save(hedef_ico_yolu, format='ICO', sizes=icon_sizes)

        print(f"Başarılı! '{hedef_ico_yolu}' dosyası oluşturuldu.")
        print(f"İçerdiği boyutlar: {icon_sizes}")

    except Exception as e:
        print(f"Bir hata oluştu: {e}")