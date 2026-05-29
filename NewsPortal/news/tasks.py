from celery import shared_task
from django.template.loader import render_to_string
from django.conf import settings
from django.core.mail import send_mail
from .models import CategorySubscription, Post
from django.utils import timezone
from datetime import timedelta


@shared_task
def send_weekly_digest_task():
now = timezone.now()
week_ago = now - timedelta(days=7)
site = getattr(settings, 'SITE_URL', 'http://localhost:8000')


categories = set(CategorySubscription.objects.values_list('category_id', flat=True))
for cat_id in categories:
subs = CategorySubscription.objects.filter(category_id=cat_id).select_related('user','category')
posts = Post.objects.filter(category_id=cat_id, created_at__gte=week_ago, published=True).order_by('-created_at')
if not posts.exists():
continue
for sub in subs:
user = sub.user
if not user.email:
continue
context = {'user': user, 'category': sub.category, 'posts': posts, 'site': site}
subject = f'Еженедельная рассылка по категории {sub.category.name}'
message = render_to_string('emails/weekly_digest_email.txt', context)
send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email])
