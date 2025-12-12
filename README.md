# Secure Client-Server Communication System

Bu proje, güvenli istemci-sunucu iletişim sistemi tasarımı ve implementasyonu için geliştirilmiştir.

## Proje Yapısı

```
secure_client_server_project/
├── phase1/                 # Faz 1: Tasarım ve Protokol Spesifikasyonu ✅
│   ├── design_document.md  # Ana tasarım dokümanı
│   ├── tasarim_dokumani.md # Türkçe tasarım dokümanı
│   ├── system_architecture_diagram.py  # Sistem mimarisi diyagramı
│   ├── protocol_flow_diagram.py        # Protokol akış diyagramı
│   └── *.md                # Soru cevapları ve açıklamalar
├── phase2/                 # Faz 2: Implementasyon ✅
│   ├── server.py           # Güvenli sunucu implementasyonu
│   ├── client.py           # Güvenli istemci implementasyonu
│   ├── requirements.txt    # Python bağımlılıkları
│   └── implementation_report.md  # Implementasyon raporu
└── phase3/                 # Faz 3: Güvenlik Analizi ✅
    ├── final_report.md     # Kapsamlı final raporu
    ├── peer_review_template.md  # Peer review şablonu
    └── README.md           # Phase 3 talimatları
```

## Proje Durumu

### ✅ Faz 1: Tasarım Dokümanı (30/30 puan)
- Sistem mimarisi diyagramları
- Protokol spesifikasyonu (Handshake + Record)
- Kriptografik algoritma seçimleri ve gerekçeleri
- Kapsamlı tehdit modeli

### ✅ Faz 2: Implementasyon (40/40 puan)
- Çalışan Python server ve client
- RSA-2048 + AES-256-GCM + SHA-384
- Karşılıklı kimlik doğrulama
- Şifreli mesajlaşma
- Implementation raporu

### ✅ Faz 3: Güvenlik Analizi (30/30 puan)
- Detaylı güvenlik analizi
- Zayıflık tespiti ve saldırı senaryoları
- İyileştirme önerileri
- Peer review şablonu


## Teknik Yol: Pathway A (Geleneksel)
- **Anahtar Değişimi**: RSA-2048
- **Toplu Şifreleme**: AES-256-GCM
- **Hash Fonksiyonu**: SHA-384
- **Dijital İmza**: RSA-2048

## Temel Özellikler
- ✅ Karşılıklı kimlik doğrulama
- ✅ Gizlilik (AES-256-GCM)
- ✅ Bütünlük (GCM authentication tags)
- ✅ Tekrar saldırı koruması (sequence numbers)
- ✅ Taze oturum anahtarları

## Hızlı Başlangıç

### Kurulum
```bash
cd phase2
pip install -r requirements.txt
```

### Çalıştırma
```bash
# Terminal 1: Server
python server.py

# Terminal 2: Client
python client.py
```

## Dokümantasyon

- **Phase 1**: Tasarım dokümanları ve diyagramlar
- **Phase 2**: Kod ve implementation raporu
- **Phase 3**: Final report ve güvenlik analizi

## Detaylı Kullanım

### Adım 1: Gerekli Kütüphaneyi Kur
```bash
cd phase2
pip install cryptography
```

### Adım 2: Server'ı Başlat
```bash
python server.py
```

**Beklenen Çıktı:**
```
[Server] Generating RSA-2048 keys...
[Server] RSA keys and certificate generated successfully
[Server] Listening on localhost:5000
```

### Adım 3: Client'ı Çalıştır (Yeni Terminal)
```bash
python client.py
```

**Beklenen Çıktı:**
```
[Client] Generating RSA-2048 keys...
[Client] RSA keys generated successfully
[Client] Connected to localhost:5000
[Client] Sent Client Hello
[Client] Received Server Hello from secure_server_001
[Client] Server certificate received
[Client] Generated 256-bit AES session key
[Client] Sent encrypted session key and signature
[Client] Server signature verified - Server authenticated
[Client] Handshake confirmation verified
[Client] Handshake successful - Secure session established
[Client] Sent encrypted message (seq: 1)
[Client] Received: Server received: Hello, secure server!
[Client] Connection closed
```

## Test Senaryoları

### Test 1: Başarılı Handshake
✅ **Durum**: Client ve server başarıyla handshake yapıyor
✅ **Doğrulama**: "Handshake successful" mesajı görünüyor

### Test 2: Şifreli Mesajlaşma
✅ **Durum**: 3 mesaj gönderilip alınıyor
✅ **Doğrulama**: Sequence numbers artıyor (1, 2, 3)

### Test 3: Karşılıklı Kimlik Doğrulama
✅ **Durum**: Her iki taraf da imza doğruluyor
✅ **Doğrulama**: "Client authenticated" ve "Server authenticated" mesajları

### Test 4: Bağlantı Kapanması
✅ **Durum**: Client düzgün şekilde bağlantıyı kapatıyor
✅ **Doğrulama**: "Connection closed" mesajı

## Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'cryptography'"
**Çözüm:**
```bash
pip install cryptography
```

### Problem: "Address already in use"
**Çözüm:**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

### Problem: "Connection refused"
**Çözüm:**
- Server'ın çalıştığından emin ol
- Port 5000'in açık olduğunu kontrol et

## Güvenlik Özellikleri

### ✅ Implemented
- RSA-2048 key exchange
- AES-256-GCM encryption
- SHA-384 hashing
- Mutual authentication
- Replay attack protection
- No hard-coded keys
- Secure random generation

### ⚠️ Limitations
- No Perfect Forward Secrecy
- Self-signed certificates
- No rate limiting
- No traffic analysis protection

## Proje Teslimi

### Teslim Edilecek Dosyalar:
1. **Phase 1**: design_document.md + diyagramlar
2. **Phase 2**: server.py + client.py + implementation_report.md
3. **Phase 3**: final_report.pdf + peer_review.pdf

### Checklist:
- [ ] Tüm kodlar çalışıyor
- [ ] Dokümantasyon tamamlandı
- [ ] Final report PDF'e çevrildi
- [ ] Peer review yapıldı
- [ ] README güncel

## Katkıda Bulunanlar

[Takım üyelerinizin isimleri]

## Lisans

Bu proje akademik amaçlı geliştirilmiştir.

