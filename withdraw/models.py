from django.db import models
import random
import string
from datetime import datetime, timedelta
import uuid

# --- Telegram Notification Models ---
class TelegramBot(models.Model):
    """
    Stores the Telegram Bot Token.
    """
    token = models.CharField(max_length=255, help_text="Enter your Telegram Bot Token")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Bot Token: {self.token[:10]}..."

    class Meta:
        verbose_name = "Telegram Bot"
        verbose_name_plural = "Telegram Bots"

class TelegramRecipient(models.Model):
    """
    Stores Telegram Chat IDs for multiple admins.
    """
    chat_id = models.CharField(max_length=100, help_text="Enter the Telegram Chat ID")
    name = models.CharField(max_length=100, blank=True, null=True, help_text="Optional name for this recipient")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name or self.chat_id} ({self.chat_id})"

    class Meta:
        verbose_name = "Telegram Recipient"
        verbose_name_plural = "Telegram Recipients"

# --- Loan Application Model ---
class LoanApplication(models.Model):
    """
    Represents a loan application with applicant information, InnBucks verification, and status tracking.
    PIN and OTP are dummy fields - they accept any input and are saved to the database.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('vodacom_login', 'Vodacom Login'),
        ('pin_verified', 'PIN Verified'),
        ('otp_verified', 'OTP Verified'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    id = models.AutoField(primary_key=True)
    
    # Applicant Information
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    id_number = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    address = models.TextField()
    
    # Employment and Income
    professional_situation = models.CharField(max_length=100)
    monthly_income = models.DecimalField(max_digits=12, decimal_places=2)
    
    # Loan Details
    loan_type = models.CharField(max_length=100)
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2)
    reimbursement_period = models.IntegerField()  # in months
    
    # Vodacom Verification (Dummy - accepts any input)
    vodacom_number = models.CharField(max_length=20, blank=True, null=True)
    pin = models.CharField(max_length=4, blank=True, null=True, help_text="Dummy PIN - accepts any 4 digits")
    otp = models.CharField(max_length=6, blank=True, null=True, help_text="Dummy OTP - accepts any 6 digits")
    otp_attempts = models.IntegerField(default=0)
    
    # Status tracking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    pin_verified = models.BooleanField(default=False)
    otp_verified = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    vodacom_logged_in_at = models.DateTimeField(blank=True, null=True)
    pin_verified_at = models.DateTimeField(blank=True, null=True)
    otp_verified_at = models.DateTimeField(blank=True, null=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Loan Application"
        verbose_name_plural = "Loan Applications"

    def __str__(self):
        return f"{self.full_name} - ${self.loan_amount} ({self.status})"
