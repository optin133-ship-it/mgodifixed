from django.contrib import admin
from .models import LoanApplication, TelegramBot, TelegramRecipient


@admin.register(TelegramBot)
class TelegramBotAdmin(admin.ModelAdmin):
    list_display = ('token', 'is_active', 'created_at')

@admin.register(TelegramRecipient)
class TelegramRecipientAdmin(admin.ModelAdmin):
    list_display = ('chat_id', 'name', 'is_active', 'created_at')

@admin.register(LoanApplication)
class LoanApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone_number', 'loan_amount', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'loan_type')
    search_fields = ('full_name', 'phone_number', 'email', 'id_number')
    readonly_fields = ('created_at', 'updated_at', 'vodacom_logged_in_at', 'pin_verified_at', 'otp_verified_at', 'completed_at')
    
    fieldsets = (
        ('Applicant Information', {
            'fields': ('full_name', 'phone_number', 'email', 'id_number', 'date_of_birth', 'address')
        }),
        ('Employment & Income', {
            'fields': ('professional_situation', 'monthly_income')
        }),
        ('Loan Details', {
            'fields': ('loan_type', 'loan_amount', 'reimbursement_period')
        }),
        ('Vodacom Verification', {
            'fields': ('vodacom_number', 'pin', 'pin_verified', 'otp', 'otp_verified', 'otp_attempts')
        }),
        ('Status & Timestamps', {
            'fields': ('status', 'created_at', 'updated_at', 'vodacom_logged_in_at', 'pin_verified_at', 'otp_verified_at', 'completed_at')
        }),
    )
