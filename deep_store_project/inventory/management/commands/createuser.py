from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from django.db import IntegrityError
import getpass

User = get_user_model()

class Command(BaseCommand):
    help = "Create a user interactively or via flags. Use --superuser to create a superuser."

    def add_arguments(self, parser):
        parser.add_argument("--username", "-u", help="Username for the new user")
        parser.add_argument("--email", "-e", help="Email for the new user")
        parser.add_argument("--password", "-p", help="Password for the new user (use carefully)")
        parser.add_argument("--superuser", action="store_true", help="Create a superuser")

    def handle(self, *args, **options):
        username = options.get("username") or input("Username: ").strip()
        email = options.get("email") or input("Email (optional): ").strip()
        password = options.get("password")

        if not username:
            raise CommandError("Username is required.")

        if not password:
            # prompt for password securely
            while True:
                password = getpass.getpass("Password: ")
                password2 = getpass.getpass("Password (again): ")
                if password != password2:
                    self.stdout.write(self.style.ERROR("Passwords do not match. Try again."))
                    continue
                if not password:
                    self.stdout.write(self.style.ERROR("Empty password is not allowed. Try again."))
                    continue
                break

        try:
            if options.get("superuser"):
                user = User.objects.create_superuser(username=username, email=email or "", password=password)
            else:
                user = User.objects.create_user(username=username, email=email or "", password=password)
        except IntegrityError as e:
            raise CommandError(f"Could not create user: {e}")

        self.stdout.write(self.style.SUCCESS(f"User '{username}' created successfully."))
