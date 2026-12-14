import tkinter as tk

def calculate_discount(price, quantity, rate):
    #calculates discount amount and post discount price
    discounted_price = price * quantity * rate
    discount_amount = (price * quantity) - discounted_price
    return discounted_price, discount_amount


def show_results():
    #Read the entry boxes, run the calculation, and display the results
    #print(price_entry.get())
    
    price = float(price_entry.get())
    quantity = int(quantity_entry.get())
    discount_percent = float(discount_entry.get())    
    rate = 1 - (discount_percent / 100)
    discounted_price, discount_amount = calculate_discount(price, quantity, rate)

    #font messes with spacing, suffered so long cuz of it 
    resulting_text = (f"{'Quantity:':<20}{quantity:>12}\n"
                         f"{'Price:':<20}{'$' + format(price, ',.2f'):>12}\n"
                         f"{'Discount amount:':<20}{'$' + format(discount_amount, ',.2f'):>12}\n"
                         f"{'Discounted price:':<20}{'$' + format(discounted_price, ',.2f'):>12}\n\n")
    results_label.config(text = resulting_text)
    save_results_file(resulting_text)


def save_results_file(results_text):
    # opens file-name and refers to it as results_file
    # Append is 'a', add to or creates the file if it doesn't exist
    with open("discount_results.txt", "a") as results_file:
        results_file.write(results_text)




#window and name, window dimensions
root = tk.Tk()
root.title("Discount Calculator")
root.geometry("400x300")
#price entering box and its label
price_label = tk.Label(root, text="Price:")
price_entry = tk.Entry(root)
#quantity entering box and label
quantity_label = tk.Label(root, text="Quantity:")
quantity_entry = tk.Entry(root)
#discount percent entry box and label
discount_label = tk.Label(root, text="Discount percent:")
discount_entry = tk.Entry(root)
#button label and function it will run
calculate_button = tk.Button(root, text="Calculate", command=show_results)
#results is a blank label, text gets added in show_results. no cool fonts, ruins spacing
results_label = tk.Label(root, text="", font=("Courier", 12), justify="left")


#.pack() each button and entry
price_label.pack()
price_entry.pack()

quantity_label.pack()
quantity_entry.pack()

discount_label.pack()
discount_entry.pack()

calculate_button.pack()
results_label.pack()


root.mainloop()