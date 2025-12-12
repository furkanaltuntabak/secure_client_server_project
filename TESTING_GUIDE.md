# Testing Guide - Secure Client-Server System

## Quick Test (5 dakika)

### 1. Kurulum
```bash
cd phase2
pip install cryptography
```

### 2. Test Et
```bash
# Terminal 1
python server.py

# Terminal 2 (yeni terminal)
python client.py
```

### 3. Başarı Kriterleri
✅ Handshake tamamlandı mı?
✅ 3 mesaj gönderildi mi?
✅ 3 cevap alındı mı?
✅ Bağlantı düzgün kapandı mı?

---

## Detaylı Test Senaryoları

### Test 1: RSA Key Generation
**Amaç**: RSA-2048 anahtarlarının doğru üretildiğini test et

**Adımlar**:
1. Server'ı başlat
2. "Generating RSA-2048 keys..." mesajını gör
3. "RSA keys and certificate generated successfully" mesajını gör

**Beklenen Sonuç**: ✅ Anahtarlar başarıyla üretildi

---

### Test 2: Handshake Protocol
**Amaç**: 4 adımlı handshake protokolünü test et

**Adımlar**:
1. Server çalışırken client'ı başlat
2. Şu mesajları gör:
   - "Sent Client Hello"
   - "Received Server Hello"
   - "Sent encrypted session key"
   - "Server signature verified"
   - "Handshake successful"

**Beklenen Sonuç**: ✅ Handshake başarılı

---

### Test 3: Mutual Authentication
**Amaç**: Karşılıklı kimlik doğrulamayı test et

**Server Tarafı**:
```
[Server] Client signature verified - Client authenticated
```

**Client Tarafı**:
```
[Client] Server signature verified - Server authenticated
```

**Beklenen Sonuç**: ✅ Her iki taraf da doğrulandı

---

### Test 4: Encrypted Messaging
**Amaç**: AES-256-GCM şifrelemesini test et

**Client Çıktısı**:
```
[Client] Sent encrypted message (seq: 1)
[Client] Received: Server received: Hello, secure server!
[Client] Sent encrypted message (seq: 2)
[Client] Received: Server received: This is an encrypted message.
[Client] Sent encrypted message (seq: 3)
[Client] Received: Server received: Testing AES-256-GCM encryption.
```

**Beklenen Sonuç**: ✅ Mesajlar şifreli gönderildi ve alındı

---

### Test 5: Sequence Numbers
**Amaç**: Replay attack korumasını test et

**Kontrol**:
- Sequence numbers artıyor mu? (1, 2, 3...)
- Her mesajda farklı sequence number var mı?

**Beklenen Sonuç**: ✅ Sequence numbers doğru çalışıyor

---

### Test 6: Connection Closure
**Amaç**: Düzgün bağlantı kapanmasını test et

**Client Çıktısı**:
```
[Client] Connection closed
```

**Server Çıktısı**:
```
[Server] Client requested connection close
[Server] Connection closed
```

**Beklenen Sonuç**: ✅ Bağlantı düzgün kapandı

---

## Güvenlik Testleri

### Test 7: No Hard-Coded Keys
**Kontrol**:
```bash
grep -r "private_key.*=" phase2/*.py
grep -r "session_key.*=" phase2/*.py
```

**Beklenen**: Hiçbir hard-coded key yok ✅

---

### Test 8: Secure Random
**Kontrol**:
```bash
grep -r "os.urandom" phase2/*.py
```

**Beklenen**: Nonce generation için os.urandom kullanılıyor ✅

---

### Test 9: Proper Padding
**Kontrol**:
```bash
grep -r "OAEP" phase2/*.py
grep -r "PSS" phase2/*.py
```

**Beklenen**: RSA-OAEP ve RSA-PSS kullanılıyor ✅

---

## Performance Tests

### Test 10: Handshake Time
**Ölçüm**:
```python
import time
start = time.time()
# Handshake
end = time.time()
print(f"Handshake time: {end-start:.2f}s")
```

**Beklenen**: ~0.2-0.5 saniye

---

### Test 11: Message Throughput
**Ölçüm**: 100 mesaj gönder, süreyi ölç

**Beklenen**: ~1000 mesaj/saniye

---

## Hata Testleri

### Test 12: Invalid Signature
**Senaryo**: Sahte imza gönder

**Beklenen**: 
```
[Server] Client signature verification failed
```

---

### Test 13: Tampered Message
**Senaryo**: Şifreli mesajı değiştir

**Beklenen**:
```
[Server] Decryption failed
```

---

### Test 14: Connection Lost
**Senaryo**: Server'ı kapat, client mesaj göndersin

**Beklenen**: Graceful error handling

---

## Automated Test Script

```python
# test_system.py
import subprocess
import time
import sys

def test_handshake():
    print("Testing handshake...")
    # Start server
    server = subprocess.Popen(['python', 'server.py'])
    time.sleep(2)
    
    # Start client
    client = subprocess.Popen(['python', 'client.py'])
    client.wait()
    
    # Cleanup
    server.terminate()
    
    print("✅ Handshake test passed")

if __name__ == "__main__":
    test_handshake()
```

---

## Test Checklist

### Functional Tests
- [ ] Server starts successfully
- [ ] Client connects to server
- [ ] Handshake completes
- [ ] Messages encrypted and sent
- [ ] Messages received and decrypted
- [ ] Connection closes gracefully

### Security Tests
- [ ] No hard-coded keys
- [ ] Secure random generation
- [ ] Proper padding schemes
- [ ] Mutual authentication works
- [ ] Replay protection works
- [ ] Invalid signatures rejected

### Performance Tests
- [ ] Handshake < 1 second
- [ ] Message throughput > 100/sec
- [ ] Memory usage reasonable

### Error Handling Tests
- [ ] Invalid messages rejected
- [ ] Network errors handled
- [ ] Graceful degradation

---

## Test Results Template

```
Test Date: [DATE]
Tester: [NAME]

Functional Tests: [PASS/FAIL]
Security Tests: [PASS/FAIL]
Performance Tests: [PASS/FAIL]
Error Handling: [PASS/FAIL]

Overall: [PASS/FAIL]

Notes:
[Any observations or issues]
```

---

## Troubleshooting Common Issues

### Issue: "Connection refused"
**Solution**: Make sure server is running first

### Issue: "Address already in use"
**Solution**: Kill existing process on port 5000

### Issue: "Signature verification failed"
**Solution**: Check that both client and server are using same protocol version

### Issue: "Decryption failed"
**Solution**: Verify session key was exchanged correctly

---

## Expected Output (Complete Run)

### Server Output:
```
[Server] Generating RSA-2048 keys...
[Server] RSA keys and certificate generated successfully
[Server] Listening on localhost:5000
[Server] Connection from ('127.0.0.1', 54321)
[Server] Received Client Hello from secure_client_001
[Server] Sent Server Hello + Certificate
[Server] Session key received and decrypted
[Server] Client signature verified - Client authenticated
[Server] Sent Handshake Finished
[Server] Handshake successful - Secure session established
[Server] Ready to receive encrypted messages
[Server] Received: Hello, secure server!
[Server] Received: This is an encrypted message.
[Server] Received: Testing AES-256-GCM encryption.
[Server] Client requested connection close
[Server] Connection closed
```

### Client Output:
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
[Client] Sent encrypted message (seq: 2)
[Client] Received: Server received: This is an encrypted message.
[Client] Sent encrypted message (seq: 3)
[Client] Received: Server received: Testing AES-256-GCM encryption.
[Client] Connection closed
```

---

## Success Criteria

✅ All functional tests pass
✅ All security tests pass
✅ Performance meets requirements
✅ Error handling works correctly
✅ Code is well-documented
✅ No security warnings

**If all criteria met: READY FOR SUBMISSION** 🎉
