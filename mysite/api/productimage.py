from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageOutSchema, ProductImageInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, APIRouter
from typing import List


product_image_router = APIRouter(prefix="/product", tags=['product'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_image_router.post('/', response_model=ProductImageOutSchema)
async def create_product_image(product_image: ProductImageInputSchema, db: Session = Depends(get_db)):
    product_image_db = ProductImage(**product_image.dict())
    db.add(product_image_db)
    db.commit()
    db.refresh(product_image_db)
    return product_image_db


@product_image_router.get('/', response_model=List[ProductImageOutSchema])
async def list_product_image(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_image_router.get('/{product_image_id}/', response_model=ProductImageOutSchema)
async def detail_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product:
        raise HTTPException(detail="Мондай жок", status_code=400)
    return product


@product_image_router.put('/{product_image_id}/', response_model=dict)
async def update_product(product_image_id: int, product_image: ProductImageInputSchema,
                          db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(detail="Мондай жок Дейм", status_code=400)

    for productimage_key, productimage_value in product_image_db.dict().items():
        setattr(product_image_db, productimage_key, productimage_value)

        db.commit()
        db.refresh(product_image_db)
        return {'message': 'Продукт озгорулду'}


@product_image_router.delete('/{product_image_id}/', response_model=dict)
async def delete_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
            raise HTTPException(detail="Мондай жок Дейм", status_code=400)

    db.delete(product_image_db)
    db.commit()
    return {'message': 'Продукт Удалено'}

