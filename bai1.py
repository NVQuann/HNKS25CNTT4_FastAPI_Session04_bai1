from fastapi import FastAPI
app = FastAPI()
products : list[dict[str, int | str]] = [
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
    
""" 
    PHÂN TÍCH LỖI:
    1. khi gọi Get /products/1 thì sẽ là lỗi 404 Not Found
    => Tại vì không có get "/products/1" mà là phần
    người dùng code chỉ có "/products/product_id"
    
    dòng code thứ 8 sẽ khai báo sai Path Parameter 
    Tại vì  "/products/product_id" la một endpoint cố định 
    giả sử ta truy cấp vào product_id là 1, 10, hoặc 100 thì sẽ clinet 
    gửi request đó lên nhưng không khớp với path từ đó 
    
    Endpoint đó cần sửa thành "/products/{product_id}"
    SỬA CODE
"""