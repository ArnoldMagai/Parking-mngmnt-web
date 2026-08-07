import os

from channels.auth import AuthMiddlewareStack
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application

import parking_app.routing

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "parking_system.settings"
)

application = ProtocolTypeRouter({

    "http": get_asgi_application(),

    "websocket": AuthMiddlewareStack(
        URLRouter(
            parking_app.routing.websocket_urlpatterns
        )
    ),
})