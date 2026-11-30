from django.urls import path
from accounts.views import RegisterView, UserDetailView, UserSearchView, UserChangeView, FollowView
from django.contrib.auth.views import LoginView, LogoutView

app_name = 'accounts'

urlpatterns = [
    path('login/', LoginView.as_view(template_name='login.html', ), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('create/', RegisterView.as_view(), name='create'),
    path('<int:pk>/', UserDetailView.as_view(), name='user_detail'),
    path('search/', UserSearchView.as_view(), name='user_search'),
    path('<int:pk>/change/', UserChangeView.as_view(), name='user_change'),
    path('<int:pk>/follow/', FollowView.as_view(), name='follow'),
]