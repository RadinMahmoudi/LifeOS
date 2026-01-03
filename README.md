# LifeOS — Personal Dashboard (English + فارسی)

Welcome to **LifeOS** — a personal dashboard and productivity web application built with **Django**. LifeOS helps you manage goals, daily activities, notes, and also includes small games to keep a healthy balance between productivity and rest.

**Note:** This project was created by a **13-year-old developer** with assistance from **AI (GitHub Copilot)** as a learning-focused and meaningful project for **Father’s Day**.

---

## Why LifeOS?

LifeOS was built to bring everything needed for daily life management into one simple and calm place.

* Focus on **daily consistency**, not complexity
* Combine **productivity + mental breaks**
* Clean backend logic with a minimal UI
* Designed as a real-world learning project

---

## Features

* Personal dashboard with daily focus, messages, and quick actions
* Goal management with progress visualization
* Daily activities and checklist
* Quick notes with categories and Markdown support
* Small brain-training games (memory, math, words, puzzles, focus)
* Responsive design with dark mode
* Basic test coverage and end-to-end helpers in `e2e/`

---

## Tech Stack

* **Backend:** Python 3.x, Django 4.2+
* **Frontend:** Django Templates + Tailwind CSS
* **Database:** SQLite (local development), configurable for PostgreSQL
* **JavaScript:** Minimal JS for UX enhancements
* **AI Assistant:** GitHub Copilot

---

## Project Philosophy

* Simple over complex
* Daily progress over perfection
* Learning by building real projects
* Clean code and readable structure

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/LifeOS.git
cd LifeOS
```

### 2. Create a virtual environment and install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Run migrations and create a superuser

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 4. Run the development server

```bash
python manage.py runserver
```

Open `http://localhost:8000` in your browser.

---

## Tests

* Run unit tests using pytest:

```bash
pytest
```

* End-to-end helpers are available in the `e2e/` directory and may start a dev server during setup.

---

## Roadmap

* [ ] User authentication & profiles
* [ ] Weekly and monthly analytics
* [ ] Smarter goal tracking
* [ ] AI-powered suggestions
* [ ] Mobile-first UI improvements

---

## Built With AI

This project was developed with assistance from **GitHub Copilot**.
AI was used as a coding assistant to speed up development and learning, not as a replacement for understanding or decision-making.

---

## Learning Project

LifeOS is a personal learning project built by a **13-year-old developer**.
The main goal is improvement, experimentation, and gaining real-world experience with Django and backend development.

---

## Contributing

Contributions are welcome!

* Open issues for bugs or feature requests
* Create small, focused pull requests
* Run tests locally before submitting

---

# LifeOS — داشبورد شخصی (فارسی)

LifeOS یک داشبورد شخصی و اپلیکیشن مدیریت زندگی است که با **Django** ساخته شده و به شما کمک می‌کند اهداف، فعالیت‌های روزانه، یادداشت‌ها و زمان استراحت ذهنی خود را مدیریت کنید.

**تذکر:** این پروژه توسط یک برنامه‌نویس **۱۳ ساله** و با کمک هوش مصنوعی (GitHub Copilot) به مناسبت **روز پدر** ساخته شده است.

---

## چرا LifeOS؟

LifeOS با هدف ساده‌سازی مدیریت زندگی روزمره ساخته شده است:

* تمرکز روی پیشرفت روزانه
* ترکیب بهره‌وری و استراحت ذهنی
* بک‌اند تمیز و رابط کاربری مینیمال
* یک پروژه واقعی برای یادگیری

---

## ویژگی‌ها

* داشبورد شخصی با تمرکز روزانه و دسترسی سریع
* مدیریت اهداف همراه با نمایش درصد پیشرفت
* برنامه روزانه و چک‌لیست
* یادداشت‌های سریع با دسته‌بندی و پشتیبانی از Markdown
* بازی‌های تمرینی کوچک (حافظه، ریاضی، کلمات، پازل)
* طراحی واکنش‌گرا با حالت تاریک
* تست‌های پایه و ابزارهای e2e

---

## تکنولوژی‌ها

* Python 3.x و Django 4.2+
* Tailwind CSS
* SQLite برای توسعه محلی (قابل تغییر به PostgreSQL)
* جاوااسکریپت سبک برای بهبود UX
* GitHub Copilot

---

## شروع سریع

```bash
git clone https://github.com/<your-username>/LifeOS.git
cd LifeOS
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

سپس به آدرس `http://localhost:8000` مراجعه کنید.

---

## نقشه راه

* احراز هویت کاربران
* گزارش‌های هفتگی و ماهانه
* هدف‌گذاری هوشمندتر
* پیشنهادهای مبتنی بر AI
* بهبود تجربه موبایل

---

## مشارکت

* Issues باز کنید یا Pull Request بفرستید
* قبل از ارسال PR تست‌ها را اجرا کنید

---

## License

MIT — Free to use, modify, and distribute.

---

## Contact

If you have ideas or suggestions, feel free to open an issue or contact via GitHub.
