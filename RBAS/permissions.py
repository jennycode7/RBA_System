from rest_framework.permissions import BasePermission, SAFE_METHODS
from rest_framework.exceptions import PermissionDenied

from rest_framework.permissions import BasePermission

class CanCreateProperty(BasePermission):
    message = "You are not allowed to create a property."

    def has_permission(self, request, view):
        return request.user.has_perm("RBAS.add_property")



class CanUpdateOrDeleteProperty(BasePermission):
    message = "You do not have permission to modify this property."

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        

        if request.method in SAFE_METHODS:
            return True

        if request.method in ["PUT", "PATCH"]:
            return request.user.has_perm("RBAS.change_property")

        elif request.method == "DELETE":
            return request.user.has_perm("RBAS.delete_property")
        
        # print("print this here")
        # print("METHOD:", request.method)
        # print("USER PERMS:", request.user.get_all_permissions())

        return False

    def has_object_permission(self, request, view, obj):
        if request.user.groups.filter(name="Admin").exists():
            return True
        return obj.owner == request.user
