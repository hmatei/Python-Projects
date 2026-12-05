from django.db import models

# Creates model of University Campus
class UniversityCampus(models.Model):
    campus_name = models.CharField(max_length=60, default="", blank=True, null=False)
    state = models.CharField(max_length=2, default="", blank=True, null=False)
    campus_id = models.IntegerField(default=0)

    # Creates model manager
    object = models.Manager()

    # Displays the campus name and state
    def __str__(self):
        display_campus = '{0.campus_name}: {0.state}'
        return display_campus.format(self)

    # Removes added 's' from the model name
    class Meta:
        verbose_name_plural = "University Campus"
