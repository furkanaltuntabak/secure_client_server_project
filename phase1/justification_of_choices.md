# Justification of Choices: Why did you choose these specific algorithms and protocols?

## Soru:
**"Justify your choices based on security strength and performance trade-offs discussed in class"**

## Cevabımız:

### Güvenlik vs Performans Dengesi

Bu algoritmaları seçtik çünkü güvenlik ve performans arasında optimal denge sağlıyorlar.

## ⚖️ RSA-2048 Seçimimiz

### Diğer Seçenekler:
- **RSA-1024** → Daha hızlı ama güvensiz ❌
- **RSA-4096** → Çok güvenli ama çok yavaş ❌
- **RSA-2048** → Orta yol, ideal! ✅

### Neden RSA-2048:
```
✅ Güvenlik: 112-bit seviye (yeterli)
✅ Performans: Makul hız (~1-5ms)
✅ Uyumluluk: Her yerde desteklenir
✅ Kanıtlanmış: 40+ yıl test edilmiş
```

**Gerekçe:**
- **Güvenlik Açısından:** 112-bit güvenlik seviyesi günümüz standartları için yeterli
- **Performans Açısından:** Anahtar üretimi ~100-500ms, şifreleme/çözme ~1-5ms
- **Endüstri Standardı:** NIST, FIPS 140-2 ve diğer standartlarda onaylanmış
- **Yaygın Destek:** Tüm modern kriptografi kütüphanelerinde mevcut

## 🔒 AES-256-GCM Seçimimiz

### Diğer Seçenekler:
- **AES-128** → Daha hızlı ama daha az güvenli
- **AES-256-CBC** → Güvenli ama yavaş
- **AES-256-GCM** → Hem güvenli hem hızlı! ✅

### Neden AES-256-GCM:
```
✅ Güvenlik: 256-bit (çok yüksek)
✅ Performans: Donanım hızlandırması
✅ Özellik: Şifreleme + doğrulama birlikte
✅ Paralellik: Çoklu işlemci desteği
```

**Gerekçe:**
- **AEAD (Authenticated Encryption with Associated Data):** Tek işlemde hem gizlilik hem de doğruluk
- **Yüksek Güvenlik:** 256-bit anahtar uzunluğu ile kuantum sonrası güvenlik marjı
- **Performans:** Donanım hızlandırması (AES-NI) desteği ile ~100+ MB/s
- **Paralelleştirme:** GCM modu paralel işleme imkanı sağlar
- **Düşük Overhead:** Minimal şifreleme overhead'i

## 🔍 SHA-384 Seçimimiz

### Diğer Seçenekler:
- **SHA-256** → Daha hızlı ama daha az güvenli
- **SHA-512** → Daha güvenli ama daha yavaş
- **SHA-384** → Dengeli seçim! ✅

### Neden SHA-384:
```
✅ Güvenlik: 192-bit seviye
✅ Performans: Optimize edilmiş
✅ Uyumluluk: AES-256 ile eşleşir
✅ Direnç: Çarpışma saldırılarına karşı güçlü
```

**Gerekçe:**
- **Güvenlik Uyumu:** AES-256 ile eşleşen güvenlik seviyesi (192-bit)
- **Çarpışma Direnci:** 2^192 işlem gerektiren çarpışma saldırısı
- **Performans:** SHA-512'den türetilmiş, optimize edilmiş implementasyon
- **Standart Uyumluluk:** NIST FIPS 180-4 standardına uygun

## 🚫 Neden Diğer Algoritmaları Seçmedik

### Neden ECDSA Değil?
- RSA daha yaygın destek görür
- Implementasyon karmaşıklığı daha düşük
- Proje kapsamı için RSA yeterli güvenlik sağlar
- Akademik proje için uygun karmaşıklık seviyesi

### Neden ChaCha20-Poly1305 Değil?
- AES donanım desteği daha yaygın
- Endüstri standardı olarak AES daha kabul görmüş
- GCM modu paralel işleme avantajı sağlar
- Mevcut altyapı ile daha uyumlu

### Neden SHA-256 Değil?
- AES-256 ile güvenlik seviyesi uyumu için SHA-384 tercih edildi
- Daha yüksek güvenlik marjı sağlar
- Gelecekteki saldırılara karşı daha dayanıklı

## 📊 Performans vs Güvenlik Karşılaştırması

| Algoritma | Güvenlik Seviyesi | Performans | Endüstri Desteği | Seçim |
|-----------|------------------|------------|------------------|-------|
| RSA-1024  | Düşük (80-bit)   | Yüksek     | Azalıyor         | ❌    |
| RSA-2048  | Orta (112-bit)   | Orta       | Yüksek           | ✅    |
| RSA-4096  | Yüksek (128-bit) | Düşük      | Orta             | ❌    |
| AES-128   | Orta (128-bit)   | Yüksek     | Yüksek           | ❌    |
| AES-256   | Yüksek (256-bit) | Orta-Yüksek| Yüksek           | ✅    |

## 🎯 Sonuç

**Bu algoritmaları seçtik çünkü:**

1. **Güvenlik** açısından yeterince güçlü
2. **Performans** açısından makul hızlı  
3. **Endüstride** kabul görmüş standartlar
4. **Proje kapsamı** için ideal seviye
5. **Implementasyon** karmaşıklığı uygun
6. **Gelecek** tehditlere karşı makul direnç

**Çok güvenli ama çok yavaş seçenekler yerine, dengeli seçenekleri tercih ettik. Bu seçimler akademik proje kapsamında optimal güvenlik-performans dengesini sağlamaktadır.**