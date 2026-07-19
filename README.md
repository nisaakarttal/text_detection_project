# Text Detection Project

## Proje Hakkında

Bu proje, Python kullanılarak geliştirilmiş bir Optik Karakter Tanıma (OCR) uygulamasıdır. OpenCV ve EasyOCR kütüphaneleri kullanılarak görüntüler içerisindeki metinler tespit edilir. Algılanan metinler görüntü üzerinde işaretlenir ve işlenmiş görseller belirtilen klasöre kaydedilir.

## Özellikler

* Görsellerden metin tespiti
* JPG, JPEG ve PNG formatlarını destekleme
* Algılanan metinlerin etrafına dikdörtgen çizme
* Tespit edilen metni görsel üzerine yazdırma
* Güven skoru düşük olan sonuçları filtreleme
* İşlenmiş görselleri otomatik olarak kaydetme
* Sonuçları Matplotlib ile görüntüleme

## Kullanılan Teknolojiler

* Python
* OpenCV
* EasyOCR
* Matplotlib

## Proje Yapısı

```text
text_detection_project/
│
├── images/                     # Giriş görselleri
├── outputs/                    # İşlenmiş görseller
├── text_detection.py           # Ana uygulama
├── frozen_east_text_detection.pb
├── LICENSE
└── README.md
```

## Kurulum

Depoyu bilgisayarınıza klonlayın:

```bash
git clone https://github.com/nisaakarttal/text_detection_project.git
cd text_detection_project
```

Gerekli kütüphaneleri yükleyin:

```bash
pip install opencv-python easyocr matplotlib
```

## Kullanım

1. Metin içeren görselleri `images` klasörüne ekleyin.
2. Aşağıdaki komutu çalıştırın:

```bash
python text_detection.py
```

Program çalıştırıldığında:

* `images` klasöründeki tüm görseller okunur.
* EasyOCR ile metinler tespit edilir.
* Güven skoru 0.30'un altında olan sonuçlar dikkate alınmaz.
* Algılanan metinlerin etrafına dikdörtgen çizilir.
* Metinler görsel üzerine yazdırılır.
* İşlenmiş görseller `outputs` klasörüne kaydedilir.
* Sonuçlar ekranda görüntülenir.

## Çalışma Akışı

```text
images/
   │
   ▼
Görsellerin Okunması
   │
   ▼
EasyOCR ile Metin Tespiti
   │
   ▼
Güven Skoru Kontrolü
   │
   ▼
Metin ve Çerçeve Çizimi
   │
   ▼
Sonucun outputs/ Klasörüne Kaydedilmesi
   │
   ▼
Sonucun Görüntülenmesi
```

## Gereksinimler

* Python 3.9 veya üzeri
* OpenCV
* EasyOCR
* Matplotlib

Gerekli paketleri yüklemek için:

```bash
pip install opencv-python easyocr matplotlib
```

## Gelecekte Yapılabilecek Geliştirmeler

* Türkçe OCR desteğinin eklenmesi
* PDF dosyalarından metin okuma
* Gerçek zamanlı kamera görüntüsünden metin tespiti
* Sonuçların CSV veya Excel formatında dışa aktarılması
* Web tabanlı kullanıcı arayüzü geliştirilmesi

## Lisans

Bu proje MIT Lisansı kapsamında sunulmaktadır.

## Geliştirici

Hayrunnisa (Nisa) Kartal

GitHub: https://github.com/nisaakarttal
