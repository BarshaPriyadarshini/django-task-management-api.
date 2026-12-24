from django.shortcuts import render

from rest_framework import generics, viewsets
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated
)

from .models import Task
from .serializers import (
    TaskSerializer,
    RegisterSerializer
)


class RegisterView(generics.CreateAPIView):

    queryset = Task.objects.none()

    serializer_class = RegisterSerializer

    permission_classes = [AllowAny]


class TaskViewSet(viewsets.ModelViewSet):

    serializer_class = TaskSerializer

    permission_classes = [IsAuthenticated]

    filterset_fields = ['status']

    search_fields = ['title', 'description']

    def get_queryset(self):

        return Task.objects.filter(
            user=self.request.user
        ).order_by('-created_at')

    def perform_create(self, serializer):

        serializer.save(user=self.request.user)