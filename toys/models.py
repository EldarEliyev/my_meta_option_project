from django.db import models


class Toy(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        ordering = ['-created_at',  'name']

    indexes = [
        models.Index(fields=["name"],  name="toy_idx"),
        models.Index(fields=["description"],  name="toy_description_idx")

    ]

    constraints = [
        models.UniqueConstraint(
            fields=["name",  "description"],
            name="unique_toy_name_description"
        )
    ]


    verbose_name = "Toy"
    verbose_name_plural = "Toys"

    def __str__(self):
        return self.name