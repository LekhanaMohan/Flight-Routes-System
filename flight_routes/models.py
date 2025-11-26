from django.db import models

class Airport(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f"{self.code}" if not self.name else f"{self.code} - {self.name}"


class Route(models.Model):
    POSITION_CHOICES = (
        ('left', 'Left'),
        ('right', 'Right'),
    )

    origin = models.ForeignKey(Airport, related_name='outgoing_routes', on_delete=models.CASCADE)
    destination = models.ForeignKey(Airport, on_delete=models.CASCADE)
    position = models.CharField(max_length=10, choices=POSITION_CHOICES)
    duration = models.FloatField()

    class Meta:
        unique_together = (('origin', 'position'),)
        # Prevents duplicate routes (e.g., two 'Left' routes from one origin).

    def __str__(self):
        return f"{self.origin} → {self.destination} ({self.position}, {self.duration} km)"

