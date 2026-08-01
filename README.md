# Student Study Planner

A Python study planner tool to manage courses, tasks, deadlines, and track study progress with JSON storage.

---

## Features

- **Course Management** – Add, list, and remove courses
- **Task Management** – Add tasks with deadlines and priorities (high/medium/low)
- **Task Completion** – Mark tasks as complete with visual feedback
- **Statistics Dashboard** – Track progress with visual progress bar
- **Search Functionality** – Find tasks by keyword
- **Deadline Alerts** – View upcoming deadlines in the next N days
- **Persistent Storage** – All data saved to JSON file automatically
- **No Dependencies** – Uses only Python standard library

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/MRAVLM/student-study-planner.git
cd student-study-planner

# Run the planner
python study_planner.py
```

---

## Usage Examples

### Add a Course
```
📚 COURSE MANAGEMENT
1. Add Course
2. List Courses
3. Remove Course
Select: 1
Course name: Python Programming
Description: Learn Python from scratch
Credits: 3
✅ Course 'Python Programming' added successfully!
```

### Add a Task
```
📝 TASK MANAGEMENT
1. Add Task
Task title: Complete NumPy exercises
Course name: Data Analysis
Deadline (YYYY-MM-DD): 2026-12-15
Priority (high/medium/low): high
Description: Do all NumPy chapter exercises
✅ Task 'Complete NumPy exercises' added successfully!
```

### View Tasks
```
==================================================
📝 YOUR TASKS
==================================================

⏳ PENDING TASKS:
----------------------------------------
⏳ 1. [Data Analysis] Complete NumPy exercises 🔴 (Due: 2026-12-15)
   📝 Do all NumPy chapter exercises
```

### Complete a Task
```
⏳ PENDING TASKS:
1. [Data Analysis] Complete NumPy exercises 🔴 (Due: 2026-12-15)
2. [Python] Study OOP concepts 🟡 (Due: 2026-12-20)

Task ID to complete: 1
✅ Task 'Complete NumPy exercises' completed! 🎉
```

### View Statistics
```
==================================================
📊 STUDY STATISTICS
==================================================
📚 Total Courses: 3
📝 Total Tasks: 10
✅ Completed: 4
⏳ Pending: 6
📈 Progress: 40.0%

[████████░░░░░░░░░░░░] 40.0%
==================================================
```

### Search Tasks
```
🔍 SEARCH RESULTS FOR 'NumPy'
----------------------------------------
⏳ [Data Analysis] Complete NumPy exercises
✅ [Data Analysis] NumPy array operations
```

### Upcoming Deadlines
```
📅 UPCOMING DEADLINES (Next 7 days)
----------------------------------------
⏳ [Data Analysis] Complete NumPy exercises
   📅 Due: 2026-12-15
⏳ [Python] Study OOP concepts
   📅 Due: 2026-12-20
```

---

## Command Reference

| Option | Description |
|--------|-------------|
| 1 | **Manage Courses** – Add, list, or remove courses |
| 2 | **Manage Tasks** – Add, list, or remove tasks |
| 3 | **Complete Task** – Mark a task as completed |
| 4 | **View Statistics** – See progress and stats |
| 5 | **Search Tasks** – Find tasks by keyword |
| 6 | **Upcoming Deadlines** – View tasks due soon |
| 7 | **Save & Exit** – Save data and quit |

---

## Priority Levels

| Priority | Icon | Color |
|----------|------|-------|
| High | 🔴 | Red |
| Medium | 🟡 | Yellow |
| Low | 🟢 | Green |

---

## Data Structure

All data saved to `data.json`:

```json
{
    "courses": [
        {
            "name": "Python Programming",
            "description": "Learn Python from scratch",
            "credits": 3,
            "added": "2026-12-01T10:30:00"
        }
    ],
    "tasks": [
        {
            "id": 1,
            "title": "Complete NumPy exercises",
            "course": "Data Analysis",
            "description": "Do all NumPy chapter exercises",
            "deadline": "2026-12-15",
            "priority": "high",
            "created": "2026-12-01T10:35:00",
            "completed": true
        }
    ],
    "completed_tasks": [
        {
            "id": 1,
            "title": "Complete NumPy exercises",
            "course": "Data Analysis"
        }
    ],
    "stats": {
        "total_tasks": 10,
        "completed": 4,
        "pending": 6
    }
}
```

---

## Project Structure

```
student-study-planner/
├── study_planner.py    # Main application
├── data.json           # Auto-created data storage
├── requirements.txt    # Empty (no dependencies)
└── README.md          # This file
```

---

## Use Cases

- **Students** – Track coursework and assignments
- **Self-learners** – Plan study sessions and track progress
- **Teachers** – Manage course materials and deadlines
- **Anyone** – Organize learning goals and tasks

---

## Future Enhancements

- [ ] Add GUI with Tkinter
- [ ] Export data to CSV/PDF
- [ ] Multiple study sessions with timers
- [ ] Subject-wise performance analytics
- [ ] Email reminders for deadlines
- [ ] Mobile app version
- [ ] Study streak tracking

---

## Requirements

- Python 3.6 or higher
- No external packages needed

---

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add something amazing'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open a Pull Request

---

## License

MIT License – Use it freely for personal or commercial projects.

---

## Connect with Me

- 🔗 **LinkedIn:** [linkedin.com/in/Amirali-Marjani](https://linkedin.com/in/Amirali-Marjani)
- 🐙 **GitHub:** [github.com/MRAVLM](https://github.com/MRAVLM)
- 📧 **Email:** Amiralimarjany@gmail.com

---

**⭐ Star this repo if you found it helpful!**

---

*Stay organized, study smarter!* 📚🚀