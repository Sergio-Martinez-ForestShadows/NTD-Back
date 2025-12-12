from django.core.management.base import BaseCommand
from django.db import transaction
from apps.characters.models import Character
from apps.characters.services.rick_and_morty_client import fetch_all_characters

BATCH_SIZE = 200

class Command(BaseCommand):
    help = "Sync characters from the Rick & Morty API to the database."

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Initiating character synchronization..."))

        buffer = []
        total = 0

        # Importante: evita el costo de savepoints por cada update_or_create
        with transaction.atomic(savepoint=False):
            for item in fetch_all_characters():
                buffer.append(Character(
                    external_id=item["id"],
                    name=item.get("name", ""),
                    status=item.get("status", ""),
                    species=item.get("species", ""),
                    type=item.get("type", ""),
                    gender=item.get("gender", ""),
                    origin_name=(item.get("origin") or {}).get("name", ""),
                    location_name=(item.get("location") or {}).get("name", ""),
                    image=item.get("image", ""),
                ))

                if len(buffer) >= BATCH_SIZE:
                    total += self._flush(buffer)
                    buffer.clear()
                    self.stdout.write(f"Synced: {total}")

            if buffer:
                total += self._flush(buffer)
                self.stdout.write(f"Synced: {total}")

        self.stdout.write(self.style.SUCCESS(f"Synchronization complete. Total synced: {total}"))

    def _flush(self, objs):
        """
        Inserta en lote y actualiza si ya existe external_id (Postgres).
        """
        Character.objects.bulk_create(
            objs,
            batch_size=BATCH_SIZE,
            update_conflicts=True,
            unique_fields=["external_id"],
            update_fields=[
                "name",
                "status",
                "species",
                "type",
                "gender",
                "origin_name",
                "location_name",
                "image",
            ],
        )
        return len(objs)
