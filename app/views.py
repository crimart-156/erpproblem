from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.http import HttpResponseBadRequest
from django.shortcuts import render

from .decorators import require_module_permission


@login_required
@require_module_permission
def module_dashboard(request, module):
    return render(request, f'{module}/dashboard.html', {'module': module})


@login_required
@require_module_permission
def module_dashboard_fragment(request, module):
    if not request.headers.get('HX-Request'):
        return HttpResponseBadRequest()

    cache_key = f'module_context_{module}'
    context = cache.get(cache_key)
    if context is None:
        context = build_module_context(module)
        cache.set(cache_key, context, timeout=30)

    return render(request, f'{module}/_panel_fragment.html', context)
