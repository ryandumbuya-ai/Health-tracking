"""Terminal menu for the Vaccination Tracker."""

from models import Patient, Vaccine, VaccinationRecord
from storage import (
    patients,
    vaccines,
    vaccination_records,
    add_record,
    display_records,
)
from utils import (
    print_banner,
    print_section,
    print_success,
    print_error,
    get_menu_choice,
    get_non_empty_text,
    get_positive_number,
    get_date_tuple,
    format_date,
)


# Tuples are immutable: these choices should not change during the program.
ALLOWED_AGE_GROUPS = ("Infant", "Child", "Adolescent", "Adult")


def load_default_vaccines():
    """Add common example vaccines to the vaccine dictionary."""
    defaults = [
        ("BCG", 1, 0, "Tuberculosis"),
        ("Polio", 4, 28, "Polio"),
        ("Measles", 2, 28, "Measles"),
        ("Yellow Fever", 1, 0, "Yellow Fever"),
    ]

    for vaccine_name, doses_required, interval_days, target_disease in defaults:
        vaccine = Vaccine(
            Vaccine.generate_next_id(vaccines),
            vaccine_name,
            doses_required,
            interval_days,
            target_disease,
        )
        add_record(vaccines, vaccine.vaccine_id, vaccine)


def register_patient():
    """Ask for patient details and register a patient."""
    print_section("Register a Person")

    name = get_non_empty_text("Nickname or first name")

    print("\nChoose an age group:")
    for index, age_group in enumerate(ALLOWED_AGE_GROUPS, start=1):
        print(f"{index}. {age_group}")

    while True:
        choice = get_menu_choice("Age group number")
        if 1 <= choice <= len(ALLOWED_AGE_GROUPS):
            age_group = ALLOWED_AGE_GROUPS[choice - 1]
            break
        print_error("Please choose a number from the age group list.")

    district = get_non_empty_text("General district")

    patient = Patient(
        Patient.generate_next_id(patients),
        name,
        age_group,
        district,
    )
    add_record(patients, patient.patient_id, patient)
    print_success(
        f"Person registered successfully. Patient ID: {patient.patient_id}"
    )


def add_vaccine():
    """Ask for vaccine details and add a vaccine."""
    print_section("Add a Vaccine")

    vaccine_name = get_non_empty_text("Vaccine name")

    for vaccine in vaccines.values():
        if vaccine.vaccine_name.lower() == vaccine_name.lower():
            print_error("A vaccine with this name already exists.")
            return

    doses_required = get_positive_number(
        "Number of doses required", allow_zero=False
    )
    interval_days = get_positive_number(
        "Days between doses (enter 0 if no interval is needed)",
        allow_zero=True,
    )
    target_disease = get_non_empty_text("Target disease")

    vaccine = Vaccine(
        Vaccine.generate_next_id(vaccines),
        vaccine_name,
        doses_required,
        interval_days,
        target_disease,
    )
    add_record(vaccines, vaccine.vaccine_id, vaccine)
    print_success(f"Vaccine added successfully. Vaccine ID: {vaccine.vaccine_id}")


def choose_patient():
    """Return a patient chosen by ID, or None."""
    if not patients:
        print_error("There are no registered people.")
        return None

    patient_id = get_non_empty_text("Patient ID").upper()
    patient = patients.get(patient_id)
    if patient is None:
        print_error("Unknown Patient ID. Please check the ID and try again.")
    return patient


def choose_vaccine():
    """Return a vaccine chosen by ID, or None."""
    if not vaccines:
        print_error("There are no vaccines in the system.")
        return None

    vaccine_id = get_non_empty_text("Vaccine ID").upper()
    vaccine = vaccines.get(vaccine_id)
    if vaccine is None:
        print_error("Unknown Vaccine ID. Please check the ID and try again.")
    return vaccine


def record_vaccination():
    """Create a vaccination record for a patient."""
    print_section("Record a Vaccination")

    patient = choose_patient()
    if patient is None:
        return

    vaccine = choose_vaccine()
    if vaccine is None:
        return

    received_dose_numbers = []
    for record in patient.vaccination_records:
        if record.vaccine_id == vaccine.vaccine_id:
            received_dose_numbers.append(record.dose_number)

    for dose_number in range(1, vaccine.doses_required + 1):
        status = "received" if dose_number in received_dose_numbers else "due"
        print(f"  Dose {dose_number}: {status}")

    while True:
        dose_number = get_positive_number(
            f"Dose number (1 to {vaccine.doses_required})",
            allow_zero=False,
        )
        if dose_number > vaccine.doses_required:
            print_error(
                f"This vaccine only requires {vaccine.doses_required} dose(s)."
            )
            continue
        if dose_number in received_dose_numbers:
            print_error("This dose has already been recorded for this person.")
            continue
        break

    date_given = get_date_tuple("Date given")
    record = VaccinationRecord(
        VaccinationRecord.generate_next_id(vaccination_records),
        patient.patient_id,
        vaccine.vaccine_id,
        dose_number,
        date_given,
    )
    add_record(vaccination_records, record.record_id, record)
    patient.add_vaccination(record)

    print_success(
        f"Dose {dose_number} of {vaccine.vaccine_name} recorded "
        f"for {patient.nickname_or_name}."
    )
    if patient.is_vaccine_complete(vaccine):
        print_success(
            f"{patient.nickname_or_name} has completed all doses "
            f"of {vaccine.vaccine_name}."
        )


def update_vaccination_record():
    """Update the dose number or date of an existing vaccination record."""
    print_section("Update a Vaccination Record")

    if not vaccination_records:
        print_error("There are no vaccination records.")
        return

    record_id = get_non_empty_text("Vaccination record ID").upper()
    record = vaccination_records.get(record_id)
    if record is None:
        print_error("Unknown Vaccination Record ID.")
        return

    print(f"\nCurrent record: {record.display_info()}")
    print("\nWhat would you like to update?")
    print("1. Dose number")
    print("2. Date given")

    choice = get_menu_choice("Update choice")

    if choice == 1:
        vaccine = vaccines.get(record.vaccine_id)
        if vaccine is None:
            print_error("The vaccine for this record no longer exists.")
            return

        patient = patients.get(record.patient_id)
        other_dose_numbers = []
        if patient is not None:
            for item in patient.vaccination_records:
                if (
                    item.record_id != record.record_id
                    and item.vaccine_id == record.vaccine_id
                ):
                    other_dose_numbers.append(item.dose_number)

        while True:
            new_dose = get_positive_number(
                f"New dose number (1 to {vaccine.doses_required})",
                allow_zero=False,
            )
            if new_dose > vaccine.doses_required:
                print_error(
                    f"This vaccine only requires {vaccine.doses_required} dose(s)."
                )
            elif new_dose in other_dose_numbers:
                print_error("That dose is already recorded for this person.")
            else:
                record.update_record(dose_number=new_dose)
                print_success("Dose number updated.")
                break

    elif choice == 2:
        new_date = get_date_tuple("New date given")
        record.update_record(date_given=new_date)
        print_success("Date given updated.")

    else:
        print_error("Please choose 1 or 2.")


def view_patients():
    """Display all registered people."""
    print_section("All Registered People")
    display_records(patients, "No people are registered.")


def view_vaccines():
    """Display all vaccines."""
    print_section("All Vaccines")
    display_records(vaccines, "No vaccines are in the system.")


def view_person_history():
    """Display vaccination history for one person."""
    print_section("Person's Vaccination History")
    patient = choose_patient()
    if patient is None:
        return

    print(f"\n{patient.display_info()}")
    if not patient.vaccination_records:
        print("No vaccinations have been recorded.")
        return

    print("\nVaccination history:")
    for record in patient.vaccination_records:
        vaccine = vaccines.get(record.vaccine_id)
        vaccine_name = vaccine.vaccine_name if vaccine else "Unknown vaccine"
        print(
            f"- {record.record_id}: {vaccine_name}, "
            f"dose {record.dose_number}, "
            f"date {format_date(record.date_given)}"
        )


def search_person():
    """Search for a person by their exact patient ID."""
    print_section("Search a Person")
    patient_id = get_non_empty_text("Patient ID").upper()
    patient = patients.get(patient_id)

    if patient is None:
        print_error("No person found with that ID.")
    else:
        print(f"\n{patient.display_info()}")


def show_summary():
    """Show total people, doses recorded, and doses still due."""
    print_section("Vaccination Summary")
    print(f"Registered people: {len(patients)}")
    print(f"Vaccines in system: {len(vaccines)}")
    print(f"Vaccination doses recorded: {len(vaccination_records)}")

    fully_vaccinated = 0
    doses_due = 0

    for patient in patients.values():
        if patient.is_fully_vaccinated(vaccines):
            fully_vaccinated += 1

        doses_received_by_vaccine = {}
        for record in patient.vaccination_records:
            count = doses_received_by_vaccine.get(record.vaccine_id, 0)
            doses_received_by_vaccine[record.vaccine_id] = count + 1

        for vaccine in vaccines.values():
            received = doses_received_by_vaccine.get(vaccine.vaccine_id, 0)
            remaining = vaccine.doses_required - received
            if remaining > 0:
                doses_due += remaining

    print(f"People fully vaccinated: {fully_vaccinated}")
    print(f"Remaining doses due: {doses_due}")


def show_about():
    """Display project and DPG information."""
    print_section("About / DPG Information")
    print("Vaccination Tracker")
    print("Course: PROG211 – Object-Oriented Programming 1")
    print("Limkokwing University of Creative Technology, Sierra Leone")
    print()
    print("Privacy notice:")
    print("- This program only asks for a nickname or first name.")
    print("- It asks for an age group and a general district.")
    print("- It does not collect phone numbers, addresses, national IDs,")
    print("  photos, medical diagnoses, or other sensitive personal data.")
    print()
    print("Digital Public Goods principles:")
    print("- Open-source: released under the MIT License.")
    print("- Inclusive: plain language, numbered choices, and clear messages.")
    print("- Privacy-respecting: only limited, non-sensitive information.")
    print("- Modular and reusable: code is split into separate Python files.")


def print_main_menu():
    """Display the main menu."""
    print_section("Main Menu")
    print("1. Register a person (patient)")
    print("2. Add a vaccine to the system")
    print("3. Record a vaccination for a person")
    print("4. Update a vaccination record")
    print("5. View all registered people")
    print("6. View all vaccines")
    print("7. View a person's vaccination history")
    print("8. Search a person by ID")
    print("9. Show vaccination summary (totals and doses due)")
    print("10. About / DPG information")
    print("0. Exit")


def main():
    """Run the interactive terminal program."""
    print_banner()
    print("Privacy notice:")
    print("Please provide only a nickname or first name, age group, and")
    print("general district. Do not enter sensitive personal information.")
    print("Data stays in this program while it is running.")

    load_default_vaccines()

    while True:
        print_main_menu()
        choice = get_menu_choice("Please choose a menu option")

        if choice == 1:
            register_patient()
        elif choice == 2:
            add_vaccine()
        elif choice == 3:
            record_vaccination()
        elif choice == 4:
            update_vaccination_record()
        elif choice == 5:
            view_patients()
        elif choice == 6:
            view_vaccines()
        elif choice == 7:
            view_person_history()
        elif choice == 8:
            search_person()
        elif choice == 9:
            show_summary()
        elif choice == 10:
            show_about()
        elif choice == 0:
            print("\nThank you for using Vaccination Tracker.")
            print("Goodbye!")
            break
        else:
            print_error("Please choose an option from 0 to 10.")


if __name__ == "__main__":
    main()
