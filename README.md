# ServerPulse V2.0

Ismatullayev Kamronbek uchun sun’iy intellekt yordamida tayyorlangan o‘quv loyihasi.

## Loyiha haqida

Disk hajmi va TCP port ulanishini tekshirish, natijalarni tarixda saqlash.

## Ishga tushirish

Python 3.10+.

```bash
python monitor_v2.py
python monitor_v2.py --report
```

## Foydalanish
pulse.example.json faylida disk va portni sozlang. Faqat ruxsat etilgan tizimlarni tekshiring.

## Fayllar tuzilishi
pulse_checks.py — tekshiruv; pulse_config.py — sozlamalar; pulse_history.py — tarix; pulse_service.py — boshqaruv; monitor_v2.py — terminal dasturi.

## Sinov
```bash
python -m unittest discover -v
```

Avvalgi versiya fayllari saqlangan.
