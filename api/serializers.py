from rest_framework import serializers
from .models import Product, Certification, GalleryImage, GalleryVideo, Profile, Origin


class OriginSerializer(serializers.ModelSerializer):
    class Meta:
        model = Origin
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):
    image_file = serializers.ImageField(source='image', required=False, allow_null=True)

    class Meta:
        model = Product
        fields = ('id', 'product_name', 'product_origin', 'altitude', 'process', 'flavor_notes', 'description', 'image_file', 'created_at')


class CertificationSerializer(serializers.ModelSerializer):
    image_file = serializers.ImageField(source='image', required=False, allow_null=True)

    class Meta:
        model = Certification
        fields = ('id', 'name', 'description', 'image_file')


class GalleryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryImage
        fields = '__all__'


class GalleryVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryVideo
        fields = '__all__'


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
