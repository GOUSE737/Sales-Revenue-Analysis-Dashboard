"""
Sales & Revenue Analysis Dashboard
Step 1: Dataset Generation
Generates 5500+ rows of realistic Indian e-commerce sales data
"""

import pandas as pd
import numpy as np
import random
import os
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

# ── Indian Names ─────────────────────────────────────────────────────────────
first_names_m = ["Arjun","Rahul","Vikram","Suresh","Rajesh","Amit","Rohit","Karan",
                 "Deepak","Nikhil","Sanjay","Manish","Arun","Vivek","Pranav",
                 "Gaurav","Harsh","Ankit","Sachin","Mohit","Kunal","Varun","Tarun"]
first_names_f = ["Priya","Sneha","Pooja","Anjali","Kavya","Neha","Divya","Shreya",
                 "Meera","Riya","Nisha","Asha","Sunita","Rekha","Geeta","Ananya",
                 "Pallavi","Swati","Rashmi","Shweta","Shalini","Preeti","Mamta"]
last_names   = ["Sharma","Verma","Singh","Gupta","Patel","Kumar","Joshi","Mehta",
                "Nair","Reddy","Rao","Iyer","Pillai","Mishra","Pandey","Chauhan",
                "Dubey","Tiwari","Yadav","Shah","Desai","Kapoor","Malhotra","Bajaj"]

# ── Indian States / Cities / Regions ─────────────────────────────────────────
state_city = {
    "Maharashtra":  {"cities":["Mumbai","Pune","Nagpur","Nashik","Aurangabad"],   "region":"West"},
    "Karnataka":    {"cities":["Bengaluru","Mysuru","Hubli","Mangaluru","Belagavi"],"region":"South"},
    "Tamil Nadu":   {"cities":["Chennai","Coimbatore","Madurai","Salem","Tiruchirappalli"],"region":"South"},
    "Delhi":        {"cities":["New Delhi","Dwarka","Rohini","Janakpuri","Pitampura"],"region":"North"},
    "Uttar Pradesh":{"cities":["Lucknow","Kanpur","Agra","Varanasi","Meerut"],    "region":"North"},
    "West Bengal":  {"cities":["Kolkata","Howrah","Durgapur","Siliguri","Asansol"],"region":"East"},
    "Telangana":    {"cities":["Hyderabad","Warangal","Nizamabad","Khammam","Karimnagar"],"region":"South"},
    "Gujarat":      {"cities":["Ahmedabad","Surat","Vadodara","Rajkot","Gandhinagar"],"region":"West"},
    "Rajasthan":    {"cities":["Jaipur","Jodhpur","Udaipur","Kota","Bikaner"],    "region":"North"},
    "Punjab":       {"cities":["Ludhiana","Amritsar","Chandigarh","Jalandhar","Patiala"],"region":"North"},
    "Bihar":        {"cities":["Patna","Gaya","Muzaffarpur","Bhagalpur","Darbhanga"],"region":"East"},
    "Madhya Pradesh":{"cities":["Bhopal","Indore","Gwalior","Jabalpur","Ujjain"], "region":"Central"},
    "Andhra Pradesh":{"cities":["Visakhapatnam","Vijayawada","Guntur","Nellore","Kurnool"],"region":"South"},
    "Odisha":       {"cities":["Bhubaneswar","Cuttack","Rourkela","Berhampur","Sambalpur"],"region":"East"},
    "Kerala":       {"cities":["Thiruvananthapuram","Kochi","Kozhikode","Thrissur","Kollam"],"region":"South"},
}

# ── Products ──────────────────────────────────────────────────────────────────
products = {
    "Electronics": {
        "items": [
            ("Samsung Galaxy M34","Mobile Phones"),("iPhone 14","Mobile Phones"),
            ("OnePlus Nord 3","Mobile Phones"),("Redmi Note 12","Mobile Phones"),
            ("HP Pavilion Laptop","Laptops"),("Dell Inspiron 15","Laptops"),
            ("Lenovo IdeaPad","Laptops"),("ASUS VivoBook","Laptops"),
            ("Sony WH-1000XM5","Headphones"),("boAt Rockerz 550","Headphones"),
            ("Samsung 43\" Smart TV","Television"),("LG 32\" LED TV","Television"),
            ("Canon EOS 1500D","Camera"),("Sony Alpha ZV-E10","Camera"),
        ],
        "price_range": (499, 89999),
    },
    "Fashion": {
        "items": [
            ("Levi's 511 Slim Jeans","Mens Clothing"),("Puma Track Pants","Mens Clothing"),
            ("Arrow Formal Shirt","Mens Clothing"),("Raymond Suit","Mens Clothing"),
            ("Biba Kurta Set","Womens Clothing"),("W Ethnic Dress","Womens Clothing"),
            ("Nike Air Max Shoes","Footwear"),("Adidas Ultraboost","Footwear"),
            ("Woodland Leather Shoes","Footwear"),("Fabindia Dupatta","Accessories"),
            ("Titan Fastrack Watch","Accessories"),("Fossil Leather Belt","Accessories"),
        ],
        "price_range": (299, 12999),
    },
    "Home & Kitchen": {
        "items": [
            ("Prestige Pressure Cooker","Kitchen Appliances"),("Pigeon Mixer Grinder","Kitchen Appliances"),
            ("Philips Air Fryer","Kitchen Appliances"),("Bajaj Induction Cooktop","Kitchen Appliances"),
            ("Sleepwell Mattress","Furniture"),("Nilkamal Plastic Chair","Furniture"),
            ("Asian Paints Wall Paint","Home Decor"),("Fabindia Cushion Cover","Home Decor"),
            ("Dyson V11 Vacuum","Cleaning"),("Scotch Brite Mop","Cleaning"),
        ],
        "price_range": (199, 24999),
    },
    "Books & Stationery": {
        "items": [
            ("Atomic Habits - James Clear","Self Help"),("Rich Dad Poor Dad","Self Help"),
            ("Wings of Fire - APJ Abdul Kalam","Biography"),("The Alchemist","Fiction"),
            ("Competitive Programming Book","Education"),("UPSC Study Material Set","Education"),
            ("Classmate Notebook Set","Stationery"),("Camlin Geometry Box","Stationery"),
            ("Parker Pen Set","Stationery"),
        ],
        "price_range": (99, 1999),
    },
    "Sports & Fitness": {
        "items": [
            ("Cosco Football","Outdoor Sports"),("Nivia Basketball","Outdoor Sports"),
            ("Yonex Badminton Racket","Racket Sports"),("SG Cricket Bat","Cricket"),
            ("MuscleBlaze Whey Protein","Supplements"),("ON Gold Standard Whey","Supplements"),
            ("Yoga Mat Premium","Yoga & Fitness"),("Resistance Band Set","Yoga & Fitness"),
            ("Adidas Running Shoes","Footwear"),("Dumbbell Set 20kg","Gym Equipment"),
        ],
        "price_range": (199, 14999),
    },
    "Health & Beauty": {
        "items": [
            ("Lakme Foundation","Makeup"),("Maybelline Mascara","Makeup"),
            ("Himalaya Face Wash","Skincare"),("Biotique Sunscreen","Skincare"),
            ("Dove Shampoo 650ml","Haircare"),("Pantene Conditioner","Haircare"),
            ("Omron Blood Pressure Monitor","Health Devices"),("Dr. Morepen Glucometer","Health Devices"),
            ("Dabur Chyawanprash","Nutrition"),("Patanjali Ghee 1kg","Nutrition"),
        ],
        "price_range": (99, 4999),
    },
}

payment_methods  = ["UPI","Credit Card","Debit Card","Net Banking","Cash on Delivery","EMI"]
shipping_modes   = ["Standard","Express","Same Day","Economy"]
delivery_statuses = ["Delivered","Pending","Cancelled","Returned"]
delivery_weights = [0.78, 0.10, 0.07, 0.05]

# ── Generate rows ─────────────────────────────────────────────────────────────
rows = []
order_id = 10001
start_date = datetime(2023, 1, 1)
end_date   = datetime(2024, 12, 31)

for _ in range(5500):
    gender = random.choice(["Male","Female"])
    fname  = random.choice(first_names_m if gender == "Male" else first_names_f)
    lname  = random.choice(last_names)
    name   = f"{fname} {lname}"

    state  = random.choice(list(state_city.keys()))
    city   = random.choice(state_city[state]["cities"])
    region = state_city[state]["region"]

    age    = int(np.random.normal(32, 9))
    age    = max(18, min(65, age))

    # Random date weighted toward 2023-2024
    delta  = (end_date - start_date).days
    order_date = start_date + timedelta(days=random.randint(0, delta))

    category   = random.choice(list(products.keys()))
    prod_data  = products[category]
    prod_name, sub_cat = random.choice(prod_data["items"])
    lo, hi     = prod_data["price_range"]
    unit_price = round(random.uniform(lo, hi), 2)

    qty        = random.choices([1,2,3,4,5], weights=[40,25,18,10,7])[0]
    discount   = random.choices([0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30],
                                 weights=[30, 15, 20, 15, 10, 7, 3])[0]
    revenue    = round(unit_price * qty * (1 - discount), 2)
    cost_pct   = random.uniform(0.45, 0.75)
    cost       = round(unit_price * qty * cost_pct, 2)
    profit     = round(revenue - cost, 2)

    payment    = random.choice(payment_methods)
    shipping   = random.choice(shipping_modes)
    delivery   = random.choices(delivery_statuses, weights=delivery_weights)[0]

    rows.append({
        "Order_ID":        f"ORD-{order_id}",
        "Order_Date":      order_date.strftime("%Y-%m-%d"),
        "Customer_Name":   name,
        "Gender":          gender,
        "Age":             age,
        "State":           state,
        "City":            city,
        "Region":          region,
        "Product_Category":category,
        "Product_Name":    prod_name,
        "Quantity":        qty,
        "Unit_Price":      unit_price,
        "Revenue":         revenue,
        "Cost":            cost,
        "Profit":          profit,
        "Discount":        discount,
        "Payment_Method":  payment,
        "Shipping_Mode":   shipping,
        "Delivery_Status": delivery,
    })
    order_id += 1

df = pd.DataFrame(rows)

# ── Inject realistic "dirty data" ─────────────────────────────────────────────
# 1. Duplicate ~80 rows
dup_idx = df.sample(80, random_state=1).index
df = pd.concat([df, df.loc[dup_idx]], ignore_index=True)

# 2. Missing values (~2-4%)
for col in ["Customer_Name","Age","City","Discount","Payment_Method","Delivery_Status"]:
    mask = df.sample(frac=0.025, random_state=2).index
    df.loc[mask, col] = np.nan

# 3. Inconsistent formatting
mask_g  = df.sample(frac=0.03, random_state=3).index
df.loc[mask_g, "Gender"] = df.loc[mask_g, "Gender"].map(
    lambda x: x.lower() if isinstance(x, str) else x)

mask_r = df.sample(frac=0.02, random_state=4).index
df.loc[mask_r, "Region"] = df.loc[mask_r, "Region"].map(
    lambda x: x.upper() if isinstance(x, str) else x)

mask_pm = df.sample(frac=0.02, random_state=5).index
df.loc[mask_pm, "Payment_Method"] = df.loc[mask_pm, "Payment_Method"].map(
    lambda x: x.lower() if isinstance(x, str) else x)

# 4. Mixed date formats
mask_d = df.sample(frac=0.04, random_state=6).index
df.loc[mask_d, "Order_Date"] = df.loc[mask_d, "Order_Date"].apply(
    lambda d: datetime.strptime(d, "%Y-%m-%d").strftime("%d/%m/%Y") if isinstance(d, str) else d)

# 5. A few outlier prices
df.loc[df.sample(10, random_state=7).index, "Unit_Price"] = -99.0
df.loc[df.sample(5,  random_state=8).index, "Unit_Price"] = 999999.0

# ── Save ──────────────────────────────────────────────────────────────────────
os.makedirs("/home/claude/sales_dashboard/data", exist_ok=True)
df.to_csv("/home/claude/sales_dashboard/data/raw_sales_data.csv", index=False)
print(f"✅  Raw dataset saved: {len(df):,} rows × {len(df.columns)} columns")
print(df.dtypes)
