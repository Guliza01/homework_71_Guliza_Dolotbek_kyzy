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
    def likes_count(self):
        return self.likes.count()

    def __str__(self):
        return f'username:{self.author.username}\npost: {self.post}]\npicture:{self.picture.url}'


class Comment(models.Model):
    post = models.ForeignKey('webapp.Post', related_name='comments', on_delete=models.CASCADE,
                                verbose_name='Публикация')
    text = models.TextField(max_length=600, verbose_name='Комментарий')
    author = models.ForeignKey(get_user_model(), related_name='comments', on_delete=models.CASCADE,verbose_name='Автор')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    def __str__(self):
        return f'{self.pk} - {self.text[:20]}'