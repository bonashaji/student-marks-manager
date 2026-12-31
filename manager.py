def get_grade(average):
    if average >= 80:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 40:
        return "C"
    else:
        return "Fail"
marks=[]
try:
    with open("marks.txt","r") as file:
        for line in file:
            marks.append(int(line))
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
            mark=int(input("Enter the mark:"))
            if mark < 0 or mark > 100:
                print("Invalid mark")
            else:    
                marks.append(mark)
                with open("marks.txt","a") as file:
                    file.write(f"{mark}\n")
                print("Marks added")
        except ValueError:
            print("Please type a number")        
    elif choice == "2":
        if len(marks)==0:
            print("No marks yet")
        else:
            print("Marks=",marks)   
    elif choice == "3":
        if len(marks)==0:
            print("No marks yet")             
        else:
            average = sum(marks)/len(marks) 
            print("Average=",average)
            print("Grade=",get_grade(average))   
    elif choice == "4":
        print("You are exiting from program")
        break

