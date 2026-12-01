from django.contrib import admin
from django.utils.html import format_html

from .models import (
    About_model,
    Background_Img,
    Category,
    Client,
    Client2,
    Contact,
    Info,
    Picture,
    Product,
    Programmer,
    Slider,
    Statistics,
    TeamMember,
    Telegram_ids,
)


def image_preview(obj, field='img'):
    img = getattr(obj, field, None)
    if img:
        return format_html(
            '<img src="{}" style="height:44px;width:64px;object-fit:cover;border-radius:4px;" />',
            img.url,
        )
    return '—'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('order', 'title_en', 'title', 'slug', 'product_count')
    prepopulated_fields = {'slug': ('title_en',)}
    ordering = ('order', 'id')

    @admin.display(description='Products')
    def product_count(self, obj):
        return obj.products.count()


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('thumb', 'name_en', 'name', 'category', 'gost_code', 'is_featured')
    list_filter = ('category', 'is_featured')
    search_fields = ('name', 'name_en', 'name_uz', 'gost_code', 'material', 'description')
    list_editable = ('is_featured',)

    @admin.display(description='Image')
    def thumb(self, obj):
        return image_preview(obj)


@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('thumb', 'title_en', 'title')

    @admin.display(description='Image')
    def thumb(self, obj):
        return image_preview(obj)


@admin.register(Picture)
class PictureAdmin(admin.ModelAdmin):
    list_display = ('thumb', 'caption_en', 'caption')

    @admin.display(description='Photo')
    def thumb(self, obj):
        return image_preview(obj)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone_number', 'subject', 'product', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'phone_number', 'subject', 'message')
    readonly_fields = ('created_at',)


@admin.register(Programmer)
class ProgrammerAdmin(admin.ModelAdmin):
    list_display = ('thumb', 'name', 'job_en', 'github', 'telegram')

    @admin.display(description='Photo')
    def thumb(self, obj):
        return image_preview(obj)


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('thumb', 'name', 'job_en', 'job')

    @admin.display(description='Photo')
    def thumb(self, obj):
        return image_preview(obj)


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'role_en', 'rate')


admin.site.register(Info)
admin.site.register(About_model)
admin.site.register(Statistics)
admin.site.register(Background_Img)
admin.site.register(Telegram_ids)
admin.site.register(Client2)

admin.site.site_header = 'Turakurgan Mechanical Plant — Admin'
admin.site.site_title = 'Turakurgan Plant Admin'
