from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.contrib.auth.models import Group, Permission

@receiver(post_migrate)
def create_roles(sender, **kwargs):
    if sender.label != 'RBAS':  
        return

    # Create groups safely
    admin_group, _ = Group.objects.get_or_create(name='Admin')
    host_group, _ = Group.objects.get_or_create(name='Host')
    user_group, _ = Group.objects.get_or_create(name='User')

    # Load permissions for Property model
    perms = Permission.objects.filter(
        content_type__app_label='RBAS',
        content_type__model='property'
    )

    add = perms.filter(codename='add_property').first()
    change = perms.filter(codename='change_property').first()
    delete = perms.filter(codename='delete_property').first()
    view = perms.filter(codename='view_property').first()

    # Avoid None values in assignment
    property_perms = [p for p in [add, change, delete, view] if p]

    # Assign permissions (EXTEND, don't overwrite)
    admin_group.permissions.add(*property_perms)
    host_group.permissions.add(add, change, view)
    user_group.permissions.add(view)





# from django.contrib.auth.models import Group, Permission

# # Create roles
# admin_role = Group.objects.create(name="Admin")
# host_role = Group.objects.create(name="Host")
# user_role = Group.objects.create(name="User")

# # Get all permissions for Property model
# add_perm = Permission.objects.get(codename='add_property')
# change_perm = Permission.objects.get(codename='change_property')
# delete_perm = Permission.objects.get(codename='delete_property')
# view_perm = Permission.objects.get(codename='view_property')

# # Assign permissions
# admin_role.permissions.set([add_perm, change_perm, delete_perm, view_perm])
# host_role.permissions.set([add_perm, change_perm, view_perm])
# user_role.permissions.set([view_perm])
