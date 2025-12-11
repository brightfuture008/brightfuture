from django.core.management.base import BaseCommand
import csv
from pathlib import Path
from applications.models import Region, District

class Command(BaseCommand):
    help = "Load Tanzania regions and districts from CSV. CSV columns: Region,District"

    def add_arguments(self, parser):
        parser.add_argument('csvfile', nargs='?', type=str, default='data/tz_locations.csv')

    def handle(self, *args, **options):
        csvpath = Path(options['csvfile'])
        if not csvpath.exists():
            self.stdout.write(self.style.ERROR(f"{csvpath} not found"))
            return

        created_regions = 0
        created_districts = 0
        with csvpath.open(newline='', encoding='utf-8') as fh:
            reader = csv.reader(fh)
            for row in reader:
                if not row: 
                    continue
                # skip header if present
                if row[0].strip().lower() == 'region':
                    continue
                region_name = row[0].strip()
                district_name = row[1].strip() if len(row) > 1 else ''
                if not region_name:
                    continue
                region, r_created = Region.objects.get_or_create(name=region_name)
                if r_created:
                    created_regions += 1
                if district_name:
                    d, d_created = District.objects.get_or_create(region=region, name=district_name)
                    if d_created:
                        created_districts += 1

        self.stdout.write(self.style.SUCCESS(f"Regions created: {created_regions}, Districts created: {created_districts}"))