
from django.db import models
from django.contrib.auth.base_user import BaseUserManager

# Create your models here.


class UserManager(BaseUserManager):

    def create_user(self, phone, password=None, **Extra_feilds):
        if not phone:
            raise ValueError('Phone Number is required')
        Extra_feilds.setdefault("is_staff", False)
        Extra_feilds.setdefault('is_superuser', False)
        user = self.model(phone=phone, **Extra_feilds)
