from django.urls import path
from .views import news_list_view, news_detail_view, category_news_view, contact_view

urlpatterns = [
    path('', news_list_view, name='news_list'),
    path('news/<int:news_id>/', news_detail_view, name='news_detail'),
    path('news/<str:category_name>/', category_news_view, name='category_news'),
    path('contact-us/', contact_view, name='contact_us'),
]