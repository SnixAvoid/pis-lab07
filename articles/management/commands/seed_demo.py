from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from articles.models import Article

DEMO_ARTICLES = (
    ("Тропа у реки", "От остановки тропа идёт вдоль воды. На развилке нужно свернуть к деревянному мосту."),
    ("Старая станция", "Станцию строили рядом с лесом. В журнале сохранились даты первых рейсов."),
    ("Сосновая поляна", "У края поляны можно отдохнуть и сверить маршрут. Отсюда видна просека."),
)

class Command(BaseCommand):
    help = "Добавить три учебные записи для локальной демонстрации"

    def handle(self, *args, **options):
        user, created = get_user_model().objects.get_or_create(username="demo_author")
        if created:
            user.set_unusable_password()
            user.save(update_fields=["password"])
        added = 0
        for title, text in DEMO_ARTICLES:
            _, fresh = Article.objects.get_or_create(title=title, defaults={"author": user, "text": text})
            added += fresh
        self.stdout.write(f"Добавлено записей: {added}")
