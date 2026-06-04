import uvicorn
from fastapi import FastAPI
from app.core.config import settings
from app.db.session import engine, Base
from app.apis import department, employee


Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME, version="1.0.0")


app.include_router(department.router)
app.include_router(employee.router)

@app.get("/")
def root():
    return {"message": "Department va Employee boshqaruv tizimi API siga xush kelibsiz!"}

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)