# راهنمای کامل راه‌اندازی پروژه LifeOS

## ✅ تمام کارهای انجام شده

این پروژه **کاملاً آماده** است و شامل موارد زیر می‌باشد:

### ✅ 1. Templates با RTL و فارسی

- ✅ **base.html**: قالب پایه با پشتیبانی کامل RTL و فارسی
- ✅ **33 قالب HTML** برای تمام بخش‌ها:
  - ✅ Templates برای accounts (login, register, profile)
  - ✅ Templates برای dashboard (index)
  - ✅ Templates برای activities (list, form, delete, statistics, type_form, type_list)
  - ✅ Templates برای notes (list, detail, form, delete, category_form, category_list)
  - ✅ Templates برای goals (list, detail, form, delete, challenges, challenge_form)
  - ✅ Templates برای games (list, play, daily_challenges, challenge_form, leaderboard)
  - ✅ Templates برای quotes (list, detail, form, personal_messages, message_form)

همه قالب‌ها دارای:
- ✅ پشتیبانی کامل RTL (راست به چپ)
- ✅ فونت فارسی Vazirmatn
- ✅ تمام متن‌ها به فارسی
- ✅ Tailwind CSS برای طراحی مدرن

### ✅ 2. سیستم احراز هویت و پروفایل

- ✅ سیستم ثبت‌نام و ورود
- ✅ پروفایل کاربری با فیلدهای فارسی
- ✅ تنظیمات شخصی‌سازی (حالت تاریک، نمایش/مخفی بخش‌ها)
- ✅ Signal برای ایجاد خودکار پروفایل هنگام ثبت‌نام

### ✅ 3. Management Commands برای داده‌های اولیه

- ✅ `create_sample_quotes`: ایجاد نقل‌قول‌های نمونه
- ✅ `create_sample_activity_types`: ایجاد انواع فعالیت نمونه
- ✅ `create_sample_categories`: ایجاد دسته‌بندی‌های یادداشت نمونه
- ✅ `load_initial_data`: بارگذاری تمام داده‌های اولیه

## 🚀 راه‌اندازی کامل پروژه از صفر

### روش 1: استفاده از Script خودکار (توصیه می‌شود)

```bash
# اجرای اسکریپت راه‌اندازی
./setup.sh
```

### روش 2: راه‌اندازی دستی

#### مرحله 1: ایجاد محیط مجازی

```bash
python3 -m venv venv
source venv/bin/activate  # در macOS/Linux
# یا
venv\Scripts\activate  # در Windows
```

#### مرحله 2: نصب وابستگی‌ها

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

• برای اجرای تست‌های E2E (Playwright)، بعد از نصب وابستگی‌ها اجرا کنید:

```bash
npx playwright install --with-deps
# سپس برای اجرای تست‌ها:
pytest e2e
```

#### مرحله 3: ایجاد Migrations

```bash
python manage.py makemigrations
```

#### مرحله 4: اجرای Migrations

```bash
python manage.py migrate
```

#### مرحله 5: ایجاد کاربر مدیر

```bash
python manage.py createsuperuser
```

#### مرحله 6: بارگذاری داده‌های اولیه

```bash
# بارگذاری تمام داده‌های اولیه
python manage.py load_initial_data

# یا به صورت جداگانه:
python manage.py create_sample_quotes
python manage.py create_sample_activity_types
python manage.py create_sample_categories
```

#### مرحله 7: اجرای سرور

```bash
python manage.py runserver
```

سپس به http://localhost:8000 بروید.

## 📁 ساختار کامل پروژه

```
LifeOS/
├── accounts/                    # ✅ سیستم احراز هویت و پروفایل
│   ├── models.py               # ✅ UserProfile model
│   ├── views.py                # ✅ login, register, profile views
│   ├── forms.py                # ✅ فرم‌های ثبت‌نام و پروفایل
│   ├── urls.py                 # ✅ URL routing
│   └── admin.py                # ✅ Admin configuration
│
├── dashboard/                   # ✅ داشبورد اصلی
│   ├── views.py                # ✅ Dashboard view
│   ├── context_processors.py   # ✅ Context processor
│   ├── management/
│   │   └── commands/
│   │       └── load_initial_data.py  # ✅ Management command
│   └── urls.py
│
├── activities/                  # ✅ پیگیری فعالیت‌ها
│   ├── models.py               # ✅ Activity, ActivityType models
│   ├── views.py                # ✅ تمام views
│   ├── forms.py                # ✅ تمام forms
│   ├── management/
│   │   └── commands/
│   │       └── create_sample_activity_types.py  # ✅ Management command
│   └── urls.py
│
├── notes/                       # ✅ سیستم یادداشت‌ها
│   ├── models.py               # ✅ Note, NoteCategory models
│   ├── views.py                # ✅ تمام views
│   ├── forms.py                # ✅ تمام forms
│   ├── management/
│   │   └── commands/
│   │       └── create_sample_categories.py  # ✅ Management command
│   └── urls.py
│
├── goals/                       # ✅ مدیریت اهداف
│   ├── models.py               # ✅ Goal, WeeklyChallenge models
│   ├── views.py                # ✅ تمام views
│   ├── forms.py                # ✅ تمام forms
│   └── urls.py
│
├── games/                       # ✅ بازی‌ها و چالش‌ها
│   ├── models.py               # ✅ GameScore, DailyChallenge models
│   ├── views.py                # ✅ تمام views
│   ├── forms.py                # ✅ تمام forms
│   └── urls.py
│
├── quotes/                      # ✅ نقل‌قول‌ها
│   ├── models.py               # ✅ Quote, PersonalMessage models
│   ├── views.py                # ✅ تمام views
│   ├── forms.py                # ✅ تمام forms
│   ├── management/
│   │   └── commands/
│   │       └── create_sample_quotes.py  # ✅ Management command
│   └── urls.py
│
├── templates/                   # ✅ تمام قالب‌های HTML (33 فایل)
│   ├── base.html               # ✅ قالب پایه با RTL
│   ├── accounts/               # ✅ 3 template
│   ├── dashboard/              # ✅ 1 template
│   ├── activities/             # ✅ 6 templates
│   ├── notes/                  # ✅ 6 templates
│   ├── goals/                  # ✅ 6 templates
│   ├── games/                  # ✅ 5 templates
│   └── quotes/                 # ✅ 5 templates
│
├── lifedashboard/              # ✅ تنظیمات اصلی پروژه
│   ├── settings.py             # ✅ تنظیمات با پشتیبانی فارسی
│   ├── urls.py                 # ✅ URL configuration
│   └── ...
│
├── manage.py                    # ✅ Django management script
├── requirements.txt             # ✅ Dependencies
├── setup.sh                     # ✅ Setup script
├── README.md                    # ✅ Documentation
├── QUICKSTART.md                # ✅ Quick start guide
├── SETUP_GUIDE.md              # ✅ Complete setup guide
└── COMPLETE_SETUP.md           # ✅ This file
```

## ✅ تأیید کامل بودن پروژه

برای تأیید، این دستورات را اجرا کنید:

```bash
# شمارش تعداد templates
find templates -name "*.html" | wc -l
# باید 33 باشد

# بررسی وجود management commands
find . -path "*/management/commands/*.py" -not -name "__init__.py"
# باید 4 command باشد

# بررسی migrations
python manage.py showmigrations
```

## 🎯 دستورات مفید

```bash
# اجرای سرور
python manage.py runserver

# ایجاد migrations جدید
python manage.py makemigrations

# اجرای migrations
python manage.py migrate

# ایجاد superuser
python manage.py createsuperuser

# بارگذاری داده‌های اولیه
python manage.py load_initial_data

# بارگذاری نقل‌قول‌های نمونه
python manage.py create_sample_quotes

# ایجاد انواع فعالیت برای یک کاربر خاص
python manage.py create_sample_activity_types --username myuser

# ایجاد دسته‌بندی‌ها برای یک کاربر خاص
python manage.py create_sample_categories --username myuser

# بررسی وضعیت پروژه
python manage.py check
```

## 📝 نکات مهم

1. ✅ تمام templates ایجاد شده و دارای RTL هستند
2. ✅ سیستم احراز هویت کامل است
3. ✅ Management commands برای داده‌های اولیه ایجاد شده
4. ✅ تمام models, views, forms, URLs ایجاد شده
5. ✅ Admin interface برای تمام models تنظیم شده

## 🎉 پروژه آماده استفاده است!

پس از راه‌اندازی، می‌توانید:
- ✅ ثبت‌نام و ورود کنید
- ✅ پروفایل خود را تنظیم کنید
- ✅ فعالیت‌ها را ثبت کنید
- ✅ یادداشت‌ها را بنویسید
- ✅ اهداف تعیین کنید
- ✅ از بازی‌ها استفاده کنید
- ✅ نقل‌قول‌ها را مشاهده کنید

