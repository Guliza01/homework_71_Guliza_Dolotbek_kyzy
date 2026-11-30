from webapp.views import PostCreateView, PostListView, PostDetailView, PostLikeView
from django.urls import path

app_name = 'webapp'

urlpatterns = [
    path('', PostListView.as_view(), name='post_list'),
    path('posts/create/', PostCreateView.as_view(), name='post_create'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('posts/<int:pk>/like/', PostLikeView.as_view(), name='like'),
]
