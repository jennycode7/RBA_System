from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PropertyViewSet, PropertyModifyView, PropertyCreateView, SignUpApiView, LoginApiView, LogoutApiView
# from .views import PropertyViewSet, SignUpApiView, LoginApiView, LogoutApiView, PropertyModifyView, PropertyCreateView


urlpatterns = [
    path('properties/', PropertyViewSet.as_view(), name='viewset'),
    path('create_property/', PropertyCreateView.as_view(), name='crud'),
    path('properties/<int:pk>/', PropertyModifyView.as_view(), name='modify_property'),
    path('signup/', SignUpApiView.as_view(), name='signup'),
    path('login/', LoginApiView.as_view(), name='login'),
    path('logout/', LogoutApiView.as_view(), name='logout'),
]