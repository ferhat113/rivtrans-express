"""En-têtes de sécurité complémentaires (CSP, Permissions-Policy).

Le site n'utilise que des ressources hébergées localement (Bootstrap compris) :
la politique peut donc être très stricte. L'interface d'administration de Django
utilise quelques styles en ligne : elle reçoit une politique légèrement assouplie.
"""
from django.conf import settings

SITE_CSP = "; ".join([
    "default-src 'self'",
    "script-src 'self'",
    "style-src 'self'",
    "img-src 'self' data:",
    "font-src 'self'",
    "connect-src 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
])
ADMIN_CSP = SITE_CSP.replace("style-src 'self'", "style-src 'self' 'unsafe-inline'")
PERMISSIONS_POLICY = "camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()"


class SecurityHeadersMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.admin_prefix = "/" + settings.ADMIN_URL

    def __call__(self, request):
        response = self.get_response(request)
        if "Content-Security-Policy" not in response:
            is_admin = request.path.startswith(self.admin_prefix)
            response["Content-Security-Policy"] = ADMIN_CSP if is_admin else SITE_CSP
        response.setdefault("Permissions-Policy", PERMISSIONS_POLICY)
        return response
