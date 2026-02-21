from django.urls import path
from .views import ProductView, TagView, ReviewView, CategoryView

urlpatterns = [
    path('product/', ProductView.as_view(), name='product'),
    path('product/<int:pk>', ProductView.as_view(), name='product_detail'),

    path('tag/', TagView.as_view(), name='tag'),
    path('tag/<int:pk>', TagView.as_view(), name='tag_detail'),

    path('review/', ReviewView.as_view(), name='review'),
    path('review/<int:pk>', ReviewView.as_view(), name='review_detail'),

    path('category/', CategoryView.as_view(), name='category'),
    path('category/<int:pk>', CategoryView.as_view(), name='category_detail'),
]
