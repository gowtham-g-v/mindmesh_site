import json

from django.http import JsonResponse, HttpResponseNotAllowed
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods

from .models import College


@ensure_csrf_cookie
def dashboard(request):
    return render(request, "publicity/dashboard.html")


def _validate(payload):
    name = (payload.get("name") or "").strip()
    if not name:
        return None, "College name is required"
    try:
        count = int(payload.get("count", 0))
        if count < 0:
            raise ValueError
    except (TypeError, ValueError):
        return None, "Student count must be a positive number"
    status = payload.get("status", "Pending")
    if status not in ("Pending", "Confirmed"):
        status = "Pending"
    return {
        "name": name[:200],
        "students": count,
        "contact_person": (payload.get("person") or "").strip()[:120],
        "contact_number": (payload.get("phone") or "").strip()[:15],
        "status": status,
    }, None


@require_http_methods(["GET", "POST"])
def college_list(request):
    if request.method == "GET":
        return JsonResponse({"colleges": [c.as_dict() for c in College.objects.all()]})

    payload = json.loads(request.body or "{}")
    data, err = _validate(payload)
    if err:
        return JsonResponse({"error": err}, status=400)
    college = College.objects.create(**data)
    return JsonResponse(college.as_dict(), status=201)


@require_http_methods(["PUT", "DELETE"])
def college_detail(request, pk):
    try:
        college = College.objects.get(pk=pk)
    except College.DoesNotExist:
        return JsonResponse({"error": "Not found"}, status=404)

    if request.method == "DELETE":
        college.delete()
        return JsonResponse({"deleted": True})

    payload = json.loads(request.body or "{}")
    data, err = _validate(payload)
    if err:
        return JsonResponse({"error": err}, status=400)
    for field, value in data.items():
        setattr(college, field, value)
    college.save()
    return JsonResponse(college.as_dict())
