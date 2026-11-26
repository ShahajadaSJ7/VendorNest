from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User
from .review import LOOKUP_URL, VerificationCase, apply_decision


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    ordering = ("phone",)
    list_display = ("phone", "business_name", "role", "badge_trade", "district")
    search_fields = ("phone", "business_name")
    fieldsets = (
        (None, {"fields": ("phone", "password")}),
        ("Business", {"fields": ("role", "business_name", "business_name_bn", "district", "trade_license_no", "badge_phone", "badge_trade")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser")}),
    )
    add_fieldsets = (
        (None, {"fields": ("phone", "password1", "password2", "role", "business_name")}),
    )


@admin.register(VerificationCase)
class VerificationCaseAdmin(admin.ModelAdmin):
    list_display = ("user", "level", "trade_license_no", "status", "payment_settled", "created_at")
    list_filter = ("status", "level", "payment_settled")
    search_fields = ("user__business_name", "user__phone", "trade_license_no")
    readonly_fields = ("lookup_link", "created_at")
    actions = ("approve_cases", "reject_cases")

    @admin.display(description="Official lookup")
    def lookup_link(self, obj):
        from django.utils.html import format_html

        return format_html('<a href="{}" target="_blank" rel="noopener">e-Trade License lookup</a>', LOOKUP_URL)

    @admin.action(description="Approve selected reviews")
    def approve_cases(self, request, queryset):
        for case in queryset:
            lookup = case.lookup_result or "Checked by hand on the official lookup."
            try:
                apply_decision(case, request.user, True, lookup)
            except ValueError as exc:
                self.message_user(request, str(exc))

    @admin.action(description="Reject selected reviews")
    def reject_cases(self, request, queryset):
        for case in queryset:
            apply_decision(case, request.user, False, case.lookup_result)
