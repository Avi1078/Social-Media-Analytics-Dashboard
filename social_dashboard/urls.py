"""
URL configuration for social_dashboard project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from analytics_app.views import analytics_dashboard, home


urlpatterns = [

    # ==========================
    # HOME
    # ==========================

    path(
        "",
        home,
        name="home"
    ),

    # ==========================
    # ADMIN
    # ==========================

    path(
        "admin/",
        admin.site.urls
    ),

    # ==========================
    # DASHBOARD
    # ==========================

    path(
        "dashboard/",
        analytics_dashboard,
        name="dashboard"
    ),

    # ==========================
    # DEPARTMENTS
    # ==========================

    path(
        "departments/",
        include("departments.urls")
    ),

    # ==========================
    # POSTS
    # ==========================

    path(
        "posts/",
        include("posts.urls")
    ),

    # ==========================
    # ANALYTICS
    # ==========================

    path(
        "analytics/",
        include("analytics_app.urls")
    ),

    # ==========================
    # ML MODEL
    # ==========================

    path(
        "ml/",
        include("ml_model.urls")
    ),

    # ==========================
    # ACCOUNTS
    # ==========================

    path(
        "accounts/",
        include("accounts.urls")
    ),

    # ==========================
    # REPORTS
    # ==========================

    path(
        "reports/",
        include("reports.urls")
    ),
]


# ==========================
# MEDIA FILES
# ==========================

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )