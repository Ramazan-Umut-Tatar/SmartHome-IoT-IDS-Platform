<<<<<<< HEAD
# Akıllı Ev (Smart Home) IoT Simülasyonu ve IDS Platformu

Bu proje, Batman Üniversitesi Yazılım Mühendisliği bölümü öğrencileri tarafından geliştirilen tamamen sanal tabanlı bir IoT siber güvenlik ve saldırı tespit (IDS) laboratuvarıdır.

## Ekip Üyeleri
- **Umut:** IDS Sorumlusu                     https://github.com/Umut-Eskin
- **Ramazan:** IoT Simülasyon Sorumlusu
- **Dilan:** Saldırı Senaryoları Sorumlusu    https://github.com/dilansrn
- **Ahmet:** Arayüz ve Dashboard Sorumlusu    https://github.com/AhmetEybek
- **Ceren:** Raporlama, Entegrasyon & Test Sorumlusu    https://github.com/Cerenglr

docker-compose up --build
=======
# SmartHome-IoT-IDS-Platform
MQTT protokolü kullanan sanal akıllı ev cihazlarının (termostat, akıllı kilit, aydınlatma) simüle edildiği, bu cihaza yapılan yetkisiz erişimlerin veya MITM (Ortadaki Adam) saldırılarının yapay zeka/imza tabanlı sistemlerle tespit edildiği bir siber güvenlik laboratuvarı.
>>>>>>> c4145e4405e84816fea92792dcdab554824bba6d
# SentinelHome-IDS

SentinelHome-IDS, akıllı ev IoT cihazları arasındaki MQTT ağ trafiğini gerçek zamanlı olarak simüle eden, kural tabanlı bir Saldırı Tespit Sistemi (IDS) motoru ile anomali ve saldırı girişimlerini izleyen ve web tabanlı bir kontrol paneli üzerinden raporlayan bir siber güvenlik projesidir. Batman Üniversitesi Bilgisayar Mühendisliği Bölümü Yazılım Mühendisliği dersi (Güz 2026) kapsamında geliştirilen proje, şifresiz veya kimlik doğrulaması zayıf IoT haberleşme ağlarındaki güvenlik açıklarını yerel bir ortamda güvenli biçimde modellemeyi ve tespit mekanizmalarını görselleştirmeyi amaçlar.

## Proje Hakkında

Akıllı ev sistemlerinde kullanılan sensörler ve aktüatörler, genellikle düşük kaynak tüketimi nedeniyle MQTT protokolü üzerinden haberleşir. MQTT varsayılan hâlinde şifresiz ve parolasız çalışabildiği için ağ dinleme (sniffing), veri manipülasyonu (spoofing), yetkisiz kilit açma, sireni susturma ve komut yağdırma (DoS) gibi saldırılara açık hâle gelir.

SentinelHome-IDS, gerçek donanım ve ücretli servis kullanmadan bu tehditleri yerel ortamda incelemek amacıyla kurulmuştur. Final sunum raporunda projenin kapsamı 14 sanal akıllı ev cihazı, 14 saldırı senaryosu ve 14 kurallı IDS motoru olarak tanımlanırken; incelenen depo ağacında 15 cihaz modülü ve 8 saldırı/dinleme betiği yer almaktadır. Sistem; IoT simülasyon katmanı, IDS analiz motoru, Docker tabanlı MQTT broker ve Flask/Socket.IO tabanlı izleme panelinden oluşur.

## Özellikler

- **Çoklu IoT Cihaz Simülasyonu:** Hava temizleyici, akıllı panjur, kapı/pencere kontak sensörü, enerji sayacı, fan, garaj kapısı, gaz kaçağı sensörü, sulama sistemi, akıllı lamba, akıllı kilit, hareket sensörü, robot süpürge, duman dedektörü, su kaçağı sensörü ve termostat simülasyonlarını çalıştırır (raporda 14 cihaz olarak özetlenmiştir; depo dizininde 15 betik doğrulanmıştır).
- **Kural Tabanlı Saldırı Tespit Motoru (IDS Engine):** `ids_engine/rules.json` dosyasındaki kelime ve eşik tabanlı kuralları kullanarak gelen MQTT paketlerini değerlendirir ve kural ihlali durumunda alarm üretir.
- **Saldırı Senaryosu ve Dinleme Betikleri:** Veri sahteciliği, duman ve gaz seviyesi manipülasyonu, hareket sensörü saldırısı, yetkisiz komut gönderimi ve pasif MQTT trafik dinleme (`mqtt_sniff.py`) betikleriyle tespit mekanizmalarını sınar.
- **Gerçek Zamanlı Web Kontrol Paneli:** Flask ve Socket.IO altyapısıyla çalışan tek sayfalık Türkçe panelde toplam paket sayısını, aktif cihaz sayısını, yakalanan IDS alarm sayısını ve sistemin güvenlik durumunu anlık günceller.
- **Canlı Sistem Logları ve Cihaz Kartları:** Her cihazın son JSON verisini ve çevrimiçi durumunu kartlarda gösterir; sağ panelde akan log akışı sunar.
- **Termostat Sıcaklık Analizi:** Termostattan gelen sıcaklık değerlerini zaman serisi grafiğinde görselleştirir.
- **Alarm Kaydı, Filtreleme ve Dışa Aktarma:** Tespit edilen alarmları zaman, kural ID, ciddiyet seviyesi, saldırı adı, hedef topic ve yakalanan paket bilgileriyle SQLite veritabanına (`alerts.db`) kaydeder; ciddiyete göre filtreleme ve CSV indirme imkânı sunar.
- **Sesli Alarm ve Durum Sıfırlama:** Arayüz üzerinden sesli alarm bildirimini açıp kapatma ve aktif alarm durumunu sıfırlama desteği sağlar.

## Kullanılan Teknolojiler

- Python — Cihaz simülasyonları, IDS motoru, saldırı betikleri ve web sunucusu geliştirme
- Eclipse Mosquitto (Docker) — MQTT broker ve mesaj yönlendirme altyapısı
- Docker & Docker Compose — Broker ve dashboard servislerinin konteynerize edilmesi
- `paho-mqtt` — Python istemcilerinin MQTT broker ile haberleşmesi
- Flask — Web arayüzü ve HTTP uç noktaları
- Flask-SocketIO — Sunucu ile tarayıcı arasında gerçek zamanlı WebSocket iletişimi
- SQLite — Tespit edilen IDS alarmlarının kalıcı kaydı (`dashboard/alerts.db`)
- HTML / CSS / JavaScript (Chart.js) — Karanlık temalı arayüz, canlı log terminali ve grafikler
- Git / GitHub — Sürüm kontrolü ve dal tabanlı ekip çalışması



<p align="center">
  <img src="https://github.com/user-attachments/assets/2af0fabe-50c3-4c4a-969a-88266364c46b" alt="Ekran görüntüsü 2026-12-21 013711" width="850" />
</p>
<br />
<p align="center">
  <img src="https://github.com/user-attachments/assets/c0bb41c4-aed9-4698-8a77-2594039d7816" alt="Ekran görüntüsü 2026-12-21 001554" width="850" />
</p>
<br />
<p align="center">
  <img src="https://github.com/user-attachments/assets/4f0a26ba-f06e-421f-ab27-e53833e83d2b" alt="Ekran görüntüsü 2026-12-21 230206" width="850" />
</p>


## Proje Yapısı

```text
Sentinel_Home - IDS/
├── attack_scripts/              # Saldırı senaryoları ve pasif MQTT sniffer betikleri
│   ├── data_spoofing_attack.py  # Veri sahteciliği saldırı simülasyonu
│   ├── gas_attack.py            # Gaz seviyesi manipülasyon betiği
│   ├── motion_attack.py         # Hareket sensörü saldırı betiği
│   ├── mqtt_sniff.py            # smart_home/# trafiğini dinleyen sniffer betiği
│   ├── run_attack.py            # Saldırı çalıştırma aracı
│   ├── smoke_attack.py          # Duman seviyesi manipülasyon betiği
│   ├── test_trigger.py          # Kural tetikleme doğrulama betiği
│   └── unauthorized_command.py  # Yetkisiz komut enjeksiyon betiği
├── broker/
│   └── mosquitto.conf           # Mosquitto MQTT broker yapılandırması
├── dashboard/                   # Flask/SocketIO izleme paneli ve veritabanı
│   ├── alerts.db                # SQLite alarm veritabanı
│   ├── app.py                   # Sunucu ve MQTT dinleyici backend
│   ├── Dockerfile               # Dashboard servisi Docker tanımı
│   ├── requirements.txt         # Dashboard Python bağımlılıkları
│   └── templates/
│       └── index.html           # Web arayüzü şablonu
├── docs/
│   └── proje_yonetim_plani.md   # Proje yönetim planı dosyası (mevcut depoda boş)
├── ids_engine/                  # Kural tabanlı IDS çekirdeği
│   ├── ids_core.py              # Kural yükleme ve paket analiz modülü
│   └── rules.json               # Eşik ve kelime tabanlı tespit kuralları
├── iot_devices/                 # Sanal akıllı ev cihaz simülatörleri
│   ├── config.py                # Merkezi broker host (127.0.0.1), port (1883) ve keepalive
│   ├── run_all_devices.py       # Cihaz simülasyonlarını toplu başlatan betik
│   └── smart_*.py / thermostat.py # Bireysel cihaz modülleri
├── docker-compose.yml           # Konteyner servis tanımları
├── requirements.txt             # Kök dizin Python bağımlılıkları
└── start_system.sh              # Sistem başlatma betiği
