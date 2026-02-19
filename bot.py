import requests
import random
import time

TOKEN = "8069789999:AAHJmyGmiixAho0TlUQFobXx9hITvwOfigw"
CHAT_ID = "@POLASITUSJOKOWINS55"

messages = [
    "🎯 JOKOWINS55 – POLA GACOR SUDAH TERBUKTI! 🎯

Main asal spin? Itu bukan gaya sultan ❌
Di sini kita main pakai POLA AUTO JP & MAXWIN 💥

✅ 10–20 spin pemanasan dulu
🔥 SCATTER mulai bermunculan
🚀 Naikkan bet – langsung pecah MAXWIN!

Rahasia yang lagi panas sekarang:
💫 Pola 30 spin manual ➜ 10 auto turbo
💫 Buy free spin di timing yang pas
💫 Ganti room saat pola mulai kering

Hasilnya?
💰 JP beruntun tanpa ampun
💰 Saldo naik berkali lipat
💰 WD tiap hari bukan mimpi lagi

⚡ Jam Gacor Paling Dicari:
🕐 Siang : SCATTER gampang turun
🌙 Malam : Momentum MAXWIN bertubi-tubi

🎁 BONUS MEMBER BARU LANGSUNG IKUT POLA!
Modal tipis bisa rasa sultan 😎

🔥 INGAT!
Yang pakai pola sudah panen duluan…
Yang masih ragu cuma jadi penonton.

👉 JOKOWINS55 – TEMPAT BELAJAR POLA SAMPAI JP BESAR!
🎰 Saatnya spin pakai strategi & bawa pulang MAXWIN!",
    "🚀 JOKOWINS55 – TEMPAT LAHIRNYA PARA SULTAN MAXWIN! 🚀

Udah saatnya berhenti jadi penonton dan mulai jadi pemenang!
Di sini tempatnya SCATTER turun tanpa permisi, JP pecah setiap hari, dan MAXWIN bukan sekadar mimpi 😎

🎰 Pola gacor gampang ditaklukkan
💥 SCATTER muncul berkali-kali
💰 JP BESAR nunggu buat dibawa pulang
⚡ WD super cepat, cuan langsung di tangan

Gak perlu modal besar buat ngerasain sensasi kemenangan bertubi-tubi…
Cukup sekali spin, alurnya kebuka, saldo langsung meroket! 🚀

🔥 Ribuan member sudah buktiin sendiri
🔥 Hari ini deposit – hari ini juga panen
🔥 Yang telat join cuma bisa lihat kemenangan orang lain

🎁 BONUS MEMBER BARU LANGSUNG GAS!
💎 Cashback melimpah
🎁 Free spin siap hajar MAXWIN
💸 Promo nonstop tiap hari

✨ Ini bukan sekadar tempat main…
Ini SARANG CUAN PARA PEMBURU JP & MAXWIN!

👉 JOKOWINS55 – SEKALI SPIN BISA UBAH SEMUANYA!
💥 Main sekarang sebelum momen gacor lewat begitu aja! 💥",
    "💥 JOKOWINS55 – SARANGNYA MAXWIN! 💥
🎰 SCATTER gampang pecah
💰 JP beruntun tiap hari
🚀 Sekali spin langsung banjir cuan

👉 MAIN SEKARANG & BURU MAXWIN!",
    
]

def send_message():
    text = random.choice(messages)

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text
    }

    requests.post(url, data=data)

while True:
    send_message()
    time.sleep(1800)  # 1800 detik = 30 menit
