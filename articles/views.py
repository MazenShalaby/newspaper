from django.views.generic import ListView, DetailView, View, FormView
from django.views.generic.detail import SingleObjectMixin
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Article
from .forms import CommentForm

# Create your views here.

################################################################### [Read] ###################################################################

class ArticleListView(LoginRequiredMixin, ListView):
    model = Article
    template_name = "article_list.html"


class CommentGet(LoginRequiredMixin, DetailView):
    model = Article
    template_name = "article_detail.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CommentForm()
        return context


class CommentPost(SingleObjectMixin, FormView):
    model = Article
    form_class = CommentForm
    template_name = "article_detail.html"
    
    def post(self, request, *args, **kwargs):
        self.article = self.get_object() 
        return super().post(request, *args, **kwargs)
    
    def form_valid(self, form):
        comment = form.save(commit=False)
        comment.article = self.article
        comment.author = self.request.user
        comment.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("article_detail", kwargs={"pk":self.article.pk})


class ArticleDetailView(LoginRequiredMixin, DetailView, View):
    
    def get(self, request, *args, **kwargs):
        view = CommentGet.as_view()
        return view(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        view = CommentPost.as_view()
        return view(request, *args, **kwargs)

################################################################### [Create] ###################################################################

class ArticleCreateView(LoginRequiredMixin, CreateView):
    model = Article
    template_name = "article_create.html"
    fields = ("title", "body")
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

################################################################### [Update] ###################################################################

class AuthorRequiredMixin(UserPassesTestMixin):
    
    owner_field = "author"
    
    def test_func(self):
        obj = self.get_object()
        owner = getattr(obj, self.owner_field) # owner = getattr(obj, "author") <=> (obj.author)
        return owner == self.request.user   # owner <=> (obj.author)


class ArticleUpdateView(LoginRequiredMixin, AuthorRequiredMixin, UpdateView):
    model = Article
    template_name = "article_edit.html"
    fields = ("title", "body")
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

################################################################### [Delete] ###################################################################

class ArticleDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Article
    template_name = "article_delete.html"
    success_url = reverse_lazy("article_list")