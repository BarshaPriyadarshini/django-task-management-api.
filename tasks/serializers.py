from rest_framework import serializers
from .models import Task
from django.contrib.auth.models import User


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task

        fields = [
            'id',
            'title',
            'description',
            'status',
            'created_at',
            'updated_at',
            'user',
        ]

        read_only_fields = [
            'id',
            'user',
            'created_at',
            'updated_at',
        ]