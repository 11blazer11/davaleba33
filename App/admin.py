from django.contrib import admin
from .models import Category, Tag, Product, Review, Brand, ProductImage, Wishlist, OrderItem

admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Product)
admin.site.register(Review)
admin.site.register(Brand)
admin.site.register(ProductImage)
admin.site.register(Wishlist)
admin.site.register(OrderItem)