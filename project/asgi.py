"""
ASGI config for project project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

from channels.auth import AuthMiddlewareStack
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.security.websocket import AllowedHostsOriginValidator

from django.urls import re_path

from editor.consumers import EditorConsumer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')

dj_asgi_applicatioon = get_asgi_application()


application = ProtocolTypeRouter({
    "http": dj_asgi_applicatioon,
    "websocket": AllowedHostsOriginValidator(
        AuthMiddlewareStack(
            URLRouter([
                re_path(r'ws/editor/(?P<room_name>\w+)/$', EditorConsumer.as_asgi()),
            ])
        ),
    )
})
