"""  
Phân tích lỗi:
    - Khi gọi GET /products/1, hệ thống trả về 404 Not Found vì không tìm thấy route nào khớp chính xác với đường dẫn /products/1. Nó chỉ đang lắng nghe tại đường dẫn cố định /products/product_id.
    - Dòng: @app.get("/products/product_id") đang khai báo sai Path Parameter
    - /products/product_id không phải là Path Parameter vì không có dấu ngoặc nhọn {} bao quanh product_id
    - Endpoint đúng cần sửa thành -> @app.get("/products/{product_id}")
"""

from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }