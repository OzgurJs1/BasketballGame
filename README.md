### 🏀 Physics Basketball 2026

Bu proje, **Python** ve **Pygame** kullanılarak geliştirilmiş, tamamen fizik tabanlı bir basketbol oyunudur. Projenin odak noktası; gerçekçi fizik hesaplamaları, dinamik nesne yönetimi ve **State Machine** mimarisiyle kurgulanmış hile korumalı skor mantığıdır.

## Özellikler
* **Gelişmiş Fizik Motoru:** Euler entegrasyonu kullanan özel bir vektör ve fizik motoru (ivme, hız, sürtünme ve esneklik hesaplamaları).
* **Dinamik Pota Sistemi:** Her basketten sonra pota ve panya rastgele bir konuma ışınlanır, tüm fiziksel kontroller (checkpoint ve invalidation) otomatik güncellenir.
* **Hile Koruması (State Machine):** Topun sadece yukarıdan kavisle girmesi durumunda puan sayılır. Potanın altından yukarı doğru geçen toplar "geçersiz" (invalid) olarak işaretlenir.
* **Bellek Yönetimi (Garbage Collection):** Ekran dışına çıkan veya basket sonrası atıl kalan tüm nesneler bellekten otomatik temizlenir.
* **Sapan Mekaniği:** Sağ tık ile topu tutup gererek (spring constraint) yüksek şiddetli atışlar yapabilme özelliği.



### Teknik Detaylar
* **Dil:** Python
* **Kütüphane:** Pygame
* **Mimari:** Modüler Yapı (Core, ui, main)
* **Fizik Parametreleri:**
    * **Yerçekimi İvmesi:** 0.5 
    * **Sürtünme Katsayısı:** 0.99
    * **Fırlatma Gücü Çarpanı:** 0.5
    * **Hız Limiti (Velocity Clamp):** 60

### 🎮 Kurulum ve Çalıştırma

Sanal ortam oluşturun

```bash
python -m venv venv

```

Sanal ortamı çalıştırın

```bash
# Windows için: venv\Scripts\activate (eğer cmd veya powershell'den çalıştıramaz iseniz şu komudu yazın) ->  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Linux/macOS için: source venv/bin/activate (eğer burada da çalışmaz ise şunu yazmanız yeterli olur.) -> chmod +x venv/bin/activate
```

Gerekli kütüphaneyi yükleyin

```bash
pip install pygame
```


Projeyi Başlatın

```bash
python main.py
```