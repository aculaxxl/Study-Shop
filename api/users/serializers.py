from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, get_user_model
from api.profiles.serializers import ProfileSerializer

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username = validated_data["username"],
            email = validated_data['email'],
            password = validated_data["password"]
        )
        return user
    
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only = True)

    def validate(self, data):
        email = data.get("email")
        password = data.get("password")
        if email is None or password is None:
            raise serializers.ValidationError("Email і пароль є необхідними для заповнення")
        
        try:
            user_obj = User.objects.get(email = email)
            username = user_obj.username
        except User.DoesNotExist:
            raise serializers.ValidationError("Невірний Email або пароль")

        user = authenticate(username = username, password = password)
        if not user:
            raise serializers.ValidationError("Невірний email або пароль")
        
        data['user'] = user
        return data

class MeSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer(read_only = True)
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'profile']