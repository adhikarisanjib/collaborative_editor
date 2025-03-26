from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404

from .models import Document


def home(request):
    documents = []
    if request.user.is_authenticated:
        documents = Document.objects.filter(users=request.user)
    return render(request, 'editor/home.html', {'documents': documents})


@login_required
def document(request, id):
    document = get_object_or_404(Document, id=id)

    if request.user not in document.users.all():
        raise PermissionDenied
    
    return render(request, 'editor/document.html', {'document': document})
