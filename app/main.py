from fastapi import FastAPI

from app.routers import auth, users, tasks, admin

app = FastAPI(
    title="TaskFlow API",
    description="Task management API with JWT authentication and RBAC",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tasks.router)
app.include_router(admin.router)


@app.get("/")
def root():
    return {"message": "TaskFlow API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}