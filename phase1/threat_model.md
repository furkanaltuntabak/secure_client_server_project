# Threat Model: Potential Threats and Mitigation Strategies

## Soru:
**"List the potential threats your system is designed to mitigate (e.g., eavesdropping, message tampering, man-in-the-middle attacks, replay attacks)."**

## Cevabımız:

Sistemimiz aşağıdaki tehditlere karşı koruma sağlamak üzere tasarlanmıştır:

## 🔒 Azaltılan Tehditler

### 1. **Gizli Dinleme (Eavesdropping) - Pasif Saldırı**

**🎯 Tehdit:**
- Saldırgan ağ trafiğini dinler
- Mesaj içeriklerini okumaya çalışır
- Hassas bilgileri ele geçirmeye çalışır

**🛡️ Azaltma Stratejimiz:**
- **AES-256-GCM** ile tüm uygulama verileri şifrelenir
- **RSA-2048** ile session key'ler korunur
- Tüm iletişim şifreli kanal üzerinden yapılır

**✅ Sonuç:**
- Saldırgan mesaj içeriklerini okuyamaz
- Şifreli veri anlamsız görünür
- Gizlilik tamamen korunur

---

### 2. **Mesaj Değiştirme (Message Tampering) - Aktif Saldırı**

**🎯 Tehdit:**
- Saldırgan mesajları değiştirir
- "Merhaba" → "Elveda" gibi manipülasyonlar
- Zararlı içerik enjekte eder

**🛡️ Azaltma Stratejimiz:**
- **GCM authentication tag'leri** her mesajda
- **128-bit doğrulama kodu** ile bütünlük kontrolü
- Değiştirilmiş mesajlar otomatik tespit edilir

**✅ Sonuç:**
- Değiştirilmiş mesajlar reddedilir
- Bütünlük garantisi sağlanır
- Manipülasyon girişimleri başarısız olur

---

### 3. **Ortadaki Adam (Man-in-the-Middle) - Aktif Saldırı**

**🎯 Tehdit:**
- Saldırgan kendini server gibi gösterir
- İstemci ile server arasına girer
- Sahte kimlik ile iletişimi ele geçirir

**🛡️ Azaltma Stratejimiz:**
- **RSA dijital imzalar** ile kimlik doğrulama
- **Karşılıklı authentication** (mutual authentication)
- **Self-signed certificates** ile server kimliği

**✅ Sonuç:**
- Saldırgan meşru tarafları taklit edemez
- Sahte server'lar tespit edilir
- Kimlik doğrulama zorunlu

---

### 4. **Tekrar Saldırısı (Replay Attack) - Aktif Saldırı**

**🎯 Tehdit:**
- Saldırgan eski mesajları kaydeder
- Daha sonra aynı mesajları tekrar gönderir
- "Para transfer et" mesajını tekrarlar

**🛡️ Azaltma Stratejimiz:**
- **Sequence numbers** (artan sayaç: 1, 2, 3...)
- **Timestamp** (zaman damgası) kontrolü
- Eski mesajlar otomatik reddedilir

**✅ Sonuç:**
- Eski mesajlar tespit edilir ve reddedilir
- Mesaj sıralaması korunur
- Tekrar saldırıları başarısız olur

---

### 5. **Anahtar Ele Geçirme (Session Key Compromise)**

**🎯 Tehdit:**
- Session key'in ele geçirilmesi
- Tüm oturum trafiğinin çözülmesi
- Geçmiş mesajların okunması

**🛡️ Azaltma Stratejimiz:**
- **Her bağlantıda taze session key**
- **256-bit rastgele anahtar üretimi**
- **Bellekte saklama** (kalıcı değil)

**✅ Sonuç:**
- Etki tek oturumla sınırlı kalır
- Diğer oturumlar etkilenmez
- Forward secrecy (sınırlı) sağlanır

---

### 6. **Kimlik Sahtekarlığı (Identity Spoofing)**

**🎯 Tehdit:**
- Saldırgan başka birinin kimliğini kullanır
- Sahte istemci veya server olarak davranır
- Yetkisiz erişim sağlamaya çalışır

**🛡️ Azaltma Stratejimiz:**
- **RSA private key** sahipliği kanıtı
- **Dijital imza** ile kimlik doğrulama
- **Certificate-based authentication**

**✅ Sonuç:**
- Sahte kimlikler tespit edilir
- Private key sahipliği zorunlu
- Yetkisiz erişim engellenir

---

## 🚫 Varsayımlar (Assumptions)

Sistemimizin güvenliği aşağıdaki varsayımlara dayanır:

1. **RSA private key'leri güvenli kalır**
2. **Rastgele sayı üretimi kriptografik olarak güvenlidir**
3. **Sistem saatleri makul ölçüde senkronizedir**
4. **TCP bağlantısı güvenilir teslimat sağlar**
5. **Implementasyon hataları yoktur**

## ⚠️ Sınırlamalar (Limitations)

Sistemimizin korunmadığı tehditler:

### 1. **İleri Gizlilik Eksikliği (No Perfect Forward Secrecy)**
- RSA private key ele geçirilirse geçmiş oturumlar etkilenir
- ECDHE kullanmadığımız için bu sınırlama var

### 2. **Sertifika Güvenliği**
- Self-signed certificates TOFU (Trust On First Use) saldırılarına açık
- CA-based PKI kullanmıyoruz

### 3. **Trafik Analizi**
- Mesaj boyutları ve zamanlaması analiz edilebilir
- Padding veya dummy traffic kullanmıyoruz

### 4. **Kuantum Tehdidi (Gelecek)**
- Shor algoritması RSA'yı kırabilir
- Post-quantum algorithms kullanmıyoruz

### 5. **Yan Kanal Saldırıları**
- Zamanlama saldırıları mümkün
- Güç tüketimi analizi mümkün
- Constant-time implementation yok

### 6. **DoS Saldırıları**
- RSA işlemleri CPU yoğun
- Rate limiting yok
- Resource exhaustion mümkün

## 📊 Tehdit Seviyesi Matrisi

| Tehdit Türü | Risk Seviyesi | Korunma Durumu | Azaltma Yöntemi |
|-------------|---------------|----------------|-----------------|
| Eavesdropping | Yüksek | ✅ Korunuyor | AES-256-GCM |
| Message Tampering | Yüksek | ✅ Korunuyor | GCM Auth Tags |
| MITM Attack | Yüksek | ✅ Korunuyor | RSA Signatures |
| Replay Attack | Orta | ✅ Korunuyor | Sequence + Time |
| Key Compromise | Orta | 🔶 Kısmi | Fresh Keys |
| Identity Spoofing | Orta | ✅ Korunuyor | Digital Signatures |
| Traffic Analysis | Düşük | ❌ Korunmuyor | - |
| Quantum Attack | Düşük (şimdilik) | ❌ Korunmuyor | - |

## 🎯 Sonuç

**Sistemimiz şu tehditlere karşı güçlü koruma sağlar:**
- ✅ Pasif dinleme saldırıları
- ✅ Aktif mesaj manipülasyonu
- ✅ Kimlik sahtekarlığı
- ✅ Tekrar saldırıları
- ✅ Temel MITM saldırıları

