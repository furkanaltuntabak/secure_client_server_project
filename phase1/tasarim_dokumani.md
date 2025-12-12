# Faz 1: Tasarım ve Protokol Spesifikasyonu
## Güvenli İstemci-Sunucu İletişim Sistemi

### Proje Genel Bakış

Bu proje, modern kriptografik teknikleri kullanarak güvenli bir istemci-sunucu iletişim sistemi tasarlamayı amaçlamaktadır. Sistem, **Pathway A (Geleneksel)** yaklaşımını benimser ve endüstride kanıtlanmış RSA ve AES algoritmalarını kullanır.

**Temel Hedefler:**
- End-to-end şifreli iletişim sağlamak
- Karşılıklı kimlik doğrulama gerçekleştirmek
- Mesaj bütünlüğünü garanti etmek
- Tekrar saldırılarına karşı koruma sağlamak
- Ölçeklenebilir ve performanslı bir sistem tasarlamak

### 1. Sistem Mimarisi

```
┌─────────────────┐                    ┌─────────────────┐
│    İSTEMCİ      │                    │     SUNUCU      │
│    (CLIENT)     │                    │    (SERVER)     │
│                 │                    │                 │
│ ┌─────────────┐ │                    │ ┌─────────────┐ │
│ │ RSA Anahtarı│ │                    │ │ RSA Anahtarı│ │
│ │ (2048-bit)  │ │                    │ │ (2048-bit)  │ │
│ └─────────────┘ │                    │ └─────────────┘ │
│                 │                    │                 │
│ ┌─────────────┐ │                    │ ┌─────────────┐ │
│ │ AES Oturum  │ │                    │ │ AES Oturum  │ │
│ │ Anahtar     │ │                    │ │ Anahtar     │ │
│ │ Yöneticisi  │ │                    │ │ Yöneticisi  │ │
│ └─────────────┘ │                    │ └─────────────┘ │
└─────────────────┘                    └─────────────────┘
         │                                       │
         │          TCP Bağlantısı               │
         └───────────────────────────────────────┘
```

#### 1.1 Mimari Bileşenler

**İstemci (Client) Bileşenleri:**
- **RSA Anahtar Yöneticisi**: 2048-bit RSA anahtar çiftlerinin oluşturulması ve yönetimi
- **AES Oturum Yöneticisi**: 256-bit AES anahtarlarının güvenli üretimi ve saklama
- **Şifreleme Motoru**: AES-256-GCM ile mesaj şifreleme/çözme işlemleri
- **İmza Doğrulayıcı**: RSA dijital imzalarının doğrulanması
- **Protokol İşleyicisi**: Handshake ve Record protokollerinin yönetimi

**Sunucu (Server) Bileşenleri:**
- **RSA Anahtar Yöneticisi**: Sunucu RSA anahtar çiftlerinin yönetimi
- **İstemci Kimlik Doğrulayıcı**: Gelen istemci bağlantılarının doğrulanması
- **Oturum Yöneticisi**: Aktif oturumların takibi ve yönetimi
- **Şifreleme Motoru**: Mesaj şifreleme/çözme işlemleri
- **Sertifika Yöneticisi**: Kendi imzalı sertifikaların yönetimi

#### 1.2 Ağ Mimarisi

```
[İstemci] ←→ [TCP Socket] ←→ [TLS-benzeri Protokol] ←→ [TCP Socket] ←→ [Sunucu]
    ↓              ↓                    ↓                    ↓              ↓
[RSA Keys]    [JSON Mesaj]        [Şifreli Kanal]      [JSON Mesaj]   [RSA Keys]
[AES Keys]    [Serileştirme]      [AES-256-GCM]       [Serileştirme]  [AES Keys]
```

#### 1.3 Güvenlik Katmanları

1. **Fiziksel Katman**: TCP/IP ağ altyapısı
2. **Taşıma Katmani**: Güvenilir TCP bağlantısı
3. **Güvenlik Katmanı**: Özel protokolümüz (TLS-benzeri)
4. **Uygulama Katmanı**: JSON tabanlı mesaj değişimi

### 2. Protokol Spesifikasyonu

#### 2.1 El Sıkışma Protokolü (Handshake Protocol)

**Protokol Amacı:**
El sıkışma protokolü, istemci ve sunucu arasında güvenli bir iletişim kanalı kurmak için tasarlanmıştır. Bu süreç karşılıklı kimlik doğrulama, anahtar değişimi ve güvenlik parametrelerinin belirlenmesini içerir.

**Adım 1: İstemci Selamlaması**
```
İstemci → Sunucu: {
    "type": "client_hello",
    "client_id": "benzersiz_istemci_kimlik",
    "supported_ciphers": ["AES-256-GCM"],
    "supported_hash": ["SHA-384"],
    "client_public_key": RSA_GENEL_ANAHTAR_PEM,
    "timestamp": guncel_zaman_damgasi
}
```

**Adım 2: Sunucu Selamlaması + Sertifika**
```
Sunucu → İstemci: {
    "type": "server_hello",
    "server_id": "sunucu_kimlik", 
    "selected_cipher": "AES-256-GCM",
    "selected_hash": "SHA-384",
    "server_public_key": RSA_GENEL_ANAHTAR_PEM,
    "server_certificate": KENDI_IMZALI_SERTIFIKA,
    "timestamp": guncel_zaman_damgasi
}
```

**Adım 3: Anahtar Değişimi**
```
İstemci → Sunucu: {
    "type": "key_exchange",
    "encrypted_session_key": RSA_SIFRELE(sunucu_genel_anahtar, oturum_anahtari),
    "client_signature": RSA_IMZALA(istemci_ozel_anahtar, oturum_anahtari_hash)
}
```

**Adım 4: El Sıkışma Tamamlandı**
```
Sunucu → İstemci: {
    "type": "handshake_finished",
    "server_signature": RSA_IMZALA(sunucu_ozel_anahtar, oturum_anahtari_hash),
    "encrypted_confirmation": AES_GCM_SIFRELE(oturum_anahtari, "handshake_complete")
}
```

#### 2.2 Kayıt Protokolü (Record Protocol)

**Mesaj Formatı:**
```
{
    "sequence_number": artan_sayac,
    "encrypted_data": AES_GCM_SIFRELE(oturum_anahtari, acik_metin_veri),
    "auth_tag": GCM_dogrulama_etiketi,
    "timestamp": guncel_zaman_damgasi
}
```

**Şifreleme Süreci:**
1. **IV Oluşturma**: Her mesaj için kriptografik olarak güvenli rastgele 96-bit IV oluştur
2. **Veri Hazırlama**: Plaintext veriyi JSON formatında serileştir
3. **Şifreleme**: AES-256-GCM kullanarak veriyi şifrele (IV + session_key)
4. **Doğrulama**: GCM authentication tag'i otomatik olarak oluştur
5. **Paketleme**: Sequence number ve timestamp ile birlikte paketle
6. **Gönderim**: JSON formatında ağ üzerinden gönder

**Çözme Süreci:**
1. **Paket Alma**: JSON mesajını al ve parse et
2. **Doğrulama**: Sequence number ve timestamp kontrolü yap
3. **Çözme**: AES-256-GCM ile şifreli veriyi çöz
4. **Bütünlük Kontrolü**: GCM authentication tag'ini doğrula
5. **Veri Çıkarma**: Plaintext veriyi uygulama katmanına ilet

#### 2.3 Hata Yönetimi Protokolü

**Hata Türleri ve Yanıtları:**
```
{
    "type": "error",
    "error_code": "HANDSHAKE_FAILED | DECRYPTION_ERROR | INVALID_SIGNATURE",
    "error_message": "İnsan okunabilir hata açıklaması",
    "timestamp": current_timestamp,
    "sequence_number": error_sequence
}
```

#### 2.4 Bağlantı Sonlandırma Protokolü

```
{
    "type": "connection_close",
    "reason": "NORMAL_CLOSURE | ERROR | TIMEOUT",
    "final_sequence": son_sequence_number,
    "timestamp": current_timestamp
}
```

### 3. Kriptografik Algoritma Seçimleri ve Gerekçeleri

#### 3.1 Anahtar Değişimi ve Dijital İmzalar için RSA-2048
**Seçim:** 2048-bit RSA anahtarları
**Gerekçe:**
- **Güvenlik Seviyesi**: 112-bit güvenlik seviyesi sağlar (AES-128'e eşdeğer)
- **Endüstri Standardı**: NIST, FIPS 140-2 ve diğer standartlarda onaylanmış
- **Yaygın Destek**: Tüm modern kriptografi kütüphanelerinde mevcut
- **Kanıtlanmış Güvenlik**: 40+ yıllık akademik inceleme ve pratik kullanım
- **Performans**: 2048-bit boyutu makul performans sağlar
- **Uyumluluk**: Mevcut PKI altyapıları ile uyumlu

**Teknik Detaylar:**
- **Anahtar Üretimi**: PKCS#1 v2.1 standardına uygun
- **Padding Şeması**: OAEP (Optimal Asymmetric Encryption Padding)
- **Hash Fonksiyonu**: SHA-384 (RSA-PSS imzalar için)
- **Anahtar Formatı**: PEM kodlaması ile X.509 standardı

#### 3.2 Doğrulanmış Şifreleme için AES-256-GCM
**Seçim:** Galois/Counter Mode'da AES-256
**Gerekçe:**
- **AEAD (Authenticated Encryption with Associated Data)**: Tek işlemde hem gizlilik hem de doğruluk
- **Yüksek Güvenlik**: 256-bit anahtar uzunluğu ile kuantum sonrası güvenlik marjı
- **Performans**: Donanım hızlandırması (AES-NI) desteği
- **Paralelleştirme**: GCM modu paralel işleme imkanı sağlar
- **Standart Uyumluluk**: NIST SP 800-38D standardına uygun
- **Düşük Overhead**: Minimal şifreleme overhead'i

**Teknik Parametreler:**
- **IV Uzunluğu**: 96-bit (GCM önerisi)
- **Tag Uzunluğu**: 128-bit authentication tag
- **Anahtar Türetme**: HKDF-SHA384 ile session key türetimi
- **Nonce Yönetimi**: Deterministik counter + rastgele salt

#### 3.3 Hash İşlemi için SHA-384
**Seçim:** SHA-384 hash fonksiyonu
**Gerekçe:**
- **SHA-2 Ailesi**: NIST FIPS 180-4 standardında tanımlı, güvenli hash ailesi
- **Güvenlik Marjı**: 384-bit çıktı ile 192-bit güvenlik seviyesi
- **Çarpışma Direnci**: 2^192 işlem gerektiren çarpışma saldırısı
- **Ön-görüntü Direnci**: 2^384 işlem gerektiren ön-görüntü saldırısı
- **Performans**: SHA-512'den türetilmiş, optimize edilmiş implementasyon
- **Uyumluluk**: AES-256 ile eşleşen güvenlik seviyesi

#### 3.4 Alternatif Algoritmaların Değerlendirilmesi

**Neden ECDSA Değil?**
- RSA daha yaygın destek görür
- Implementasyon karmaşıklığı daha düşük
- Proje kapsamı için RSA yeterli güvenlik sağlar

**Neden ChaCha20-Poly1305 Değil?**
- AES donanım desteği daha yaygın
- Endüstri standardı olarak AES daha kabul görmüş
- GCM modu paralel işleme avantajı sağlar

**Neden SHA-256 Değil?**
- AES-256 ile güvenlik seviyesi uyumu için SHA-384 tercih edildi
- Daha yüksek güvenlik marjı sağlar

### 4. Sağlanan Güvenlik Özellikleri

#### 4.1 Gizlilik (Confidentiality)
- Tüm uygulama verileri AES-256-GCM ile şifrelenir
- Oturum anahtarları değişim sırasında RSA şifreleme ile korunur
- Her bağlantı için taze oturum anahtarı oluşturulur

#### 4.2 Bütünlük (Integrity)
- GCM doğrulama etiketi mesaj bütünlüğünü sağlar
- Dijital imzalar el sıkışma mesajlarının doğruluğunu doğrular
- Sıra numaraları mesaj yeniden sıralamasını önler

#### 4.3 Kimlik Doğrulama (Authentication)
- RSA dijital imzaları kullanarak karşılıklı kimlik doğrulama
- Sunucu kendi imzalı sertifika sunar
- İstemci imza yoluyla anahtar sahipliğini kanıtlar

#### 4.4 Tazelik (Freshness)
- Zaman damgaları eski mesaj tekrarını önler
- Sıra numaraları mesaj sıralamasını sağlar
- Bağlantı başına yeni oturum anahtarı

### 5. Tehdit Modeli

#### 5.1 Güvenlik Hedefleri

**CIA Triad (Gizlilik-Bütünlük-Erişilebilirlik):**
- **Confidentiality**: Yetkisiz erişime karşı veri gizliliği
- **Integrity**: Veri değişikliklerinin tespiti ve önlenmesi
- **Availability**: Sistemin meşru kullanıcılar için erişilebilir olması

**Ek Güvenlik Özellikleri:**
- **Authentication**: Karşılıklı kimlik doğrulama
- **Non-repudiation**: İnkar edilemezlik (dijital imzalar ile)
- **Forward Secrecy**: Gelecekteki anahtar ele geçirmelerinden korunma (sınırlı)

#### 5.2 Azaltılan Tehditler

**Gizli Dinleme (Pasif Saldırı)**
- Azaltma: Tüm uygulama verilerinin AES-256-GCM şifrelemesi
- Etki: Saldırgan mesaj içeriklerini okuyamaz

**Mesaj Değiştirme (Aktif Saldırı)**
- Azaltma: GCM doğrulama etiketleri değişiklikleri tespit eder
- Etki: Değiştirilmiş mesajlar reddedilir

**Ortadaki Adam Saldırısı (Man-in-the-Middle)**
- Azaltma: RSA imzaları mesaj doğruluğunu doğrular
- Etki: Saldırgan meşru tarafları taklit edemez

**Tekrar Saldırısı (Replay Attack)**
- Azaltma: Sıra numaraları ve zaman damgaları
- Etki: Eski mesajlar tespit edilir ve reddedilir

**Anahtar Ele Geçirme (Oturum Anahtarı)**
- Azaltma: Bağlantı başına taze oturum anahtarı
- Etki: Tek oturumla sınırlı

#### 5.2 Varsayımlar ve Sınırlamalar

**Varsayımlar:**
- RSA özel anahtarları güvenli kalır
- Rastgele sayı üretimi kriptografik olarak güvenlidir
- Sistem saatleri makul ölçüde senkronizedir
- TCP bağlantısı güvenilir teslimat sağlar

**Sınırlamalar:**
- **İleri Gizlilik Eksikliği**: RSA anahtar ele geçirme geçmiş oturumları etkiler
- **Sertifika Güvenliği**: Kendi imzalı sertifikalar TOFU (Trust On First Use) saldırılarına açık
- **Trafik Analizi**: Mesaj boyutları ve zamanlaması analiz edilebilir
- **Kuantum Tehdidi**: Shor algoritması RSA'yı kırabilir (gelecek tehdit)
- **Yan Kanal Saldırıları**: Zamanlama ve güç tüketimi saldırıları mümkün
- **DoS Saldırıları**: RSA işlemleri CPU yoğun, DoS saldırılarına açık

#### 5.3 Risk Değerlendirmesi

**Yüksek Risk Senaryoları:**
- Sunucu private key'inin ele geçirilmesi
- Zayıf rastgele sayı üretimi
- Implementasyon hataları (buffer overflow, vb.)

**Orta Risk Senaryoları:**
- İstemci private key'inin ele geçirilmesi
- Ağ seviyesinde DoS saldırıları
- Zaman senkronizasyon sorunları

**Düşük Risk Senaryoları:**
- Pasif ağ dinleme
- Mesaj tekrar saldırıları
- Basit MITM saldırıları

### 6. Implementasyon Notları

**Kullanılacak Kütüphaneler:**
- `cryptography` kütüphanesi tüm kriptografik işlemler için
- `socket` ağ iletişimi için
- `json` mesaj serileştirme için
- `time` zaman damgası oluşturma için

**Anahtar Yönetimi:**
- RSA anahtar çiftleri başlangıçta oluşturulur
- Oturum anahtarları güvenli rastgele kullanarak oluşturulur
- Anahtarlar sadece bellekte saklanır (kalıcı değil)

**Hata Yönetimi:**
- Ağ hatalarının zarif şekilde ele alınması
- Kriptografik materyallerin düzgün temizlenmesi
- Güvenlik olaylarının günlüklenmesi (hassas veri olmadan)

### 7. Performans Analizi

#### 7.1 Beklenen Performans Metrikleri

**Handshake Performansı:**
- RSA-2048 anahtar üretimi: ~100-500ms
- RSA şifreleme/çözme: ~1-5ms per işlem
- AES-256 anahtar üretimi: <1ms
- Toplam handshake süresi: ~200-1000ms

**Record Protocol Performansı:**
- AES-256-GCM şifreleme: ~1-10 MB/s (CPU'ya bağlı)
- Donanım hızlandırması ile: ~100+ MB/s
- Mesaj overhead: ~50-100 bytes per mesaj

#### 7.2 Ölçeklenebilirlik

**Sunucu Kapasitesi:**
- Eşzamanlı bağlantı sayısı: CPU ve RAM'e bağlı
- Her oturum için ~1-5KB bellek kullanımı
- RSA işlemleri CPU bottleneck oluşturabilir

### 8. Gelecek Geliştirmeler

#### 8.1 Güvenlik İyileştirmeleri

- **Perfect Forward Secrecy**: ECDHE anahtar değişimi eklenmesi
- **Certificate Pinning**: Sertifika sabitleme mekanizması
- **HSTS benzeri**: Güvenli bağlantı zorlama
- **Post-Quantum**: Kuantum sonrası algoritmaların entegrasyonu

#### 8.2 Performans İyileştirmeleri

- **Session Resumption**: Oturum devam ettirme mekanizması
- **Hardware Acceleration**: AES-NI ve diğer donanım desteği
- **Connection Pooling**: Bağlantı havuzu yönetimi
- **Compression**: Veri sıkıştırma desteği

### 9. Test Stratejisi

#### 9.1 Güvenlik Testleri

- **Penetration Testing**: Bilinen saldırı vektörlerinin test edilmesi
- **Fuzzing**: Rastgele veri ile protokol testleri
- **Timing Attacks**: Yan kanal saldırı testleri
- **Cryptographic Validation**: NIST test vektörleri ile doğrulama

#### 9.2 Performans Testleri

- **Load Testing**: Yüksek yük altında performans
- **Stress Testing**: Sistem limitlerinin belirlenmesi
- **Latency Testing**: Gecikme ölçümleri
- **Throughput Testing**: Veri aktarım hızı testleri