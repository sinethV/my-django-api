from django.db import models

class Poll(models.Model):
    question = models.CharField(max_length=255)

    def __str__(self):
        return self.question
