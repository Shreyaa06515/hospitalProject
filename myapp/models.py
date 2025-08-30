from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=20)
    subject= models.CharField(max_length=20)
    email= models.EmailField()
    message= models.CharField(max_length=100)

class Testimonial(models.Model):
    name=models.CharField(max_length=20)
    image= models.ImageField(upload_to='image')
    detail= models.CharField(max_length=200)
    profession= models.CharField(max_length=100)

class Service(models.Model):
    image=models.ImageField(upload_to='service/')
    service=models.CharField(max_length=20)
    detail=models.CharField(max_length=200)

class Doctor(models.Model):
    image = models.ImageField(upload_to='image')
    name = models.CharField(max_length=20)
    specialist = models.CharField(max_length=20)
    detail = (models.CharField(max_length=200))

class Blog(models.Model):
    image = models.ImageField(upload_to='image')
    about = models.CharField(max_length=20)
    detail = models.CharField(max_length=200)
    smallimage = models.ImageField(upload_to='image')
    name = models.CharField(max_length=20)

class Price(models.Model):
    image = models.ImageField(upload_to='image')
    program = models.CharField(max_length=20)
    price = models.CharField(max_length=20)
    description = models.CharField(max_length=200)

class Appointment(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    date = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    contact =models.CharField(max_length=10)

class Review(models.Model):
 img = models.ImageField(upload_to='image/')
text = models.CharField(max_length=150)
name = models.CharField(max_length=30)
profession = models.CharField(max_length=15)

class Blogdetail(models.Model):
 i = models.ImageField(upload_to='image/')
h = models.CharField(max_length=50)
t1 = models.CharField(max_length=100)
t2 = models.CharField(max_length=100)
t3 = models.CharField(max_length=100)
pb = models.CharField(max_length=30)
i2 = models.ImageField(upload_to='image/')

class Newsletter(models.Model):
 email = models.EmailField()

class Prescription(models.Model):
 p = models.CharField(max_length=1000)
name = models.CharField(max_length=30)
email = models.EmailField()
date = models.CharField(max_length=10)
time = models.CharField(max_length=10)
contact = models.CharField(max_length=20)

class Sign_up(models.Model):
    dname = models.CharField(max_length=20)
    demail = models.EmailField()
    dpassword = models.CharField(max_length=15)

class Sign(models.Model):
    name = models.CharField(max_length=20)
    email = models.EmailField()
    password = models.CharField(max_length=15)

