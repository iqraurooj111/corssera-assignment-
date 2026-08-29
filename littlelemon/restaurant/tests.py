from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, MenuItem, Booking

User = get_user_model()


class MenuItemModelTest(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(title='Starters')

    def test_menu_item_creation(self):
        item = MenuItem.objects.create(
            title='Greek Salad', price=12.50, category=self.category
        )
        self.assertEqual(str(item), 'Greek Salad')
        self.assertEqual(item.price, 12.50)
        self.assertFalse(item.featured)


class MenuItemAPITest(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(title='Mains')
        self.item = MenuItem.objects.create(
            title='Lemon Chicken', price=18.00, category=self.category
        )
        self.user = User.objects.create_user(username='chef', password='pass12345')

    def test_list_menu_items_is_public(self):
        url = reverse('menu-items')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_menu_item_requires_authentication(self):
        url = reverse('menu-items')
        response = self.client.post(url, {'title': 'Bruschetta', 'price': 9.00})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_menu_item_when_authenticated(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('menu-items')
        response = self.client.post(
            url, {'title': 'Bruschetta', 'price': 9.00, 'category_id': self.category.id}
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MenuItem.objects.count(), 2)

    def test_retrieve_single_menu_item(self):
        url = reverse('menu-item-detail', args=[self.item.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Lemon Chicken')


class BookingAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='guest', password='pass12345')
        self.other_user = User.objects.create_user(username='other', password='pass12345')

    def test_booking_requires_authentication(self):
        url = reverse('booking-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_user_can_create_booking(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('booking-list')
        payload = {
            'name': 'Table for two',
            'no_of_guests': 2,
            'booking_date': '2026-09-20T19:00:00Z',
        }
        response = self.client.post(url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(Booking.objects.first().user, self.user)

    def test_user_only_sees_their_own_bookings(self):
        Booking.objects.create(
            user=self.user, name='My booking', no_of_guests=2,
            booking_date='2026-09-20T19:00:00Z'
        )
        Booking.objects.create(
            user=self.other_user, name='Not mine', no_of_guests=4,
            booking_date='2026-09-21T19:00:00Z'
        )
        self.client.force_authenticate(user=self.user)
        url = reverse('booking-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)


class UserRegistrationTest(APITestCase):
    def test_user_can_register(self):
        url = '/auth/users/'
        payload = {
            'username': 'newcustomer',
            'password': 'StrongPass123',
            're_password': 'StrongPass123',
        }
        response = self.client.post(url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='newcustomer').exists())
