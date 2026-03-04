"""
Student Performance Analytics Dashboard
A comprehensive Streamlit web application for managing and analyzing student marks using MySQL
"""

# Import all the libraries we need
import streamlit as st
import mysql.connector
from mysql.connector import Error
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ============================================================================
# DATABASE CONFIG - Update your MySQL connection here
# ============================================================================

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Pooja@6305',  # Put your MySQL password here
    'database': 'student_performance'
}

# App settings
PAGE_TITLE = "Student Performance Dashboard"
PAGE_ICON = "📊"
LAYOUT = "wide"

# Colors for the theme
PRIMARY_COLOR = "#667eea"
SECONDARY_COLOR = "#764ba2"

# List of subjects students can take
AVAILABLE_SUBJECTS = [
    'Mathematics',
    'English',
    'Science',
    'History',
    'Geography',
    'Computer Science',
    'Physics',
    'Chemistry'
]

# Marks range - students can get 0 to 100
MARKS_MIN = 0
MARKS_MAX = 100

# Page names - these match the sidebar options
PAGE_HOME = "Home"
PAGE_ADD_STUDENT = "Add Student"
PAGE_RECORDS = "Student Records"
PAGE_ANALYTICS = "Performance Analytics"

PAGE_OPTIONS = [PAGE_HOME, PAGE_ADD_STUDENT, PAGE_RECORDS, PAGE_ANALYTICS]

# ============================================================================
# DATABASE FUNCTIONS
# ============================================================================

def create_connection():
    # Try to connect to our MySQL database
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        st.error(f"❌ Database connection error: {e}")
        return None

def create_database_and_table():
    # Create the database and table if they don't exist yet
    try:
        # First, connect without the database name so we can create it
        temp_config = DB_CONFIG.copy()
        temp_config.pop('database')
        conn = mysql.connector.connect(**temp_config)
        cursor = conn.cursor()
        
        # Create the database
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        cursor.close()
        conn.close()
        
        # Now connect to the new database and create the table
        conn = create_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS students (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    subject VARCHAR(255) NOT NULL,
                    marks INT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
            cursor.close()
            conn.close()
    except Error as e:
        st.error(f"❌ Database setup error: {e}")

def create_table():
    # Just calls the function above (for compatibility)
    create_database_and_table()

def add_student(name, subject, marks):
    # Check if all fields are filled in
    if not name or not subject or marks is None:
        return False, "❌ Please fill all fields"
    
    # Make sure marks are between 0 and 100
    if marks < 0 or marks > 100:
        return False, "❌ Marks must be between 0 and 100"
    
    # Try to add the student to the database
    try:
        conn = create_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO students (name, subject, marks) VALUES (%s, %s, %s)',
                (name, subject, marks)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True, f"✅ Student '{name}' added successfully!"
        else:
            return False, "❌ Database connection failed"
    except Error as e:
        return False, f"❌ Error: {str(e)}"

def get_students(sort_by_marks=False):
    # Get all students from the database
    try:
        conn = create_connection()
        if conn:
            query = 'SELECT id, name, subject, marks FROM students'
            
            # Sort by marks if requested
            if sort_by_marks:
                query += ' ORDER BY marks DESC'
            
            df = pd.read_sql_query(query, conn)
            conn.close()
            return df
        else:
            st.error("Could not connect to database")
            return pd.DataFrame()
    except Error as e:
        st.error(f"Error fetching data: {str(e)}")
        return pd.DataFrame()

def calculate_statistics():
    # Calculate total, average, highest, and lowest marks
    df = get_students()
    
    if df.empty:
        return None
    
    stats = {
        'total_students': len(df),
        'average_marks': round(df['marks'].mean(), 2),
        'highest_marks': df['marks'].max(),
        'lowest_marks': df['marks'].min()
    }
    
    return stats

def delete_student(student_id):
    # Remove a student from the database by their ID
    try:
        conn = create_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM students WHERE id = %s', (student_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        else:
            st.error("Could not connect to database")
            return False
    except Error as e:
        st.error(f"Error deleting record: {str(e)}")
        return False

# ============================================================================
# STYLING AND DESIGN
# ============================================================================

def apply_custom_css():
    # Add custom styling to make the app look nice
    st.markdown("""
        <style>
        /* Main background gradient */
        .main {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        
        /* Custom metric card styling */
        .metric-card {
            background: linear-gradient(135deg, #ffffff 0%, #f5f5f5 100%);
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            text-align: center;
            border-left: 5px solid #667eea;
        }
        
        /* Button styling */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 20px;
            font-weight: 600;
            transition: transform 0.2s;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
        }
        
        /* Input field styling */
        .stTextInput > div > div > input,
        .stNumberInput > div > div > input,
        .stSelectbox > div > div > select {
            border-radius: 8px;
            border: 2px solid #667eea;
        }
        
        /* Title styling */
        h1 {
            color: #ffffff;
            text-align: center;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
            margin-bottom: 30px;
        }
        
        h2 {
            color: #667eea;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }
        
        /* Success message */
        .success-box {
            background-color: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 15px;
        }
        
        /* Container styling */
        .stContainer {
            background: white;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        }
        
        /* Table styling */
        .dataframe {
            border-radius: 8px;
            overflow: hidden;
        }
        </style>
    """, unsafe_allow_html=True)

# ============================================================================
# SETUP & INITIALIZATION
# ============================================================================

# Setup the page
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state="expanded"
)

# Apply the custom styling
apply_custom_css()

# Initialize session state for page tracking
if 'page' not in st.session_state:
    st.session_state.page = PAGE_HOME

# Create the database and table when app starts
create_database_and_table()

# ============================================================================
# NAVIGATION MENU
# ============================================================================

# Sidebar with navigation options
with st.sidebar:
    st.markdown("### 📚 Navigation")
    page = st.radio(
        "Select a page:",
        options=PAGE_OPTIONS,
        key='page'
    )

# ============================================================================
# HOME PAGE
# ============================================================================

if page == PAGE_HOME:
    st.markdown("<h1>📊 Student Performance Analytics Dashboard</h1>", unsafe_allow_html=True)
    
    # Show four metric cards for key stats
    col1, col2, col3, col4 = st.columns(4)
    
    stats = calculate_statistics()
    
    if stats:
        # Total students card
        with col1:
            st.markdown(f"""
                <div class="metric-card">
                    <h3>👥 Total Students</h3>
                    <h2 style='color: #667eea; margin: 10px 0;'>{stats['total_students']}</h2>
                </div>
            """, unsafe_allow_html=True)
        
        # Average marks card
        with col2:
            st.markdown(f"""
                <div class="metric-card">
                    <h3>📈 Average Marks</h3>
                    <h2 style='color: #667eea; margin: 10px 0;'>{stats['average_marks']}</h2>
                </div>
            """, unsafe_allow_html=True)
        
        # Highest marks card
        with col3:
            st.markdown(f"""
                <div class="metric-card">
                    <h3>🏆 Highest Marks</h3>
                    <h2 style='color: #667eea; margin: 10px 0;'>{stats['highest_marks']}</h2>
                </div>
            """, unsafe_allow_html=True)
        
        # Lowest marks card
        with col4:
            st.markdown(f"""
                <div class="metric-card">
                    <h3>📉 Lowest Marks</h3>
                    <h2 style='color: #667eea; margin: 10px 0;'>{stats['lowest_marks']}</h2>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.info("📝 No student data available yet. Start by adding a student!")
    
    st.markdown("---")
    
    # Show charts on the home page
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.markdown("### 📊 Quick Stats")
        df = get_students()
        if not df.empty:
            # Histogram of marks distribution
            fig = px.histogram(
                df,
                x='marks',
                title='Marks Distribution',
                labels={'marks': 'Marks', 'count': 'Number of Students'},
                color_discrete_sequence=['#667eea']
            )
            fig.update_layout(
                height=400,
                showlegend=False,
                template='plotly_white'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with col_right:
        st.markdown("### 📚 Subjects Overview")
        if not df.empty:
            # Table showing average marks per subject
            subject_stats = df.groupby('subject').agg({
                'marks': 'mean',
                'id': 'count'
            }).round(2)
            subject_stats.columns = ['Average Marks', 'Count']
            st.table(subject_stats)

# ============================================================================
# ADD STUDENT PAGE
# ============================================================================

elif page == PAGE_ADD_STUDENT:
    st.markdown("<h1>➕ Add New Student</h1>", unsafe_allow_html=True)
    
    # Input fields for student info
    col1, col2 = st.columns(2)
    
    with col1:
        student_name = st.text_input(
            "👤 Student Name",
            placeholder="Enter student's full name"
        )
    
    with col2:
        subject = st.selectbox(
            "📖 Subject",
            options=AVAILABLE_SUBJECTS
        )
    
    marks = st.number_input(
        "📊 Marks (0-100)",
        min_value=MARKS_MIN,
        max_value=MARKS_MAX,
        step=1
    )
    
    # Add Student and Clear buttons
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        if st.button("✅ Add Student", use_container_width=True):
            success, message = add_student(student_name, subject, marks)
            if success:
                st.success(message)
                st.balloons()
            else:
                st.warning(message)
    
    with col_btn2:
        if st.button("🔄 Clear Form", use_container_width=True):
            st.rerun()
    
    st.markdown("---")
    st.info("💡 Tip: Fill all fields and click 'Add Student' to save the record to the database.")

# ============================================================================
# STUDENT RECORDS PAGE
# ============================================================================

elif page == PAGE_RECORDS:
    st.markdown("<h1>📋 Student Records</h1>", unsafe_allow_html=True)
    
    # Options to sort, refresh, and search
    col1, col2, col3 = st.columns(3)
    
    with col1:
        sort_by = st.checkbox("Sort by Marks (Highest First)", value=False)
    
    with col2:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
    
    with col3:
        search_term = st.text_input("🔍 Search by Name", placeholder="Enter student name")
    
    # Get students from database
    df = get_students(sort_by_marks=sort_by)
    
    if not df.empty:
        # Filter by search term if provided
        if search_term:
            df = df[df['name'].str.contains(search_term, case=False, na=False)]
        
        if not df.empty:
            st.markdown(f"### Total Records: {len(df)}")
            
            # Show the table of students
            st.dataframe(
                df.reset_index(drop=True),
                use_container_width=True,
                hide_index=True,
                height=400
            )
            
            st.markdown("---")
            st.markdown("### 🗑️ Delete Record")
            
            # Delete a student
            col1, col2 = st.columns([3, 1])
            with col1:
                student_to_delete = st.selectbox(
                    "Select student to delete:",
                    options=df.apply(lambda x: f"{x['id']}. {x['name']} - {x['subject']}", axis=1).tolist(),
                    key='delete_select'
                )
            
            with col2:
                if st.button("Delete", use_container_width=True):
                    student_id = int(student_to_delete.split('.')[0])
                    if delete_student(student_id):
                        st.success("Record deleted successfully!")
                        st.rerun()
        else:
            st.warning(f"❌ No students found matching '{search_term}'")
    else:
        st.info("📝 No student records found. Add a new student to get started!")

# ============================================================================
# PERFORMANCE ANALYTICS PAGE
# ============================================================================

elif page == PAGE_ANALYTICS:
    st.markdown("<h1>📈 Performance Analytics</h1>", unsafe_allow_html=True)
    
    df = get_students()
    
    if not df.empty:
        # Show key metrics at the top
        col1, col2, col3, col4 = st.columns(4)
        
        stats = calculate_statistics()
        
        with col1:
            st.metric("Total Students", stats['total_students'], delta=None)
        
        with col2:
            st.metric("Average Marks", f"{stats['average_marks']}/100")
        
        with col3:
            st.metric("Highest Marks", f"{stats['highest_marks']}/100")
        
        with col4:
            st.metric("Lowest Marks", f"{stats['lowest_marks']}/100")
        
        st.markdown("---")
        
        # Show two charts - marks by subject and marks distribution
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            st.markdown("### 📊 Marks by Subject")
            subject_marks = df.groupby('subject')['marks'].mean().sort_values(ascending=False)
            fig = px.bar(
                subject_marks,
                title='Average Marks by Subject',
                labels={'index': 'Subject', 'value': 'Average Marks'},
                color_discrete_sequence=['#667eea']
            )
            fig.update_layout(
                height=400,
                showlegend=False,
                template='plotly_white',
                xaxis_tickangle=-45
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col_chart2:
            st.markdown("### 💡 Marks Distribution")
            fig = px.histogram(
                df,
                x='marks',
                nbins=10,
                title='Student Marks Distribution',
                labels={'marks': 'Marks', 'count': 'Number of Students'},
                color_discrete_sequence=['#764ba2']
            )
            fig.update_layout(
                height=400,
                showlegend=False,
                template='plotly_white'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Show detailed analysis
        col_analysis1, col_analysis2 = st.columns(2)
        
        with col_analysis1:
            st.markdown("### 🎯 Top Performers")
            top_students = df.nlargest(5, 'marks')[['name', 'subject', 'marks']]
            st.dataframe(
                top_students.reset_index(drop=True),
                use_container_width=True,
                hide_index=True
            )
        
        with col_analysis2:
            st.markdown("### 📍 Subject Performance")
            subject_analysis = df.groupby('subject').agg({
                'marks': ['mean', 'max', 'min', 'count']
            }).round(2)
            subject_analysis.columns = ['Average', 'Max', 'Min', 'Students']
            st.dataframe(
                subject_analysis,
                use_container_width=True
            )
        
        # Final chart showing all students and their scores
        st.markdown("---")
        st.markdown("### 👥 Student Performance Overview")
        
        fig = px.scatter(
            df,
            x='subject',
            y='marks',
            color='marks',
            size='marks',
            hover_data=['name'],
            title='Student Marks by Subject',
            color_continuous_scale='Viridis'
        )
        fig.update_layout(
            height=400,
            template='plotly_white',
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig, use_container_width=True)
    
    else:
        st.info("📝 No data available. Add students first to see analytics!")

# ============================================================================
# FOOTER
# ============================================================================

# Show the footer at the bottom of every page
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #667eea; font-size: 12px;'>"
    "Student Performance Analytics Dashboard | Data last updated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") +
    "</div>",
    unsafe_allow_html=True
)
