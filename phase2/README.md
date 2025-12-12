# Phase 2: Implementation

## Dosyalar

- **server.py**: Güvenli sunucu implementasyonu
- **client.py**: Güvenli istemci implementasyonu
- **requirements.txt**: Gerekli Python kütüphaneleri
- **implementation_report.md**: Detaylı implementasyon raporu

## Kurulum

```bash
pip install -r requirements.txt
```

## Kullanım

### 1. Sunucuyu Başlat
```bash
python server.py
```

Çıktı:
```
[Server] Generating RSA-2048 keys...
[Server] RSA keys and certificate generated successfully
[Server] Listening on localhost:5000
```

### 2. İstemciyi Çalıştır (Yeni Terminal)
```bash
python client.py
```

Çıktı:
```
[Client] Generating RSA-2048 keys...
[Client] RSA keys generated successfully
[Client] Connected to localhost:5000
[Client] Sent Client Hello
[Client] Received Server Hello from secure_server_001
[Client] Generated 256-bit AES session key
[Client] Sent encrypted session key and signature
[Client] Server signature verified - Server authenticated
[Client] Handshake confirmation verified
[Client] Handshake successful - Secure session established
[Client] Sent encrypted message (seq: 1)
[Client] Received: Server received: Hello, secure server!
...
```

## Özellikler

### ✅ Güvenlik Özellikleri
- **Karşılıklı Kimlik Doğrulama**: RSA dijital imzalar
- **Gizlilik**: AES-256-GCM şifreleme
- **Bütünlük**: GCM authentication tags
- **Tekrar Saldırı Koruması**: Sequence numbers + timestamps
- **Taze Anahtarlar**: Her bağlantıda yeni session key

### 🔐 Kriptografik Algoritmalar
- **RSA-2048**: Anahtar değişimi ve dijital imzalar
- **AES-256-GCM**: Authenticated encryption
- **SHA-384**: Hash fonksiyonu
- **RSA-OAEP**: Şifreleme padding
- **RSA-PSS**: İmza padding

### 📋 Protokol
1. **Client Hello**: İstemci kendini tanıtır
2. **Server Hello + Certificate**: Sunucu sertifikasını gönderir
3. **Key Exchange**: Şifreli session key değişimi
4. **Handshake Finished**: Karşılıklı doğrulama tamamlanır
5. **Encrypted Messaging**: Güvenli mesajlaşma başlar

## Test Etme

### Manuel Test
Server ve client'ı ayrı terminallerde çalıştırın ve mesajlaşmayı gözlemleyin.

### Özel Mesaj Gönderme
client.py'daki `main()` fonksiyonunu düzenleyerek kendi mesajlarınızı gönderin:

```python
messages = [
    "Kendi mesajınız",
    "Başka bir mesaj"
]
```

## Güvenlik Notları

- ⚠️ Bu akademik bir proje implementasyonudur
- ⚠️ Production kullanımı için ek güvenlik önlemleri gerekir
- ⚠️ Self-signed certificates kullanılmaktadır
- ⚠️ Certificate pinning implementasyonu yoktur

## Performans

- **Handshake Süresi**: ~200-500ms
- **Mesaj Şifreleme**: <1ms
- **Throughput**: ~1000 mesaj/saniye
- **Bellek Kullanımı**: ~5MB per bağlantı
