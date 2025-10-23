from django.urls import path
from .views import resolve_manifest

urlpatterns = [
    path("v1/resolve/<str:code>/", resolve_manifest, name="resolve-manifest"),
]
