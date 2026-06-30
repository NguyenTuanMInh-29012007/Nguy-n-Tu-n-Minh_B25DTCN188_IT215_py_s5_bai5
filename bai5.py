from fastapi import FastAPI

app = FastAPI()


products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "is_active": True},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "is_active": True},
    {"id": 3, "code": "SP003", "name": "Monitor", "price": 2500000, "is_active": False},
]


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            if not product['is_active']:
                return {
                    'status': 400,
                    'message': "Product already inactive"
                }
            
            product["is_active"] = False
            return {
                "status": 200,
                "messgae": "Ngừng kinh doanh thành công",
                "data": products,
            }
    return {"status": 404, "message": f"Không tìm thấy sản phẩm với ID {product_id}"}
