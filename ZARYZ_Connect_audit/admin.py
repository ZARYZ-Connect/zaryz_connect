"""
admin.py
"""

from django.contrib import admin

from ZARYZ_Connect_audit.models import AuditTag, ZARYZ_ConnectAuditInfo, ZARYZ_ConnectAuditLog

# Register your models here.

admin.site.register(AuditTag)
