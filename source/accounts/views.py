from django.contrib.auth import login, get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect, reverse, render, get_object_or_404
from django.views.generic import CreateView, DetailView, ListView, UpdateView, View
from accounts.forms import RegistrationForm, UserChangeForm
from webapp.models import Post
from accounts.models import User
from django.db.models import Q


class UserSearchView(LoginRequiredMixin, ListView):
    model = get_user_model()
    template_name = "user_search.html"
    context_object_name = "users"

    def get_queryset(self):
        query = self.request.GET.get("q", "").strip()
        users = super().get_queryset()
        if not query:
            return users.none()
        queryset = users.filter(
            Q(username__icontains=query) |
            Q(email__icontains=query) |
            Q(first_name__icontains=query)).order_by("username")
        return queryset


class UserDetailView(LoginRequiredMixin, DetailView):
    model = get_user_model()
    template_name = 'user_detail.html'
    context_object_name = 'user_object'
    success_url = 'accounts:user_detail'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['posts'] = Post.objects.filter(author=self.kwargs['pk']).order_by('-created_at')
        context['is_following'] = self.request.user.following.filter(pk=self.kwargs['pk']).exists()
        return context


class FollowView(LoginRequiredMixin, View):
    model = get_user_model()

    def post(self, request, pk):
        user = self.request.user
        following_user = get_object_or_404(User, pk=pk)
        following = user.following
        if user.pk != following_user.pk:
            if not following.filter(pk=pk).exists():
                following.add(following_user)
            else:
                following.remove(following_user)
        return redirect('accounts:user_detail', pk=pk)


class UserChangeView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = get_user_model()
    template_name = 'user_change.html'
    context_object_name = 'user_object'
    form_class = UserChangeForm

    def test_func(self):
        return self.request.user == self.get_object()

    def get_success_url(self):
        return reverse('accounts:user_detail', kwargs={'pk': self.request.user.pk})


class RegisterView(CreateView):
    model = User
    template_name = 'user_create.html'
    form_class = RegistrationForm

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.get_success_url())

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        if not next_url:
            next_url = self.request.POST.get('next')
        if not next_url:
            next_url = reverse('webapp:post_list')
        return next_url
