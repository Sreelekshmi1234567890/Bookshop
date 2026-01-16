from django.db import models

# Create your models here.
class CategoryDB(models.Model):
    Category_Name = models.CharField(max_length=50,null=True,blank=True)
    Description = models.TextField(null=True, blank=True)
    Cover_Image = models.ImageField(upload_to="Categories", null=True,blank=True)

class BookDB(models.Model):
    Book_Title = models.CharField(max_length=50,null=True,blank=True)
    Author_Name = models.CharField(max_length=50,null=True,blank=True)
    Book_Category =  models.CharField(max_length=50,null=True,blank=True)
    Book_Price = models.PositiveIntegerField()
    Publisher_Name =models.CharField(max_length=50,null=True,blank=True)
    Book_Description =models.TextField(null=True, blank=True)
    Book_Image =models.ImageField(upload_to="Categories", null=True,blank=True)





