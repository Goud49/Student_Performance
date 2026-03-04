# Student Performance Analytics Dashboard

A Streamlit web application for managing and analyzing student marks with an intuitive interface and beautiful UI design.

## Features

### 📊 Home Dashboard
- Welcome dashboard with key performance metrics
- Quick stats overview with distributions
- Subject performance summary

### ➕ Add Student
- Input fields for student name, subject, and marks
- Data validation with error handling
- Success confirmation messages
- Subject selection from predefined list

### 📋 Student Records
- View all student records in an organized table
- Sort by marks (highest to lowest)
- Search functionality by student name
- Delete student records with confirmation
- Real-time data refresh

### 📈 Performance Analytics
- Comprehensive performance metrics
- Average marks by subject (bar chart)
- Marks distribution histogram
- Top performers list
- Subject-wise performance analysis
- Interactive scatter plot of student marks

## Technology Stack

- **Python 3.8+**
- **Streamlit** - Web app framework
- **SQLite** - Database management
- **Pandas** - Data manipulation and analysis
- **Plotly** - Interactive charts and visualizations

## Database Structure

The application uses SQLite with the following table:

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    subject TEXT NOT NULL,
    marks INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

## Installation

1. Clone or download the project
2. Navigate to the project directory
3. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Navigation

Use the sidebar to navigate between different sections:

- **Home** - View dashboard and key metrics
- **Add Student** - Add new student records
- **Student Records** - View, search, and manage student data
- **Performance Analytics** - View detailed performance analytics and charts

## Features in Detail

### Add Student Page
- Enter student name, select subject, and enter marks (0-100)
- Form validation ensures all fields are filled
- Success/error messages provide feedback
- Clear button to reset the form

### Student Records Page
- Display all records in a sortable table
- Sort by marks option for performance ranking
- Search functionality to find specific students
- Delete button to remove records permanently

### Performance Analytics Page
- Total students count
- Average marks calculation
- Highest and lowest marks display
- Multiple interactive charts:
  - Average marks by subject
  - Marks distribution histogram
  - Scatter plot of student performance
- Subject-wise performance metrics
- Top 5 performers list

## UI Design

- Custom gradient background (Purple theme)
- Rounded button corners with hover effects
- Colored metric cards for quick insights
- Responsive layout using Streamlit columns
- Interactive charts with Plotly
- Professional color scheme (#667eea, #764ba2)

## Key Functions

### `create_table()`
Creates the SQLite table if it doesn't exist.

### `add_student(name, subject, marks)`
Adds a new student record with validation.
- Returns: (success: bool, message: str)

### `get_students(sort_by_marks=False)`
Retrieves all student records.
- Optional sorting by marks in descending order

### `calculate_statistics()`
Calculates performance metrics.
- Returns dictionary with: total_students, average_marks, highest_marks, lowest_marks

### `delete_student(student_id)`
Deletes a student record by ID.

## Input Validation

- Student name: Required, non-empty
- Subject: Selected from predefined list
- Marks: Must be between 0-100

## Database File

The SQLite database file `students.db` is automatically created in the project directory when the app first runs.

## Troubleshooting

- **Database access error**: Ensure the project directory has write permissions
- **Port already in use**: Run `streamlit run app.py --server.port 8502`
- **Missing packages**: Run `pip install -r requirements.txt` again

## Future Enhancements

- Export data to CSV/Excel
- Student authentication
- Grade calculation based on marks
- Attendance tracking
- Parent notifications
- PDF report generation
- Data import from CSV

## License

This project is open source and available for educational purposes.
