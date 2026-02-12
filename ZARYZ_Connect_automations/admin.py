from django.contrib import admin

from ZARYZ_Connect_automations.models import MailAutomation

# Register your models here.


admin.site.register(
    [
        MailAutomation,
    ]
)
