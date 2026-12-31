def get_grade(average):
    if average >= 80:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 40:
        return "C"
    else:
        return "Fail"
marks={}
try:
    with open("marks2.txt","r") as file:
        for line in file:
            subject,mark = line.split(",")
            marks[subject] = int(mark)
except FileNotFoundError:
    pass            
while True:
    print("1.Add a mark")
    print("2.Show all marks")
    print("3.Show average and grade")
    print("4.Exit")
    choice=input("Choose an option:")

    if choice == "1":
        try:    
            subject=input("Subject:")
            mark=int(input(f"Mark of {subject} :"))
            if mark < 0 or mark > 100:
                print("Invalid mark")
            else:    
                marks[subject] = mark
                with open("marks2.txt","a") as file:
                    file.write(f"{subject},{mark}\n")
                print("Marks added")
        except ValueError:
            print("Please type a number")        
    elif choice == "2":
        if len(marks)==0:
            print("No marks yet")
        else:
            for subject,mark in marks.items():
                print(subject,mark)   
    elif choice == "3":
        if len(marks)==0:
            print("No marks yet")             
        else:
            average = sum(marks.values())/len(marks) 
            print("Average=",average)
            print("Grade=",get_grade(average))   
    elif choice == "4":
        print("You are exiting from program")
        break


