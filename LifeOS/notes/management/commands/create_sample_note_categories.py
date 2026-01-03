from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from notes.models import NoteCategory

User = get_user_model()


class Command(BaseCommand):
    help = 'Create sample note categories for users.'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, help='Create for a single username')

    def handle(self, *args, **options):
        username = options.get('username')
        users = User.objects.filter(username=username) if username else User.objects.all()

        if not users.exists():
            self.stdout.write(self.style.WARNING('No users found.'))
            return

        defaults = [
            ('شخصی', '#ef4444'),
            ('کار', '#3b82f6'),
            ('ایده‌ها', '#f59e0b'),
            ('خریدها', '#10b981'),
            ('روزانه', '#8b5cf6'),
        ]

        created = 0
        for user in users:
            for name, color in defaults:
                obj, was_created = NoteCategory.objects.get_or_create(user=user, name=name, defaults={'color': color})
                if was_created:
                    created += 1
        self.stdout.write(self.style.SUCCESS(f'Created {created} note categories'))
