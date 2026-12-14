def estimate_tasks(requirements):

    task_hours = {
        "Business profiles": 8,
        "Member registration": 6,
        "Membership plans": 8,
        "Online payments": 12,
        "Business search": 10,
        "Admin dashboard": 8,
        "Email notifications": 6,
        "Mobile-friendly design": 8,
        "Appointment booking": 16,
        "Appointment management": 10,
        "SMS notifications": 6,
        "Customer reviews and ratings": 10,
        "Android and iOS application": 40,
        "Analytics dashboard": 12
    }

    tasks = []
    total_hours = 0

    for requirement in requirements:

        hours = task_hours.get(requirement, 4)

        task = {
            "task": requirement,
            "estimated_hours": hours
        }

        tasks.append(task)
        total_hours += hours

    return {
        "tasks": tasks,
        "total_estimated_hours": total_hours
    }


if __name__ == "__main__":

    requirements = [
        "Business profiles",
        "Member registration",
        "Membership plans",
        "Online payments"
    ]

    result = estimate_tasks(requirements)

    print("Estimated Tasks:")
    print(result)