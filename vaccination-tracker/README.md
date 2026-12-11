# Vaccination Tracker

A simple terminal-based health application that helps clinics and community health workers record which vaccines people have received and identify remaining doses.

## Chosen domain

Health – Vaccination Tracker.

## Features

- Register people using a nickname or first name, age group, and general district
- Add custom vaccines
- Record and update vaccination doses
- View registered people, vaccines, and a person's history
- Search a person by Patient ID
- View totals and remaining doses
- Pre-loaded BCG, Polio, Measles, and Yellow Fever examples

## How to run

Requires Python 3.9 or later. Open a terminal in this project folder and run:

```bash
python main.py
```

No external libraries or database are required.

## Example terminal session

```text
============================================================
       VACCINATION TRACKER
============================================================
Welcome! Record and review vaccination information.

Privacy notice:
Please provide only a nickname or first name, age group, and
general district. Do not enter sensitive personal information.
Data stays in this program while it is running.

------------------------------------------------------------
Main Menu
------------------------------------------------------------
1. Register a person (patient)
...
Please choose a menu option: 1

------------------------------------------------------------
Register a Person
------------------------------------------------------------
Nickname or first name: Ami

Choose an age group:
1. Infant
2. Child
3. Adolescent
4. Adult
Age group number: 4
General district: Western Area
SUCCESS: Person registered successfully. Patient ID: P001

Please choose a menu option: 3
Patient ID: P001
Vaccine ID: V001
  Dose 1: due
Dose number (1 to 1): 1
Date given (DD/MM/YYYY): 10/12/2026
SUCCESS: Dose 1 of BCG recorded for Ami.
```

## OOP concepts used

- `Patient`, `Vaccine`, and `VaccinationRecord` classes demonstrate objects and attributes
- `Patient` stores a list of `VaccinationRecord` objects
- Instance methods such as `add_vaccination()` and `display_info()` operate on objects
- Class methods such as `Patient.get_total_registered()` and ID generators operate on classes
- Static methods such as `VaccinationRecord.validate_date()` perform helper validation
- Dictionaries use `P001`, `V001`, and `R001` IDs as unique keys
- Tuples store immutable `(day, month, year)` dates and the allowed age groups

## How this project aligns with DPG standards

### Open-source

The project is released under the MIT License. The `LICENSE` file contains the full license text.

### Inclusive and accessible

The interface uses plain English, numbered menu choices, clear headings, and helpful errors. A user can retry invalid input instead of restarting.

### Privacy-respecting

The application collects only a nickname or first name, an age group, and a general district. It does not collect phone numbers, addresses, national IDs, photos, diagnoses, or other sensitive data.

### Modular and reusable

The project separates model classes, in-memory storage, input helpers, and menu code into different files.

## Project structure

```text
vaccination-tracker/
├── main.py
├── models.py
├── storage.py
├── utils.py
├── README.md
├── LICENSE
└── .gitignore
```

## Author

- Name: [My Name]
- Student ID: [My Student ID]
- Course: PROG211
- University: Limkokwing University of Creative Technology
- Country: Sierra Leone

## Test steps

1. Run `python main.py` and confirm the welcome banner, privacy notice, and menu appear.
2. Choose option `1`, register a person, and save the displayed Patient ID.
3. Choose option `6` and confirm BCG, Polio, Measles, and Yellow Fever are listed.
4. Choose option `3`, enter the Patient ID and `V001`, record dose 1 for BCG, and save the Record ID.
5. Choose option `7` and enter the Patient ID to view the recorded BCG dose.
6. Choose option `4`, enter the Record ID, and change the date. Confirm the update.
7. Choose option `9` and note the total people, vaccines, recorded doses, and doses due.
8. Try an invalid menu choice or invalid date and confirm the program shows a clear error and continues.

## GitHub upload steps

Run these commands from the `vaccination-tracker` folder:

```bash
git init
git add .
git commit -m "Add terminal vaccination tracker"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace `YOUR-USERNAME` and `YOUR-REPOSITORY` with the names from GitHub. Create the GitHub repository first, and do not select a README or license during creation if you want these local files uploaded unchanged. After pushing, ask the lecturer to be added as a collaborator.

## License

MIT License. See the `LICENSE` file.
