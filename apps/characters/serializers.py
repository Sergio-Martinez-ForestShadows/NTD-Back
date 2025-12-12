from rest_framework import serializers
from .models import Character


class CharacterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Character
        # Incluimos el id interno y el external_id de la API
        fields = [
            "id",
            "external_id",
            "name",
            "status",
            "species",
            "type",
            "gender",
            "origin_name",
            "location_name",
            "image",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]
