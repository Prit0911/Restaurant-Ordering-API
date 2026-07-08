from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsCustomer(BasePermission):

	message = "Only customers can perform this action"

	def has_permission(self, request, view):
		return {
			request.user.is_authenticated and
			request.user.is_customer
		}

class IsRestaurantOwner(BasePermission):
	message = "Only restaurant owners can perform this action"

	def has_permission(self, request, view):
		return {
			request.user.is_authenticated and
			request.user.is_restaurant_owner
		}

class IsDeliveryPartner(BasePermission):
	message = "Only delivery partners can perform this action"

	def has_permission(self, request, view):
		return {
			request.user.is_authenticated and
			request.user.is_delivery_partner
		}

class IsOwnerOrReadOnly(BasePermission):
    """
    Allow owners to edit their own resources.
    Supports Restaurant and Category.
    """

    message = "You do not have permission to modify this resource."

    def has_object_permission(self, request, view, obj):

        if request.method in SAFE_METHODS:
            return True

        if hasattr(obj, "owner"):
            return obj.owner == request.user

        if hasattr(obj, "restaurant"):
            return obj.restaurant.owner == request.user

        return False

class IsAdmin(BasePermission):
	message = "Admin access required"

	def has_permission(self, request, view):
		return (
			request.user.is_authenticated and
			request.user.is_staff
		)

