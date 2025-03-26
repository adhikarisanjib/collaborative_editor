from django.contrib import admin
from django.urls import path

from editor.views import home, document

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('document/<int:id>/', document, name='document'),
]
