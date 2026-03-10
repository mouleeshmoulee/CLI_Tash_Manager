
#####CLI_Task_Manager#####
# tasks =[]
# while True:
#     print("\n1.Add_Task")
#     print("2.Show_Task")
#     print("3.remove_Task")
#     print("4.Exit_Task")

#     choice = input("\nEnter_Your_Choice :")

#     if choice == "1":
#         task=input("\nEnter_Your_Task :")
#         tasks.append(task)

#     elif choice == "2":
#         for t in tasks:
#             print(t)

#     elif choice == "3":
#         task = input("Enter_Remove_task :")
#         tasks.remove(task)

#     elif choice == "4":
#         break    

#####Small Improvements######
tasks = []

while True:
    print("\n1.Add_Task")
    print("2.Show_Tasks")
    print("3.Delete_Task")
    print("4.Exit")
    
    choice = input("Enter_the_Choice : ")

    if choice == "1":
        task = input("Enter_Your_Task :")
        tasks.append(task)

    elif choice == "2":
        if not tasks:
            print("No_Task_Available.")
        else:
            for i ,t in enumerate(tasks,1):
                print(i,".",t)
    elif choice == "3":
        task = input("Enter_Task_To_Remove :")
        if task in tasks:
            tasks.remove(task)
        else:
            print("Task_Not_Found!")
    elif choice == "4":
        print("Exiting_Program...")
        break

                   

        


        
        
        
        