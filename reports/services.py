from django.db.models import Sum

from app.models import Asset, Contract


def total_portfolio_value_by_currency():
    return (
        Asset.objects
        .exclude(currency__isnull=True)
        .exclude(currency='')
        .values('currency')
        .annotate(total=Sum('value'))
        .order_by('currency')
    )


def total_portfolio_value_by_country_and_currency():
    return (
        Asset.objects
        .exclude(currency__isnull=True)
        .exclude(currency='')
        .values('country', 'currency')
        .annotate(total=Sum('value'))
        .order_by('country', 'currency')
    )


def active_contracts_for_asset(asset_id):
    return Contract.objects.filter(asset_id=asset_id, status='active')
