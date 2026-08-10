import re
raw_products = [
    {"product_code": "P301", "type": "Điện thoại", "price": 12000000, "status": "available"},
    {"product_code": " p101 ", "type": "Gia dụng", "price": 500000, "status": "available"},
    {"product_code": "P202", "type": "Laptop", "price": 25000000, "status": "out_of_stock"},
    {"product_code": "P102", "type": "Gia dụng", "price": 600000, "status": "maintenance"},
    {"product_code": "P302", "type": "Điện thoại", "price": 15000000, "status": "available"}
]

def clean_and_validate_products(products: list) -> list:
    cleaned_list = []
    pattern = r"^[PP]\d{3}$"
    for item in products:
        raw_code = item.get("product_code", "")
        cleaned_code = raw_code.strip().upper()
        if re.match(pattern, cleaned_code):
            product_copy = item.copy()
            product_copy["product_code"] = cleaned_code
            cleaned_list.append(product_copy)
    return cleaned_list

def search_products(products: list, max_price: float, status: str = None) -> list:
    results = []
    for product in products:
        match_price = product["price"] <= max_price
        match_status = (status is None) or (product.get("status") == status)
        if match_price and match_status:
            results.append(product)
    return results

def sort_products_by_price_desc(products: list) -> list:
    arr = [p.copy() for p in products]
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j]["price"] < arr[j + 1]["price"]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

if __name__ == "__main__":
    print("1. Dữ liệu sau chuẩn hóa")
    valid_products = clean_and_validate_products(raw_products)
    print(valid_products)

    print("2. Tìm kiếm tuyến tính (Giá <= 15 triệu, Status = 'available')")
    search_res = search_products(valid_products, max_price=15000000, status="available")
    print(search_res)
    
    print("3. Sắp xếp giảm dần theo giá")
    sorted_res = sort_products_by_price_desc(valid_products)
    print(sorted_res)