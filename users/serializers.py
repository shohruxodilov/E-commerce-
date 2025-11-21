from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password


User = get_user_model()




class RegisterSerializer(serializers.ModelSerializer):
 password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
password2 = serializers.CharField(write_only=True, required=True)


class Meta:
  model = User
fields = ('email', 'full_name', 'password', 'password2', 'role')
extra_kwargs = {'role': {'required': False}}


def validate(self, attrs):
 if attrs.get('password') != attrs.get('password2'):
  raise serializers.ValidationError({"password": "Password fields didn't match."})
 return attrs


def create(self, validated_data):
    validated_data.pop('password2', None)
    password = validated_data.pop('password')
    role = validated_data.get('role', 'customer')
    user = User.objects.create_user(password=password, **validated_data)
    user.role = role
    user.save()
    return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
     model = User
     fields = ('id', 'email', 'full_name', 'role', 'created_at')
     read_only_fields = ('id', 'role', 'created_at')


class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('email', 'full_name')
        read_only_fields = ('email',)