from django.shortcuts import render
from rest_framework import generics, permissions

from .models import Category, MenuItem, Booking
from .serializers import CategorySerializer, MenuItemSerializer, BookingSerializer


def index(request):
    """Serve the static Little Lemon homepage."""
    return render(request, 'index.html')


class CategoryListView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class MenuItemsView(generics.ListCreateAPIView):
    """GET  /api/menu-items/  -> list all menu items (open to everyone)
    POST /api/menu-items/  -> create a menu item (authenticated users only)
    """
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    """GET/PUT/PATCH/DELETE /api/menu-items/<pk>/"""
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class BookingListCreateView(generics.ListCreateAPIView):
    """GET  /api/bookings/  -> list the logged-in user's bookings
    POST /api/bookings/  -> create a new booking for the logged-in user
    Requires authentication.
    """
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    """GET/PUT/PATCH/DELETE /api/bookings/<pk>/  (only your own bookings)"""
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)
