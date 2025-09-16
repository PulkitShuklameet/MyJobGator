from django.db import models
from django.contrib.auth.hashers import make_password


class Signup(models.Model):
    enrollmentno = models.IntegerField(unique=True)
    name = models.CharField(max_length=200)
    fathersname = models.CharField(max_length=250)
    mothersname = models.CharField(max_length=200)
    gender = models.CharField(max_length=250)
    Course = models.CharField(max_length=50)
    Courseyear = models.IntegerField()
    email = models.EmailField(max_length=50, unique=True)
    addresses = models.TextField(max_length=500)
    branchname = models.CharField(max_length=250)
    contact = models.BigIntegerField()
    passwords = models.CharField(max_length=128,null=True, blank=True) 


class contact(models.Model):
    yourname=models.CharField(max_length=120)
    yourcontact=models.IntegerField()
    email=models.EmailField(max_length=50)
    address =models.TextField()

    # def save(self, *args, **kwargs):
    #     if self.name:
    #         self.name = self.name.title()

    #     if self.email:
    #         self.email = self.email.lower()

    #     if self.passwords and not self.passwords.startswith('pbkdf2_'):
    #         self.passwords = make_password(self.passwords)

    #     super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.enrollmentno})"


class Login(models.Model):
    email = models.EmailField(max_length=200)
    passwords = models.CharField(max_length=128)
    remember = models.CharField(max_length=500, blank=True)

    def __str__(self):
        return f"Login ({self.email})"
    
