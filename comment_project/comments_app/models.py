from django.db import models

class Comment(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True) # Время создания записи
    text = models.CharField(max_length=20) # Текст длиной 20 символов

    class Meta:
        # Сортируем по убыванию времени, чтобы последние были первыми
        ordering = ['-timestamp']

    def __str__(self):
        return f"[{self.timestamp}] {self.text}"
