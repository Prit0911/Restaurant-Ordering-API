from django.db import models
from django.conf import settings

class Restaurant(models.Model):
	owner = models.OneToOneField(
		settings.AUTH_USER_MODEL,
		on_delete = models.CASCADE,
		related_name = 'restaurant',
	)

	name = models.CharField(max_length=255)

	description = models.TextField(blank=True)

	logo = models.ImageField(
		upload_to = "restaurants/logos/",
		blank=True,
		null=True,
	)

	cover_image = models.ImageField(
		upload_to = 'restaurants/covers/',
		blank=True,
		null=True,
	)

	phone = models.CharField(max_length=15)

	email = models.EmailField()

	address = models.TextField()

	city = models.CharField(max_length=100)

	state = models.CharField(max_length=100)

	country = models.CharField(max_length=100)

	zipcode = models.CharField(max_length=10)

	opening_time = models.TimeField()

	closing_time = models.TimeField()

	is_open = models.BooleanField(default=True)

	created_at = models.DateTimeField(auto_now_add=True)

	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['name']
		verbose_name = "Restaurant"
		verbose_name_plural = "Restaurants"

	def __str__(self):
		return self.name
