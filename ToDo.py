print("--------------------WELCOME TO THE TASK MANAGEMENT TASK--------------------")
tasks = [] 
while True :
    print("***MAIN MENU***\n1.Add\n2.Delete\n3.View\n4.Exit")
    op = int(input("Enter : "))
    if op == 1 :
        n = int(input("enter the number of tasks you want to add : "))
        for i in range(n):
            add = input("Enter task to be added : ")
            tasks.append(add)
        print("Successfully added...")

    elif op == 2 :
        m = int(input("Enter the number of tasks you want to delete : "))
        for i in range(m):
            rem = input("Enter the task to be deleted : ")
            if rem in tasks:
                tasks.remove(rem)
            else:
                print("Task not found")
        print("Successfully deleted...")

    elif op == 3 :
        if not tasks:
            print("No tasks available")
        else:
            for task in tasks:
                print(task)

    else:
        quit()
