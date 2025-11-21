from fastapi import FastAPI
from fastapi import HTTPException, Depends
from typing import List
from sqlalchemy.orm import Session

from fastapi.middleware.cors import CORSMiddleware
from database import engine, session_local, Base
from class_schema import User, UserCreate, Post, PostCreate
from table_model import User as UserTable, Post as PostTable

app = FastAPI()

#найстройка CORS
origins = [
    "http://localhost:8080",    # фронтенд работает на порту 8080
    "http://127.0.0.1:8080",    # тот же, что и localhost
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # разрешенные источники
    allow_credentials=True,
    allow_methods=["*"],  # все методы
    allow_headers=["*"],  # все заголовки
)

Base.metadata.create_all(bind=engine)

def database():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

@app.post("/users/", response_model=User)
async def create_user(user: UserCreate, db: Session = Depends(database)) -> User:
    try:
        user = UserTable(name=user.name, age=user.age)
        db.add(user)
        db.commit()
        db.refresh(user)
        print(f"User created: {user}")
        return user
    except Exception as e:
        print(f"Error during user creation: {e}")
        raise HTTPException(status_code=500, detail="Error creating user")

@app.post("/posts/", response_model=Post)
async def create_post(post: PostCreate, db: Session = Depends(database)) -> Post:
    user = db.query(UserTable).filter(UserTable.id == post.author_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    post = PostTable(title=post.title, body=post.body, author_id=user.id)
    db.add(post)
    db.commit()
    db.refresh(post)

    return post

@app.get("/posts/", response_model = List[Post])
async def get_posts(db: Session = Depends(database)):
    return db.query(PostTable).all()

@app.get("/users/", response_model=List[User])
async def get_users(db: Session = Depends(database)) -> List[User]:
    return db.query(UserTable).all()


@app.get("/users/{name}", response_model=User)
async def get_user(name: str, db: Session = Depends(database)):
    user = db.query(UserTable).filter(UserTable.name == name).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user
