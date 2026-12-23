from rest_framework import viewsets
from webapp.models import Post
from api.serializers import PostSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(methods=['post'], detail=True)
    def like(self, request, pk=None):
        post = self.get_object()
        post.likes.add(request.user)
        post.save()
        return Response({'likes': post.likes.count()})


