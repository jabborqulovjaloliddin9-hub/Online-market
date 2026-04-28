import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from shop.models import Category, Product

def seed():
    # Only seed if no categories exist
    if Category.objects.count() > 0:
        print("Database already seeded")
        return

    c1 = Category.objects.create(name='Elektronika', description='Maishiy texnika va elektronika qurilmalari')
    c2 = Category.objects.create(name='Kiyimlar', description='Erkaklar va ayollar kiyimlari')
    c3 = Category.objects.create(name='Oziq-ovqat', description='Guzallik, shirinliklar, mevalar')

    Product.objects.create(category=c1, name='Smartfon', price=300.00, description='Yangi avlod smartfoni', is_available=True)
    Product.objects.create(category=c1, name='Noutbuk', price=800.00, description='Oyin va ish uchun', is_available=True)
    Product.objects.create(category=c1, name='Quloqchin', price=50.00, description='Simsiz quloqchin', is_available=False)

    Product.objects.create(category=c2, name='Futbolka', price=15.00, description='Paxtadan toza futbolka', is_available=True)
    Product.objects.create(category=c2, name='Shim', price=25.00, description='Jinsi shim', is_available=True)

    Product.objects.create(category=c3, name='Shokolad', price=2.50, description='Sutli shokolad', is_available=True)
    Product.objects.create(category=c3, name='Olma', price=1.20, description='Shirin olma 1kg', is_available=True)
    Product.objects.create(category=c3, name='Non', price=0.50, description='Issiq non', is_available=True)

    print("Seeded successfully")

if __name__ == '__main__':
    seed()
