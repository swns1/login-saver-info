from tkinter import *
from tkinter import messagebox
import random
import os
import pyperclip
import json as j
os.chdir("C:\\Python-Workspace\\Tkinter\\login data")

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def password_generator():
    password_entry.delete(0, END)
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = []

    password_list.extend([random.choice(letters) for char in range(nr_letters)])
    password_list.extend([random.choice(symbols) for char in range(nr_symbols)])
    password_list.extend([random.choice(numbers) for char in range(nr_numbers)])

    random.shuffle(password_list)
    password = "".join(password_list)
    password_entry.insert(END, password)
    pyperclip.copy(password_entry)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def search():
    website = website_entry.get()

    try:
        with open("data.json", "r") as f:
            data = j.load(f)
    except FileNotFoundError:
         messagebox.showerror(title="Error", message="No Data File Found")
    else:
        if website in data.keys():
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title="Information", message=f"Email: {email}\nPassword: {password}")
        else:
             messagebox.showinfo(title="Information", message="No details for the website exist")


def save_password():
    website_value = website_entry.get()
    email = email_entry.get()
    password_value = password_entry.get()
    new_data = {
        website_value: {
            "email": email,
            "password": password_value,
        }
    }

    if website_value == "" or password_value == "":
        messagebox.showerror(title="Error", message="Completely filled all the textbox")
    else:
        is_ok = messagebox.askokcancel(title=website_value, message=f"Email: {email}\nPassword: {password_value}\nAre you sure you want to save it?")
        if is_ok == True:
            try:
                with open("data.json", "r") as f:
                    data = j.load(f)
                    data.update(new_data)
            except FileNotFoundError:
                    with open("data.json", mode="w") as f:
                        j.dump(new_data, f, indent=3)
            else:
                with open("data.json", mode="w") as f:
                    j.dump(data, f, indent=3)
            finally:
                    website_entry.delete(0, END)
                    password_entry.delete(0, END)
                    messagebox.showinfo(title="Successful Input", message="The information is stored in you local data file")
                    website_entry.focus()
            
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Log In Credential Maker")
window.config(padx=20, pady=20)

canvas = Canvas(width=200, height=200, highlightthickness=0, bd=0)
image = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=image)
canvas.grid(row=0, column=1)

website = Label(text="Website: ", font=("Courier", 12))
website.grid(row=1, column=0)

email_username = Label(text="Label/Username: ", font=("Courier", 12))
email_username.grid(row=2, column=0)

password = Label(text="Password: ", font=("Courier", 12))
password.grid(row=3, column=0)

website_entry = Entry(width=32)
website_entry.grid(row=1, column=1)
website_entry.focus()

search = Button(width=10, text="Search", command=search)
search.grid(row=1, column=2)

email_entry = Entry(width=52)
email_entry.grid(row=2, column=1, columnspan=2)
email_entry.insert(END, "seanwesleysalapare@gmail.com")

password_entry = Entry(width=21)
password_entry.grid(row=3, column=1)

generate = Button(text="Generate Password", font=("Courier", 12), command=password_generator)
generate.grid(row=3, column=2)

add = Button(text="Add", width=48, command=save_password)
add.grid(row=4, column=1, columnspan=2)

window.mainloop()