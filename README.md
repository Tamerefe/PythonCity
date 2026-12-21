![PythonCity — sinema, restoran, kütüphane, pastane, veteriner kliniği, okul, konsolosluk ve MyLifeSim robotunun yer aldığı şehir meydanı](docs/images/pythoncity.png)

<p align="center">
  <strong>PythonCity · Sahil Mahallesi</strong><br>
  Sekiz uygulamayı tek bir piksel haritada keşfet. Sinemaya uğra, bir kitabı ödünç al<br>
  ya da meydandaki robota tıklayıp MyLifeSim’de bir yıl ilerle.
</p>

<p align="center">
  <a href="https://github.com/Tamerefe/PythonCity/actions/workflows/tests.yml"><img alt="GitHub Actions testleri" src="https://github.com/Tamerefe/PythonCity/actions/workflows/tests.yml/badge.svg?branch=main"></a>
  <img alt="Python 3.12 ile test edildi" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&amp;logoColor=white">
  <a href="LICENSE.md"><img alt="MIT lisansı" src="https://img.shields.io/badge/Lisans-MIT-16836b"></a>
</p>

<p align="center">
  <a href="https://github.com/Tamerefe/PythonCity/releases/latest/download/PythonCity-Windows-x64.zip"><strong>Windows x64 için indir</strong></a> ·
  <a href="https://github.com/Tamerefe/PythonCity/releases">Sürümler</a> ·
  <a href="#uygulamalar">Uygulamalar</a> ·
  <a href="#kurulum">Kaynak koddan çalıştır</a> ·
  <a href="#testler">Testler</a>
</p>

## İlk tur

Windows’ta **PythonCity-Windows-x64.zip** dosyasının tamamını yazma iznin olan bir klasöre çıkar ve **PythonCity.cmd** dosyasına çift tıkla. Python ve gerekli paketler arşive dahildir. İlk açılışta şehir Türkçe başlar.

![PythonCity’nin PyQt5 ana menüsünde pastane seçiliyken sahil mahallesi](docs/images/city-menu.png)

Bir binanın üzerine geldiğinde alt çubukta o mekânın işlevini görürsün. İçeri girmek için tıkla. Açılan pencerede yanıtını alt satıra yazıp **Enter**’a bas. **Şehre dön** açık uygulamayı kapatır.

| Kontrol | İşlev |
| --- | --- |
| **1–8** | Numarasıyla bir mekân aç |
| **Tab** / **Shift+Tab** | Mekânlar arasında ileri veya geri gez |
| **Enter** | Seçtiğin mekâna gir |
| **Vapur** / **Ctrl+L** | Türkçe ve İngilizce arasında geçiş yap |
| **Esc** | Uygulamadan haritaya dön veya haritadayken çık |

Sağ alttaki turist vapurunun üzerinde hedef dil yazar. Vapur iskeleye yanaşınca yolcular iner, tabelalar ve açıklamalar değişir. Dil tercihin bilgisayarda saklanır ve sonraki açılışta da kullanılır.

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

**Okulda ilk deneme** için **6 → 2 → 8** yoluyla üçgen aracını aç. Kenarları sırasıyla `5`, `3` ve `4` gir. Araç, üçgenin dik açılı ve çeşitkenar olduğunu, çevresinin de 12 olduğunu gösterir.

<details>
<summary>Okuldaki sekiz matematik aracı</summary>

1. Romen rakamlarına dönüştürme
2. Sembolik türev
3. Fibonacci dizisi
4. Logaritmik integral
5. Hesap makinesi ve frekans sınıflandırma
6. En büyük ve en küçük sayı
7. Palindrom kontrolü
8. Üçgenin türü, açı kontrolü ve çevresi

</details>

Çevrimiçi film araması, haritalar, hava durumu, Google Trends ve posta kodu sorguları internet bağlantısı kullanır. Sağlayıcılardan gelen film adları ve ülke bilgileri özgün dillerinde görünebilir.

## Kurulum

Python 3.12 ve Git ile başlayabilirsin. Kütüphane için Python kurulumunda Tkinter da bulunmalı.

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

Klasik terminal menüsü için başlatma komutuna `--cli` ekle. Windows paketinde PowerShell üzerinden `.\PythonCity.cmd --cli` çalıştırabilirsin.

## Restoran

**2 · Restoran → 5 · Masa işlem geçmişini göster**

Bir masa seçerek her işlemin saatini, eklenen veya düşülen tutarı ve işlemden sonraki bakiyeyi görebilirsin. Aşağıdaki örnekte 7 numaralı masaya iki kalem ekleniyor. Hesaptan 50,00 düşüldüğünde 120,50 kalıyor.

![7 numaralı masanın işlem geçmişinde 125,50 ve 45,00 ekleme, 50,00 düşme ve 120,50 bakiye](docs/images/restaurant.png)

Aynı örneği denemek için boş bir masa seç. **2 · Add Account** ile önce `125.50`, ardından `45.00` ekle. **3 · Remove Account** ile `50.00` düş. **5** ile geçmişi açıp aynı masa numarasını gir.

Restoran ilk açılışta `record.txt` dosyasındaki bakiyeleri `Builds/Restaurant/restaurant.db` dosyasına aktarır. Bundan sonraki işlemleri bakiyeleriyle birlikte SQLite’a kaydeder.

## Kütüphane

**3 · Kütüphane → 8 · Ödünçteki kitapları göster**

Ödünçteki kitaplar en yakın teslim tarihinden başlayarak sıralanır. Her satırda kayıt numarası, kitap, yazar, okuyucu ve iki tarih bulunur.

![Ada’nın ödünç aldığı Dune ve Ece’nin ödünç aldığı 1984 için kayıt numaraları ve teslim tarihleri](docs/images/library.png)

**9 · Kitap iade et** seçeneğinde iade etmek istediğin kaydın numarasını gir. Örnekte `1` girersen *Dune* yeniden rafa eklenir. Aynı kitabın birden çok kopyası ödünçteyse her kopyayı kendi kayıt numarasıyla ayrı ayrı iade edebilirsin.

Kitaplar ve ödünç kayıtları `Builds/Library/Books/booklist.db` dosyasında saklanır. Yeni kitapların barkodları `Books/Barcode/by-book/` altında oluşturulur.

> Görsellerdeki terminal çıktıları örnek verilerle alınmış, okunabilirlik için renklendirilmiştir.

## Sürüm yükseltme

Windows paketini güncellerken uygulamayı kapat ve yeni sürümü ayrı bir klasöre çıkar. İlk açılıştan önce eski klasördeki `Builds/Library/Books/` dizinini ve varsa `Builds/Restaurant/restaurant.db` dosyasını yeni klasörde aynı konumlara kopyala. Yalnızca `record.txt` bulunan eski sürümlerde bu dosyayı taşı. Veteriner rehberinde yaptığın değişiklikler ve MyLifeSim karakteri oturum süresince tutulur.

## Testler

Proje dizininde Windows için aşağıdaki komutu çalıştır. macOS veya Linux’ta sanal ortam etkinken `python -m unittest discover -s tests -v` kullan.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

[GitHub Actions](.github/workflows/tests.yml) her pull request’te ve `main` dalına her gönderimde testleri Windows üzerinde Python 3.12 ile çalıştırır. [Şehir testi](tests/test_city.py) haritadaki hedefleri ve vapurla dil değişimini kontrol eder. [Regresyon testleri](tests/test_regressions.py) geçici kayıtlarla çalışır. [Zaman aşımı testleri](tests/test_service_retries.py) ağ isteklerini taklit ederek yeniden deneme davranışını doğrular.

## Lisans

[MIT](LICENSE.md) · B. Tamer Akipek
