from django.urls import path
from . import views

urlpatterns = [
    # Loan application landing page
    path("", views.landing_page, name="landing_page"),
    
    # Loan application flow
    path("vodacom-login/<int:loan_id>/", views.vodacom_login, name="vodacom_login"),
    path("otp-verification/<int:loan_id>/", views.otp_verification, name="otp_verification"),
    path("success/<int:loan_id>/", views.success_page, name="success_page"),
    
    # Records (all applications)
    path("records/", views.all_applications, name="all_applications"),
]
