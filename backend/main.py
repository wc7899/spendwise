from fastapi import FastAPI
from backend.models import ShoppingTrip
from backend.database import (
    get_shopping_trips,
    get_trip_total,
    get_trip_items,
    add_shopping_trip,
    get_spending_by_category,
    get_spending_by_store,
    get_monthly_spending
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="SpendWise API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Welcome to SpendWise!"}


@app.get("/trips")
def get_trips(
    start_date: str | None = None,
    end_date: str | None = None
):
    trips = get_shopping_trips(start_date, end_date)

    results = []

    for trip in trips:
        trip_id, store, purchase_date = trip

        items = get_trip_items(trip_id)
        total = get_trip_total(trip_id)

        results.append({
            "id": trip_id,
            "store": store,
            "purchase_date": purchase_date,
            "items": [
                {
                    "item_name": item[0],
                    "amount": item[1],
                    "category": item[2]
                }
                for item in items
            ],
            "total": total
        })

    return results


@app.post("/trips")
def create_trip(trip: ShoppingTrip):
    items = [
        item.model_dump()
        for item in trip.items
    ]

    add_shopping_trip(
        store=trip.store,
        purchase_date=trip.purchase_date.isoformat(),
        items=items
    )

    return {
        "message": "Shopping trip saved successfully!"
    }


@app.get("/analytics/category")
def spending_by_category(
    start_date: str | None = None,
    end_date: str | None = None
):
    results = get_spending_by_category(start_date, end_date)

    return [
        {
            "category": category, 
            "total": total
         }
        for category, total in results
    ]


@app.get("/analytics/store")
def spending_by_store(
    start_date: str | None = None,
    end_date: str | None = None
):
    results = get_spending_by_store(start_date, end_date)

    return [
        {
            "store": store,
            "total": total
        }
        for store, total in results
    ]


@app.get("/analytics/monthly")
def monthly_spending(
    start_date: str | None = None,
    end_date: str | None = None
):
    results = get_monthly_spending(start_date, end_date)

    return [
        {
            "month": month,
            "total": total
        }
        for month, total in results
    ]
