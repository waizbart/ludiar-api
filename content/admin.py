from django.contrib import admin
from .models import Book, Page, ARObject, PageObject, PageQRCode


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title")


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ("id", "book", "number", "title")
    list_filter = ("book",)
    search_fields = ("title",)


@admin.register(ARObject)
class ARObjectAdmin(admin.ModelAdmin):
    list_display = ("id", "slug", "name", "has_glb", "has_usdz", "has_icon")
    search_fields = ("slug", "name")

    def has_glb(self, obj):
        return bool(obj.glb_file)
    has_glb.boolean = True
    has_glb.short_description = "GLB"

    def has_usdz(self, obj):
        return bool(obj.usdz_file)
    has_usdz.boolean = True
    has_usdz.short_description = "USDZ"

    def has_icon(self, obj):
        return bool(obj.icon)
    has_icon.boolean = True
    has_icon.short_description = "Ícone"


@admin.register(PageObject)
class PageObjectAdmin(admin.ModelAdmin):
    list_display = ("id", "page", "obj")
    list_filter = ("page__book", "page")
    autocomplete_fields = ("page", "obj")


@admin.register(PageQRCode)
class PageQRCodeAdmin(admin.ModelAdmin):
    list_display = ("code", "page", "active", "expires_at")
    list_filter = ("active", "page__book")
    search_fields = ("code",)
