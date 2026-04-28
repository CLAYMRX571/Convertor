from django.db import models

class WordFile(models.Model):
    file = models.FileField(upload_to="word_files/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name