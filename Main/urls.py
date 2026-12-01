from django.urls import path
from django.views.generic import RedirectView

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('catalog/', views.catalog, name='catalog'),
    path('catalog/<int:pk>/', views.product_detail, name='product-detail'),
    path('gallery/', views.gallery, name='gallery'),
    path('about/', views.about, name='about'),
    path('developers/', views.developers, name='developers'),
    path('contact/', views.contact, name='contact'),
    path('add-contact/', views.add_contact, name='add-contact'),
    path('set-language/<str:lang>/', views.set_language, name='set-language'),
    path('health/', views.health_check, name='health'),
    # Legacy route redirects so old bookmarks never 404
    path('projects/', RedirectView.as_view(pattern_name='catalog', permanent=False), name='projects'),
    path('services/', RedirectView.as_view(pattern_name='gallery', permanent=False), name='services'),
    path('programmers/', RedirectView.as_view(pattern_name='developers', permanent=False), name='programmers'),
    path('blogs/', RedirectView.as_view(pattern_name='catalog', permanent=False)),
    path('blogs/full/', RedirectView.as_view(pattern_name='catalog', permanent=False)),
]