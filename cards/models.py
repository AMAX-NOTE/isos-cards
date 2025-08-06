from django.db import models

# cards/models.py

from django.db import models
# Value of NUM_BOXES defines how many boxes are in the app
# BOXES contains the iterable range use number of boxes
NUM_BOXES = 5
BOXES = range(1, NUM_BOXES + 1)

# Keep track of box number where card sits
class Card(models.Model):
    question = models.CharField(max_length=100)
    answer = models.CharField(max_length=100)
    # models.InterField must contain a number thats within the range
    box = models.IntegerField(
        choices=zip(BOXES, BOXES),
        default=BOXES[0],
    )
    # Contain a timestamp of cards date and time of creation
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question