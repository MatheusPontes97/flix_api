from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from app.permissions import GlobalUsersPermissions
from reviews.models import Review
from reviews.serializers import ReviewSerializer


class ReviewsCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated, GlobalUsersPermissions,)
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class ReviewsRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (IsAuthenticated, GlobalUsersPermissions,)
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
