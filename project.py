# Defective Product Detection using Thresholding and Sorting
# Sample product data (can be replaced with sensor or image features)
products = [
    {"id": 1, "size": 10.1},
    {"id": 2, "size": 9.5},
    {"id": 3, "size": 10.4},
    {"id": 4, "size": 11.2},
    {"id": 5, "size": 10.0},
]
# Define thresholds (example: size)
THRESH_LOW = 9.8
THRESH_HIGH = 10.5
# Lists to store classification
good_products = []
defective_products = []
# Thresholding and classification
for product in products:
    if THRESH_LOW <= product["size"] <= THRESH_HIGH:
        good_products.append(product)
    else:
        defective_products.append(product)

# Sorting by size
good_products_sorted = sorted(good_products, key=lambda x: x["size"])
defective_products_sorted = sorted(defective_products, key=lambda x: x["size"])

# Display results
print("Good Products (sorted):")
for p in good_products_sorted:
    print(f"ID: {p['id']}, Size: {p['size']}")

print("\nDefective Products (sorted):")
for p in defective_products_sorted:
    print(f"ID: {p['id']}, Size: {p['size']}")
