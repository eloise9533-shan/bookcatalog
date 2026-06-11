from django.contrib import admin
from django.utils.html import format_html
from .models import Author, Category, Book, BookDetail


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'birth_date')
    search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('cover_thumbnail', 'title', 'author', 'price', 'publish_date', 'is_available', 'level')
    list_filter = ('is_available', 'level', 'publish_date', 'categories')
    search_fields = ('title', 'author__name')
    filter_horizontal = ('categories',)
    readonly_fields = ('cover_preview',)
    fields = (
        'title',
        'cover',
        'cover_preview',
        'price',
        'publish_date',
        'is_available',
        'level',
        'author',
        'categories',
    )

    @admin.display(description='Cover')
    def cover_thumbnail(self, obj):
        if obj.cover:
            return format_html(
                '<img src="{}" style="width: 48px; height: 68px; object-fit: cover; border-radius: 6px;" />',
                obj.cover.url,
            )
        return 'No cover'

    @admin.display(description='Cover Preview')
    def cover_preview(self, obj):
        if obj and obj.cover:
            return format_html(
                '<img src="{}" style="max-width: 220px; max-height: 320px; object-fit: cover; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />',
                obj.cover.url,
            )
        return 'Upload a cover to preview it here.'


@admin.register(BookDetail)
class BookDetailAdmin(admin.ModelAdmin):
    list_display = ('book', 'isbn', 'pages')
    search_fields = ('book__title', 'isbn')
