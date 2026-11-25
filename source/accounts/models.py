from django.db import models
from django.contrib.auth.models import AbstractUser


GENDER = [
        ("Женский", "Female"),
        ("Мужской", "Male"),
    ]

class User(AbstractUser):
    login = models.CharField(max_length=200, unique=True, null=False, blank=False, verbose_name='Логин')
    email = models.EmailField(max_length=200, unique=True, null=False, blank=False, verbose_name='E-mail')
    avatar = models.ImageField(null=False, blank=False, upload_to='uploads', verbose_name='Аватар')
    password = models.CharField(max_length=200, null=False, blank=False)
    name = models.CharField(max_length=200, null=False, blank=False)
    info = models.TextField(max_length=1000, null=True, blank=True, verbose_name='Информация о пользователе')
    phone = models.CharField(max_length=17, blank=False, verbose_name='Номер телефона')
    gender = models.CharField(max_length=20, choices=GENDER, default=None, verbose_name='Пол')
    following = models.ManyToManyField("self", symmetrical=False, related_name="followers", blank=True, verbose_name="Подписки",)

    @property
    def following_count(self):
        return self.following.count()

    @property
    def followers_count(self):
        return self.followers.count()

    @property
    def posts_count(self):
        return self.posts.count()

    def __str__(self):
        return self.login


class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.TextField(verbose_name="Текст")
    picture = models.ImageField(upload_to='uploads', null=True, blank=True)


