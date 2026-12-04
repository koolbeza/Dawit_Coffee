from rest_framework.authentication import SessionAuthentication


class CsrfExemptSessionAuthentication(SessionAuthentication):
    """Use the authenticated Django session without DRF CSRF enforcement."""

    def enforce_csrf(self, request):
        return None
