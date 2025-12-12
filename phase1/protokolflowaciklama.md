 Protocol Flow - Adım Adım
Durum: İki kişi güvenli konuşmak istiyor
AHMET (Client)                    MEHMET (Server)
     |                                 |

ADIM 1: Merhaba Diyoruz
AHMET → MEHMET: "Merhaba! Ben Ahmet. 
                 AES şifreleme kullanabilirim.
                 İşte benim public key'im."


Ne oluyor: Ahmet kendini tanıtıyor, ne yapabileceğini söylüyor.

ADIM 2: Mehmet Cevap Veriyor
MEHMET → AHMET: "Merhaba Ahmet! Ben Mehmet.
                 Tamam, AES kullanacağız.
                 İşte benim sertifikam ve public key'im."


Ne oluyor: Mehmet de kendini tanıtıyor, anlaştıklarını onaylıyor.

ADIM 3: Gizli Anahtar Gönderiyoruz
AHMET → MEHMET: "İşte gizli anahtar (şifrelenmiş halde).
                 Bu benim imzam (kanıt olarak)."

Ne oluyor: Ahmet bir gizli anahtar oluşturuyor, Mehmet'in public key'i ile şifreleyip gönderiyor.

ADIM 4: Hazırız!
MEHMET → AHMET: "Tamam, anahtarı aldım!
                 İşte benim imzam.
                 Artık güvenli konuşabiliriz!"


Ne oluyor: Mehmet anahtarı çözdü, artık ikisi de aynı gizli anahtara sahip.

ADIM 5-6-7: Güvenli Mesajlaşma
AHMET ↔ MEHMET: "Şifreli mesajlar..."


Ne oluyor: Artık tüm mesajlar o gizli anahtar ile şifreleniyor.

🔐 Basit Benzetme:
Adım 1-2: "Merhaba, tanışalım"
Adım 3-4: "Gizli şifremizi belirleyelim"
Adım 5+: "Artık gizli konuşabiliriz"

Sonuç: Kimse dinleyemez, kimse değiştiremez! 🛡️

Hangi adımı daha detaylı açıklayayım?

RSA = Kapı Kilidi (Yavaş ama güvenli, anahtar değişimi için)

AES = Kasa Şifresi (Hızlı, mesaj şifreleme için)

SHA = Parmak İzi (Değişiklik kontrolü için)