class EmploymentManager:
    def __init__(self):
        self.staff = {}  # Dictionary to store staff details: {staff_id: {"name": str, "role": str, "performance": int, "welfare_notes": str}}
        self.tasks = []  # List to store daily tasks: [{"task": str, "assigned_to": staff_id, "status": str}]

    def select_and_recruit(self, name: str, role: str) -> str:
        """Add a new staff member to the system."""
        staff_id = f"STF{len(self.staff) + 1}"
        self.staff[staff_id] = {"name": name, "role": role, "performance": 0, "welfare_notes": ""}
        return f"Recruited {name} as {role} with ID: {staff_id}"

    def update_staff_performance(self, staff_id: str, performance_score: int) -> str:
        """Update the performance score of a staff member."""
        if staff_id in self.staff:
            self.staff[staff_id]["performance"] = performance_score
            return f"Performance updated for {self.staff[staff_id]['name']} to {performance_score}"
        return f"Staff ID {staff_id} not found."

    def add_welfare_note(self, staff_id: str, note: str) -> str:
        """Add a welfare note for a staff member."""
        if staff_id in self.staff:
            self.staff[staff_id]["welfare_notes"] = note
            return f"Welfare note added for {self.staff[staff_id]['name']}"
        return f"Staff ID {staff_id} not found."

    def create_safe_environment(self) -> str:
        """Placeholder for creating a safe and inclusive work environment."""
        return "Safe and inclusive work environment policies implemented."

    def schedule_task(self, task: str, assigned_to: str) -> str:
        """Schedule a new task for the day."""
        if assigned_to in self.staff:
            self.tasks.append({"task": task, "assigned_to": assigned_to, "status": "Pending"})
            return f"Task '{task}' assigned to {self.staff[assigned_to]['name']}"
        return f"Staff ID {assigned_to} not found."

    def get_staff_details(self, staff_id: str) -> dict:
        """Retrieve details of a staff member."""
        return self.staff.get(staff_id, {"error": "Staff ID not found"})

    def get_daily_tasks(self) -> list:
        """Retrieve the list of scheduled tasks for the day."""
        return self.tasks

# Example usage
if __name__ == "__main__":
    manager = EmploymentManager()

    # Recruit staff
    print(manager.select_and_recruit("John Doe", "Developer"))
    print(manager.select_and_recruit("Jane Smith", "HR Manager"))

    # Schedule tasks
    print(manager.schedule_task("Develop feature X", "STF1"))
    print(manager.schedule_task("Conduct team meeting", "STF2"))

    # Update performance
    print(manager.update_staff_performance("STF1", 90))

    # Add welfare note
    print(manager.add_welfare_note("STF2", "Needs ergonomic chair"))

    # Display staff details
    print(manager.get_staff_details("STF1"))

    # Display daily tasks
    print(manager.get_daily_tasks())
