from django.db import models
from django.contrib.auth.models import User

class Entry(models.Model):
    entry_title = models.CharField(max_length=500)
    entry_image = models.FileField()
    entry_text = models.TextField()
    entry_date = models.DateTimeField(auto_now=False,auto_now_add=True,null=True,blank=True)
    entry_author = models.ForeignKey(User,null=True,blank=True,on_delete=models.CASCADE)
    entry_email = models.EmailField()
    
    class Meta:

        ordering = ['-entry_date']
    def __str__(self):
        return self.entry_title