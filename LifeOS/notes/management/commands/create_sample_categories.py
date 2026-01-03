"""
Management command to create sample note categories.
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from notes.models import NoteCategory


class Command(BaseCommand):
    help = 'Creates sample note categories for users'

    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            type=str,
            help='Username to create categories for (optional, creates for all users if not specified)',
        )

    def handle(self, *args, **options):
        """Create sample note categories."""
        username = options.get('username')
        
        if username:
            try:
                users = [User.objects.get(username=username)]
            except User.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(f'❌ کاربر "{username}" یافت نشد.')
                )
                return
        else:
            users = User.objects.all()
        
        if not users.exists():
            self.stdout.write(
                self.style.WARNING('⚠️ هیچ کاربری در سیستم وجود ندارد. لطفاً ابتدا یک کاربر ایجاد کنید.')
            )
            return
        
        categories_data = [
            {
                'name': 'شخصی',
                'color': '#ef4444',  # Red
            },
            {
                'name': 'کار',
                'color': '#3b82f6',  # Blue
            },
            {
                'name': 'ایده‌ها',
                'color': '#10b981',  # Green
            },
            {
                'name': 'یادآوری',
                'color': '#f59e0b',  # Orange
            },
            {
                'name': 'پروژه',
                'color': '#8b5cf6',  # Purple
            },
        ]
        
        total_created = 0
        for user in users:
            self.stdout.write(f'\n📝 ایجاد دسته‌بندی‌ها برای کاربر: {user.username}')
            created_count = 0
            
            for category_data in categories_data:
                category, created = NoteCategory.objects.get_or_create(
                    user=user,
                    name=category_data['name'],
                    defaults={
                        'color': category_data['color'],
                    }
                )
                if created:
                    created_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(f'  ✓ {category_data["name"]}')
                    )
            
            total_created += created_count
            if created_count == 0:
                self.stdout.write(
                    self.style.WARNING(f'  ⚠️ همه دسته‌بندی‌ها برای {user.username} از قبل وجود دارند.')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n✅ در مجموع {total_created} دسته‌بندی جدید ایجاد شد.')
        )

