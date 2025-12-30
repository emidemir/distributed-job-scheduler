# ========== DRF IMPORTS ==========
from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        # https://www.geeksforgeeks.org/python/python-getattr-method/
        # https://stackoverflow.com/a/45386984/17799171
        return getattr(obj, view.user_lookup_kwarg) == request.user