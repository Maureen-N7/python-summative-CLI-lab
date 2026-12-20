# Python Project Management CLI Tool

A command-line application built with Python that helps users manage projects and tasks.

## Features

- Create and manage users.
- Create and manage projects.
- Create and assign tasks.
- Track task completion.
- Store application data in JSON files.
- Display information using Rich tables.
- Validate user input.

## Installation

Follow these steps to install and set up the project.

### 1. Clone the repository

```bash
git clone https://github.com/Maureen-N7/python-summative-CLI-lab.git
```

### 2. Navigate into the project directory

```bash
cd python-summative-CLI-lab
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

### 5. Install the required dependencies

```bash
pip install -r requirements.txt
`## Usage

Run the application using Python:

```bash
python main.py --help
```

### Available Commands

**1. Add a user**

```bash
python main.py add-user --name John --email john@example.com
```

**2. List users**

```bash
python main.py list-users
```

**3. Add a project**

```bash
python main.py add-project --user-id 1 --title "Website Development" --description "Build a company website" --due-date 2027-01-15
```

**4. List projects**

```bash
python main.py list-projects
```

**5. Add a task**

```bash
python main.py add-task --project-id 1 --title "Design homepage" --assignee-ids 1
```

**6. List tasks**

```bash
python main.py list-tasks --project-id 1
```

**7. Complete a task**

```bash
python main.py complete-task --task-id 1
`## Testing

The project uses `pytest` to run automated tests and verify that the application works correctly.

### Run all tests

```bash
pytest -v
```

### Run tests for a specific module

```bash
pytest tests/test_user.py -v
pytest tests/test_project.py -v
pytest tests/test_task.py -v
pytest tests/test_storage.py -v
```

The tests cover:

- User creation and validation.
- Project creation and validation.
- Task creation and status management.
- JSON data storage and retrieval.
- Relationships between users, projects, and tasks.`
## Project Structure

The application is organized into separate folders to keep the code clean and maintainable.

```text
python-summative-CLI-lab/
│
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
│
├── models/
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── tests/
│   ├── test_user.py
│   ├── test_project.py
│   ├── test_task.py
│   └── test_storage.py
│
├── utils/
│   ├── helpers.py
│   └── storage.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Folder Descriptions

- **data/** – Stores application information in JSON files.
- **models/** – Contains the classes used to represent people, users, projects, and tasks.
- **tests/** – Contains automated tests for the application.
- **utils/** – Contains helper and data storage functions.
- **main.py** – Runs the command-line application.
- **requirements.txt** – Lists the required Python dependencies.
- **.gitignore** – Specifies files and folders Git should ignore.```
## Application Architecture

The application follows an object-oriented programming approach.

### Main Classes

- **Person:** Provides the basic name and email attributes.
- **User:** Inherits from Person and manages user information and associated projects.
- **Project:** Represents a project, including its title, description, due date, owner and tasks.
- **Task:** Represents an individual task, including its title, status, project and assigned contributors.

### Class Relationships

- User inherits from Person.
- A User can manage multiple Projects.
- A Project belongs to a User.
- A Project can contain multiple Tasks.
- A Task can have multiple assigned Users.

These relationships help organize the application's data and support project and task management.
## Data Persistence

The application uses JSON files to store information and preserve data between executions.

The following files are used:

- `users.json` – Stores user information.
- `projects.json` – Stores project information.
- `tasks.json` – Stores task information.

The storage functionality is implemented in `utils/storage.py`.

The application supports saving and loading data using Python's built-in JSON library.

## Input Validation

The application uses validation to maintain accurate and consistent data.

Examples of validation include:

- User names cannot be empty.
- Email addresses must contain an `@` symbol.
- Project titles cannot be empty.
- Project descriptions cannot be empty.
- Due dates must follow the `YYYY-MM-DD` format.
- Task titles cannot be empty.
- Task statuses must be valid.

Invalid values raise `ValueError` exceptions where appropriate.

## Task Management

Tasks are associated with projects and can have multiple assigned contributors.

Each task has:

- A unique task ID.
- A title.
- A status.
- An associated project.
- A list of assigned contributors.

Available task statuses are:

- Pending
- In Progress
- Completed

Tasks can be marked as completed through the command-line interface.

## Error Handling

The application includes error handling to improve reliability and provide useful feedback.

Examples include:

- Handling invalid user input.
- Handling missing users, projects or tasks.
- Handling invalid JSON data.
- Handling file reading and writing errors.
- Providing feedback when an operation is unsuccessful.

## Technologies Used

The project was developed using the following technologies:

- **Python** – Main programming language.
- **Argparse** – Command-line argument parsing.
- **Rich** – Formatting terminal output and tables.
- **JSON** – Data storage and retrieval.
- **Pytest** – Automated testing.
- **Git and GitHub** – Version control and project hosting.

## Future Improvements

Possible future enhancements include:

- Editing existing users, projects and tasks.
- Deleting users, projects and tasks.
- Searching and filtering records.
- Adding project progress reports.
- Improving command-line interaction.
- Adding more comprehensive automated tests.

## Author

Developed as a Python programming project demonstrating object-oriented programming, command-line application development, JSON persistence and automated testing.