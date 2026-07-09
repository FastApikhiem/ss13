from datetime import datetime

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import MenuItem
from schemas import MenuItemCreate, MenuItemUpdate
from services import *

Base.metadata.create_all(bind=engine)

app = FastAPI()


def response(
        status_code,
        message,
        error,
        data,
        path
):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/menu-items")
def create(
        item: MenuItemCreate,
        db: Session = Depends(get_db)
):

    data = create_menu_item(db, item)

    return response(
        200,
        "Thêm món ăn thành công",
        None,
        data,
        "/menu-items"
    )


@app.get("/menu-items")
def get_all(
        db: Session = Depends(get_db)
):

    data = get_all_menu_items(db)

    return response(
        200,
        "Lấy danh sách thành công",
        None,
        data,
        "/menu-items"
    )


@app.get("/menu-items/{item_id}")
def get_one(
        item_id: int,
        db: Session = Depends(get_db)
):

    data = get_menu_item(db, item_id)

    return response(
        200,
        "Lấy chi tiết thành công",
        None,
        data,
        f"/menu-items/{item_id}"
    )


@app.put("/menu-items/{item_id}")
def update(
        item_id: int,
        item: MenuItemUpdate,
        db: Session = Depends(get_db)
):

    data = update_menu_item(
        db,
        item_id,
        item
    )

    return response(
        200,
        "Cập nhật món ăn thành công",
        None,
        data,
        f"/menu-items/{item_id}"
    )


@app.delete("/menu-items/{item_id}")
def delete(
        item_id: int,
        db: Session = Depends(get_db)
):

    delete_menu_item(
        db,
        item_id
    )

    return response(
        200,
        "Xóa món ăn thành công",
        None,
        None,
        f"/menu-items/{item_id}"
    )