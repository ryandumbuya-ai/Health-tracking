"""Classes used by the Vaccination Tracker."""

from datetime import datetime


class Patient:
    """Represent a person receiving vaccinations."""

    total_registered = 0

    def __init__(self, patient_id, nickname_or_name, age_group, district):
        """Instance method: initialize a Patient object."""
        self.patient_id = patient_id
        self.nickname_or_name = nickname_or_name
        self.age_group = age_group
        self.district = district
        self.vaccination_records = []
        Patient.total_registered += 1

    # Instance method
    def add_vaccination(self, vaccination_record):
        """Add a vaccination record to this patient's history."""
        self.vaccination_records.append(vaccination_record)

    # Instance method
    def is_fully_vaccinated(self, vaccines):
        """Return True if the patient has all doses for every vaccine."""
        if not vaccines:
            return False

        for vaccine in vaccines.values():
            received = sum(
                1
                for record in self.vaccination_records
                if record.vaccine_id == vaccine.vaccine_id
            )
            if received < vaccine.doses_required:
                return False
        return True

    # Instance method
    def is_vaccine_complete(self, vaccine):
        """Return True if this patient has all doses for one vaccine."""
        received = sum(
            1
            for record in self.vaccination_records
            if record.vaccine_id == vaccine.vaccine_id
        )
        return received >= vaccine.doses_required

    # Instance method
    def display_info(self):
        """Return a short description of this patient."""
        return (
            f"ID: {self.patient_id} | Name: {self.nickname_or_name} | "
            f"Age group: {self.age_group} | District: {self.district}"
        )

    # Class method
    @classmethod
    def get_total_registered(cls):
        """Return the number of Patient objects created."""
        return cls.total_registered

    # Class method
    @classmethod
    def generate_next_id(cls, patients):
        """Create the next patient ID from the patient dictionary."""
        next_number = len(patients) + 1
        return f"P{next_number:03d}"


class Vaccine:
    """Represent a vaccine and the doses it requires."""

    def __init__(
        self,
        vaccine_id,
        vaccine_name,
        doses_required,
        interval_days,
        target_disease,
    ):
        """Instance method: initialize a Vaccine object."""
        self.vaccine_id = vaccine_id
        self.vaccine_name = vaccine_name
        self.doses_required = doses_required
        self.interval_days = interval_days
        self.target_disease = target_disease

    # Instance method
    def display_info(self):
        """Return a short description of this vaccine."""
        interval_text = (
            "No interval" if self.interval_days == 0
            else f"{self.interval_days} days"
        )
        return (
            f"ID: {self.vaccine_id} | Name: {self.vaccine_name} | "
            f"Doses: {self.doses_required} | Interval: {interval_text} | "
            f"Disease: {self.target_disease}"
        )

    # Instance method
    def can_accept_dose(self, dose_number):
        """Return True if a dose number is valid for this vaccine."""
        return 1 <= dose_number <= self.doses_required

    # Class method
    @classmethod
    def generate_next_id(cls, vaccines):
        """Create the next vaccine ID from the vaccine dictionary."""
        next_number = len(vaccines) + 1
        return f"V{next_number:03d}"


class VaccinationRecord:
    """Represent one dose given to a patient."""

    def __init__(
        self,
        record_id,
        patient_id,
        vaccine_id,
        dose_number,
        date_given,
    ):
        """Instance method: initialize a VaccinationRecord object."""
        self.record_id = record_id
        self.patient_id = patient_id
        self.vaccine_id = vaccine_id
        self.dose_number = dose_number
        # A tuple stores the date as one immutable (day, month, year) value.
        self.date_given = date_given

    # Instance method
    def update_record(self, dose_number=None, date_given=None):
        """Update this record's dose number or date."""
        if dose_number is not None:
            self.dose_number = dose_number
        if date_given is not None:
            self.date_given = date_given

    # Instance method
    def display_info(self):
        """Return a description of this vaccination record."""
        day, month, year = self.date_given
        date_text = f"{day:02d}/{month:02d}/{year}"
        return (
            f"ID: {self.record_id} | Patient: {self.patient_id} | "
            f"Vaccine: {self.vaccine_id} | Dose: {self.dose_number} | "
            f"Date: {date_text}"
        )

    # Class method
    @classmethod
    def generate_next_id(cls, vaccination_records):
        """Create the next record ID from the record dictionary."""
        next_number = len(vaccination_records) + 1
        return f"R{next_number:03d}"

    # Static method
    @staticmethod
    def validate_date(date_tuple):
        """Return True if a (day, month, year) tuple is a real date."""
        try:
            day, month, year = date_tuple
            datetime(year, month, day)
            return True
        except (TypeError, ValueError):
            return False
