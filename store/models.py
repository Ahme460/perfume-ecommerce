from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


SIZE_CHOICES = [
    ('30ml', '30 ml'),
    ('50ml', '50 ml'),
    ('100ml', '100 ml'),
    ('200ml', '200 ml'),
]


class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to='products/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    is_best_seller = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def get_min_price(self):
        """Return lowest price among all sizes"""
        size = self.sizes.order_by('price').first()
        return size.price if size else 0

    def get_default_size(self):
        """Return the first (cheapest) size"""
        return self.sizes.order_by('price').first()

    def get_sizes_with_prices(self):
        """Return all sizes ordered by price for template use"""
        return self.sizes.order_by('price')


class ProductSize(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sizes')
    size = models.CharField(max_length=10, choices=SIZE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ('product', 'size')
        ordering = ['price']

    def __str__(self):
        return f"{self.product.name} - {self.get_size_display()} (${self.price})"


class Order(models.Model):
    customer_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_items')
    size = models.CharField(max_length=10, choices=SIZE_CHOICES, default='100ml')
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity}x {self.product.name} ({self.size})"

    def get_total(self):
        return self.price * self.quantity
