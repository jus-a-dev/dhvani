from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """The project's user model.

    Identical to Django's default for now. It exists from the first migration because
    swapping AUTH_USER_MODEL after tables exist is a painful manual migration; owner
    accounts (roadmap 1.1) will extend this class instead.
    """
