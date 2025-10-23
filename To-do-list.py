# Created two empty lists for the storage of two variables
tasks = []
times = []

# Showcases the menu 
while True:
    print(" TO-DO LIST ")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")

    choice = input("Choose an option: ")

# To add a task to the list with the time taken 
    if choice == "1":
        name = input("Task name: ")
        time_input = input("Time in hrs: ")
        
        if time_input.replace(".", "", 1).isdigit():
            time = float(time_input)
            tasks.append(name)
            times.append(time)
            print("Added:", name, "-", time, "hrs")
        else:
            print("Invalid number")

# To view the task list 
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks to show")
        else:
            total = 0
            print("Your Tasks:")
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i], "-", times[i], "hrs")
                total += times[i]
            print("Total time for all tasks:", total, "hrs")

# To remove finished or unwanted tasks 
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to delete")
        else:
            num_input = input("Task number to delete: ")
            if num_input.isdigit():
                num = int(num_input)
                if 1 <= num <= len(tasks):
                    removed_task = tasks.pop(num - 1)
                    removed_time = times.pop(num - 1)
                    print("Deleted:", removed_task, "-", removed_time, "hrs")
                else:
                    print("Invalid task number")
# To exit from the program 
    elif choice == "4":
        print("You have exited the program")
        break

    else:
        print("Invalid choice: Enter 1-4.")

