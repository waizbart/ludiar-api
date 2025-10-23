from django.http import JsonResponse, Http404
from django.utils.timezone import now
from .models import PageQRCode, PageObject


def resolve_manifest(request, code: str):
    try:
        qr = PageQRCode.objects.select_related(
            "page__book").get(code=code, active=True)
    except PageQRCode.DoesNotExist:
        raise Http404("Not found")

    if qr.expires_at and qr.expires_at < now():
        return JsonResponse({"detail": "expired"}, status=410)

    page = qr.page
    book = page.book

    items = []
    for po in PageObject.objects.select_related("obj").filter(page=page).order_by("id"):
        o = po.obj
        items.append({
            "id": o.id,
            "slug": o.slug,
            "name": o.name,
            "assets": o.get_assets_dict(request),
        })

    resp = {
        "book": {"id": book.id, "title": book.title},
        "page": {"id": page.id, "number": page.number, "title": page.title},
        "objects": items,
        "cache_ttl_sec": 86400,
        "version": "1.0.0",
    }
    response = JsonResponse(resp, status=200)
    response["Cache-Control"] = "public, max-age=86400"
    return response
