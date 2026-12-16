# LogiCode

Algoritmik masalalar va dasturlash tillarini o'rganish uchun ilova (Android, Web, Linux).
An app for practising algorithms and learning programming languages (Android, Web, Linux).

- **Masalalar** — 208 ta masala, oson darajadan qiyingacha. Har biriga 5 tilda (Python, Java, C++, Kotlin, JavaScript) namunaviy yechim va bosqichma-bosqich tushuntirish yozilgan.
- **O'rganish** — dasturlash tillarini noldan o'rgatadigan kurslar. Hozircha Kotlin'ning 1–3-bo'limlari tayyor: 16 dars, 3 imtihon va 118 amaliy topshiriq. Darslarda kodni qadamma-qadam bajaradigan animatsiyalar, testlar va amaliy topshiriqlar bor.
- Kod LogiCode'ning o'z serverida (judge) tekshiriladi. Server Dart'da yozilgan va kodni bubblewrap sandbox ichida ishga tushiradi.

## Tuzilishi

| Papka | Ichida nima bor |
|---|---|
| `app/` | Flutter ilova |
| `judge/` | Tekshiruvchi server va quruvchilar (`bin/build.dart`, `bin/build_course.dart`) |
| `problems/` | Masalalar manbasi: `problem.yaml`, 5 tildagi yechim, test generatori |
| `courses/` | Kurslar: `course.yaml` va YAML formatidagi darslar |
| `tools/` | O'rnatish, web paketi, rasm va logo skriptlari |
| `branding/` | Logo |

`judge/data/` repoga kiritilmagan (yuzlab MB testlar). U quruvchilar tomonidan qayta yaratiladi.

## Ishga tushirish

Talablar: Flutter, Dart, bubblewrap, hamda Python 3, JDK, g++, Kotlin (kotlinc) va Node.js.

```bash
cd judge && dart pub get
dart run bin/build.dart          # masalalar: yechimlarni tekshiradi, testlarni yaratadi
dart run bin/build_course.dart   # kurslar: har bir kod va javobni tekshiradi
```

```bash
bash tools/install_linux.sh      # Linux ilova va lokal judge (127.0.0.1:8080)
bash tools/build_web.sh          # web paketi: dist/logicode-web
```
