#!/bin/bash

# LifeOS Django Project Setup Script
# This script sets up the entire Django project from scratch

echo "🚀 شروع راه‌اندازی پروژه LifeOS..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 یافت نشد. لطفاً Python 3 را نصب کنید."
    exit 1
fi

# Step 1: Create virtual environment
echo "📦 مرحله 1: ایجاد محیط مجازی..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ محیط مجازی ایجاد شد."
else
    echo "⚠️ محیط مجازی از قبل وجود دارد."
fi

# Step 2: Activate virtual environment
echo ""
echo "📦 مرحله 2: فعال‌سازی محیط مجازی..."
source venv/bin/activate
echo "✅ محیط مجازی فعال شد."

# Step 3: Upgrade pip
echo ""
echo "📦 مرحله 3: بروزرسانی pip..."
pip install --upgrade pip

# Step 4: Install dependencies
echo ""
echo "📦 مرحله 4: نصب وابستگی‌ها..."
pip install -r requirements.txt
echo "✅ وابستگی‌ها نصب شدند."

# Step 5: Create migrations
echo ""
echo "📦 مرحله 5: ایجاد migrations..."
python manage.py makemigrations
echo "✅ Migrations ایجاد شدند."

# Step 6: Run migrations
echo ""
echo "📦 مرحله 6: اجرای migrations..."
python manage.py migrate
echo "✅ Migrations اجرا شدند."

# Step 7: Create superuser (optional)
echo ""
echo "📦 مرحله 7: ایجاد کاربر مدیر..."
echo "⚠️ آیا می‌خواهید کاربر مدیر ایجاد کنید؟ (y/n)"
read -r create_superuser
if [ "$create_superuser" = "y" ] || [ "$create_superuser" = "Y" ]; then
    python manage.py createsuperuser
    echo "✅ کاربر مدیر ایجاد شد."
else
    echo "⏭️ ایجاد کاربر مدیر رد شد. می‌توانید بعداً با دستور 'python manage.py createsuperuser' ایجاد کنید."
fi

# Step 8: Load initial data
echo ""
echo "📦 مرحله 8: بارگذاری داده‌های اولیه..."
python manage.py load_initial_data
echo "✅ داده‌های اولیه بارگذاری شدند."

# Step 9: Create necessary directories
echo ""
echo "📦 مرحله 9: ایجاد دایرکتوری‌های لازم..."
mkdir -p static
mkdir -p media
echo "✅ دایرکتوری‌ها ایجاد شدند."

echo ""
echo "🎉 راه‌اندازی پروژه با موفقیت انجام شد!"
echo ""
echo "📝 دستورات مفید:"
echo "  - اجرای سرور: python manage.py runserver"
echo "  - دسترسی به سایت: http://localhost:8000"
echo "  - دسترسی به پنل مدیریت: http://localhost:8000/admin"
echo ""
echo "💡 نکته: برای فعال‌سازی مجدد محیط مجازی در آینده، از دستور زیر استفاده کنید:"
echo "   source venv/bin/activate"

