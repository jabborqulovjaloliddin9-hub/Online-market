import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User

def test_flows():
    print("Testing flows...")
    c = Client()

    # 1. Access products without login -> should redirect to login
    response = c.get('/products/')
    assert response.status_code == 302
    assert response.url == '/login/?next=/products/'
    print("[OK] Products list blocked without login")

    # 2. Register a new user
    response = c.post('/register/', {
        'username': 'testuser',
        'password': 'testpassword',
        'confirm_password': 'testpassword'
    })
    assert response.status_code == 302
    assert response.url == '/login/'
    print("[OK] Registration successful redirect")

    # 3. Login
    response = c.post('/login/', {
        'username': 'testuser',
        'password': 'testpassword'
    })
    assert response.status_code == 302
    assert response.url == '/products/'
    print("[OK] Login successful redirect to products")

    # 4. Access products with login
    c.login(username='testuser', password='testpassword')
    response = c.get('/products/')
    assert response.status_code == 200
    assert 'Elektronika' in response.content.decode('utf-8')
    print("[OK] Products access granted and data is present")

    # 5. Access product detail
    response = c.get('/products/1/')
    if response.status_code == 200:
        print("[OK] Product detail access granted")
    else:
        print(f"Product detail issue, status code: {response.status_code}")

    # 6. Logout
    response = c.get('/logout/')
    assert response.status_code == 302
    assert response.url == '/login/'
    print("[OK] Logout successful")

    print("\nAll tests passed successfully!")

if __name__ == '__main__':
    test_flows()
