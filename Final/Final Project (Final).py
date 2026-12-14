"""
Budget Tracker
-------------------------------
This program helps a person keep track of money they spend.
The user can enter a starting budget and then add their expenses with names, categories
and amounts. Expenses can be viewed, removed and saved in a file for later viewing.
At the end the user can see how much of their budget is left. 
"""
"""
SUBMIT --- START BUDGET
star budget --- expense_menu_screen
(user adds expense)
expense_menu_screen --- update_balance
update_balance prints remaining balance --- expense_menu_screen
expense_menu_escren --- show message (find remove using name box)
USER DETERMINES NEXT PATHS
(user )
REMOVE
runs remove_expenses --- update_balance
update_balance prints remaining balance --- ends

VIEW - view_expenses
loops through expenses and adds them to a string, prints it out along with its category and expense
view_expenses --- total_spent() to get total
print total and each expense

FIND
loops through names checks them against user input and prints it out along with its category and expense

SAVE AND END
loops through every expense and writes into a txt file. --- total_spent() to get total
write total into file, close file
"""

import tkinter as tk

starting_budget = 0.0  
expenses = []          

"""THESE KEPT GETTING USED SO INSTEAD OF COPY PASTING I ADDED SHORTER VARAIBLE NAMES TO USE THEM FASTER """
           
#colors for text and background
text_color = "#042782"
bg_color = "#fee3ff"
main_font = ("Courier New", 12, "bold")          

"""HERE ARE THE FUNCTIONS USED IN THE APPLICATION """

def show_message(text):
    #make text thats inputted show up as results, open ended, will show whatever is sent in parameter
    results_label.config(text=text)


def total_spent():
    #ADDS UP EXPENSES
    total = 0.0
    for spent_money in expenses:            
        total = total + spent_money["amount"]
    return total


def update_balance():
    #remaining money is original minus spent
    balance = starting_budget - total_spent()
    balance_label.config(text=f"Remaining balance: ${balance:.2f}")


def start_budget():
    #RUNS WHEN SUBMIT CLICKS SAVE BUDGET, HIDE FIRST PART STUFF, SHOWS EXPENSES SCREEN
    global starting_budget
    
    try:
        budget_text = int(budget_entry.get())
        starting_budget = budget_text
        
        #deleting all the previous screen;s items
        budget_label.pack_forget()
        budget_entry.pack_forget()
        submit_button.pack_forget()
        message_label.pack_forget()
        
        expense_menu_screen()
    except:
        message_label.config(text="Please enter a number, like 500", fg = text_color, font=main_font, bg = "red")


def expense_menu_screen():
    # Shows the main expenses screen

    add_title_label.pack()

    name_label.pack()
    name_entry.pack()
    
    amount_label.pack()
    amount_entry.pack()
    
    category_label.pack()
    category_entry.pack()
    
    # These buttons are the "expense_screen" the user navigates with
    add_button.pack()
    remove_button.pack()
    find_button.pack()
    
    
    view_button.pack(pady="20")    
    save_button.pack()

    results_label.pack()
    balance_label.pack()
    
    #work
    update_balance()
    show_message("Find and Remove use the Name box.")


def add_expense():
    # Reads the three boxes and adds a new expense to the list.
    name = name_entry.get()
    amount_text = amount_entry.get()
    category = category_entry.get()

    # Make sure nothing is blank and the amount is a number
    if name == "" or category == "":
        show_message("Please fill in the Name and Category boxes.")
    else: 
        try: 
            amount_text = float(amount_entry.get())
            # dictionary of expenses
            new_expense = {"name": name, "amount": amount_text, "category": category}
            # append it to the original expenses list that i made at the top
            expenses.append(new_expense)
            
            # clear the boxes for the next expense
            name_entry.delete(0, tk.END)
            amount_entry.delete(0, tk.END)
            category_entry.delete(0, tk.END)
     
            update_balance()
            show_message(f"Added {name}")
        except:
            show_message("input number like 50 or 45.5")
        


def view_expenses():
    # Shows every expense and then total at the end 
    if len(expenses) == 0:        #get empty list check out hte way first
        show_message("No expenses yet.")
    else:
        text = ""                        # this will be the looping text that will print and update
        for expense in expenses:                  
            text = (text + f"{expense['name']} - {expense['category']} - ${expense['amount']:.2f}\n") #loops every expense and adds it to text
        text = text + f"Total spent: ${total_spent():.2f}" #adds total to text
        show_message(text) #prints text below everything 


def find_expense():
    # Looks for expenses by inputted search_name
    search_name = name_entry.get()

    found_text = ""
    for expense in expenses:
        if expense["name"].lower() == search_name.lower(): #lowercase search term, compared with each name in  expense dictionary
            found_text = (found_text + f"Found {expense['name']} - {expense['category']} - ${expense['amount']:.2f}\n") #prints out entry it found

    if found_text == "": #if found string is empty, didnt find it
        show_message(f"Sorry, unable to find {search_name}")
    else:
        show_message(found_text) #print out the name user looked for


def remove_expense():
    # Removes the first expense whose name matches entry
    remove_name = name_entry.get()

    found = False       #check in every expense for name matching the remove name
    for expense in expenses:
        if expense["name"].lower() == remove_name.lower():
            expenses.remove(expense)    # take it out of the list
            found = True
            break       #break loop because the looking for item has been removed
            

    if found:
        name_entry.delete(0, tk.END) #empty out name entry text box because it has bee ncompleted
        update_balance() #calculate remaining balance without the expense in it
        show_message(f"{remove_name} removed.") #update user
    else:
        show_message(f"Sorry, unable to find {remove_name}") #not found message to warn user 


def save_and_end():
    # Writes the final report to a file, then closes the window.
    #apparently the w means write and rewrite or override. thats what i need to do
    with open("budget_report.txt", "w") as report_file:   #opens budgetreport txt under the nickaname report_file
        report_file.write("Final Budget Report\n")        #tittle 
        report_file.write(f"Starting balance: ${starting_budget:.2f}\n\n") #remind user the starting amount
#loop through each expense, print it out, name then category, then amount
        for expense in expenses:
            report_file.write(f"{expense['name']} - {expense['category']} - ${expense['amount']:.2f}\n")
#print out total expenses
        report_file.write(f"\nTotal spent: ${total_spent():.2f}\n")
        report_file.write(f"Remaining balance: ${starting_budget - total_spent():.2f}\n")

    root.destroy()      #hardcore window close command  DESTROY THAT WINDOWWWW


def main():
    # The program loads here. Shows the starting screen and runs the window
    title_label.pack()
    budget_label.pack()
    budget_entry.pack()
    submit_button.pack()
    
    message_label.pack()

    root.mainloop()


"""
WIDGETS!
"""
#THIS MAKES THE WINDOW THAT HOLDS EVERYTHING, COLOR, SIZE AND NAME/TITLE LSITED
root = tk.Tk()
root.title("Budget Tracker")
root.geometry("480x600")
root.configure(bg= bg_color)
title_label = tk.Label(root, text="Budget Tracker", fg = text_color, font=('courier new bold', 23), bg = bg_color)

#FIRST INPUT DETERMINES THE REST OF THE PROGRAM AND I WANTED IT TO DISAPPEAR AFTER BECAUSE THERES NO NEED FOR IT AGAIN
#TAKES IN INITIAL BUDGET, WILL GET RID OF IT AFTER
budget_label = tk.Label(root, text="Enter your starting budget:", fg = text_color, font=main_font, bg = bg_color)
budget_entry = tk.Entry(root)
"""SUBMIT TAKES US TO START_BUDGET ONCE CLICKED """
submit_button = tk.Button(root, text="Submit", fg = text_color, font=main_font, bg = bg_color, command=start_budget)


#IN CASE OF MISINPUT, CAN TEL USER TO TRYAGAIN
message_label = tk.Label(root, text="")

"""SECOND PART"""

#SECOND PORTION, DOES EVERYTHING TO THE INITIAL BUDGET (ADDING REMOVING FINDING EXPENSES)
#HEADING TELLING USER TO ADD EXPENSES
add_title_label = tk.Label(root, text="Add an Expense", fg = text_color, font=("COURIER NEW BOLD", 18), bg = bg_color)

#LABEL OF NAME OF EXPENSE AND ENTRY OF NAME
name_label = tk.Label(root, text="Name of expense:",fg = text_color, font=main_font, bg = bg_color)
name_entry = tk.Entry(root)

#LABEL OF AMOUNT AND ENTRY OF AMOUNT
amount_label = tk.Label(root, text="Amount:",fg = text_color, font=main_font, bg = bg_color)
amount_entry = tk.Entry(root)

#LABEL OF CATEGEORY AND ENTRY OF CATEGORY NAME
category_label = tk.Label(root, text="Category:",fg = text_color, font=main_font, bg = bg_color)
category_entry = tk.Entry(root)
#BUTTONS, ADD EXPENSE, VIEW EXPENSE, FIND EXPENSE, REMOVE EXPENSE AND SAVE AND END BOTTONS AND THEIR COLORS
add_button = tk.Button(root, text="Add Expense", command=add_expense,fg = text_color, font=main_font, bg = bg_color)
remove_button = tk.Button(root, text="Remove Expense", command=remove_expense,fg = text_color, font=main_font, bg = bg_color)
find_button = tk.Button(root, text="Find Expense", command=find_expense, fg = text_color, font=main_font, bg = bg_color)

view_button = tk.Button(root, text="View Expenses", command=view_expenses, fg = text_color, font=main_font, bg = bg_color)
save_button = tk.Button(root, text="Save and End", command=save_and_end, fg = text_color, font=main_font, bg = bg_color)
#RESULTS DISPLAY AREA AND BALANCE DISPLAY AREA. THESE TWO GET REUSED
results_label = tk.Label(root, text="", justify="left", fg = text_color, font=main_font, bg = bg_color)
balance_label = tk.Label(root, text="", fg = text_color, font=main_font, bg = bg_color)

#ALl these defined buttons and stuff arent shown on the screen until main is called
main()