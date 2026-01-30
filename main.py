from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from pydantic import BaseModel

app = FastAPI(
    title="Premium.lk E-commerce API",
    description="Backend API for premium.lk e-commerce platform",
    version="1.0.0"
)

# Configure CORS
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data Models
class Product(BaseModel):
    id: int
    name: str
    price: float
    original_price: Optional[float] = None
    description: str
    image: str
    category_id: Optional[int] = None
    rating: Optional[float] = 4.5
    reviews_count: Optional[int] = 0
    in_stock: Optional[bool] = True
    views: Optional[int] = 0
    sold_count: Optional[int] = 0

class Category(BaseModel):
    id: int
    name: str

# Mock Database
PRODUCTS_DB = [
    # Electronics
    {
        "id": 1,
        "name": "Sony WH-1000XM5 Wireless Headphones",
        "price": 348.00,
        "original_price": 399.99,
        "description": "Industry-leading noise cancellation, crystal clear hands-free calling.",
        "image": "https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.8,
        "reviews_count": 1250,
        "in_stock": True,
        "views": 15420,
        "sold_count": 3500
    },
    {
        "id": 2,
        "name": "Apple Watch Series 9",
        "price": 399.00,
        "original_price": 429.00,
        "description": "Smarter, brighter, and mightier. Advanced health sensors.",
        "image": "https://images.unsplash.com/photo-1546868871-7041f2a55e12?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.7,
        "reviews_count": 890,
        "in_stock": True,
        "views": 12300,
        "sold_count": 2100
    },
    {
        "id": 4,
        "name": "Canon EOS R5 Camera",
        "price": 3899.00,
        "original_price": 4199.00,
        "description": "Professional mirrorless camera with 8K video recording.",
        "image": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.6,
        "reviews_count": 450,
        "in_stock": True,
        "views": 8900,
        "sold_count": 120
    },
    {
        "id": 5,
        "name": "PlayStation 5 Console",
        "price": 499.00,
        "description": "Experience lightning-fast loading with an ultra-high-speed SSD.",
        "image": "https://images.unsplash.com/photo-1606144042614-b2417e99c4e3?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.8,
        "reviews_count": 3200,
        "in_stock": True,
        "views": 45000,
        "sold_count": 12000
    },
    {
        "id": 6,
        "name": "Samsung 65\" QLED 4K TV",
        "price": 1299.00,
        "original_price": 1499.99,
        "description": "Quantum Dot technology delivers vibrant, lifelike colors.",
        "image": "https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.5,
        "reviews_count": 780,
        "in_stock": True,
        "views": 6700,
        "sold_count": 540
    },
    {
        "id": 7,
        "name": "Bose QuietComfort Earbuds II",
        "price": 279.00,
        "original_price": 299.00,
        "description": "Personalized noise cancellation and sound. All-day comfort.",
        "image": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.6,
        "reviews_count": 620,
        "in_stock": True,
        "views": 8200,
        "sold_count": 1450
    },
    {
        "id": 8,
        "name": "DJI Mini 3 Pro Drone",
        "price": 759.00,
        "description": "Lightweight and foldable, 4K HDR video, extended flight time.",
        "image": "https://images.unsplash.com/photo-1473968512647-3e447244af8f?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.7,
        "reviews_count": 340,
        "in_stock": True,
        "views": 5600,
        "sold_count": 280
    },
    {
        "id": 9,
        "name": "Nintendo Switch OLED",
        "price": 349.00,
        "description": "Vibrant 7-inch OLED screen, enhanced audio, 64GB storage.",
        "image": "https://images.unsplash.com/photo-1578303512597-81e6cc155b3e?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.8,
        "reviews_count": 2890,
        "in_stock": True,
        "views": 32000,
        "sold_count": 8900
    },
    {
        "id": 10,
        "name": "GoPro HERO12 Black",
        "price": 399.00,
        "original_price": 449.99,
        "description": "5.3K60 video, HyperSmooth 6.0, waterproof to 33ft.",
        "image": "https://images.unsplash.com/photo-1519638399535-1b036603ac77?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.5,
        "reviews_count": 1120,
        "in_stock": True,
        "views": 9800,
        "sold_count": 2300
    },
    
    # Computers
    {
        "id": 3,
        "name": "MacBook Pro 16-inch",
        "price": 2499.00,
        "description": "Mind-blowing. Head-turning. Supercharged by M3 Max.",
        "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca4?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.9,
        "reviews_count": 2100,
        "in_stock": True,
        "views": 25000,
        "sold_count": 850
    },
    {
        "id": 11,
        "name": "Dell XPS 15 Laptop",
        "price": 1799.00,
        "original_price": 1999.00,
        "description": "Intel i9, 32GB RAM, 1TB SSD, NVIDIA RTX 4060.",
        "image": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.6,
        "reviews_count": 890,
        "in_stock": True,
        "views": 12400,
        "sold_count": 560
    },
    {
        "id": 12,
        "name": "iPad Pro 12.9-inch",
        "price": 1099.00,
        "description": "M2 chip, Liquid Retina XDR display, all-day battery.",
        "image": "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.8,
        "reviews_count": 1560,
        "in_stock": True,
        "views": 18900,
        "sold_count": 3200
    },
    {
        "id": 13,
        "name": "Microsoft Surface Pro 9",
        "price": 999.00,
        "original_price": 1199.00,
        "description": "2-in-1 laptop and tablet, Intel i7, 16GB RAM.",
        "image": "https://images.unsplash.com/photo-1587614382346-4ec70e388b28?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.4,
        "reviews_count": 670,
        "in_stock": True,
        "views": 8900,
        "sold_count": 1100
    },
    {
        "id": 14,
        "name": "ASUS ROG Gaming Desktop",
        "price": 2299.00,
        "description": "AMD Ryzen 9, RTX 4080, 32GB DDR5, 2TB NVMe SSD.",
        "image": "https://images.unsplash.com/photo-1587202372634-32705e3bf49c?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.7,
        "reviews_count": 450,
        "in_stock": True,
        "views": 7800,
        "sold_count": 320
    },
    
    # Smart Home
    {
        "id": 15,
        "name": "Amazon Echo Dot (5th Gen)",
        "price": 49.99,
        "original_price": 59.99,
        "description": "Smart speaker with Alexa, improved audio, temperature sensor.",
        "image": "https://images.unsplash.com/photo-1543512214-318c7553f230?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.6,
        "reviews_count": 8900,
        "in_stock": True,
        "views": 45000,
        "sold_count": 25000
    },
    {
        "id": 16,
        "name": "Ring Video Doorbell Pro 2",
        "price": 249.00,
        "description": "1536p HD video, 3D motion detection, Alexa compatible.",
        "image": "https://images.unsplash.com/photo-1558002038-1055907df827?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.5,
        "reviews_count": 3400,
        "in_stock": True,
        "views": 16700,
        "sold_count": 4200
    },
    {
        "id": 17,
        "name": "Philips Hue Smart Bulb Starter Kit",
        "price": 199.00,
        "original_price": 229.99,
        "description": "4 color bulbs + bridge, 16 million colors, voice control.",
        "image": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.7,
        "reviews_count": 5600,
        "in_stock": True,
        "views": 22000,
        "sold_count": 7800
    },
    {
        "id": 18,
        "name": "Nest Learning Thermostat",
        "price": 249.00,
        "description": "Auto-schedule, energy saving, remote control via app.",
        "image": "https://images.unsplash.com/photo-1545259741-2ea3ebf61fa3?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.6,
        "reviews_count": 2100,
        "in_stock": True,
        "views": 11200,
        "sold_count": 3400
    },
    {
        "id": 19,
        "name": "Arlo Pro 4 Security Camera",
        "price": 199.00,
        "original_price": 249.99,
        "description": "2K HDR, color night vision, wireless, weather resistant.",
        "image": "https://images.unsplash.com/photo-1557324232-b8917d3c3dcb?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.4,
        "reviews_count": 1890,
        "in_stock": True,
        "views": 9600,
        "sold_count": 2700
    },
    
    # Arts & Crafts
    {
        "id": 20,
        "name": "Cricut Maker 3",
        "price": 399.00,
        "description": "Smart cutting machine, cuts 300+ materials, Bluetooth.",
        "image": "https://images.unsplash.com/photo-1452860606245-08befc0ff44b?q=80&w=1000&auto=format&fit=crop",
        "category_id": 4,
        "rating": 4.8,
        "reviews_count": 4200,
        "in_stock": True,
        "views": 18900,
        "sold_count": 5600
    },
    {
        "id": 21,
        "name": "Professional Art Set - 120 Pieces",
        "price": 79.99,
        "original_price": 99.99,
        "description": "Colored pencils, markers, pastels, watercolors in wooden case.",
        "image": "https://images.unsplash.com/photo-1513364776144-60967b0f800f?q=80&w=1000&auto=format&fit=crop",
        "category_id": 4,
        "rating": 4.7,
        "reviews_count": 1560,
        "in_stock": True,
        "views": 8900,
        "sold_count": 3200
    },
    {
        "id": 22,
        "name": "Brother Sewing Machine",
        "price": 189.00,
        "description": "Computerized, 60 built-in stitches, automatic needle threader.",
        "image": "https://images.unsplash.com/photo-1597839447447-0a6e4c4b2b8e?q=80&w=1000&auto=format&fit=crop",
        "category_id": 4,
        "rating": 4.6,
        "reviews_count": 890,
        "in_stock": True,
        "views": 6700,
        "sold_count": 1200
    },
    
    # Fashion
    {
        "id": 23,
        "name": "Ray-Ban Aviator Sunglasses",
        "price": 169.00,
        "original_price": 199.00,
        "description": "Classic metal frame, 100% UV protection, polarized lenses.",
        "image": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.8,
        "reviews_count": 3400,
        "in_stock": True,
        "views": 15600,
        "sold_count": 6700
    },
    {
        "id": 24,
        "name": "Levi's 501 Original Jeans",
        "price": 89.50,
        "description": "Classic straight fit, button fly, 100% cotton denim.",
        "image": "https://images.unsplash.com/photo-1542272604-787c3835535d?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.6,
        "reviews_count": 5600,
        "in_stock": True,
        "views": 22000,
        "sold_count": 12000
    },
    {
        "id": 25,
        "name": "Nike Air Max Sneakers",
        "price": 140.00,
        "original_price": 160.00,
        "description": "Iconic visible Air cushioning, breathable mesh upper.",
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.7,
        "reviews_count": 8900,
        "in_stock": True,
        "views": 34000,
        "sold_count": 15600
    },
    {
        "id": 26,
        "name": "Fossil Leather Watch",
        "price": 125.00,
        "description": "Chronograph, stainless steel case, genuine leather strap.",
        "image": "https://images.unsplash.com/photo-1524592094714-0f0654e20314?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.5,
        "reviews_count": 2100,
        "in_stock": True,
        "views": 9800,
        "sold_count": 3400
    },
    
    # Health & Household
    {
        "id": 27,
        "name": "Fitbit Charge 6",
        "price": 159.95,
        "original_price": 179.95,
        "description": "Heart rate tracking, GPS, sleep monitoring, 7-day battery.",
        "image": "https://images.unsplash.com/photo-1575311373937-040b8e1fd5b6?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.4,
        "reviews_count": 4500,
        "in_stock": True,
        "views": 18900,
        "sold_count": 7800
    },
    {
        "id": 28,
        "name": "Dyson V15 Detect Vacuum",
        "price": 649.00,
        "description": "Laser dust detection, powerful suction, HEPA filtration.",
        "image": "https://images.unsplash.com/photo-1558317374-067fb5f30001?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.7,
        "reviews_count": 2890,
        "in_stock": True,
        "views": 14500,
        "sold_count": 3200
    },
    {
        "id": 29,
        "name": "Vitamix Professional Blender",
        "price": 449.00,
        "original_price": 549.99,
        "description": "2.2 HP motor, variable speed control, self-cleaning.",
        "image": "https://images.unsplash.com/photo-1585515320310-259814833e62?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.8,
        "reviews_count": 6700,
        "in_stock": True,
        "views": 23000,
        "sold_count": 8900
    },
    {
        "id": 30,
        "name": "Instant Pot Duo Plus",
        "price": 119.95,
        "description": "9-in-1 pressure cooker, 6 quart, stainless steel.",
        "image": "https://images.unsplash.com/photo-1585515320310-259814833e62?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.7,
        "reviews_count": 12000,
        "in_stock": True,
        "views": 45000,
        "sold_count": 23000
    },
    {
        "id": 31,
        "name": "Kindle Paperwhite",
        "price": 139.99,
        "original_price": 159.99,
        "description": "Waterproof, 6.8\" display, adjustable warm light, weeks of battery.",
        "image": "https://images.unsplash.com/photo-1592422746281-394f0f23e744?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.7,
        "reviews_count": 15600,
        "in_stock": True,
        "views": 67000,
        "sold_count": 34000
    },
    {
        "id": 32,
        "name": "JBL Flip 6 Bluetooth Speaker",
        "price": 129.95,
        "description": "Portable waterproof speaker, 12 hours playtime, powerful bass.",
        "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?q=80&w=1000&auto=format&fit=crop",
        "category_id": 1,
        "rating": 4.6,
        "reviews_count": 4200,
        "in_stock": True,
        "views": 18900,
        "sold_count": 8900
    },
    {
        "id": 33,
        "name": "Logitech MX Master 3S Mouse",
        "price": 99.99,
        "original_price": 119.99,
        "description": "Wireless ergonomic mouse, 8K DPI sensor, quiet clicks.",
        "image": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.8,
        "reviews_count": 6700,
        "in_stock": True,
        "views": 23000,
        "sold_count": 11200
    },
    {
        "id": 34,
        "name": "Samsung Galaxy Tab S9",
        "price": 799.99,
        "description": "11\" AMOLED display, Snapdragon 8 Gen 2, S Pen included.",
        "image": "https://images.unsplash.com/photo-1561154464-82e9adf32764?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.6,
        "reviews_count": 2100,
        "in_stock": True,
        "views": 12400,
        "sold_count": 3400
    },
    {
        "id": 35,
        "name": "Razer BlackWidow V4 Keyboard",
        "price": 179.99,
        "description": "Mechanical gaming keyboard, RGB lighting, programmable keys.",
        "image": "https://images.unsplash.com/photo-1595225476474-87563907a212?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.7,
        "reviews_count": 3400,
        "in_stock": True,
        "views": 15600,
        "sold_count": 5600
    },
    {
        "id": 36,
        "name": "LG 27\" 4K Monitor",
        "price": 449.00,
        "original_price": 549.00,
        "description": "UHD IPS display, HDR10, USB-C connectivity, height adjustable.",
        "image": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.6,
        "reviews_count": 1890,
        "in_stock": True,
        "views": 9800,
        "sold_count": 2700
    },
    {
        "id": 37,
        "name": "Western Digital 2TB SSD",
        "price": 179.99,
        "description": "Portable external SSD, 1050MB/s read speed, USB-C.",
        "image": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?q=80&w=1000&auto=format&fit=crop",
        "category_id": 2,
        "rating": 4.7,
        "reviews_count": 5600,
        "in_stock": True,
        "views": 22000,
        "sold_count": 9800
    },
    {
        "id": 38,
        "name": "Google Nest Hub Max",
        "price": 229.00,
        "original_price": 279.00,
        "description": "10\" smart display, built-in Nest Cam, video calls.",
        "image": "https://images.unsplash.com/photo-1558089687-f282ffcbc126?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.5,
        "reviews_count": 3400,
        "in_stock": True,
        "views": 16700,
        "sold_count": 5600
    },
    {
        "id": 39,
        "name": "TP-Link Kasa Smart Plug (4-Pack)",
        "price": 29.99,
        "description": "WiFi smart plugs, voice control, scheduling, energy monitoring.",
        "image": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.6,
        "reviews_count": 12000,
        "in_stock": True,
        "views": 45000,
        "sold_count": 28000
    },
    {
        "id": 40,
        "name": "August Smart Lock Pro",
        "price": 279.00,
        "description": "Keyless entry, remote access, auto-lock/unlock, works with Alexa.",
        "image": "https://images.unsplash.com/photo-1558002038-1055907df827?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.4,
        "reviews_count": 2100,
        "in_stock": True,
        "views": 11200,
        "sold_count": 3400
    },
    {
        "id": 41,
        "name": "Ecobee SmartThermostat",
        "price": 249.00,
        "original_price": 299.00,
        "description": "Voice control, room sensors, energy reports, Alexa built-in.",
        "image": "https://images.unsplash.com/photo-1545259741-2ea3ebf61fa3?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.7,
        "reviews_count": 4500,
        "in_stock": True,
        "views": 18900,
        "sold_count": 6700
    },
    {
        "id": 42,
        "name": "Wyze Cam v3",
        "price": 35.99,
        "description": "1080p HD indoor/outdoor camera, color night vision, weatherproof.",
        "image": "https://images.unsplash.com/photo-1557324232-b8917d3c3dcb?q=80&w=1000&auto=format&fit=crop",
        "category_id": 3,
        "rating": 4.5,
        "reviews_count": 8900,
        "in_stock": True,
        "views": 34000,
        "sold_count": 15600
    },
    {
        "id": 43,
        "name": "Silhouette Cameo 4",
        "price": 299.99,
        "description": "Digital cutting machine, 12\" cutting width, Bluetooth enabled.",
        "image": "https://images.unsplash.com/photo-1452860606245-08befc0ff44b?q=80&w=1000&auto=format&fit=crop",
        "category_id": 4,
        "rating": 4.7,
        "reviews_count": 3400,
        "in_stock": True,
        "views": 15600,
        "sold_count": 4500
    },
    {
        "id": 44,
        "name": "Faber-Castell Polychromos Pencils (36 Set)",
        "price": 89.99,
        "description": "Professional colored pencils, oil-based, lightfast pigments.",
        "image": "https://images.unsplash.com/photo-1513364776144-60967b0f800f?q=80&w=1000&auto=format&fit=crop",
        "category_id": 4,
        "rating": 4.9,
        "reviews_count": 2100,
        "in_stock": True,
        "views": 9800,
        "sold_count": 3400
    },
    {
        "id": 45,
        "name": "Crayola Inspiration Art Case",
        "price": 24.99,
        "original_price": 34.99,
        "description": "140 pieces, crayons, markers, colored pencils, portable case.",
        "image": "https://images.unsplash.com/photo-1513364776144-60967b0f800f?q=80&w=1000&auto=format&fit=crop",
        "category_id": 4,
        "rating": 4.6,
        "reviews_count": 5600,
        "in_stock": True,
        "views": 22000,
        "sold_count": 12000
    },
    {
        "id": 46,
        "name": "Yarn Bee Soft & Sleek Yarn (10 Pack)",
        "price": 39.99,
        "description": "Acrylic yarn bundle, assorted colors, perfect for knitting.",
        "image": "https://images.unsplash.com/photo-1452860606245-08befc0ff44b?q=80&w=1000&auto=format&fit=crop",
        "category_id": 4,
        "rating": 4.7,
        "reviews_count": 1890,
        "in_stock": True,
        "views": 8900,
        "sold_count": 4200
    },
    {
        "id": 47,
        "name": "Speedball Screen Printing Kit",
        "price": 69.99,
        "description": "Complete starter kit, inks, squeegee, screens, instructions.",
        "image": "https://images.unsplash.com/photo-1513364776144-60967b0f800f?q=80&w=1000&auto=format&fit=crop",
        "category_id": 4,
        "rating": 4.5,
        "reviews_count": 890,
        "in_stock": True,
        "views": 5600,
        "sold_count": 1890
    },
    {
        "id": 48,
        "name": "Adidas Ultraboost Running Shoes",
        "price": 180.00,
        "original_price": 200.00,
        "description": "Responsive cushioning, Primeknit upper, continental rubber outsole.",
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.7,
        "reviews_count": 6700,
        "in_stock": True,
        "views": 28000,
        "sold_count": 11200
    },
    {
        "id": 49,
        "name": "The North Face Jacket",
        "price": 199.00,
        "description": "Waterproof, breathable, insulated winter jacket, multiple pockets.",
        "image": "https://images.unsplash.com/photo-1551028719-00167b16eac5?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.8,
        "reviews_count": 4500,
        "in_stock": True,
        "views": 18900,
        "sold_count": 7800
    },
    {
        "id": 50,
        "name": "Michael Kors Handbag",
        "price": 298.00,
        "original_price": 398.00,
        "description": "Leather tote bag, gold-tone hardware, multiple compartments.",
        "image": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.6,
        "reviews_count": 3400,
        "in_stock": True,
        "views": 15600,
        "sold_count": 5600
    },
    {
        "id": 51,
        "name": "Calvin Klein Men's Belt",
        "price": 45.00,
        "description": "Genuine leather, reversible black/brown, signature buckle.",
        "image": "https://images.unsplash.com/photo-1624222247344-550fb60583c2?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.5,
        "reviews_count": 2100,
        "in_stock": True,
        "views": 9800,
        "sold_count": 4500
    },
    {
        "id": 52,
        "name": "Tommy Hilfiger Polo Shirt",
        "price": 49.50,
        "original_price": 69.50,
        "description": "Classic fit, 100% cotton pique, embroidered logo.",
        "image": "https://images.unsplash.com/photo-1586790170083-2f9ceadc732d?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.6,
        "reviews_count": 5600,
        "in_stock": True,
        "views": 22000,
        "sold_count": 9800
    },
    {
        "id": 53,
        "name": "Timex Weekender Watch",
        "price": 55.00,
        "description": "Casual analog watch, Indiglo night-light, interchangeable strap.",
        "image": "https://images.unsplash.com/photo-1524592094714-0f0654e20314?q=80&w=1000&auto=format&fit=crop",
        "category_id": 5,
        "rating": 4.7,
        "reviews_count": 4200,
        "in_stock": True,
        "views": 16700,
        "sold_count": 7800
    },
    {
        "id": 54,
        "name": "Garmin Forerunner 255",
        "price": 349.99,
        "description": "GPS running smartwatch, training metrics, 14-day battery life.",
        "image": "https://images.unsplash.com/photo-1575311373937-040b8e1fd5b6?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.7,
        "reviews_count": 3400,
        "in_stock": True,
        "views": 15600,
        "sold_count": 5600
    },
    {
        "id": 55,
        "name": "Philips Sonicare Toothbrush",
        "price": 89.99,
        "original_price": 119.99,
        "description": "Electric toothbrush, pressure sensor, 2-week battery, travel case.",
        "image": "https://images.unsplash.com/photo-1607613009820-a29f7bb81c04?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.6,
        "reviews_count": 8900,
        "in_stock": True,
        "views": 34000,
        "sold_count": 15600
    },
    {
        "id": 56,
        "name": "Ninja Air Fryer",
        "price": 129.99,
        "description": "4-quart capacity, 400°F max temp, dishwasher safe basket.",
        "image": "https://images.unsplash.com/photo-1585515320310-259814833e62?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.8,
        "reviews_count": 12000,
        "in_stock": True,
        "views": 45000,
        "sold_count": 23000
    },
    {
        "id": 57,
        "name": "Keurig K-Elite Coffee Maker",
        "price": 169.99,
        "original_price": 199.99,
        "description": "Single serve, iced coffee setting, 75oz reservoir, strong brew.",
        "image": "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.5,
        "reviews_count": 9800,
        "in_stock": True,
        "views": 38000,
        "sold_count": 18900
    },
    {
        "id": 58,
        "name": "iRobot Roomba j7+",
        "price": 799.99,
        "description": "Self-emptying robot vacuum, obstacle avoidance, smart mapping.",
        "image": "https://images.unsplash.com/photo-1558317374-067fb5f30001?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.6,
        "reviews_count": 4500,
        "in_stock": True,
        "views": 22000,
        "sold_count": 6700
    },
    {
        "id": 59,
        "name": "Waterpik Water Flosser",
        "price": 69.99,
        "description": "Electric dental flosser, 10 pressure settings, 7 tips included.",
        "image": "https://images.unsplash.com/photo-1607613009820-a29f7bb81c04?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.7,
        "reviews_count": 11200,
        "in_stock": True,
        "views": 42000,
        "sold_count": 19800
    },
    {
        "id": 60,
        "name": "Cuisinart Food Processor",
        "price": 199.00,
        "original_price": 249.00,
        "description": "14-cup capacity, stainless steel blades, multiple attachments.",
        "image": "https://images.unsplash.com/photo-1585515320310-259814833e62?q=80&w=1000&auto=format&fit=crop",
        "category_id": 6,
        "rating": 4.7,
        "reviews_count": 6700,
        "in_stock": True,
        "views": 28000,
        "sold_count": 11200
    }
]

CATEGORIES_DB = [
    {"id": 1, "name": "Electronics"},
    {"id": 2, "name": "Computers"},
    {"id": 3, "name": "Smart Home"},
    {"id": 4, "name": "Arts & Crafts"},
    {"id": 5, "name": "Fashion"},
    {"id": 6, "name": "Health & Household"}
]

# API Endpoints
@app.get("/")
def read_root():
    return {
        "message": "Welcome to Premium.lk E-commerce API",
        "version": "1.0.0",
        "endpoints": {
            "products": "/products",
            "categories": "/categories",
            "product_by_id": "/products/{id}",
            "docs": "/docs"
        }
    }

@app.get("/products", response_model=List[Product])
def get_products(
    category_id: Optional[int] = None, 
    min_price: Optional[float] = None, 
    max_price: Optional[float] = None,
    search: Optional[str] = None
):
    """Get all products with optional filters"""
    products = PRODUCTS_DB.copy()
    
    if category_id:
        products = [p for p in products if p.get("category_id") == category_id]
    
    if min_price is not None:
        products = [p for p in products if p["price"] >= min_price]
    
    if max_price is not None:
        products = [p for p in products if p["price"] <= max_price]
        
    if search:
        search_lower = search.lower()
        products = [
            p for p in products 
            if search_lower in p["name"].lower() or search_lower in p["description"].lower()
        ]
    
    return products

@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    """Get a single product by ID"""
    product = next((p for p in PRODUCTS_DB if p["id"] == product_id), None)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.get("/categories", response_model=List[Category])
def get_categories():
    """Get all categories"""
    return CATEGORIES_DB

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "products_count": len(PRODUCTS_DB)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
