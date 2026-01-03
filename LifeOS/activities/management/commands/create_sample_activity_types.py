"""
Management command to create sample activity types.
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from activities.models import ActivityType


class Command(BaseCommand):
    help = 'Creates sample activity types for users'

    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            type=str,
            help='Username to create activity types for (optional, creates for all users if not specified)',
        )

    def handle(self, *args, **options):
        """Create sample activity types."""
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
        
        activity_types_data = [
            {
                'name': 'ورزش',
                'name_en': 'Exercise',
                'icon': '🏃',
                'color': '#ef4444',  # Red
            },
            {
                'name': 'مطالعه',
                'name_en': 'Reading',
                'icon': '📚',
                'color': '#3b82f6',  # Blue
            },
            {
                'name': 'کار',
                'name_en': 'Work',
                'icon': '💼',
                'color': '#10b981',  # Green
            },
            {
                'name': 'تفریح',
                'name_en': 'Entertainment',
                'icon': '🎮',
                'color': '#f59e0b',  # Orange
            },
            {
                'name': 'استراحت',
                'name_en': 'Rest',
                'icon': '😴',
                'color': '#8b5cf6',  # Purple
            },
            {
                'name': 'خرید',
                'name_en': 'Shopping',
                'icon': '🛒',
                'color': '#ec4899',  # Pink
            },
        ]
        
        total_created = 0
        for user in users:
            self.stdout.write(f'\n📝 ایجاد انواع فعالیت برای کاربر: {user.username}')
            created_count = 0
            
            for activity_type_data in activity_types_data:
                activity_type, created = ActivityType.objects.get_or_create(
                    user=user,
                    name=activity_type_data['name'],
                    defaults={
                        'name_en': activity_type_data['name_en'],
                        'icon': activity_type_data['icon'],
                        'color': activity_type_data['color'],
                    }
                )
                if created:
                    created_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(f'  ✓ {activity_type_data["name"]}')
                    )
            
            total_created += created_count
            if created_count == 0:
                self.stdout.write(
                    self.style.WARNING(f'  ⚠️ همه انواع فعالیت برای {user.username} از قبل وجود دارند.')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n✅ در مجموع {total_created} نوع فعالیت جدید ایجاد شد.')
        )

