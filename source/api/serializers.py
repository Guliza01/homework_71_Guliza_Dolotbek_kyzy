from rest_framework import serializers
from webapp.models import Post, Comment

class PostSerializer(serializers.ModelSerializer):
    likes_count = serializers.ReadOnlyField()

    class Meta:
        model = Post
        fields =['id','post','picture', 'likes_count']
        read_only_fields = ('author',)


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'author','post','text']
        read_only_fields = ('author', 'post')








