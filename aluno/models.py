from django.db import models

class Topic(models.Model):
    """Topico para sqllite3"""

    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Devolve uma representação em string do modelo"""
        return self.text

class Entrada(models.Model):         
    """Entrada invidual para um topico"""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta: 
        verbose_name_plural = 'entradas'

    def __str__(self):

        return f"{self.text[:50]}..." 