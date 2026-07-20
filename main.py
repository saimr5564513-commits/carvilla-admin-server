import os
from fastapi import FastAPI
import uvicorn
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware


from config.database import Base, engine
from routes.menu_route import router as MenuRoute
from routes.services_card_route import router as Services_CardRoute
# from routes.newest_car_route import router as Newest_CarRoute
from controller.newest_car_controller import router as Newest_CarRoute
from controller.featured_car_controller import router as Featured_CarRoute

load_dotenv()

app = FastAPI(title="Carvilla")

# Create tables(Models) in database if not exist
Base.metadata.create_all(bind = engine)
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173/",
    
 ]
# cors - allow all origins (change for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Routes Set Here
app.include_router(MenuRoute)
app.include_router(router=Services_CardRoute)
app.include_router(router=Newest_CarRoute)
app.include_router(router=Featured_CarRoute)

hostIP = os.getenv('SYS_IP')
hostPort = int(os.getenv('SYS_PORT'))

if __name__ == "__main__":
    uvicorn.run("main:app",host=hostIP, port=hostPort, reload=True)
