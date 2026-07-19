import cv2 #bilgisayara görsel işleme yapma yeteneği kazandırır
import easyocr # metin okuma işlemleri
import os # Dosya ve klasör işlemleri için os modülünü içe aktarır
import matplotlib.pyplot as plt # Görselleri ekranda gösterme

input_folder = "images" # Girdi görsellerinin bulunduğu klasör adı
output_folder = "outputs" # Çıktı görsellerinin kaydedileceği klasör adı

os.makedirs(output_folder, exist_ok=True) # Eğer output klasörü yoksa oluşturur

reader = easyocr.Reader(['en']) # İngilizce dil desteği ile OCR okuyucusunu başlatır

# images klasöründeki tüm jpg, png ve jpeg uzantılı dosyaları listeye ekler
image_paths = [
    os.path.join(input_folder, f)  # Dosyanın tam yolunu oluşturur
    for f in os.listdir(input_folder)  # Klasördeki tüm dosyaları dolaşır
    if f.lower().endswith((".jpg", ".png", ".jpeg"))  # Sadece görsel dosyalarını filtreler
]

print(f"{len(image_paths)} resim bulundu")

for path in image_paths:

    image = cv2.imread(path)

    if image is None:
        print("okunamadı:", path)
        continue

    results = reader.readtext(image)

    # OCR sonuçlarını tek tek dolaşır
    for (bbox, text, conf) in results:

        # Güven skoru 0.3'ten küçükse o sonucu atlar
        if conf < 0.3:
            continue

        (tl, tr, br, bl) = bbox   # Bounding box koordinelerini alır

        tl = tuple(map(int, tl))   # Sol üst koordinatını integer tipe dönüştürür
        br = tuple(map(int, br))   # Sağ alt koordinatını integer tipe dönüştürür

        cv2.rectangle(image, tl, br, (0, 255, 0), 2)  # Metin alanının etrafına yeşil dikdörtgen çizer

        # Tespit edilen metni görsel üzerine yazar
        cv2.putText(
            image, 
            text, 
            tl,  
            cv2.FONT_HERSHEY_SIMPLEX, 
            0.6,  
            (0, 0, 255),  
            2 
        )

    filename = os.path.basename(path)  
    save_path = os.path.join(output_folder, f"result_{filename}") # Kaydedilecek dosyanın tam yolunu oluşturur
    cv2.imwrite(save_path, image)     # İşlenmiş görseli çıktı klasörüne kaydeder

    print(f"✔ Kaydedildi: {save_path}")
    
    img_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB) # OpenCV BGR formatını matplotlib için RGB formatına çevirir

    plt.figure(figsize=(10, 8)) # Yeni bir figür oluşturur
    plt.imshow(img_rgb)  
    plt.axis("off")     # Eksenleri gizler
    plt.title(f"OCR Result: {filename}")

    plt.show()

print("Bitti")