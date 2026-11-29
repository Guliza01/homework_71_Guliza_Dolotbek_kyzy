from django.db import models
from django.contrib.auth import get_user_model

class Post(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    post = models.TextField(max_length=1000, blank=True, verbose_name="Текст")
    picture = models.ImageField(upload_to='posts/', null=False, blank=False, verbose_name='Фото')

    def __str__(self):
        return f'username:{self.user.username}\npost: {self.post}]\npicture:{self.picture} '