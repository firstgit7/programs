# # ==========================================
# # 1. IN-MEMORY DATA STORAGE
# # ==========================================
# doctors = {}       # { "D1": {"id": "D1", "name": "Dr. Smith", "specialization": "Cardiology"} }
# patients = {}      # { "P1": {"id": "P1", "name": "Alice"} }
# slots = {}         # { "S1": {"id": "S1", "doctor_id": "D1", "time": "2026-12-10 10:00", "is_available": True} }
# appointments = {}  # { "A1": {"id": "A1", "patient_id": "P1", "doctor_id": "D1", "slot_id": "S1", "status": "BOOKED"} }

# # Counters to generate clean, readable IDs
# counters = {"doctor": 1, "patient": 1, "slot": 1, "appointment": 1}


# def generate_id(prefix, counter_key):
#     new_id = f"{prefix}{counters[counter_key]}"
#     counters[counter_key] += 1
#     return new_id


# # ==========================================
# # 2. CORE BUSINESS LOGIC FUNCTIONS
# # ==========================================

# # Req 1: Register doctors with their specializations
# def register_doctor(name, specialization):
#     doc_id = generate_id("D", "doctor")
#     doctors[doc_id] = {
#         "id": doc_id,
#         "name": name,
#         "specialization": specialization
#     }
#     return f"Success: Registered {name} ({specialization}) with ID: {doc_id}"


# # Req 2: Register patients
# def register_patient(name):
#     pat_id = generate_id("P", "patient")
#     patients[pat_id] = {
#         "id": pat_id,
#         "name": name
#     }
#     return f"Success: Registered patient {name} with ID: {pat_id}"

# import time
# # Req 3: Allow doctors to define available appointment slots
# def add_slot(doctor_id, time_str):
#     if doctor_id not in doctors:
#         return f"Error: Doctor ID '{doctor_id}' does not exist."

#     slot_id = generate_id("S", "slot")
#     slots[slot_id] = {
#         "id": slot_id,
#         "doctor_id": doctor_id,
#         "time": time_str,
#         "is_available": True
#     }
#     return f"Success: Slot {slot_id} ({time_str}) added for {doctors[doctor_id]['name']}."


# # Req 4: Display available slots for a doctor
# def get_available_slots(doctor_id):
#     if doctor_id not in doctors:
#         return None, f"Error: Doctor ID '{doctor_id}' does not exist."

#     available = [
#         slot for slot in slots.values()
#         if slot["doctor_id"] == doctor_id and slot["is_available"]
#     ]
#     return available, None


# # Req 5, 6, 7: Book an available slot & prevent double-booking
# def book_appointment(patient_id, slot_id):
#     if patient_id not in patients:
#         return f"Error: Patient ID '{patient_id}' does not exist."
#     if slot_id not in slots:
#         return f"Error: Slot ID '{slot_id}' does not exist."

#     slot = slots[slot_id]

#     # Business Rules: Slot can only have 1 active booking; prevents same/different patient double booking
#     if not slot["is_available"]:
#         return f"Error: Slot '{slot_id}' is already booked and unavailable."

#     # Update slot availability
#     slot["is_available"] = False

#     # Create appointment record
#     app_id = generate_id("A", "appointment")
#     appointments[app_id] = {
#         "id": app_id,
#         "patient_id": patient_id,
#         "doctor_id": slot["doctor_id"],
#         "slot_id": slot_id,
#         "status": "BOOKED"
#     }
#     return f"Success: Appointment {app_id} booked for {patients[patient_id]['name']} at {slot['time']}."


# # Req 8: Allow appointment cancellation with ownership & status rules
# def cancel_appointment(patient_id, appointment_id):
#     if patient_id not in patients:
#         return f"Error: Patient ID '{patient_id}' does not exist."
#     if appointment_id not in appointments:
#         return f"Error: Appointment ID '{appointment_id}' does not exist."

#     appointment = appointments[appointment_id]

#     # Business Rule: A patient cannot cancel another patient's appointment
#     if appointment["patient_id"] != patient_id:
#         return "Error: Unauthorized. You can only cancel your own appointments."

#     # Business Rule: A completed appointment cannot be cancelled
#     if appointment["status"] == "COMPLETED":
#         return "Error: Completed appointments cannot be cancelled."

#     if appointment["status"] == "CANCELLED":
#         return "Error: This appointment is already cancelled."

#     # Cancel appointment and free up the slot (Business Rule: Cancelled slot becomes available again)
#     appointment["status"] = "CANCELLED"
#     slot_id = appointment["slot_id"]
#     slots[slot_id]["is_available"] = True

#     return f"Success: Appointment {appointment_id} cancelled. Slot {slot_id} is available again."


# # Helper function to test the "Completed appointments cannot be cancelled" rule
# def complete_appointment(appointment_id):
#     if appointment_id not in appointments:
#         return f"Error: Appointment ID '{appointment_id}' does not exist."
#     if appointments[appointment_id]["status"] == "CANCELLED":
#         return "Error: Cannot complete a cancelled appointment."

#     appointments[appointment_id]["status"] = "COMPLETED"
#     return f"Success: Appointment {appointment_id} marked as COMPLETED."


# # Req 9: Allow patients to view their appointments
# def get_patient_appointments(patient_id):
#     if patient_id not in patients:
#         return None, f"Error: Patient ID '{patient_id}' does not exist."

#     pat_apps = [app for app in appointments.values() if app["patient_id"] == patient_id]
#     return pat_apps, None


# # Req 10: Allow doctors to view their scheduled appointments
# def get_doctor_appointments(doctor_id):
#     if doctor_id not in doctors:
#         return None, f"Error: Doctor ID '{doctor_id}' does not exist."

#     doc_apps = [
#         app for app in appointments.values()
#         if app["doctor_id"] == doctor_id and app["status"] == "BOOKED"
#     ]
#     return doc_apps, None


# # ==========================================
# # 3. CONSOLE INTERFACE (CLI)
# # ==========================================
# def run_cli():
#     while True:
#         print("\n=== DOCTOR APPOINTMENT SYSTEM ===")
#         print("1. Register Doctor")
#         print("2. Register Patient")
#         print("3. Add Doctor Slot")
#         print("4. View Available Slots for a Doctor")
#         print("5. Book Appointment")
#         print("6. Cancel Appointment")
#         print("7. View Patient Appointments")
#         print("8. View Doctor Scheduled Appointments")
#         print("9. Mark Appointment as Completed (Admin/Doctor)")
#         print("0. Exit")

#         choice = input("\nSelect an option: ").strip()

#         if choice == "1":
#             name = input("Doctor Name: ").strip()
#             spec = input("Specialization: ").strip()
#             print(register_doctor(name, spec))

#         elif choice == "2":
#             name = input("Patient Name: ").strip()
#             print(register_patient(name))

#         elif choice == "3":
#             doc_id = input("Doctor ID (e.g., D1): ").strip().upper()
#             time_str = input("Slot Time (e.g., 2026-12-10 10:00 AM): ").strip()
#             print(add_slot(doc_id, time_str))

#         elif choice == "4":
#             doc_id = input("Doctor ID (e.g., D1): ").strip().upper()
#             avail_slots, err = get_available_slots(doc_id)
#             if err:
#                 print(err)
#             elif not avail_slots:
#                 print(f"No available slots for {doctors[doc_id]['name']}.")
#             else:
#                 print(f"\nAvailable Slots for {doctors[doc_id]['name']}:")
#                 for s in avail_slots:
#                     print(f"  - Slot ID: {s['id']} | Time: {s['time']}")

#         elif choice == "5":
#             pat_id = input("Patient ID (e.g., P1): ").strip().upper()
#             slot_id = input("Slot ID (e.g., S1): ").strip().upper()
#             print(book_appointment(pat_id, slot_id))

#         elif choice == "6":
#             pat_id = input("Your Patient ID (e.g., P1): ").strip().upper()
#             app_id = input("Appointment ID to cancel (e.g., A1): ").strip().upper()
#             print(cancel_appointment(pat_id, app_id))

#         elif choice == "7":
#             pat_id = input("Patient ID (e.g., P1): ").strip().upper()
#             pat_apps, err = get_patient_appointments(pat_id)
#             if err:
#                 print(err)
#             elif not pat_apps:
#                 print("No appointments found.")
#             else:
#                 print(f"\nAppointments for {patients[pat_id]['name']}:")
#                 for a in pat_apps:
#                     doc_name = doctors[a["doctor_id"]]["name"]
#                     slot_time = slots[a["slot_id"]]["time"]
#                     print(f"  - ID: {a['id']} | Doctor: {doc_name} | Time: {slot_time} | Status: {a['status']}")

#         elif choice == "8":
#             doc_id = input("Doctor ID (e.g., D1): ").strip().upper()
#             doc_apps, err = get_doctor_appointments(doc_id)
#             if err:
#                 print(err)
#             elif not doc_apps:
#                 print("No active scheduled appointments.")
#             else:
#                 print(f"\nScheduled Appointments for {doctors[doc_id]['name']}:")
#                 for a in doc_apps:
#                     pat_name = patients[a["patient_id"]]["name"]
#                     slot_time = slots[a["slot_id"]]["time"]
#                     print(f"  - ID: {a['id']} | Patient: {pat_name} | Time: {slot_time}")

#         elif choice == "9":
#             app_id = input("Appointment ID to complete (e.g., A1): ").strip().upper()
#             print(complete_appointment(app_id))

#         elif choice == "0":
#             print("Exiting system. Goodbye!")
#             break

#         else:
#             print("Invalid option. Please try again.")


# if __name__ == "__main__":
#     run_cli()




#================== USING THE CLASS OOPS CONCEPT ===============
#===============================================================

from enum import Enum


# ==========================================
# 1. ENUMS & MODELS (Domain Entities)
# ==========================================
class AppointmentStatus(Enum):
    BOOKED = "BOOKED"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"


class Doctor:
   def __init__(self,doc_id:str,name:str,specialization:str):
       self.id=doc_id
       self.name=name
       self.specialization=specialization


class Patient:
    def __init__(self, pat_id: str, name: str):
        self.id = pat_id
        self.name = name


class Slot:
    def __init__(self, slot_id: str, doctor_id: str, time: str):
        self.id = slot_id
        self.doctor_id = doctor_id
        self.time = time
        self.is_available = True

    def mark_booked(self):
        if not self.is_available:
            raise ValueError(f"Slot '{self.id}' is already booked.")
        self.is_available = False

    def mark_available(self):
        self.is_available = True


class Appointment:
    def __init__(self, app_id: str, patient_id: str, doctor_id: str, slot: Slot):
        self.id = app_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.slot = slot
        self.status = AppointmentStatus.BOOKED

    def cancel(self, requesting_patient_id: str):
        if self.patient_id != requesting_patient_id:
            raise PermissionError("You can only cancel your own appointments.")
        if self.status == AppointmentStatus.COMPLETED:
            raise ValueError("Completed appointments cannot be cancelled.")
        if self.status == AppointmentStatus.CANCELLED:
            raise ValueError("Appointment is already cancelled.")

        self.status = AppointmentStatus.CANCELLED
        self.slot.mark_available()  # Automatically frees the linked slot

    def complete(self):
        if self.status == AppointmentStatus.CANCELLED:
            raise ValueError("Cannot complete a cancelled appointment.")
        self.status = AppointmentStatus.COMPLETED


# ==========================================
# 2. SERVICE LAYER (Orchestration & Storage)
# ==========================================
class AppointmentService:
    def __init__(self):
        self.doctors: dict[str, Doctor] = {}
        self.patients: dict[str, Patient] = {}
        self.slots: dict[str, Slot] = {}
        self.appointments: dict[str, Appointment] = {}
        self._counters = {"D": 1, "P": 1, "S": 1, "A": 1}

    def _next_id(self, prefix: str) -> str:
        uid = f"{prefix}{self._counters[prefix]}"
        self._counters[prefix] += 1
        return uid

    def register_doctor(self, name: str, specialization: str) -> Doctor:
        doc_id = self._next_id("D")
        doctor = Doctor(doc_id, name, specialization)
        self.doctors[doc_id] = doctor
        return doctor

    def register_patient(self, name: str) -> Patient:
        pat_id = self._next_id("P")
        patient = Patient(pat_id, name)
        self.patients[pat_id] = patient
        return patient

    def add_slot(self, doctor_id: str, time: str) -> Slot:
        if doctor_id not in self.doctors:
            raise KeyError(f"Doctor ID '{doctor_id}' not found.")
        slot_id = self._next_id("S")
        slot = Slot(slot_id, doctor_id, time)
        self.slots[slot_id] = slot
        return slot

    def get_available_slots(self, doctor_id: str) -> list[Slot]:
        if doctor_id not in self.doctors:
            raise KeyError(f"Doctor ID '{doctor_id}' not found.")
        return [
            s for s in self.slots.values()
            if s.doctor_id == doctor_id and s.is_available
        ]

    def book_appointment(self, patient_id: str, slot_id: str) -> Appointment:
        if patient_id not in self.patients:
            raise KeyError(f"Patient ID '{patient_id}' not found.")
        if slot_id not in self.slots:
            raise KeyError(f"Slot ID '{slot_id}' not found.")

        slot = self.slots[slot_id]
        slot.mark_booked()  # Validates availability and locks the slot

        app_id = self._next_id("A")
        appointment = Appointment(app_id, patient_id, slot.doctor_id, slot)
        self.appointments[app_id] = appointment
        return appointment

    def cancel_appointment(self, patient_id: str, appointment_id: str) -> Appointment:
        if patient_id not in self.patients:
            raise KeyError(f"Patient ID '{patient_id}' not found.")
        if appointment_id not in self.appointments:
            raise KeyError(f"Appointment ID '{appointment_id}' not found.")

        appointment = self.appointments[appointment_id]
        appointment.cancel(patient_id)  # Enforces ownership, status, and slot release
        return appointment

    def complete_appointment(self, appointment_id: str) -> Appointment:
        if appointment_id not in self.appointments:
            raise KeyError(f"Appointment ID '{appointment_id}' not found.")
        appointment = self.appointments[appointment_id]
        appointment.complete()
        return appointment

    def get_patient_appointments(self, patient_id: str) -> list[Appointment]:
        if patient_id not in self.patients:
            raise KeyError(f"Patient ID '{patient_id}' not found.")
        return [a for a in self.appointments.values() if a.patient_id == patient_id]

    def get_doctor_appointments(self, doctor_id: str) -> list[Appointment]:
        if doctor_id not in self.doctors:
            raise KeyError(f"Doctor ID '{doctor_id}' not found.")
        return [
            a for a in self.appointments.values()
            if a.doctor_id == doctor_id and a.status == AppointmentStatus.BOOKED
        ]


# ==========================================
# 3. DRIVER / CONSOLE INTERFACE
# ==========================================
def run_cli():
    service = AppointmentService()

    while True:
        print("\n=== DOCTOR APPOINTMENT SYSTEM (OOP) ===")
        print("1. Register Doctor  2. Register Patient  3. Add Slot")
        print("4. View Slots       5. Book Appointment  6. Cancel Appointment")
        print("7. Patient Appts    8. Doctor Appts      9. Complete Appt  0. Exit")

        choice = input("\nSelect option: ").strip()

        try:
            if choice == "1":
                doc = service.register_doctor(input("Name: ").strip(), input("Specialization: ").strip())
                print(f"Registered {doc.name} (ID: {doc.id})")

            elif choice == "2":
                pat = service.register_patient(input("Name: ").strip())
                print(f"Registered {pat.name} (ID: {pat.id})")

            elif choice == "3":
                slot = service.add_slot(input("Doctor ID: ").strip().upper(), input("Time: ").strip())
                print(f"Added Slot {slot.id} at {slot.time}")

            elif choice == "4":
                doc_id = input("Doctor ID: ").strip().upper()
                slots = service.get_available_slots(doc_id)
                for s in slots:
                    print(f"  {s.id} | {s.time}")
                if not slots:
                    print("No available slots.")

            elif choice == "5":
                app = service.book_appointment(
                    input("Patient ID: ").strip().upper(),
                    input("Slot ID: ").strip().upper()
                )
                print(f"Booked! Appointment ID: {app.id}")

            elif choice == "6":
                app = service.cancel_appointment(
                    input("Patient ID: ").strip().upper(),
                    input("Appointment ID: ").strip().upper()
                )
                print(f"Cancelled Appointment {app.id}. Slot {app.slot.id} is free again.")

            elif choice == "7":
                apps = service.get_patient_appointments(input("Patient ID: ").strip().upper())
                for a in apps:
                    print(f"  {a.id} | Doctor: {a.doctor_id} | Time: {a.slot.time} | {a.status.value}")

            elif choice == "8":
                apps = service.get_doctor_appointments(input("Doctor ID: ").strip().upper())
                for a in apps:
                    print(f"  {a.id} | Patient: {a.patient_id} | Time: {a.slot.time}")

            elif choice == "9":
                app = service.complete_appointment(input("Appointment ID: ").strip().upper())
                print(f"Appointment {app.id} marked COMPLETED.")

            elif choice == "0":
                break

            else:
                print("Invalid choice.")

        except (KeyError, ValueError, PermissionError) as err:
            # Centralized error handling keeps business logic clean
            print(f"Error: {err}")


if __name__ == "__main__":
    run_cli()