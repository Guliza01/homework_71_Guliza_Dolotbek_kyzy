from webapp.views.post_views import PostCreateView, PostListView, PostDetailView, PostLikeView
from webapp.views.comment_views import CommentCreateView
from django.urls import path

app_name = 'webapp'

urlpatterns = [
    path('', PostListView.as_view(), name='post_list'),
    path('posts/create/', PostCreateView.as_view(), name='post_create'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('posts/<int:pk>/like/', PostLikeView.as_view(), name='like'),
    path('posts/<int:pk>/comment/', CommentCreateView.as_view(), name='comment_create'),
]
