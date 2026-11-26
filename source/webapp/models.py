from django.db import models
from django.contrib.auth import get_user_model

class Post(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    post = models.TextField(verbose_name="Текст")
    picture = models.ImageField(upload_to='uploads', null=True, blank=True)
