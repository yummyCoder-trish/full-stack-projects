from rest_framework import serializers
from ..models import ClubUserModel


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClubUserModel
        fields = '__all__'