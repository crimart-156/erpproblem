import logging
from functools import wraps

from django.http import HttpResponseForbidden, Http404

logger = logging.getLogger('security')

ALLOWED_MODULES = {'contabilidad', 'compras', 'crm', 'inmobiliario'}


def require_module_permission(view_func):
    @wraps(view_func)
    def wrapper(request, module, *args, **kwargs):
        if module not in ALLOWED_MODULES:
            raise Http404
        if not request.user.has_module_permission(module):
            logger.warning(
                'Acceso denegado | módulo=%s | usuario=%s | ip=%s | path=%s',
                module,
                request.user.username,
                request.META.get('REMOTE_ADDR'),
                request.path,
            )
            return HttpResponseForbidden()
        return view_func(request, module, *args, **kwargs)
    return wrapper
