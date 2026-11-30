from django.db import models
from django.contrib.auth import get_user_model


class Post(models.Model):
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name="posts", verbose_name='Автор')
    post = models.TextField(max_length=1000, blank=True, verbose_name="Текст")
    picture = models.ImageField(upload_to='posts/', null=False, blank=False, verbose_name='Фото')
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    likes = models.ManyToManyField(get_user_model(), related_name="liked_posts", blank=True, verbose_name='Лайк')

    @property
    def like_count(self):
        return self.likes.count()

    def __str__(self):
        return f'username:{self.user.username}\npost: {self.post}]\npicture:{self.picture} '