from django.shortcuts import render

from rest_framework import viewsets, filters
from rest_framework.permissions import AllowAny
from .models import Character
from .serializers import CharacterSerializer


class CharacterViewSet(viewsets.ModelViewSet):
    """
    CRUD completo para personajes.
    GET /characters/
    GET /characters/{id}/
    POST /characters/
    PUT /characters/{id}/
    PATCH /characters/{id}/
    DELETE /characters/{id}/
    """
    queryset = Character.objects.all()
    serializer_class = CharacterSerializer
    permission_classes = [AllowAny]

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "species", "status", "gender", "origin_name", "location_name"]
    ordering_fields = ["id", "name", "created_at"]
    ordering = ["id"]



