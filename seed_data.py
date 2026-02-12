import os
import django

os.environ['DJANGO_SETTINGS_MODULE'] = 'perfume_project.settings'
django.setup()

from store.models import Category, Product, ProductSize

# Create categories
categories_data = [
    {'name': 'Men', 'slug': 'men'},
    {'name': 'Women', 'slug': 'women'},
    {'name': 'Unisex', 'slug': 'unisex'},
]

for cat_data in categories_data:
    cat, created = Category.objects.get_or_create(**cat_data)
    if created:
        print(f"Created category: {cat.name}")
    else:
        print(f"Category already exists: {cat.name}")

men = Category.objects.get(slug='men')
women = Category.objects.get(slug='women')
unisex = Category.objects.get(slug='unisex')

# Create sample products with sizes and prices
# Each product has: base_price (for 50ml), then scaled for other sizes
products_data = [
    {
        'name': 'Royale Oud',
        'slug': 'royale-oud',
        'description': 'A majestic blend of oud wood and royal amber, crafted for the modern gentleman. This luxurious fragrance opens with spicy saffron and cardamom, transitions to a heart of rich oud and rose, and settles into a warm base of amber and musk.',
        'category': men,
        'is_best_seller': True,
        'sizes': [('30ml', 89), ('50ml', 149), ('100ml', 249), ('200ml', 399)],
    },
    {
        'name': 'Velvet Bloom',
        'slug': 'velvet-bloom',
        'description': 'A captivating floral fragrance that wraps you in soft petals of jasmine and peony. The delicate opening of bergamot and pink pepper leads to a lush heart of Bulgarian rose and iris, finishing with creamy sandalwood and vanilla.',
        'category': women,
        'is_best_seller': True,
        'sizes': [('30ml', 79), ('50ml', 129), ('100ml', 219), ('200ml', 359)],
    },
    {
        'name': 'Noir Mystique',
        'slug': 'noir-mystique',
        'description': 'An enigmatic and seductive fragrance that embodies midnight elegance. Dark plum and black currant open to a mysterious heart of patchouli and incense, with a smoky vetiver and leather base that lingers all night.',
        'category': unisex,
        'is_best_seller': True,
        'sizes': [('30ml', 85), ('50ml', 139), ('100ml', 229)],
    },
    {
        'name': 'Amber Luxe',
        'slug': 'amber-luxe',
        'description': 'A warm and inviting fragrance centered around precious amber resin. Sweet orange and cinnamon create a spicy opening, while amber and benzoin form a rich, enveloping heart that dries down to creamy vanilla and tonka bean.',
        'category': women,
        'is_best_seller': True,
        'sizes': [('50ml', 159), ('100ml', 269), ('200ml', 429)],
    },
    {
        'name': 'Ocean Breeze',
        'slug': 'ocean-breeze',
        'description': 'A fresh and invigorating marine fragrance that captures the essence of ocean waves. Crisp citrus and sea salt open to an aquatic heart of water lily and seaweed, with a clean base of driftwood and white musk.',
        'category': men,
        'is_best_seller': False,
        'sizes': [('30ml', 69), ('50ml', 119), ('100ml', 199)],
    },
    {
        'name': 'Golden Sands',
        'slug': 'golden-sands',
        'description': 'An exotic oriental fragrance inspired by desert sunsets. Warm saffron and dried fruits lead to an opulent heart of Damask rose and frankincense, settling into a luxurious base of sandalwood and golden amber.',
        'category': unisex,
        'is_best_seller': True,
        'sizes': [('30ml', 109), ('50ml', 189), ('100ml', 319), ('200ml', 499)],
    },
    {
        'name': 'Rose Elixir',
        'slug': 'rose-elixir',
        'description': 'A timeless and sophisticated rose fragrance that celebrates the queen of flowers. Bulgarian rose and Turkish rose absolute are enhanced with raspberry and lychee, grounded in a base of white musk and cedarwood.',
        'category': women,
        'is_best_seller': False,
        'sizes': [('50ml', 169), ('100ml', 289)],
    },
    {
        'name': 'Cedar Heights',
        'slug': 'cedar-heights',
        'description': 'A bold and woody fragrance for the adventurous spirit. Fresh bergamot and juniper berry open to a heart of Atlas cedar and vetiver, with a powerful base of oakmoss, leather, and smoky birch tar.',
        'category': men,
        'is_best_seller': True,
        'sizes': [('30ml', 85), ('50ml', 145), ('100ml', 239), ('200ml', 389)],
    },
]

for prod_data in products_data:
    sizes_info = prod_data.pop('sizes')
    prod, created = Product.objects.get_or_create(
        slug=prod_data['slug'],
        defaults=prod_data
    )
    if created:
        print(f"Created product: {prod.name}")
    else:
        print(f"Product already exists: {prod.name}")

    # Create sizes for this product
    for size_key, price in sizes_info:
        ps, ps_created = ProductSize.objects.get_or_create(
            product=prod,
            size=size_key,
            defaults={'price': price}
        )
        if ps_created:
            print(f"  → Size {size_key}: ${price}")
        else:
            print(f"  → Size {size_key} already exists")

print(f"\nDone! Sample data created successfully.")
print(f"Categories: {Category.objects.count()}")
print(f"Products: {Product.objects.count()}")
print(f"Product Sizes: {ProductSize.objects.count()}")
