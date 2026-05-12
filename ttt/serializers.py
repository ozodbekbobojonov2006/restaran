from rest_framework import serializers
from .models import Product, Category, Cart,User,Order



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['phone_number','password', 'email', 'full_name']


class UserRegisterSerializer(serializers.Serializer):
    phone_number = serializers.IntegerField()
    password = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    full_name = serializers.CharField(max_length=100)

# 2. Swagger uchun 'data' kalitini o'rab beruvchi serializer
class DataWrapperSerializer(serializers.Serializer):
    data = UserRegisterSerializer()


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']

class Registerserializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['phone_number','password', 'email', 'full_name']

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    aloo=serializers.SerializerMethodField()
    def get_aloo(self, obj):
        return (tag.name for tag in obj.tags.all())

    class Meta:
        model = Product
        fields =['id','name','price','description', 'category', 'aloo']


class ProductPostSerilSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'



class CategoryPostSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class CartSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    order = OrderSerializer()
    class Meta:
        model = Cart
        fields = '__all__'