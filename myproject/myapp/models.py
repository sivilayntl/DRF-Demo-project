from django.db import models
#ຂັ້ນຕອນທີ1
# Create your models here.
class Book(models.Model):
    titel = models.CharField(max_length=100)
    description = models.TextField()
    published_at = models.DateField()
    image = models.ImageField(upload_to='book_image', null=True, blank=True)
    
    def __str__(self):
        return self.titel
class BookImage(models.Model):
    image = models.ImageField(upload_to='book_image', null=True, blank=True)
    book = models.ForeignKey(Book, related_name='images', on_delete=models.CASCADE)