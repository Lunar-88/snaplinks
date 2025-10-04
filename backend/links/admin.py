from django.contrib import admin
from .models import Profile, Link


# Inline link editor inside the Profile admin
class LinkInline(admin.TabularInline):  # or admin.StackedInline for vertical layout
    model = Link
    extra = 1  # show one empty link form by default
    fields = ('title', 'url', 'icon', 'order')
    ordering = ('order',)


# Customize how Profile appears in the admin
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'username_slug', 'created_at')
    search_fields = ('user__username', 'username_slug')
    inlines = [LinkInline]  # This adds the inline Link editor


# Customize how Link appears if opened separately
@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'profile', 'order', 'created_at')
    list_filter = ('profile',)
    search_fields = ('title', 'url', 'profile__user__username')
    ordering = ('profile', 'order')

