from django.db import models


class Category(models.Model):
    name=models.CharField(max_length=50)
    description=models.TextField(null=True)
    
    def __str__(self):
        return self.name
    
class Participant(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(unique=True)


    def __str__(self):
        return self.name



class Event(models.Model):


    name=models.CharField(max_length=50)
    description=models.TextField(null=True)
    create_date = models.DateField(auto_now_add=True)
    start_date=models.DateField(auto_now=False, auto_now_add=False)
    time=models.TimeField()
    location=models.TextField(max_length=50)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name="reverse_category")
    participant=models.ManyToManyField(Participant,related_name="reverse_participant")


    def __str__(self):
        return self.name

    









