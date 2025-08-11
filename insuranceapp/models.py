from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Registration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    mobile = models.CharField(max_length=100, null=True, blank=True)
    gender = models.CharField(max_length=100, null=True, blank=True)
    creationdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class Category(models.Model):
    category = models.CharField(max_length=100, null=True, blank=True)
    creationdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.category

class Subcategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    subcategory = models.CharField(max_length=100, null=True, blank=True)
    creationdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subcategory

class Policy(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    register = models.ForeignKey(Registration, on_delete=models.CASCADE, null=True, blank=True)
    subcategory = models.ForeignKey(Subcategory, on_delete=models.CASCADE, null=True, blank=True)
    policyname = models.CharField(max_length=100, null=True, blank=True)
    sum = models.CharField(max_length=100, null=True, blank=True)
    premium = models.CharField(max_length=100, null=True, blank=True)
    tenure = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=100, default="Apply", null=True, blank=True)
    active = models.BooleanField(default=True)
    creationdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.policyname

STATUS = ((1, "Pending"), (2, "Approved"), (3, 'Disapproved'))
class Apply(models.Model):
    policy = models.ForeignKey(Policy, on_delete=models.CASCADE, null=True, blank=True)
    register = models.ForeignKey(Registration, on_delete=models.CASCADE, null=True, blank=True)
    policynumber = models.CharField(max_length=100, null=True, blank=True)
    status = models.IntegerField(choices=STATUS, default=1)
    creationdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.policy.policyname

class Ticket(models.Model):
    register = models.ForeignKey(Registration, on_delete=models.CASCADE, null=True, blank=True)
    subject = models.CharField(max_length=100, null=True, blank=True)
    issue = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=100, default="UnResolved", null=True, blank=True)
    discription = models.CharField(max_length=100, null=True, blank=True)
    creationdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject

class Trackinghistory(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, null=True, blank=True)
    remark = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=100, default="UnResolved", null=True, blank=True)
    time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.status

