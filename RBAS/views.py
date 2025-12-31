from rest_framework import viewsets, status, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from .models import Property
from .serializers import PropertySerializer, SignUpSerializer
from .permissions import CanCreateProperty, CanUpdateOrDeleteProperty
from django.contrib.auth import authenticate, login, logout
from rest_framework.response import Response



class PropertyViewSet(generics.ListAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [IsAuthenticated]

    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        user = request.user
        role = user.groups.first().name if user.groups.exists() else "No Role"

        # Wrap response
        response.data = {
            "user": {
                "username": user.username,
                "role": role,
            },
            "properties": response.data
        }

        return response


# generics.RetrieveUpdateDestroyAPIView,
class PropertyCreateView(generics.CreateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [IsAuthenticated, CanCreateProperty]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class PropertyModifyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [CanUpdateOrDeleteProperty]
    lookup_field = 'pk'

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class LoginApiView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return Response({"message": "logged in successfully", "redirect": 'properties/'}, status=status.HTTP_200_OK)

        else:
            return Response({"message" : "Invalid Credentials"}, status=status.HTTP_400_BAD_REQUEST)
        
class LogoutApiView(APIView):
    def post(self, request):
        logout(request)

        return Response({"message": "Logged out successfully", "redirect": 'login/'}, status=status.HTTP_200_OK)
    

class SignUpApiView(APIView):
    def post(self, request):
        serializer = SignUpSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "user created successfully", "redirect": 'properties/'}, status=status.HTTP_201_CREATED,)
        
        return Response({"message": "Invalid Credentials"}, status=status.HTTP_400_BAD_REQUEST)

