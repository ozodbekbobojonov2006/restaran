from django.db.migrations import serializer
from django.shortcuts import render
from rest_framework import status,serializers,permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Product, Category, Cart, User
from .serializers import  CategoryPostSerializers, ProductSerializer, ProductPostSerilSerializer,CartSerializer,UserSerializer,OrderSerializer,Registerserializers
from django.contrib.auth import authenticate,login,logout
from django.db.models import Sum
from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView, ListCreateAPIView, RetrieveUpdateAPIView

# class ProductListApiView(APIView):
#     def get(self, request,  format=None):
#         products =  Product.objects.annotate(total_sold=Sum('orderitem__quantity')).order_by('-total_sold')[:5]
#         serializer = ProductSerializer(products, many=True)
class ProductListApiView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class UserApiView(CreateAPIView):
    quaryset = User.objects.all()
    serializer_class = UserSerializer

class CartListApiView(APIView):
    def get(self, request, format=None):
        cart = Cart.objects.all()
        serializer = CartSerializer(cart, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductPostApiView(APIView):
    def post(self, request, format=None):
        serializer = ProductPostSerilSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class CategoryPostApiView(APIView):
    def get(self, request, format=None):
        categories = Product.objects.all()
        serializer = CategoryPostSerializers(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, cat_range):
        categories = Product.objects.all()
        serializer = CategoryPostSerializers(categories, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request, cat_range):
        categories = Product.objects.filter(category__id=cat_range)
        serializer = CategoryPostSerializers(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, cat_range):
        categories = Product.objects.filter(category__id=cat_range)
        serializer = CategoryPostSerializers(categories, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, category_id, format=None):
        categories = Category.objects.filter(id=category_id).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)




class ProductsApiView(APIView):
    def put(self, request,product_id,format=None):
        products = Product.objects.filter(id=product_id)
        serializer = ProductSerializer(products, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request,product_id,format=None):
        products = Product.objects.filter(id=product_id)
        products.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class RegisterApiView(APIView):
    def post(self, request):
        serializer = Registerserializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'messages':"Royhatdan otdingiz"},serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginApiView(APIView):
    def post(self, request):
        username = request.data.get('username', None)
        password = request.data.get('password', None)

        user=authenticate(username=username, password=password)
        if user:
            login(request, user)
            return Response({"message": "Kirdingiz!!!"}, status=status.HTTP_200_OK)
        return Response({"message": "Xatolik!!"}, status=status.HTTP_400_BAD_REQUEST)

class LogoutApiView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    def post(self, request):
        logout(request)
        return Response({"message": "Chiqdingiz"}, status=status.HTTP_200_OK)