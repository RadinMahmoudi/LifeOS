"""
Management command to load all initial data.
This command runs all other initialization commands.
"""
from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Loads all initial data (quotes, activity types, note categories)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            type=str,
            help='Username to create data for (optional)',
        )

    def handle(self, *args, **options):
        """Load all initial data."""
        self.stdout.write(self.style.SUCCESS('\n🚀 شروع بارگذاری داده‌های اولیه...\n'))
        
        username = options.get('username')
        
        # Create sample quotes
        self.stdout.write(self.style.WARNING('📝 ایجاد نقل‌قول‌های نمونه...'))
        try:
            call_command('create_sample_quotes')
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ خطا در ایجاد نقل‌قول‌ها: {e}')
            )
        
        # Create sample activity types
        self.stdout.write(self.style.WARNING('\n📝 ایجاد انواع فعالیت نمونه...'))
        try:
            if username:
                call_command('create_sample_activity_types', username=username)
            else:
                call_command('create_sample_activity_types')
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ خطا در ایجاد انواع فعالیت: {e}')
            )
        
        # Create sample note categories
        self.stdout.write(self.style.WARNING('\n📝 ایجاد دسته‌بندی‌های یادداشت نمونه...'))
        try:
            if username:
                call_command('create_sample_categories', username=username)
            else:
                call_command('create_sample_categories')
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ خطا در ایجاد دسته‌بندی‌ها: {e}')
            )
        
        self.stdout.write(
            self.style.SUCCESS('\n✅ بارگذاری داده‌های اولیه با موفقیت انجام شد!\n')
        )
        self.stdout.write(
            self.style.SUCCESS('💡 نکته: می‌توانید از پنل مدیریت یا رابط کاربری برای افزودن داده‌های بیشتر استفاده کنید.')
        )

