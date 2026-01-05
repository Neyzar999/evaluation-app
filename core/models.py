from django.db import models

class Evaluation(models.Model):
    showcase_name = models.CharField(max_length=200)
    # participant_name line is DELETED
    category = models.CharField(max_length=100)
    date = models.DateField()
    comments = models.TextField(blank=True)
    
    # Scores
    creativity_score = models.IntegerField(default=0)
    technical_score = models.IntegerField(default=0)
    presentation_score = models.IntegerField(default=0)
    impact_score = models.IntegerField(default=0)
    execution_score = models.IntegerField(default=0)

    def __str__(self):
        return self.showcase_name