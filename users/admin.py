from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
	list_display = (
		"id",
		"email",
		"username",
		"first_name",
		"last_name",
		"is_customer",
		"is_restaurant_owner",
		"is_delivery_partner",
		"is_staff",
		"is_active",
	)

	list_filter = (
		"is_customer",
		"is_restaurant_owner",
		"is_delivery_partner",
		"is_staff",
		"is_active",
		"is_superuser",
	)

	search_fields = (
		"email",
		"username",
		"first_name",
		"last_name",
	)

	ordering = ('email',)

	readonly_fields = (
		"date_joined",
		"updated_at",
		"last_login",
	)

	fieldsets = (
		(
			"Authentication",
			{
				"fields":(
					"email",
					"username",
					"password",
				)

			},
		),
		(
			"Personal Information",
			{
				"fields":(
					"first_name",
					"last_name",
					"phone_number",
					"profile_image",
				)

			},
		),
		(
			"Roles",
			{
				"fields": (
					"is_customer",
					"is_restaurant_owner",
					"is_delivery_partner",
				)
			},
		),
		(
			"Permissions", 
			{
				"fields": (
					"is_active",
					"is_staff",
					"is_superuser",
					"groups",
					"user_permissions",
				)
			},
		),
		(
			"Important Dates",
			{
				"fields" : (
					"last_login",
					"date_joined",
					"updated_at",
				)
			},
		),
	)

	add_fieldsets = (
		(
			None,
			{
				"classes" : ('wide',),
				"fields":(
					"email",
					"username",
					"password1",
					"password2",
					"is_customer",
					"is_restaurant_owner",
					"is_staff",
					"is_active",
				),
			},
		),
	)