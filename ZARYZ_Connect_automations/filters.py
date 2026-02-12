"""
ZARYZ_Connect_automations/filters.py
"""

from ZARYZ_Connect.filters import ZARYZ_ConnectFilterSet, django_filters
from ZARYZ_Connect_automations.models import MailAutomation


class AutomationFilter(ZARYZ_ConnectFilterSet):
    """
    AutomationFilter
    """

    search = django_filters.CharFilter(field_name="title", lookup_expr="icontains")

    class Meta:
        model = MailAutomation
        fields = "__all__"
