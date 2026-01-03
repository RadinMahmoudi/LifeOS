# راهنمای کامل راه‌اندازی پروژه

این راهنما تمام دستورات ترمینال مورد نیاز برای راه‌اندازی پروژه را شرح می‌دهد.

## مرحله 1: ایجاد محیط مجازی (Virtual Environment)

```bash
# ایجاد محیط مجازی
python3 -m venv venv

# فعال‌سازی محیط مجازی در macOS/Linux
source venv/bin/activate

# فعال‌سازی محیط مجازی در Windows
# venv\Scripts\activate
```

## مرحله 2: نصب وابستگی‌ها

```bash
# اطمینان از فعال بودن محیط مجازی
# سپس نصب Django و سایر پکیج‌ها
pip install -r requirements.txt

# یا نصب مستقیم Django
pip install Django>=4.2.0,<5.0.0 Pillow>=10.0.0 python-dateutil>=2.8.2
```

## مرحله 3: ایجاد پروژه Django (در صورتی که از ابتدا می‌سازید)

```bash
# ایجاد پروژه Django
django-admin startproject lifedashboard .

# نکته: نقطه (.) در پایان یعنی پروژه در دایرکتوری فعلی ایجاد شود
```

## مرحله 4: ایجاد اپلیکیشن‌های Django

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

## مرحله 5: ایجاد Migrations

```bash
# ایجاد فایل‌های migration برای تمام اپلیکیشن‌ها
python manage.py makemigrations

# یا برای یک اپلیکیشن خاص
python manage.py makemigrations accounts
python manage.py makemigrations activities
python manage.py makemigrations notes
python manage.py makemigrations goals
python manage.py makemigrations games
python manage.py makemigrations quotes
```

## مرحله 6: اجرای Migrations

```bash
# اجرای migrations و ایجاد جداول در دیتابیس
python manage.py migrate
```

## مرحله 7: ایجاد کاربر مدیر (Superuser)

```bash
# ایجاد کاربر مدیریت
python manage.py createsuperuser

# وارد کردن اطلاعات:
# - Username: (نام کاربری مورد نظر)
# - Email: (ایمیل - اختیاری)
# - Password: (رمز عبور)
# - Password (again): (تکرار رمز عبور)
```

## مرحله 8: بارگذاری داده‌های اولیه (اختیاری)

```bash
# اجرای دستور برای ایجاد داده‌های اولیه
python manage.py load_initial_data

# یا ایجاد نقل‌قول‌های اولیه
python manage.py create_sample_quotes
```

## مرحله 9: اجرای سرور توسعه

```bash
# اجرای سرور Django
python manage.py runserver

# یا با پورت مشخص
python manage.py runserver 8000

# یا با آدرس IP مشخص (برای دسترسی از شبکه محلی)
python manage.py runserver 0.0.0.0:8000
```

## مرحله 10: دسترسی به برنامه

پس از اجرای سرور، به آدرس‌های زیر دسترسی دارید:

- **وب‌سایت اصلی**: http://localhost:8000
- **پنل مدیریت**: http://localhost:8000/admin
- **صفحه ورود**: http://localhost:8000/accounts/login
- **صفحه ثبت‌نام**: http://localhost:8000/accounts/register

## دستورات مفید دیگر

### جمع‌آوری فایل‌های استاتیک

```bash
python manage.py collectstatic
```

### پاک کردن دیتابیس و شروع مجدد

```bash
# حذف فایل دیتابیس
rm db.sqlite3

# حذف migrations (به جز __init__.py)
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete

# ایجاد migrations جدید
python manage.py makemigrations

# اجرای migrations
python manage.py migrate

# ایجاد superuser جدید
python manage.py createsuperuser
```

### ایجاد Shell برای تست

```bash
# باز کردن Django shell
python manage.py shell
```

### بررسی وضعیت پروژه

```bash
# بررسی تنظیمات
python manage.py check

# بررسی migrations
python manage.py showmigrations
```

## نکات مهم

1. **همیشه محیط مجازی را فعال کنید** قبل از کار با پروژه
2. **پس از تغییر Models** حتماً `makemigrations` و `migrate` را اجرا کنید
3. **برای Production** باید `DEBUG = False` و `SECRET_KEY` را تغییر دهید
4. **استفاده از محیط مجازی** برای جداسازی پکیج‌ها از سایر پروژه‌ها

## عیب‌یابی

### مشکل: ModuleNotFoundError

```bash
# اطمینان از نصب تمام پکیج‌ها
pip install -r requirements.txt
```

### مشکل: No such table

```bash
# اجرای migrations
python manage.py migrate
```

### مشکل: TemplateDoesNotExist

```bash
# بررسی وجود پوشه templates
# بررسی تنظیمات TEMPLATES در settings.py
```

