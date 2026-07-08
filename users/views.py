from django.shortcuts import render
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import User

from .serializers import (
	UserRegistrationSerializer,
	UserSerializer,
	UpdateProfileSerializer,
	ChangePasswordSerializer,
)

class UserRegistrationView(generics.CreateAPIView):

	queryset = User.objects.all()
	serializer_class = UserRegistrationSerializer
	permission_classes = [permissions.AllowAny]


class UserProfileView(generics.RetrieveUpdateAPIView):
	permission_classes = [permissions.IsAuthenticated]

	def get_object(self):
		return self.request.user

	def get_serializer_class(self):
		if self.request.method in ['PUT', 'PATCH']:
			return UpdateProfileSerializer

		return UserSerializer

class ChangePasswordView(generics.GenericAPIView):
	serializer_class = ChangePasswordSerializer
	permission_classes = [permissions.IsAuthenticated]

	def post(self, request):
		serializer = self.get_serializer(
			data = request.data,
			context = {'request':request},
		)

		serializer.is_valid(raise_exception=True)
		serializer.save()

		return Response(
			{
				'message': "Password changed successfully"
			},
			status = status.HTTP_200_OK,
		)
