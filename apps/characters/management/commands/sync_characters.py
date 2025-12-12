from django.core.management.base import BaseCommand
from apps.characters.models import Character
from apps.characters.services.rick_and_morty_client import fetch_all_characters
from django.db import transaction


class Command(BaseCommand):
    help = "Sincroniza personajes desde la API de Rick & Morty a la base de datos local."

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Iniciando sincronización de personajes..."))

        created_count = 0
        updated_count = 0

        with transaction.atomic():
            for item in fetch_all_characters():
                external_id = item["id"]
                defaults = {
                    "name": item.get("name", ""),
                    "status": item.get("status", ""),
                    "species": item.get("species", ""),
                    "type": item.get("type", ""),
                    "gender": item.get("gender", ""),
                    "origin_name": (item.get("origin") or {}).get("name", ""),
                    "location_name": (item.get("location") or {}).get("name", ""),
                    "image": item.get("image", ""),
                }

                obj, created = Character.objects.update_or_create(
                    external_id=external_id,
                    defaults=defaults,
                )

                if created:
                    created_count += 1
                else:
                    updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Sincronización completada. Creados: {created_count}, Actualizados: {updated_count}"
            )
        )