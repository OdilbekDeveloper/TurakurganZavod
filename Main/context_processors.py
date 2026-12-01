from .i18n import SUPPORTED_LANGUAGES, TRANSLATIONS, get_lang
from .models import Category, Info


def site_context(request):
    lang = get_lang(request)
    t = TRANSLATIONS[lang]
    info = Info.objects.last()

    site_info = None
    if info:
        site_info = {
            'name': info.get_name(lang),
            'location': info.get_location(lang),
            'phone_uz': info.phone_uz,
            'phone_ru': info.phone_ru,
            'email': info.email,
            'timetable': info.get_timetable(lang),
        }

    nav_categories = [
        {
            'slug': c.slug,
            'title': c.get_title(lang),
            'count': c.products.count(),
        }
        for c in Category.objects.all()
    ]

    resolver_match = getattr(request, 'resolver_match', None)
    url_name = resolver_match.url_name if resolver_match else ''

    return {
        'lang': lang,
        'supported_languages': SUPPORTED_LANGUAGES,
        't': t,
        'site_info': site_info,
        'nav_categories': nav_categories,
        'current_url_name': url_name,
    }
