from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from app.permissions import GlobalUsersPermissions
from actors.models import Actor
from actors.serializers import ActorsSerializers

class ActorCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated, GlobalUsersPermissions,)
    queryset = Actor.objects.all()
    serializer_class = ActorsSerializers

    
class ActorRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (IsAuthenticated, GlobalUsersPermissions,)
    queryset = Actor.objects.all()
    serializer_class = ActorsSerializers
    