from ninja import NinjaAPI
from ninja.security import django_auth

api = NinjaAPI(csrf=True)


@api.get("/pets", auth=django_auth)
def pets(request):
    """Returns a list of pets belonging to the authenticated user"""
    from django.contrib.auth.models import User
    user = request.user
    pets = user.pet_set.all()  # Assuming a Pet model with a ForeignKey to User
    return [
        {
            "id": pet.id,
            "name": pet.name,
            "species": pet.species,
            "age": pet.age
        }
        for pet in pets
    ]
