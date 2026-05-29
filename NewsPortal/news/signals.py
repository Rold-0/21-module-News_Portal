from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.template.loader import render_to_string
from django.conf import settings
from django.core.mail import send_mail
from .models import Post, CategorySubscription

@receiver(post_save, sender=User)
def send_welcome_email(sender, instance, created, **kwargs):
    if created and instance.email:
        context = {'user': instance, 'site': settings.SITE_URL}
        subject = 'Добро пожаловать в NewsPortal'
        message = render_to_string('news/emails/welcome_email.txt', context)
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [instance.email])

@receiver(post_save, sender=Post)
def notify_subscribers_on_new_post(sender, instance, created, **kwargs):
    # отправляем только при создании новой статьи и если опубликована
    if not created or not instance.published:
        return

    subscriptions = CategorySubscription.objects.filter(category=instance.category).select_related('user')
    if not subscriptions.exists():
        return

    site = getattr(settings, 'SITE_URL', 'http://localhost:8000')
    url = site + instance.get_absolute_url()

    for sub in subscriptions:
        user = sub.user
        if not user.email:
            continue
        context = {'user': user, 'post': instance, 'url': url, 'site': site}
        subject = f'Новая статья в категории {instance.category.name}: {instance.title}'
        message = render_to_string('news/emails/new_post_email.txt', context)
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email])
