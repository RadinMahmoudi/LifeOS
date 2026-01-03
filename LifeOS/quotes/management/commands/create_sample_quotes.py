"""
Management command to create sample quotes (Persian motivational quotes).
"""
from django.core.management.base import BaseCommand
from quotes.models import Quote


class Command(BaseCommand):
    help = 'Creates sample motivational quotes in Persian'

    def handle(self, *args, **options):
        """Create sample quotes."""
        quotes_data = [
            {
                'text': 'موفقیت یک سفر است، نه مقصد. لذت بردن از سفر مهم‌تر از رسیدن به مقصد است.',
                'author': 'آرتور اشتاین',
                'quote_type': 'motivational',
                'is_favorite': False,
            },
            {
                'text': 'تنها راه انجام کارهای بزرگ، عاشق بودن به کاری است که انجام می‌دهی.',
                'author': 'استیو جابز',
                'quote_type': 'motivational',
                'is_favorite': True,
            },
            {
                'text': 'زندگی ۱۰٪ چیزی است که برایتان اتفاق می‌افتد و ۹۰٪ نحوه واکنش شما به آن.',
                'author': 'چارلز سوئندول',
                'quote_type': 'wisdom',
                'is_favorite': False,
            },
            {
                'text': 'فرصت‌ها خود به خود پیدا نمی‌شوند، شما باید آنها را ایجاد کنید.',
                'author': 'کریس گروسر',
                'quote_type': 'motivational',
                'is_favorite': False,
            },
            {
                'text': 'اگر می‌خواهید زندگی را تغییر دهید، ابتدا خود را تغییر دهید.',
                'author': 'جیم ران',
                'quote_type': 'wisdom',
                'is_favorite': False,
            },
            {
                'text': 'هر روز بهترین روز برای شروع یک هدف جدید است.',
                'author': 'نااشناس',
                'quote_type': 'motivational',
                'is_favorite': True,
            },
            {
                'text': 'شکست تنها زمانی اتفاق می‌افتد که از تلاش دست بکشید.',
                'author': 'نااشناس',
                'quote_type': 'motivational',
                'is_favorite': False,
            },
            {
                'text': 'مهم نیست چقدر کند حرکت می‌کنید، تا زمانی که توقف نکنید.',
                'author': 'کنفیسیوس',
                'quote_type': 'wisdom',
                'is_favorite': True,
            },
            {
                'text': 'امروز خواندن این نقل‌قول، اولین قدم به سوی فردایی بهتر است.',
                'author': 'شما',
                'quote_type': 'personal',
                'is_favorite': False,
            },
            {
                'text': 'هر صبح زمانی برای شروع دوباره است.',
                'author': 'نااشناس',
                'quote_type': 'motivational',
                'is_favorite': False,
            },
        ]
        
        created_count = 0
        for quote_data in quotes_data:
            quote, created = Quote.objects.get_or_create(
                text=quote_data['text'],
                defaults={
                    'author': quote_data['author'],
                    'quote_type': quote_data['quote_type'],
                    'is_favorite': quote_data['is_favorite'],
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ ایجاد نقل‌قول: "{quote_data["text"][:50]}..."')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n✅ {created_count} نقل‌قول جدید ایجاد شد.')
        )

