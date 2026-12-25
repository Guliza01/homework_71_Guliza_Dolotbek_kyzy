from rest_framework import serializers
from webapp.models import Post

class PostSerializer(serializers.ModelSerializer):
    likes_count = serializers.ReadOnlyField()

    class Meta:
        model = Post
        fields =['id','post','picture', 'likes_count']
        read_only_fields = ('author',)








