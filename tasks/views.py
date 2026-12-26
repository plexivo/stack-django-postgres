import logging

from django.db import DatabaseError
from django.db.models import Case, Value, When
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import Task

log = logging.getLogger(__name__)


def healthz(_request):
    return HttpResponse("ok", content_type="text/plain")


def home(request):
    try:
        tasks = list(Task.objects.all()[:100])
    except DatabaseError as error:  # the database is still being connected
        log.warning("database not ready: %s", error)
        return render(request, "tasks/connecting.html", status=503)
    return render(request, "tasks/home.html", {"tasks": tasks})


@require_POST
def add(request):
    title = request.POST.get("title", "").strip()[:200]
    if title:
        Task.objects.create(title=title)
    return redirect("/")


@require_POST
def toggle(_request, task_id):
    Task.objects.filter(id=task_id).update(done=Case(When(done=True, then=Value(False)), default=Value(True)))
    return redirect("/")
