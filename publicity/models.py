from django.db import models


class College(models.Model):
    STATUS_CHOICES = [("Pending", "Pending"), ("Confirmed", "Confirmed")]

    name = models.CharField(max_length=200)
    students = models.PositiveIntegerField(default=0)
    contact_person = models.CharField(max_length=120, blank=True)
    contact_number = models.CharField(max_length=15, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"{self.name} ({self.students})"

    def as_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "count": self.students,
            "person": self.contact_person,
            "phone": self.contact_number,
            "status": self.status,
        }
