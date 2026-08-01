import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class StudyPlanner:
    """
    Student Study Planner - Manage courses, tasks, and study progress
    """
    
    def __init__(self, filename: str = "data.json"):
        self.filename = filename
        self.data = self._load_data()
    
    def _load_data(self) -> Dict:
        """Load data from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return self._default_structure()
        return self._default_structure()
    
    def _default_structure(self) -> Dict:
        """Return default data structure"""
        return {
            "courses": [],
            "tasks": [],
            "completed_tasks": [],
            "stats": {
                "total_tasks": 0,
                "completed": 0,
                "pending": 0
            }
        }
    
    def save(self):
        """Save data to JSON file"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)
    
    # ============ Course Management ============
    
    def add_course(self, name: str, description: str = "", credits: int = 0):
        """Add a new course"""
        if self.get_course(name):
            print(f"⚠️ Course '{name}' already exists!")
            return
        
        course = {
            "name": name,
            "description": description,
            "credits": credits,
            "added": datetime.now().isoformat()
        }
        self.data["courses"].append(course)
        self.save()
        print(f"✅ Course '{name}' added successfully!")
    
    def get_course(self, name: str) -> Optional[Dict]:
        """Get course by name"""
        for course in self.data["courses"]:
            if course["name"].lower() == name.lower():
                return course
        return None
    
    def list_courses(self):
        """List all courses"""
        if not self.data["courses"]:
            print("📚 No courses added yet!")
            return
        
        print("\n" + "="*50)
        print("📚 YOUR COURSES")
        print("="*50)
        for i, course in enumerate(self.data["courses"], 1):
            print(f"{i}. {course['name']}")
            if course['description']:
                print(f"   📝 {course['description']}")
            if course['credits']:
                print(f"   🎓 {course['credits']} credits")
            print()
    
    def remove_course(self, name: str):
        """Remove a course"""
        course = self.get_course(name)
        if not course:
            print(f"⚠️ Course '{name}' not found!")
            return
        
        self.data["courses"].remove(course)
        # Remove tasks for this course
        self.data["tasks"] = [t for t in self.data["tasks"] if t["course"].lower() != name.lower()]
        self.save()
        print(f"🗑️ Course '{name}' removed!")
    
    # ============ Task Management ============
    
    def add_task(self, title: str, course: str, deadline: str = "", priority: str = "medium", description: str = ""):
        """Add a new task"""
        if not self.get_course(course):
            print(f"⚠️ Course '{course}' not found! Add the course first.")
            return
        
        task = {
            "id": len(self.data["tasks"]) + 1,
            "title": title,
            "course": course,
            "description": description,
            "deadline": deadline,
            "priority": priority.lower(),
            "created": datetime.now().isoformat(),
            "completed": False
        }
        self.data["tasks"].append(task)
        self.data["stats"]["total_tasks"] += 1
        self.data["stats"]["pending"] += 1
        self.save()
        print(f"✅ Task '{title}' added successfully!")
    
    def list_tasks(self, show_completed: bool = False):
        """List all tasks"""
        tasks = self.data["tasks"]
        completed = self.data["completed_tasks"]
        
        if not tasks and not completed:
            print("📝 No tasks yet!")
            return
        
        print("\n" + "="*50)
        print("📝 YOUR TASKS")
        print("="*50)
        
        # Pending tasks
        pending = [t for t in tasks if not t["completed"]]
        if pending:
            print("\n⏳ PENDING TASKS:")
            print("-" * 40)
            for i, task in enumerate(pending, 1):
                status = "⏳"
                deadline = f" (Due: {task['deadline']})" if task['deadline'] else ""
                priority_icon = "🔴" if task["priority"] == "high" else "🟡" if task["priority"] == "medium" else "🟢"
                print(f"{status} {i}. [{task['course']}] {task['title']} {priority_icon}{deadline}")
                if task['description']:
                    print(f"   📝 {task['description']}")
        
        # Completed tasks
        if show_completed and completed:
            print("\n✅ COMPLETED TASKS:")
            print("-" * 40)
            for i, task in enumerate(completed, 1):
                print(f"✅ {i}. [{task['course']}] {task['title']}")
    
    def complete_task(self, task_id: int):
        """Mark a task as completed"""
        for task in self.data["tasks"]:
            if task["id"] == task_id and not task["completed"]:
                task["completed"] = True
                self.data["completed_tasks"].append(task)
                self.data["stats"]["pending"] -= 1
                self.data["stats"]["completed"] += 1
                self.save()
                print(f"✅ Task '{task['title']}' completed! 🎉")
                return
        
        print("⚠️ Task not found or already completed!")
    
    def remove_task(self, task_id: int):
        """Remove a task"""
        for task in self.data["tasks"]:
            if task["id"] == task_id:
                self.data["tasks"].remove(task)
                if task["completed"]:
                    self.data["completed_tasks"] = [t for t in self.data["completed_tasks"] if t["id"] != task_id]
                self.save()
                print(f"🗑️ Task '{task['title']}' removed!")
                return
        print("⚠️ Task not found!")
    
    # ============ Statistics ============
    
    def show_stats(self):
        """Show study statistics"""
        stats = self.data["stats"]
        total = stats["total_tasks"]
        completed = stats["completed"]
        pending = stats["pending"]
        
        progress = (completed / total * 100) if total > 0 else 0
        
        print("\n" + "="*50)
        print("📊 STUDY STATISTICS")
        print("="*50)
        print(f"📚 Total Courses: {len(self.data['courses'])}")
        print(f"📝 Total Tasks: {total}")
        print(f"✅ Completed: {completed}")
        print(f"⏳ Pending: {pending}")
        print(f"📈 Progress: {progress:.1f}%")
        
        # Progress bar
        bar_length = 20
        filled = int(bar_length * progress / 100)
        bar = "█" * filled + "░" * (bar_length - filled)
        print(f"\n[{bar}] {progress:.1f}%")
        print("="*50)
    
    # ============ Search ============
    
    def search_tasks(self, keyword: str):
        """Search tasks by keyword"""
        results = []
        for task in self.data["tasks"]:
            if keyword.lower() in task["title"].lower() or keyword.lower() in task["course"].lower():
                results.append(task)
        
        if not results:
            print(f"🔍 No tasks found for '{keyword}'")
            return
        
        print(f"\n🔍 SEARCH RESULTS FOR '{keyword}'")
        print("-" * 40)
        for task in results:
            status = "✅" if task["completed"] else "⏳"
            print(f"{status} [{task['course']}] {task['title']}")
    
    # ============ Upcoming Deadlines ============
    
    def show_upcoming(self, days: int = 7):
        """Show tasks due in next N days"""
        from datetime import timedelta
        
        now = datetime.now()
        upcoming = []
        
        for task in self.data["tasks"]:
            if not task["completed"] and task["deadline"]:
                try:
                    deadline = datetime.fromisoformat(task["deadline"])
                    if now <= deadline <= now + timedelta(days=days):
                        upcoming.append(task)
                except:
                    pass
        
        if not upcoming:
            print(f"📅 No upcoming deadlines in the next {days} days! 🎉")
            return
        
        print(f"\n📅 UPCOMING DEADLINES (Next {days} days)")
        print("-" * 40)
        for task in sorted(upcoming, key=lambda x: x["deadline"]):
            print(f"⏳ [{task['course']}] {task['title']}")
            print(f"   📅 Due: {task['deadline']}")


# ============ CLI Interface ============

def main():
    planner = StudyPlanner()
    
    while True:
        print("\n" + "="*50)
        print("📚 STUDENT STUDY PLANNER")
        print("="*50)
        print("1. 📚 Manage Courses")
        print("2. 📝 Manage Tasks")
        print("3. ✅ Complete Task")
        print("4. 📊 View Statistics")
        print("5. 🔍 Search Tasks")
        print("6. 📅 Upcoming Deadlines")
        print("7. 💾 Save & Exit")
        print("="*50)
        
        choice = input("\nSelect option (1-7): ").strip()
        
        if choice == "1":
            print("\n📚 COURSE MANAGEMENT")
            print("1. Add Course")
            print("2. List Courses")
            print("3. Remove Course")
            sub = input("Select: ").strip()
            
            if sub == "1":
                name = input("Course name: ").strip()
                desc = input("Description (optional): ").strip()
                credits = input("Credits (optional): ").strip()
                planner.add_course(name, desc, int(credits) if credits else 0)
            
            elif sub == "2":
                planner.list_courses()
            
            elif sub == "3":
                name = input("Course name to remove: ").strip()
                planner.remove_course(name)
        
        elif choice == "2":
            print("\n📝 TASK MANAGEMENT")
            print("1. Add Task")
            print("2. List All Tasks")
            print("3. List Pending Tasks")
            print("4. Remove Task")
            sub = input("Select: ").strip()
            
            if sub == "1":
                title = input("Task title: ").strip()
                course = input("Course name: ").strip()
                deadline = input("Deadline (YYYY-MM-DD): ").strip()
                priority = input("Priority (high/medium/low): ").strip() or "medium"
                desc = input("Description (optional): ").strip()
                planner.add_task(title, course, deadline, priority, desc)
            
            elif sub == "2":
                planner.list_tasks(show_completed=True)
            
            elif sub == "3":
                planner.list_tasks(show_completed=False)
            
            elif sub == "4":
                task_id = int(input("Task ID to remove: ").strip())
                planner.remove_task(task_id)
        
        elif choice == "3":
            planner.list_tasks(show_completed=False)
            task_id = int(input("\nTask ID to complete: ").strip())
            planner.complete_task(task_id)
        
        elif choice == "4":
            planner.show_stats()
        
        elif choice == "5":
            keyword = input("Enter keyword to search: ").strip()
            planner.search_tasks(keyword)
        
        elif choice == "6":
            days = int(input("How many days ahead? (default 7): ").strip() or 7)
            planner.show_upcoming(days)
        
        elif choice == "7":
            planner.save()
            print("💾 Data saved! Goodbye! 👋")
            break


if __name__ == "__main__":
    main()