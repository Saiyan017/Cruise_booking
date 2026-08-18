from django.db import models


class Cruise(models.Model):

    cruise_line = models.CharField(max_length=200)

    ship = models.CharField(max_length=200)

    destination = models.CharField(max_length=200)

    nights = models.IntegerField()

    adult_fare = models.IntegerField()

    capacity = models.IntegerField()


    def __str__(self):
        return self.cruise_line
    

class Booking(models.Model):

    cruise = models.ForeignKey(
        Cruise,
        on_delete=models.CASCADE,
        related_name="bookings"
    )

    adults = models.PositiveIntegerField(
        default=1
    )

    children = models.PositiveIntegerField(
        default=0
    )

    total_passengers = models.PositiveIntegerField(
        default=1
    )

    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.cruise.ship} - {self.total_passengers}"
    
    
class Promotion(models.Model):

    code = models.CharField(
        max_length=50,
        unique=True
    )

    type = models.CharField(
        max_length=20
    )

    value = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    valid_from = models.DateTimeField()

    valid_to = models.DateTimeField()

    max_uses = models.PositiveIntegerField(
        default=1
    )

    per_customer = models.PositiveIntegerField(
        default=1
    )

    min_spend = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    def __str__(self):
        return self.code
    
class PromotionUsage(models.Model):

    promotion = models.ForeignKey(
        Promotion,
        on_delete=models.CASCADE,
        related_name="usages"
    )

    customer = models.ForeignKey(
        "auth.User",
        on_delete=models.CASCADE
    )

    booking = models.ForeignKey(
        "Booking",
        on_delete=models.CASCADE
    )

    used_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.customer} - "
            f"{self.promotion.code}"
        )