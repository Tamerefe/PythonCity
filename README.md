![PythonCity — sinema, restoran, kütüphane, pastane, veteriner kliniği, okul, konsolosluk ve MyLifeSim robotunun yer aldığı şehir meydanı](docs/images/pythoncity.png)

<p align="center">
  PythonCity, sekiz Python uygulamasını tek bir terminal menüsünde bir araya getirir.<br>
  Film tahmin et, bir pastane işlet, hava durumuna bak veya MyLifeSim’de bir yıl ilerle.
</p>

<p align="center">
  <a href="https://github.com/Tamerefe/PythonCity/actions/workflows/tests.yml"><img alt="GitHub Actions testleri" src="https://github.com/Tamerefe/PythonCity/actions/workflows/tests.yml/badge.svg?branch=main"></a>
  <img alt="Python 3.12 ile test edildi" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&amp;logoColor=white">
  <a href="LICENSE.md"><img alt="MIT lisansı" src="https://img.shields.io/badge/Lisans-MIT-16836b"></a>
</p>

<p align="center">
  <a href="#uygulamalar">Uygulamalar</a> ·
  <a href="#kurulum">Kurulum</a> ·
  <a href="#restoran">Restoran</a> ·
  <a href="#kütüphane">Kütüphane</a> ·
  <a href="#testler">Testler</a>
</p>

## Uygulamalar

| Menü | Neler yapabilirsin? |
| --- | --- |
| [1 · Cinema](Builds/Cinema/cinema.py) | Emojilerden film tahmin et, IMDb’de film ara veya örnek bilet listesini gör. |
| [2 · Restaurant](Builds/Restaurant/payment.py) | 0–19 arasındaki 20 masanın bakiyelerini ve işlem geçmişini takip et. |
| [3 · Library](Builds/Library/lib.py) | Kitap bağışla, ödünç ver, iade al veya çalışma kronometresini aç. |
| [4 · Pastry](Builds/Pastry/store.py) | Günlük müşteri sayısını gir. Simülasyonun seçtiği müşteriyi ve gün sonu kazancını gör. |
| [5 · Veterinary](Builds/Veterinary/animal.py) | Hayvan kayıtlarını düzenle ve altı hayvan türü için insan yaşına göre yaklaşık yaş hesapla. |
| [6 · School](Builds/School) | Harf notu hesapla, periyodik tabloda element ara veya sekiz matematik aracından birini seç. |
| [7 · Consulate](Builds/Consulate/maps.py) | Ülke ve para birimi bilgilerine bak, harita aç, hava durumunu, arama trendlerini ve posta kodlarını sorgula. |
| [8 · Bot](Bot/sim.py) | MyLifeSim’de Enter ile bir yıl ilerle. Rastgele olayların sağlık, para ve mutluluk üzerindeki etkisini izle. |

Çevrimiçi film araması, hava durumu, Google Trends ve posta kodu sorguları internet bağlantısı kullanır. Ana menüden çıkmak için `0` gir.

## Kurulum

Python 3.12 ve Git ile başlayabilirsin. Menülerin dili İngilizce. Kütüphane için Python kurulumunda Tkinter da bulunmalı.

```bash
git clone https://github.com/Tamerefe/PythonCity.git
cd PythonCity
```

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe Main/main.py
```

<details>
<summary><strong>macOS ve Linux</strong></summary>

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python Main/main.py
```

</details>

Ana menüde uygulamanın numarasını yazıp Enter’a bas. İlk deneme için **6 → 2 → 8** yoluyla üçgen aracını aç. Kenarları sırasıyla `5`, `3` ve `4` girdiğinde araç üçgenin dik açılı ve çeşitkenar olduğunu, çevresinin de 12 olduğunu gösterir.

## Restoran

**2 · Restaurant → 5 · View Table Transaction History**

Bir masa seçerek her işlemin saatini, eklenen veya düşülen tutarı ve işlemden sonraki bakiyeyi görebilirsin. Aşağıdaki örnekte 7 numaralı masaya iki kalem ekleniyor. Hesaptan 50,00 düşüldüğünde 120,50 kalıyor.

![7 numaralı masanın işlem geçmişinde 125,50 ve 45,00 ekleme, 50,00 düşme ve 120,50 bakiye](docs/images/restaurant.png)

Aynı örneği denemek için boş bir masa seç. **2 · Add Account** ile önce `125.50`, ardından `45.00` ekle. **3 · Remove Account** ile `50.00` düş. **5** ile geçmişi açıp aynı masa numarasını gir.

Restoran ilk açılışta `record.txt` dosyasındaki bakiyeleri `Builds/Restaurant/restaurant.db` dosyasına aktarır. Bundan sonraki işlemleri bakiyeleriyle birlikte SQLite’a kaydeder.

## Kütüphane

**3 · Library → 8 · List Borrowed Books**

Ödünçteki kitaplar en yakın teslim tarihinden başlayarak sıralanır. Her satırda kayıt numarası, kitap, yazar, okuyucu ve iki tarih bulunur.

![Ada’nın ödünç aldığı Dune ve Ece’nin ödünç aldığı 1984 için kayıt numaraları ve teslim tarihleri](docs/images/library.png)

**9 · Return a Book** seçeneğinde iade etmek istediğin kaydın numarasını gir. Örnekte `1` girersen *Dune* yeniden rafa eklenir. Aynı kitabın birden çok kopyası ödünçteyse her kopyayı kendi kayıt numarasıyla ayrı ayrı iade edebilirsin.

Kitaplar ve ödünç kayıtları `Builds/Library/Books/booklist.db` dosyasında saklanır. Yeni kitapların barkodları `Books/Barcode/by-book/` altında oluşturulur.

> Görsellerdeki terminal çıktıları örnek verilerle alınmış, okunabilirlik için renklendirilmiştir.

## Testler

Proje dizininde Windows için aşağıdaki komutu çalıştır. macOS veya Linux’ta sanal ortam etkinken `python -m unittest discover -s tests -v` kullan.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

[GitHub Actions](.github/workflows/tests.yml) her pull request’te ve `main` dalına her gönderimde testleri Windows üzerinde Python 3.12 ile çalıştırır. [Regresyon testleri](tests/test_regressions.py) geçici kayıtlarla çalışır. [Zaman aşımı testleri](tests/test_service_retries.py) ağ isteklerini taklit ederek yeniden deneme davranışını doğrular.

## Lisans

[MIT](LICENSE.md) · B. Tamer Akipek
