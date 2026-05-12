from django.urls import path
from .views import  CategoryPostApiView, ProductPostApiView,ProductListApiView,ProductsApiView,CartListApiView,RegisterApiView,LoginApiView,LogoutApiView,UserApiView

urlpatterns = [
   path('products/', ProductListApiView.as_view(), name='product-list'),
   path('product-post/', ProductPostApiView.as_view(), name='product-post'),
   path('category/<int:category_id>/',CategoryPostApiView.as_view(), name='category-list'),
   path('categories/<int:product_id>/',ProductsApiView.as_view(), name='category-post'),
   path('cart/', CartListApiView.as_view(), name='cart-list'),
   path('register/', RegisterApiView.as_view(), name='register'),
   path('login/', LoginApiView.as_view(), name='login'),
   path('logout/', LogoutApiView.as_view(), name='logout'),
   path('user/', UserApiView.as_view(), name='user'),
]