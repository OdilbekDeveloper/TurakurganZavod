import logging

import requests
from django.conf import settings
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .i18n import SUPPORTED_LANGUAGES, TRANSLATIONS, get_lang
from .models import (
    About_model,
    Category,
    Client,
    Contact,
    Picture,
    Product,
    Programmer,
    Slider,
    Statistics,
    TeamMember,
    Telegram_ids,
)

logger = logging.getLogger(__name__)


def _serialize_product(p, lang):
    return {
        'id': p.id,
        'url': p.get_absolute_url(),
        'img_url': p.img.url if p.img else '',
        'name': p.get_name(lang),
        'name_ru': p.name,
        'description': p.get_description(lang),
        'gost_code': p.gost_code,
        'material': p.material,
        'category_slug': p.category.slug if p.category else '',
        'category_title': p.category.get_title(lang) if p.category else '',
    }


def index(request):
    lang = get_lang(request)

    slides = [
        {
            'title': s.get_title(lang),
            'text': s.get_text(lang),
            'img_url': s.img.url if s.img else '',
        }
        for s in Slider.objects.all()
    ]

    categories = [
        {
            'slug': c.slug,
            'title': c.get_title(lang),
            'text': c.get_text(lang),
            'icon': c.icon,
            'count': c.product_count,
        }
        for c in Category.objects.annotate(product_count=Count('products'))
    ]

    featured_qs = Product.objects.select_related('category').filter(is_featured=True)[:6]
    if not featured_qs:
        featured_qs = Product.objects.select_related('category').all()[:6]
    featured_products = [_serialize_product(p, lang) for p in featured_qs]

    about_obj = About_model.objects.last()
    about = None
    if about_obj:
        about = {
            'title': about_obj.get_title(lang),
            'text': about_obj.get_text(lang),
            'img_url': about_obj.img.url if about_obj.img else '',
        }

    gallery_preview = [
        {
            'img_url': pic.img.url,
            'caption': pic.get_caption(lang),
        }
        for pic in Picture.objects.all()[:4]
    ]

    clients = [
        {
            'name': c.name,
            'role': c.get_role(lang),
            'idea': c.get_idea(lang),
            'rate': c.clamped_rate(),
            'stars': range(c.clamped_rate()),
            'empty_stars': range(5 - c.clamped_rate()),
        }
        for c in Client.objects.all()
    ]

    stats = Statistics.objects.last()

    return render(
        request,
        'index.html',
        {
            'slides': slides,
            'categories': categories,
            'featured_products': featured_products,
            'total_products': Product.objects.count(),
            'about': about,
            'gallery_preview': gallery_preview,
            'clients': clients,
            'stats': stats,
        },
    )


def catalog(request):
    lang = get_lang(request)
    query = request.GET.get('q', '').strip()
    active_category = request.GET.get('category', '').strip()

    qs = Product.objects.select_related('category').all()
    if active_category:
        qs = qs.filter(category__slug=active_category)
    if query:
        qs = qs.filter(
            Q(name__icontains=query)
            | Q(name_en__icontains=query)
            | Q(name_uz__icontains=query)
            | Q(description__icontains=query)
            | Q(description_en__icontains=query)
            | Q(description_uz__icontains=query)
            | Q(gost_code__icontains=query)
            | Q(material__icontains=query)
        )

    total_filtered = qs.count()
    paginator = Paginator(qs, 12)
    page_obj = paginator.get_page(request.GET.get('page', 1))

    products = [_serialize_product(p, lang) for p in page_obj.object_list]
    categories = [
        {
            'slug': c.slug,
            'title': c.get_title(lang),
            'count': c.product_count,
        }
        for c in Category.objects.annotate(product_count=Count('products'))
    ]

    t = TRANSLATIONS[lang]
    results_label = t['catalog_results_count'].format(
        shown=len(products),
        total=total_filtered,
    )

    return render(
        request,
        'catalog.html',
        {
            'products': products,
            'page_obj': page_obj,
            'categories': categories,
            'active_category': active_category,
            'query': query,
            'total_products': Product.objects.count(),
            'total_filtered': total_filtered,
            'results_label': results_label,
        },
    )


def product_detail(request, pk):
    lang = get_lang(request)
    product_obj = get_object_or_404(Product.objects.select_related('category'), pk=pk)
    product = _serialize_product(product_obj, lang)

    related_qs = Product.objects.select_related('category').exclude(pk=product_obj.pk)
    if product_obj.category:
        related_qs = related_qs.filter(category=product_obj.category)
    related_products = [_serialize_product(p, lang) for p in related_qs[:4]]

    return render(
        request,
        'product_detail.html',
        {
            'product': product,
            'related_products': related_products,
        },
    )


def gallery(request):
    lang = get_lang(request)
    photos = [
        {
            'img_url': pic.img.url,
            'caption': pic.get_caption(lang),
        }
        for pic in Picture.objects.all()
    ]
    stats = Statistics.objects.last()
    return render(
        request,
        'gallery.html',
        {
            'photos': photos,
            'stats': stats,
        },
    )


def about(request):
    lang = get_lang(request)
    about_obj = About_model.objects.last()
    about_data = None
    if about_obj:
        about_data = {
            'title': about_obj.get_title(lang),
            'text': about_obj.get_text(lang),
            'img_url': about_obj.img.url if about_obj.img else '',
        }

    team_members = [
        {
            'name': m.name,
            'job': m.get_job(lang),
            'img_url': m.img.url if m.img else '',
            'facebook': m.facebook,
            'instagram': m.instagram,
            'telegram': m.telegram,
        }
        for m in TeamMember.objects.all()
    ]

    clients = [
        {
            'name': c.name,
            'role': c.get_role(lang),
            'idea': c.get_idea(lang),
            'stars': range(c.clamped_rate()),
            'empty_stars': range(5 - c.clamped_rate()),
        }
        for c in Client.objects.all()
    ]

    stats = Statistics.objects.last()
    return render(
        request,
        'about.html',
        {
            'about': about_data,
            'team_members': team_members,
            'clients': clients,
            'stats': stats,
        },
    )


def developers(request):
    lang = get_lang(request)
    devs = [
        {
            'name': p.name,
            'job': p.get_job(lang),
            'text': p.get_text(lang),
            'img_url': p.img.url if p.img else '',
            'skills': p.skill_list(),
            'github': p.github,
            'telegram': p.telegram,
            'instagram': p.instagram,
            'facebook': p.facebook,
        }
        for p in Programmer.objects.all()
    ]
    return render(
        request,
        'developers.html',
        {
            'developers': devs,
        },
    )


def contact(request):
    prefill_subject = request.GET.get('subject', '').strip()
    prefill_product_id = request.GET.get('product', '').strip()
    return render(
        request,
        'contact.html',
        {
            'prefill_subject': prefill_subject,
            'prefill_product_id': prefill_product_id,
        },
    )


def _send_telegram_notification(contact_obj):
    token = getattr(settings, 'TELEGRAM_BOT_TOKEN', '')
    if not token:
        return

    chat_ids = list(getattr(settings, 'TELEGRAM_CHAT_IDS', []))
    if not chat_ids:
        chat_ids = [str(tid.ids) for tid in Telegram_ids.objects.all()]
    if not chat_ids:
        return

    text = (
        f"New Plant Inquiry\n\n"
        f"Name: {contact_obj.name}\n"
        f"Phone: {contact_obj.phone_number}\n"
        f"Subject: {contact_obj.subject}\n"
        f"Message: {contact_obj.message}"
    )
    endpoint = f"https://api.telegram.org/bot{token}/sendMessage"
    for chat_id in chat_ids:
        try:
            requests.post(
                endpoint,
                json={'chat_id': chat_id, 'text': text},
                timeout=4,
            )
        except requests.RequestException as exc:
            logger.warning('Telegram notification failed for %s: %s', chat_id, exc)


@require_POST
def add_contact(request):
    lang = get_lang(request)
    t = TRANSLATIONS[lang]
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'

    # Honeypot field for bots
    if request.POST.get('website', '').strip():
        if is_ajax:
            return JsonResponse({'ok': True, 'message': t['form_success']})
        return redirect('contact')

    name = request.POST.get('name', '').strip()[:255]
    phone_number = request.POST.get('phone_number', '').strip()[:255]
    subject = request.POST.get('subject', '').strip()[:255]
    message = request.POST.get('message', '').strip()[:2000]
    product_id = request.POST.get('product_id', '').strip()

    if not name or not phone_number or not subject or not message:
        if is_ajax:
            return JsonResponse({'ok': False, 'message': t['form_error']}, status=400)
        return redirect('contact')

    product_obj = None
    if product_id.isdigit():
        product_obj = Product.objects.filter(pk=int(product_id)).first()

    contact_obj = Contact.objects.create(
        name=name,
        phone_number=phone_number,
        subject=subject,
        message=message,
        product=product_obj,
    )

    _send_telegram_notification(contact_obj)

    if is_ajax:
        return JsonResponse({'ok': True, 'message': t['form_success']})
    return redirect('contact')


def set_language(request, lang):
    if lang in SUPPORTED_LANGUAGES:
        request.session['lang'] = lang

    next_url = request.GET.get('next') or request.META.get('HTTP_REFERER') or '/'
    if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        next_url = '/'

    response = redirect(next_url)
    if lang in SUPPORTED_LANGUAGES:
        response.set_cookie('site_lang', lang, max_age=60 * 60 * 24 * 180, samesite='Lax')
    return response


def health_check(request):
    return JsonResponse(
        {
            'status': 'ok',
            'products': Product.objects.count(),
            'categories': Category.objects.count(),
        }
    )
