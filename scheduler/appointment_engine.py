booked_slots = []

def book(slot):

    if slot in booked_slots:

        return "Slot already booked"

    booked_slots.append(slot)

    return "Appointment confirmed"