from rest_framework import viewsets, status
from webapp.models import Post, Comment
from api.serializers import PostSerializer, CommentSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from api.permissions import IsPostAuthor, IsCommentAuthor
from django.shortcuts import get_object_or_404


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.action in ["update","partial_update","destroy",]:
            permission_classes = [IsAuthenticated,IsPostAuthor,]
        elif self.action in ["create", "like"]:
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [AllowAny,]
        return [permission()for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(methods=["POST"], detail=True, url_path='likes')
    def like(self, request, pk= None):
        post = self.get_object()
        is_liked = post.likes.filter(pk=request.user.pk).exists()
        if is_liked:
            post.likes.remove(request.user)
        else:
            post.likes.add(request.user)
        return Response({"likes_count": post.likes.count()}, status=status.HTTP_200_OK)


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def perform_create(self, serializer):
        post = get_object_or_404(Post, pk=self.request.data.get("post"))
        serializer.save(author=self.request.user, post=post)

    def get_permissions(self):
        if self.action in ["update","partial_update","destroy",]:
            permission_classes = [IsAuthenticated, IsCommentAuthor,]
        elif self.action in ["create", "like"]:
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [AllowAny,]
        return [permission()for permission in permission_classes]



