from ZARYZ_Connect.settings import TEMPLATES

TEMPLATES[0]["OPTIONS"]["context_processors"].append(
    "ZARYZ_Connect_crumbs.context_processors.breadcrumbs",
)
