# Programming for AI - Assignment Repository
## MSc in Artificial Intelligence - University of Moratuwa

This repository contains two comprehensive Python applications developed as part of the Programming for AI course assignments, demonstrating advanced object-oriented programming, data analysis, and web application development.

## 📁 Repository Structure

```
Programming-for-AI-/
├── README.md                          # This file
├── requirements.txt                   # Main dependencies
├── .gitignore                        # Git ignore patterns
├── Python Assignment - B17.pdf       # Assignment requirements
├── hospital_admission_system/         # Hospital Management System
│   ├── hospital_backend.py           # Core hospital system logic (1,253 lines)
│   ├── hospital_ui.py                # Streamlit web interface (1,189 lines)
│   ├── demo.py                       # System demonstration script
│   ├── requirements.txt              # Hospital-specific dependencies
│   ├── README.md                     # Detailed hospital system documentation
│   └── hospital_data/                # Generated data files (created at runtime)
│       ├── appointments.json         # Appointment records
│       ├── patients.csv             # Patient database
│       ├── checkup_bookings.txt     # Health checkup bookings
│       └── lab_reports/             # Generated lab reports
└── Sri_Lanka_Tourism_Assistant/       # Tourism Management System
    ├── backend.py                    # Tourism system backend (1,698 lines)
    ├── streamlitui.py               # Tourism web interface (1,812 lines)
    ├── ASSIGNMENT_REPORT.md         # Comprehensive technical report
    └── reservations.json            # Tourism booking data (created at runtime)
```

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation & Setup

1. **Clone or download the repository**
   ```bash
   cd Programming-for-AI-
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the applications**

   **Hospital Management System:**
   ```bash
   cd hospital_admission_system
   streamlit run hospital_ui.py
   ```
   Access at: http://localhost:8501

   **Tourism Assistant System:**
   ```bash
   cd Sri_Lanka_Tourism_Assistant
   streamlit run streamlitui.py
   ```
   Access at: http://localhost:8502

4. **Test backend functionality (optional)**
   ```bash
   # Test hospital system
   cd hospital_admission_system
   python demo.py

   # Test tourism system
   cd Sri_Lanka_Tourism_Assistant
   python backend.py
   ```

## 🏥 Hospital Admission Assistant

A comprehensive hospital management system that streamlines patient interactions and medical service bookings.

### Key Features
- **🏠 Dashboard**: Overview of all hospital services
- **👨‍⚕️ OPD Booking**: Doctor consultations across 12 medical departments
- **📋 Health Checkups**: 8 comprehensive health screening packages
- **🧪 Lab Tests**: 22+ diagnostic tests with report generation
- **🚨 Emergency Services**: 24/7 emergency contact information
- **📝 Appointment Management**: Complete booking history and management
- **⭐ Patient Feedback**: Reviews and testimonials system

### Technical Highlights
- **Object-Oriented Design**: 4-level inheritance hierarchy
- **Data Management**: JSON, CSV, and text file handling
- **30+ Doctors** across medical specialties
- **Real-time booking** with confirmation system
- **Interactive dashboards** with data visualization

### Usage
```bash
cd hospital_admission_system
streamlit run hospital_ui.py
```

## 🌴 Sri Lanka Tourism Assistant

An intelligent tourism management platform for Sri Lanka featuring booking capabilities and recommendation systems.

### Key Features
- **📍 Destination Explorer**: 7 major Sri Lankan destinations
- **🔍 Smart Search**: Advanced filtering and search capabilities
- **🏨 Accommodation**: Hotel booking with 28+ properties
- **🍽️ Dining**: Restaurant reservations with 27+ venues
- **🎯 Attractions**: Tourist site bookings with 28+ attractions
- **💡 AI Recommendations**: Intelligent suggestion engine
- **💰 Budget Planner**: Cost optimization and trip planning
- **📊 Analytics**: Data visualization and insights dashboard

### Technical Highlights
- **Advanced OOP**: Multi-level inheritance with polymorphism
- **Data Analysis**: NumPy and Pandas statistical operations
- **Machine Learning**: Recommendation algorithms
- **Interactive UI**: 10 specialized web pages
- **Real-time booking** with JSON persistence

### Usage
```bash
cd Sri_Lanka_Tourism_Assistant
streamlit run streamlitui.py
```

## 🛠️ Technology Stack

### Core Technologies
- **Python 3.8+**: Primary programming language
- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib/Seaborn**: Data visualization
- **JSON**: Data persistence and configuration

### Development Tools
- **Git**: Version control
- **VS Code**: Development environment
- **PowerShell**: Terminal/command line

### Python Packages
```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
uuid (built-in)
```

## 🎯 Learning Objectives Demonstrated

### Programming Fundamentals
- ✅ **Variables & Data Types**: Comprehensive use of Python data types
- ✅ **Control Structures**: Loops, conditionals, exception handling
- ✅ **Functions**: Modular programming with parameter handling
- ✅ **File I/O**: JSON, CSV, and text file operations

### Object-Oriented Programming
- ✅ **Classes & Objects**: 25+ class definitions
- ✅ **Inheritance**: 4-level hierarchy implementation
- ✅ **Polymorphism**: Method overriding and dynamic dispatch
- ✅ **Encapsulation**: Data protection and access control

### Data Science & Analysis
- ✅ **Data Structures**: Lists, dictionaries, DataFrames
- ✅ **Statistical Analysis**: NumPy-based calculations
- ✅ **Data Visualization**: Interactive charts and graphs
- ✅ **Algorithm Implementation**: Search, sort, optimization

### Web Development
- ✅ **UI/UX Design**: User-friendly interface development
- ✅ **Form Handling**: Input validation and processing
- ✅ **State Management**: Session and application state
- ✅ **Interactive Components**: Real-time updates and feedback

## 📊 Project Statistics

| Metric | Hospital System | Tourism System | Total |
|--------|-----------------|----------------|-------|
| **Lines of Code** | 2,442 | 3,510 | 5,952 |
| **Classes** | 15+ | 20+ | 35+ |
| **Functions** | 80+ | 90+ | 170+ |
| **Web Pages** | 7 | 10 | 17 |
| **Data Entities** | 4 types | 3 types | 7 types |

## 🏗️ Architecture Overview

### System Design Principles
- **Modular Architecture**: Clear separation of concerns
- **Scalable Design**: Component-based structure
- **Data-Driven**: Comprehensive data management
- **User-Centric**: Intuitive interface design

### Design Patterns Used
- **Inheritance Hierarchy**: Base classes with specialized implementations
- **Data Access Layer**: Centralized data management
- **MVC Pattern**: Model-View-Controller separation
- **Factory Pattern**: Dynamic object creation

## 🔧 Advanced Features

### Hospital System
- **Synthetic Data Generation**: Realistic medical data
- **Multi-format File Handling**: JSON, CSV, TXT operations
- **Interactive Booking**: Real-time appointment scheduling
- **Report Generation**: Automated lab report creation
- **Department Analytics**: Statistical analysis and visualization

### Tourism System
- **Recommendation Engine**: AI-driven suggestions
- **Budget Optimization**: Cost calculation algorithms
- **Location-based Services**: Geographic data management
- **Reservation Management**: Complete booking lifecycle
- **Interactive Analytics**: Dynamic data visualization

## 🚀 Future Enhancement Opportunities

### Short-term Improvements
- **Database Integration**: Replace file-based storage
- **User Authentication**: Account management system
- **Mobile Responsiveness**: Enhanced mobile experience
- **Email Notifications**: Automated booking confirmations

### Long-term Enhancements
- **Machine Learning**: Predictive analytics and personalization
- **API Development**: RESTful service endpoints
- **Payment Integration**: Online payment processing
- **Multi-language Support**: Internationalization features

## 🤝 Contributing & Development

### Code Quality Standards
- **Documentation**: Comprehensive docstrings and comments
- **Naming Conventions**: Consistent Python naming standards
- **Error Handling**: Robust exception management
- **Testing**: Unit tests and integration validation

### Development Workflow
1. **Setup**: Environment preparation and dependency installation
2. **Development**: Feature implementation with testing
3. **Testing**: Comprehensive validation and error checking
4. **Documentation**: Code documentation and user guides

## 📖 Documentation

### Detailed Documentation
- **Hospital System**: See `hospital_admission_system/README.md`
- **Tourism System**: See `Sri_Lanka_Tourism_Assistant/ASSIGNMENT_REPORT.md`
- **Code Documentation**: Inline comments and docstrings

### Learning Resources
- **Technical Report**: 47-page comprehensive analysis
- **Demo Scripts**: Interactive system demonstrations
- **Code Examples**: Documented implementation patterns

## 🎓 Academic Context

**Course**: Programming for AI  
**Institution**: University of Moratuwa  
**Program**: MSc in Artificial Intelligence  
**Assignment**: Python Programming Fundamentals (B17)  
**Semester**: 1  

### Assessment Criteria Coverage
- ✅ **Programming Fundamentals**: Variables, control structures, functions
- ✅ **Object-Oriented Programming**: Inheritance, polymorphism, encapsulation
- ✅ **Data Structures**: Lists, dictionaries, custom objects
- ✅ **File Operations**: JSON, CSV, text file handling
- ✅ **Algorithm Implementation**: Search, sort, statistical analysis
- ✅ **User Interface**: Web application development
- ✅ **Code Quality**: Documentation, error handling, best practices

## 📝 License & Usage

This repository contains educational projects developed for academic purposes. The code demonstrates Python programming concepts and can be used for:
- Learning object-oriented programming principles
- Understanding web application development
- Exploring data analysis and visualization techniques
- Studying software architecture and design patterns

## 📞 Support & Contact

For questions about the implementation or to report issues:
- Review the detailed documentation in each project folder
- Check the demo scripts for usage examples
- Refer to the comprehensive technical reports

---

**Repository**: Programming for AI Assignments  
**Last Updated**: October 2025  
**Total Code**: 5,952+ lines across 2 comprehensive applications  
**Status**: Complete and Functional ✅

---

*Developed as part of the MSc in AI program at University of Moratuwa, demonstrating advanced Python programming, object-oriented design, and web application development skills.*
