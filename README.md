# Collatz Sanısı Tabanlı Rastgele Sayı Üreteci (CollatzRNG)

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Collatz Sanısı'nın matematiksel adımlarını kullanarak rastgele sayılar üreten yenilikçi bir Python kütüphanesi.

## 📖 Hakkında

Bu proje, matematiksel olarak kanıtlanmamış ancak geniş çapta test edilmiş olan **Collatz Sanısı**'nın (3n+1 problemi) adımlarını kullanarak kriptografik olmayan rastgele sayılar üretir. Collatz algoritmasının kaotik ve öngörülemez doğası, rastgele sayı üretimi için ilginç bir temel oluşturur.

### 🧮 Collatz Sanısı Nedir?

Collatz Sanısı, pozitif tam sayılar üzerinde çalışan basit bir algoritmadır:

1. **Eğer sayı çiftse**: Sayıyı 2'ye böl
2. **Eğer sayı tekse**: Sayıyı 3 ile çarpıp 1 ekle
3. **Sonuç 1 olana kadar** bu adımları tekrarla

Örnek: `7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1`

## ✨ Özellikler

- 🔐 **Deterministik**: Aynı seed ile aynı sayı dizisi üretilir
- ⚡ **Hızlı**: Basit matematiksel işlemler kullanır
- 🎯 **Esnek**: 1-64 bit aralığında tam sayılar üretebilir
- 🌱 **Seed Desteği**: Manuel veya otomatik seed ile başlatma
- 📊 **Test Edilmiş**: Kapsamlı test senaryoları içerir

## 🚀 Kurulum

Bu proje harici bağımlılıklar gerektirmez. Sadece Python 3.6+ sürümü yeterlidir.

```bash
# Projeyi klonlayın
git clone https://github.com/kullanici/collatz-rng.git
cd collatz-rng

# Python dosyasını doğrudan çalıştırın
python collatz_rng.py
```

## 📖 Kullanım

### Temel Kullanım

```python
from collatz_rng import CollatzRNG

# Otomatik seed ile üreteç oluştur
rng = CollatzRNG()

# 32-bit rastgele sayı üret
random_number = rng.generate_random_int(32)
print(f"Rastgele sayı: {random_number}")

# 10 tane 16-bit rastgele sayı
for i in range(10):
    num = rng.generate_random_int(16)
    print(f"Sayı {i+1}: {num}")
```

### Manuel Seed ile Kullanım

```python
from collatz_rng import CollatzRNG

# Belirli bir seed ile üreteç oluştur
rng = CollatzRNG(seed=42)

# Aynı seed ile aynı sayıları üretir
print(rng.generate_random_int(32))  # Her zaman aynı değer
```

### Bit Üretimi

```python
from collatz_rng import CollatzRNG

rng = CollatzRNG()

# 20 bit rastgele bit dizisi
bits = rng.generate_random_bits(20)
print(f"Bit dizisi: {bits}")  # Örn: "10110101100101011011"

# Bit dizisini tam sayıya çevir
number = int(bits, 2)
print(f"Tam sayı: {number}")
```

### Üreteci Sıfırlama

```python
from collatz_rng import CollatzRNG

rng = CollatzRNG(seed=123)

# Yeni seed ile sıfırla
rng.reset(seed=456)

# Otomatik seed ile sıfırla
rng.reset()
```

## 🏗️ Sınıf Yapısı

### `CollatzRNG`

#### Metotlar

- `__init__(seed=None)`: Üreteci başlatır
- `generate_random_int(bit_length=32)`: Belirtilen bit uzunluğunda tam sayı üretir
- `generate_random_bits(bit_count)`: Belirtilen sayıda bit üretir
- `reset(new_seed=None)`: Üreteci sıfırlar

#### Parametreler

- `seed` (int, optional): Başlangıç değeri. Belirtilmezse zaman damgası kullanılır
- `bit_length` (int): Üretilecek tam sayının bit uzunluğu (1-64)
- `bit_count` (int): Üretilecek bit sayısı

## 🧪 Testler

Projeyi çalıştırdığınızda otomatik olarak test senaryoları çalışır:

```bash
python collatz_rng.py
```

Test senaryoları şunları içerir:
- Farklı seed değerleri ile sayı üretimi
- Farklı bit uzunlukları (8, 16, 32, 64 bit)
- Bit dizisi üretimi
- Deterministik davranış doğrulaması

## ⚠️ Önemli Notlar

### Güvenlik Uyarısı

Bu rastgele sayı üreteci **kriptografik olarak güvenli değildir** ve şu amaçlar için **kullanılmamalıdır**:

- Şifreleme anahtarı üretimi
- Güvenlik token'ları
- Parola oluşturma
- Kriptografik protokoller

### Uygun Kullanım Alanları

- Simülasyonlar
- Oyun geliştirme
- Test verisi üretimi
- Matematiksel deneyler
- Eğitimsel amaçlar

## 🔬 Algoritmanın Çalışma Prensibi

1. **Seed Değeri**: Başlangıç sayısı olarak kullanılır
2. **Collatz Adımları**: Sayı sürekli olarak Collatz kurallarına göre işlenir
3. **Bit Çıkarma**: Her adımda sayının son biti (çift/tek durumu) rastgele bit olarak kullanılır
4. **Birleştirme**: Üretilen bitler birleştirilerek tam sayılar oluşturulur

## 📊 Performans

- **Hız**: Milyonlarca sayı saniyede üretilebilir
- **Bellek**: Minimum bellek kullanımı
- **Determinizm**: Aynı seed ile tekrarlanabilir sonuçlar

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Lütfen şu adımları izleyin:

1. Projeyi fork'layın
2. Özellik dalı oluşturun (`git checkout -feature/yeni-ozellik`)
3. Değişikliklerinizi commit'leyin (`git commit -am 'Yeni özellik eklendi'`)
4. Dalınıza push'layın (`git push origin feature/yeni-ozellik`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje MIT Lisansı altında dağıtılmaktadır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## 🙏 Teşekkürler

- Lothar Collatz - Matematiksel hipotezin orijinal yazarı
- Python topluluğu - Harika dil ve ekosistem için

## 📞 İletişim

- **Proje Sahibi**: [Adınız Soyadınız]
- **E-posta**: email@example.com
- **GitHub**: [@kullaniciadi](https://github.com/kullaniciadi)

---

**Matematiksel Keşiflerden Pratik Uygulamalara** 🚀
