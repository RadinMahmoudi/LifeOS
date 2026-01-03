from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model

from activities.models import ActivityType
from notes.models import NoteCategory


@receiver(post_save, sender=get_user_model())
def create_default_types_and_categories(sender, instance, created, **kwargs):
    """Create a set of default ActivityType and NoteCategory entries for new users."""
    if not created:
        return
    user = instance

    activity_defaults = ['ورزش', 'مطالعه', 'کار', 'یادگیری', 'استراحت']
    for name in activity_defaults:
        ActivityType.objects.get_or_create(user=user, name=name)

    note_defaults = ['شخصی', 'کار', 'ایده‌ها', 'خریدها', 'روزانه']
    for name in note_defaults:
        NoteCategory.objects.get_or_create(user=user, name=name)
