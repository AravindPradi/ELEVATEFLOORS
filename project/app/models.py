from django.db import models

class Services(models.Model):
    name = models.CharField(max_length=100,blank=True)
    desc = models.TextField()
    img = models.ImageField(upload_to='services/',null=True,blank=True)
    img1 = models.ImageField(upload_to='services/',null=True,blank=True)

    def __str__(self):
        return self.name



class Blog(models.Model):
    name = models.CharField(max_length=100,blank=True)
    tagline = models.CharField(max_length=250,blank=True)
    desc = models.TextField()
    img = models.ImageField(upload_to='blog/',null=True)

    def __str__(self):
        return self.name
    

class Gallery(models.Model):
    name = models.CharField(max_length=200,blank=True)
    img = models.ImageField(upload_to='gallery/',null=True)
    


    def __str__(self):
        return self.name

  

class Client(models.Model):
    name = models.CharField(max_length=200,null=True) 
    img = models.ImageField(upload_to='clients/',null=True,blank=True)

    def __str__(self):
        return self.name
    


class Faq(models.Model):
    question = models.TextField()
    answer = models.TextField()

    def __str__(self):
        return self.question
    

class Enquiry(models.Model):
    name = models.CharField(max_length=200)
    mail = models.CharField(max_length=100)
    message = models.TextField()


    def __str__(self):
        return self.name