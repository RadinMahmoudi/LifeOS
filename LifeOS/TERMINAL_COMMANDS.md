# دستورات ترمینال کامل برای راه‌اندازی پروژه

این فایل شامل تمام دستورات ترمینال مورد نیاز برای راه‌اندازی پروژه از صفر تا اجرا است.

## 🎯 راه‌اندازی سریع (از پروژه آماده)

اگر پروژه را از قبل دارید:

```bash
# 1. فعال‌سازی محیط مجازی
source venv/bin/activate  # macOS/Linux
# یا
venv\Scripts\activate  # Windows

# 2. نصب وابستگی‌ها (اگر نصب نشده)
pip install -r requirements.txt

# 3. اجرای migrations
python manage.py migrate

# 4. بارگذاری داده‌های اولیه
python manage.py load_initial_data

# 5. اجرای سرور
python manage.py runserver
```

## 📦 راه‌اندازی کامل از صفر

### مرحله 1: ایجاد محیط مجازی

```bash
# ایجاد محیط مجازی
python3 -m venv venv

# فعال‌سازی در macOS/Linux
source venv/bin/activate

# فعال‌سازی در Windows
venv\Scripts\activate

# بررسی نصب Python (باید نسخه 3.8+ باشد)
python --version
# یا
python3 --version
```

### مرحله 2: نصب Django و وابستگی‌ها

```bash
# بروزرسانی pip
pip install --upgrade pip

# نصب از requirements.txt
pip install -r requirements.txt

# یا نصب دستی
pip install Django>=4.2.0,<5.0.0
pip install Pillow>=10.0.0
pip install python-dateutil>=2.8.2
```

### مرحله 3: ایجاد پروژه Django (اگر از ابتدا می‌سازید)

```bash
# ایجاد پروژه در دایرکتوری فعلی
django-admin startproject lifedashboard .

# یا ایجاد در دایرکتوری جدید
django-admin startproject lifedashboard
cd lifedashboard
```

### مرحله 4: ایجاد اپلیکیشن‌های Django

```bash
# ایجاد اپلیکیشن accounts
python manage.py startapp accounts

# ایجاد اپلیکیشن dashboard
python manage.py startapp dashboard

# ایجاد اپلیکیشن activities
python manage.py startapp activities

# ایجاد اپلیکیشن notes
python manage.py startapp notes

# ایجاد اپلیکیشن goals
python manage.py startapp goals

# ایجاد اپلیکیشن games
python manage.py startapp games

# ایجاد اپلیکیشن quotes
python manage.py startapp quotes
```

### مرحله 5: ایجاد ساختار Management Commands

```bash
# برای quotes app
mkdir -p quotes/management/commands
touch quotes/management/__init__.py
touch quotes/management/commands/__init__.py

# برای activities app
mkdir -p activities/management/commands
touch activities/management/__init__.py
touch activities/management/commands/__init__.py

# برای notes app
mkdir -p notes/management/commands
touch notes/management/__init__.py
touch notes/management/commands/__init__.py

# برای dashboard app
mkdir -p dashboard/management/commands
touch dashboard/management/__init__.py
touch dashboard/management/commands/__init__.py
```

### مرحله 6: ایجاد Migrations

```bash
# ایجاد migrations برای تمام اپلیکیشن‌ها
python manage.py makemigrations

# یا برای اپلیکیشن خاص
python manage.py makemigrations accounts
python manage.py makemigrations activities
python manage.py makemigrations notes
python manage.py makemigrations goals
python manage.py makemigrations games
python manage.py makemigrations quotes
```

### مرحله 7: اجرای Migrations

```bash
# اجرای تمام migrations
python manage.py migrate

# بررسی migrations
python manage.py showmigrations

# اجرای migration خاص
python manage.py migrate accounts
```

### مرحله 8: ایجاد کاربر مدیر

```bash
# ایجاد superuser
python manage.py createsuperuser

# وارد کردن اطلاعات:
# Username: admin (یا نام دلخواه)
# Email: admin@example.com (اختیاری)
# Password: [رمز عبور قوی]
# Password (again): [تکرار رمز عبور]
```

### مرحله 9: بارگذاری داده‌های اولیه

```bash
# بارگذاری تمام داده‌های اولیه (توصیه می‌شود)
python manage.py load_initial_data

# یا به صورت جداگانه:
# ایجاد نقل‌قول‌های نمونه
python manage.py create_sample_quotes

# ایجاد انواع فعالیت برای تمام کاربران
python manage.py create_sample_activity_types

# ایجاد انواع فعالیت برای کاربر خاص
python manage.py create_sample_activity_types --username myuser

# ایجاد دسته‌بندی‌های یادداشت برای تمام کاربران
python manage.py create_sample_categories

# ایجاد دسته‌بندی‌ها برای کاربر خاص
python manage.py create_sample_categories --username myuser
```

### مرحله 10: ایجاد دایرکتوری‌های لازم

```bash
# ایجاد دایرکتوری static
mkdir -p static

# ایجاد دایرکتوری media
mkdir -p media

# ایجاد فایل .gitkeep (اختیاری)
touch static/.gitkeep
touch media/.gitkeep
```

### مرحله 11: اجرای سرور توسعه

```bash
# اجرای سرور در پورت پیش‌فرض (8000)
python manage.py runserver

# اجرای سرور در پورت خاص
python manage.py runserver 8080

# اجرای سرور برای دسترسی از شبکه محلی
python manage.py runserver 0.0.0.0:8000

# اجرای سرور با IP خاص
python manage.py runserver 192.168.1.100:8000
```

## 🔧 دستورات مدیریتی مفید

### کار با Migrations

```bash
# نمایش وضعیت migrations
python manage.py showmigrations

# نمایش SQL یک migration
python manage.py sqlmigrate accounts 0001

# بازگرداندن migration (fake)
python manage.py migrate accounts 0001 --fake

# بازگرداندن migration (real)
python manage.py migrate accounts 0001
```

### کار با دیتابیس

```bash
# پاک کردن دیتابیس و شروع مجدد (توجه: تمام داده‌ها پاک می‌شود!)
rm db.sqlite3
python manage.py migrate

# باز کردن Django shell
python manage.py shell

# در shell می‌توانید:
# >>> from accounts.models import UserProfile
# >>> UserProfile.objects.all()
# >>> exit()
```

### کار با Static Files

```bash
# جمع‌آوری فایل‌های استاتیک
python manage.py collectstatic

# بررسی فایل‌های استاتیک
python manage.py findstatic base.html
```

### بررسی و عیب‌یابی

```bash
# بررسی تنظیمات پروژه
python manage.py check

# بررسی با دقت بیشتر
python manage.py check --deploy

# نمایش URL patterns
python manage.py show_urls  # نیاز به django-extensions دارد
```

## 🧹 پاکسازی و شروع مجدد

### پاک کردن کامل و شروع مجدد

```bash
# 1. غیرفعال کردن محیط مجازی
deactivate

# 2. حذف محیط مجازی (اختیاری)
rm -rf venv

# 3. حذف دیتابیس
rm db.sqlite3

# 4. حذف migrations (به جز __init__.py)
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete

# 5. حذف __pycache__
find . -type d -name "__pycache__" -exec rm -r {} +

# 6. ایجاد مجدد محیط مجازی
python3 -m venv venv
source venv/bin/activate

# 7. نصب وابستگی‌ها
pip install -r requirements.txt

# 8. ایجاد migrations
python manage.py makemigrations

# 9. اجرای migrations
python manage.py migrate

# 10. ایجاد superuser
python manage.py createsuperuser
```

## 📝 استفاده از Management Commands

```bash
# فهرست تمام commands
python manage.py help

# کمک برای یک command خاص
python manage.py help load_initial_data
python manage.py help create_sample_quotes

# اجرای command با verbose
python manage.py load_initial_data --verbosity 2
```

## 🌐 دسترسی به برنامه

پس از اجرای سرور:

- **صفحه اصلی**: http://localhost:8000
- **پنل مدیریت**: http://localhost:8000/admin
- **ورود**: http://localhost:8000/accounts/login
- **ثبت‌نام**: http://localhost:8000/accounts/register
- **داشبورد**: http://localhost:8000/dashboard/
- **فعالیت‌ها**: http://localhost:8000/activities/
- **یادداشت‌ها**: http://localhost:8000/notes/
- **اهداف**: http://localhost:8000/goals/
- **بازی‌ها**: http://localhost:8000/games/
- **نقل‌قول‌ها**: http://localhost:8000/quotes/

## ⚠️ نکات مهم

1. **همیشه محیط مجازی را فعال کنید** قبل از کار با پروژه
2. **پس از تغییر Models** حتماً `makemigrations` و `migrate` را اجرا کنید
3. **برای Production** باید `DEBUG = False` در settings.py تنظیم شود
4. **SECRET_KEY** باید از متغیر محیطی خوانده شود در Production
5. **استفاده از محیط مجازی** برای جداسازی پکیج‌ها ضروری است

## 🐛 عیب‌یابی

### مشکل: ModuleNotFoundError

```bash
# اطمینان از نصب پکیج‌ها
pip install -r requirements.txt

# بررسی محیط مجازی
which python  # باید مسیر venv را نشان دهد
```

### مشکل: No such table

```bash
# اجرای migrations
python manage.py migrate

# بررسی migrations
python manage.py showmigrations
```

### مشکل: TemplateDoesNotExist

```bash
# بررسی وجود templates
ls templates/

# بررسی settings.py - TEMPLATES setting
```

### مشکل: Permission denied

```bash
# تغییر دسترسی به setup.sh
chmod +x setup.sh

# اجرای با sudo (در صورت نیاز)
sudo python manage.py runserver 80
```

## 📚 منابع بیشتر

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Tutorial](https://docs.djangoproject.com/en/4.2/intro/tutorial01/)
- [Virtual Environments Guide](https://docs.python.org/3/tutorial/venv.html)

