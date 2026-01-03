# راهنمای سریع شروع

## نصب و راه‌اندازی

### 1. نصب وابستگی‌ها

```bash
pip install -r requirements.txt
```

### 2. اجرای Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. ایجاد کاربر مدیریت (Superuser)

```bash
python manage.py createsuperuser
```

پس از اجرای این دستور، نام کاربری، ایمیل و رمز عبور را وارد کنید.

### 4. اجرای سرور توسعه

```bash
python manage.py runserver
```

سپس به آدرس زیر بروید:
- وب‌سایت: http://localhost:8000
- پنل مدیریت: http://localhost:8000/admin

## اولین قدم‌ها

### 1. ثبت‌نام کاربر جدید

1. به آدرس `/accounts/register/` بروید
2. فرم ثبت‌نام را پر کنید
3. وارد سیستم شوید

### 2. تنظیم پروفایل

1. به `/accounts/profile/` بروید
2. نام فارسی خود را وارد کنید
3. عکس پروفایل (اختیاری) اضافه کنید
4. بخش‌های مورد نیاز را فعال کنید

### 3. ایجاد نوع فعالیت

1. به `/activities/types/create/` بروید
2. انواع فعالیت مورد نیاز خود را ایجاد کنید (مثلاً: پیاده‌روی، مطالعه، کار)

### 4. ثبت اولین فعالیت

1. به `/activities/create/` بروید
2. فعالیت جدید را ثبت کنید

### 5. ایجاد یادداشت

1. به `/notes/create/` بروید
2. یادداشت جدید ایجاد کنید

### 6. تعیین هدف

1. به `/goals/create/` بروید
2. هدف جدید با تاریخ و مقدار هدف تعیین کنید

## نکات مهم

- پروفایل کاربر به صورت خودکار هنگام ثبت‌نام ایجاد می‌شود
- تمام متن‌های UI به فارسی هستند
- طراحی RTL (راست به چپ) برای پشتیبانی کامل از فارسی
- از Tailwind CSS برای طراحی استفاده شده است

## ساختار پایگاه داده

پس از اجرای migrations، جداول زیر ایجاد می‌شوند:

- `auth_user` - کاربران سیستم
- `accounts_userprofile` - پروفایل‌های کاربری
- `activities_activitytype` - انواع فعالیت
- `activities_activity` - فعالیت‌ها
- `notes_notecategory` - دسته‌بندی یادداشت‌ها
- `notes_note` - یادداشت‌ها
- `goals_goal` - اهداف
- `goals_weeklychallenge` - چالش‌های هفتگی
- `games_gamescore` - امتیازهای بازی‌ها
- `games_dailychallenge` - چالش‌های روزانه
- `quotes_quote` - نقل‌قول‌ها
- `quotes_personalmessage` - پیام‌های شخصی

## توسعه آینده

این پروژه آماده برای:
- یکپارچه‌سازی با AI
- ارتقا به PostgreSQL
- افزودن API RESTful
- توسعه اپلیکیشن موبایل

