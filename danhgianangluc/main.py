from fastapi import FastAPI, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session, joinedload

from database import engine, Base, get_db
import models
import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product Management System")


@app.post("/products", response_model=schemas.APIResponse, status_code=status.HTTP_201_CREATED)
def create_product(product_in: schemas.ProductCreate, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == product_in.category_id).first()
    if not category:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content=schemas.APIResponse(
                statusCode=404,
                error="Not Found",
                message=f"Loại sản phẩm với ID {product_in.category_id} không tồn tại",
                data=None
            ).model_dump()
        )

    existing_code = db.query(models.Product).filter(models.Product.product_code == product_in.product_code).first()
    if existing_code:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=schemas.APIResponse(
                statusCode=400,
                error="Bad Request",
                message=f"Mã sản phẩm '{product_in.product_code}' đã tồn tại",
                data=None
            ).model_dump()
        )
    new_product = models.Product(
        product_code=product_in.product_code,
        price=product_in.price,
        category_id=product_in.category_id
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    product_data = schemas.ProductResponse.model_validate(new_product).model_dump()

    return schemas.APIResponse(
        statusCode=201,
        error=None,
        message="Thêm mới sản phẩm thành công",
        data=product_data
    )

@app.get("/products", response_model=schemas.APIResponse)
def get_products(db: Session = Depends(get_db)):
    products = db.query(models.Product).options(joinedload(models.Product.category)).all()
    
    products_data = [
        schemas.ProductResponse.model_validate(p).model_dump() for p in products
    ]

    return schemas.APIResponse(
        statusCode=200,
        error=None,
        message="Lấy danh sách sản phẩm thành công",
        data=products_data
    )

@app.delete("/categories/{id}", response_model=schemas.APIResponse)
def delete_category(id: int, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == id).first()
    if not category:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content=schemas.APIResponse(
                statusCode=404,
                error="Not Found",
                message=f"Không tìm thấy loại sản phẩm có ID {id}",
                data=None
            ).model_dump()
        )
    has_products = db.query(models.Product).filter(models.Product.category_id == id).first()
    if has_products:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=schemas.APIResponse(
                statusCode=400,
                error="Bad Request",
                message="Không thể xóa loại sản phẩm này vì đang có sản phẩm liên kết",
                data=None
            ).model_dump()
        )

    db.delete(category)
    db.commit()

    return schemas.APIResponse(
        statusCode=200,
        error=None,
        message=f"Xóa loại sản phẩm ID {id} thành công",
        data=None
    )