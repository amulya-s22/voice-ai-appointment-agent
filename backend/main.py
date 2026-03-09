from fastapi import FastAPI

app = FastAPI()

booked_slots = []

@app.get("/")
def health():
    return {"status": "running"}

@app.get("/test")
def test():
    return {"message": "AI agent working"}

@app.post("/book")
def book_appointment(time: str):

    if time in booked_slots:
        return {"message": "Slot already booked"}

    booked_slots.append(time)

    return {"message": f"Appointment booked at {time}"}


@app.get("/check")
def check_slots():

    available = ["10:00 AM", "2:00 PM", "4:00 PM"]

    free_slots = [slot for slot in available if slot not in booked_slots]

    return {"available_slots": free_slots}


@app.post("/cancel")
def cancel_appointment(time: str):

    if time in booked_slots:
        booked_slots.remove(time)
        return {"message": f"Appointment at {time} cancelled"}

    return {"message": "No appointment found"}