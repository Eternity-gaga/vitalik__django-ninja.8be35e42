from ninja.security import HttpBearer


class AuthBearer(HttpBearer):
    def authenticate(self, request, token):
        pass


@api.get("/bearer", auth=AuthBearer())
def bearer(request):
    return {"token": request.auth}
