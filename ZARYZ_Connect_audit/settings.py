"""
ZARYZ_Connect_audit/settings.py

This module is used to write settings contents related to payroll app
"""

from ZARYZ_Connect.settings import TEMPLATES

TEMPLATES[0]["OPTIONS"]["context_processors"].append(
    "ZARYZ_Connect_audit.context_processors.history_form",
)
