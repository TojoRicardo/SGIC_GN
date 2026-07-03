"""
Serializers for authentication app
"""
from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Gendarmerie, Grade, Role

User = get_user_model()


class GendarmerieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gendarmerie
        fields = '__all__'


class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = '__all__'


class RoleSerializer(serializers.ModelSerializer):
    nom_display = serializers.CharField(source='get_nom_display', read_only=True)
    
    class Meta:
        model = Role
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    grade_detail = GradeSerializer(source='grade', read_only=True)
    role_detail = RoleSerializer(source='role', read_only=True)
    gendarmerie_detail = GendarmerieSerializer(source='gendarmerie', read_only=True)
    full_name = serializers.CharField(source='get_full_name', read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name', 'full_name',
            'matricule', 'grade', 'grade_detail', 'role', 'role_detail',
            'gendarmerie', 'gendarmerie_detail', 'telephone', 'photo',
            'is_active', 'is_active_duty', 'date_entree_service',
            'date_joined', 'last_login'
        ]
        read_only_fields = ['date_joined', 'last_login']
        extra_kwargs = {'password': {'write_only': True}}


class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    password_confirm = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    
    class Meta:
        model = User
        fields = [
            'username', 'email', 'password', 'password_confirm',
            'first_name', 'last_name', 'matricule', 'grade',
            'role', 'gendarmerie', 'telephone', 'photo'
        ]
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({"password": "Les mots de passe ne correspondent pas."})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

