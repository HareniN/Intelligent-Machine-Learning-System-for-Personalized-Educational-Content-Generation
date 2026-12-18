from functools import wraps
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect


def role_required(*allowed_roles):
    """Restrict view access strictly to users whose role is in allowed_roles."""

    def decorator(view_func):
        @login_required
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if request.user.role in allowed_roles:
                return view_func(request, *args, **kwargs)
            messages.error(
                request,
                "You do not have permission to access that page for your role.",
            )
            raise PermissionDenied("Insufficient role permissions.")

        return _wrapped

    return decorator
