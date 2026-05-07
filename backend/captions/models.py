from django.db import models


class Caption(models.Model):
    STYLE_CHOICES = [
        ('funny', 'Funny'),
        ('aesthetic', 'Aesthetic'),
        ('attitude', 'Attitude'),
        ('romantic', 'Romantic'),
        ('sad', 'Sad'),
        ('trending', 'Trending'),
    ]
    
    topic = models.CharField(max_length=255)
    style = models.CharField(max_length=50, choices=STYLE_CHOICES)
    generated_text = models.TextField()
    image = models.ImageField(upload_to='captions/%Y/%m/%d/', null=True, blank=True)
    image_description = models.TextField(null=True, blank=True)
    is_favorite = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.topic} - {self.style}"
