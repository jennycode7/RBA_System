from rest_framework.permissions import BasePermission, SAFE_METHODS

class PropertyPermission(BasePermission):

    def deny(self, request, message=None):
        self.custom_message = message
        return False

    def has_permission(self, request, view):
        user = request.user
        
        if not user.is_authenticated:
            return False

        # SUPERUSER — always allow
        if user.is_superuser:
            return True
        
        # ADMIN — full CRUD
        if user.groups.filter(name='Admin').exists():
            return True

        # HOST — add, update, but NOT delete
        if user.groups.filter(name='Host').exists():
            if request.method in ['POST', 'PUT', 'PATCH']:
                return True
            return False

        # USER — only view
        if user.groups.filter(name='User').exists():
            if request.method in SAFE_METHODS:
                return True 
        return False
