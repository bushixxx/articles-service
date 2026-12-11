from django.db import models


class Article(models.Model):
    title = models.CharField("Заголовок", max_length=200)
    content = models.TextField("Текст статьи")
    created_at = models.DateTimeField("Создано", auto_now_add=True)

    def __str__(self):
        return self.title
