from django.core.management.base import BaseCommand

from marketplace.services import open_due


class Command(BaseCommand):
    help = "Open sealed tenders whose deadline has passed."

    def handle(self, *args, **options):
        opened = open_due()
        if opened:
            self.stdout.write("Opened " + ", ".join(opened))
        else:
            self.stdout.write("No tenders due.")
