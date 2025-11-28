from django.urls import path
from .views import list_authors,detail_author
urlpatterns = [
    path('list_authors/',list_authors),
    path('detail_author/',detail_author)
]