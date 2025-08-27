from json import load
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.user_routes import router as user_router
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="FastAPI MVC Example")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(user_router)

@app.get("/")
def root():
    return {"message": "FastAPI MVC running!"}
