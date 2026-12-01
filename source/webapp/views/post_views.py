from django.shortcuts import get_object_or_404, redirect
from webapp.models import Post, Comment
from django.views.generic import CreateView, DetailView, ListView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from webapp.forms import PostForm, CommentForm
from django.urls import reverse_lazy, reverse
from django.utils.http import url_has_allowed_host_and_scheme


class PostCreateView(LoginRequiredMixin, CreateView):
    template_name = 'post_create.html'
    model = Post
    form_class = PostForm
    success_url = reverse_lazy('webapp:post_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostDetailView(LoginRequiredMixin, DetailView):
    template_name = 'post_detail.html'
    model = Post
    context_object_name = 'post_obj'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comments"] = Comment.objects.filter(post=self.object,).order_by("-created_at")
        context["form"] = CommentForm()
        return context


class PostListView(LoginRequiredMixin, ListView):
    template_name = 'index.html'
    model = Post
    context_object_name = 'post_obj_list'

    def get_queryset(self):
        following = self.request.user.following.all()
        return Post.objects.filter(author__in=following).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CommentForm()
        return context
    

class PostLikeView(LoginRequiredMixin, View):
    model = Post

    def post(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        user = request.user
        if post.likes.filter(pk=user.pk).exists():
            post.likes.remove(user)
        else:
            post.likes.add(user)
        return redirect(self.get_success_url())

    def get_success_url(self):
        next_url = self.request.POST.get("next")
        if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={self.request.get_host()}, require_https=self.request.is_secure(),):
            return next_url
        return reverse("webapp:post_list")








