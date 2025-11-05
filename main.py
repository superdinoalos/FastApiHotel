from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
import uvicorn
from typing import List

from database import SessionLocal
from models import Country, City, Hotel, Room, Booking, Review, UserProfile
from Schema import CountrySchema, CitySchema, HotelSchema, RoomSchema, BookingSchema, BookingSchema, UserProfileSchema, \
    ReviewSchema


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



booking_app = FastAPI()



@booking_app.post("/countries/", response_model=CountrySchema)
async def create_country(country: CountrySchema, db: Session = Depends(get_db)):
    country_db = Country(**country.dict())
    db.add(country_db)
    db.commit()
    db.refresh(country_db)
    return country_db


@booking_app.get("/countries/", response_model=List[CountrySchema])
async def list_countries(db: Session = Depends(get_db)):
    return db.query(Country).all()



@booking_app.post("/cities/", response_model=CitySchema)
async def create_city(city: CitySchema, db: Session = Depends(get_db)):
    city_db = City(**city.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return city_db


@booking_app.get("/cities/", response_model=List[CitySchema])
async def list_cities(db: Session = Depends(get_db)):
    return db.query(City).all()



@booking_app.post("/hotels/", response_model=HotelSchema)
async def create_hotel(hotel: HotelSchema, db: Session = Depends(get_db)):
    hotel_db = Hotel(**hotel.dict())
    db.add(hotel_db)
    db.commit()
    db.refresh(hotel_db)
    return hotel_db


@booking_app.get("/hotels/", response_model=List[HotelSchema])
async def list_hotels(db: Session = Depends(get_db)):
    return db.query(Hotel).all()


@booking_app.get("/hotels/{hotel_id}/", response_model=HotelSchema)
async def get_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).get(hotel_id)
    if not hotel_db:
        raise HTTPException(status_code=404, detail="Hotel not found")
    return hotel_db


@booking_app.delete("/hotels/{hotel_id}/", response_model=dict)
async def delete_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel_db = db.query(Hotel).get(hotel_id)
    if not hotel_db:
        raise HTTPException(status_code=404, detail="Hotel not found")
    db.delete(hotel_db)
    db.commit()
    return {"message": "Deleted"}



@booking_app.post("/rooms/", response_model=RoomSchema)
async def create_room(room: RoomSchema, db: Session = Depends(get_db)):
    room_db = Room(**room.dict())
    db.add(room_db)
    db.commit()
    db.refresh(room_db)
    return room_db


@booking_app.get("/rooms/", response_model=List[RoomSchema])
async def list_rooms(db: Session = Depends(get_db)):
    return db.query(Room).all()



@booking_app.post("/bookings/", response_model=BookingSchema)
async def create_booking(booking: BookingSchema, db: Session = Depends(get_db)):
    booking_db = Booking(**booking.dict())
    db.add(booking_db)
    db.commit()
    db.refresh(booking_db)
    return booking_db


@booking_app.get("/bookings/", response_model=List[BookingSchema])
async def list_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).all()


@booking_app.post("/reviews/", response_model=ReviewSchema)
async def create_review(review: ReviewSchema, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db


@booking_app.get("/reviews/", response_model=List[ReviewSchema])
async def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()



@booking_app.post("/users/", response_model=UserProfileSchema)
async def create_user(user: UserProfileSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db


@booking_app.get("/users/", response_model=List[UserProfileSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()



if __name__ == "__main__":
    uvicorn.run(booking_app, host="127.0.0.1", port=8000)