from django.urls import path
from .views import (ArticleListView, ArticleDetailView, ArticleCreateView, ArticleUpdateView, ArticleDeleteView)

urlpatterns = [
    path("", ArticleListView.as_view(), name="article_list"), # list of all articles (R)
    path("<int:pk>/", ArticleDetailView.as_view(), name="article_detail"), # an article details (R)
    path("create/", ArticleCreateView.as_view(), name="article_create"),   # create (C)
    path("<int:pk>/edit/", ArticleUpdateView.as_view(), name="article_edit"),   # edit (U) 
    path("<int:pk>/delete/", ArticleDeleteView.as_view(), name="article_delete"),   # delete (D) 
]