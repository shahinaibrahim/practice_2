from tkinter import *
import random
from tkinter import messagebox
import pyperclip

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_gen():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
    password_list = []
    for char in range(random.randint(6,8)):
        password_list.append(random.choice(letters))

    for char in range(random.randint(2,3)):
        password_list.append(random.choice(symbols))

    for char in range(random.randint(2,3)):
        password_list.append(random.choice(numbers))

    random.shuffle(password_list)

    password = "".join(map(str, password_list))
    pass_entry.insert(0,password)
    print(password)
    pyperclip.copy(password) #--------Adding/Saving password to clipboard---------





# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(window, width=200, height=200)
image=PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=image)
canvas.grid(row=0, column=1)

web_text=Label(text="Website:", fg="black")
web_text.grid(row=1, column=0)

email_user=Label(text="Email/Username:", fg="black")
email_user.grid(row=2, column=0)

pass_text=Label(text="Password:", fg="black")
pass_text.grid(row=3, column=0,)

web_entry=Entry(width=35)
web_entry.grid(row=1, column=1, columnspan=2)
web_entry.focus()

email_entry=Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=2)

pass_entry=Entry(width=30)
pass_entry.grid(row=3, column=1,)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
    website=web_entry.get()
    email=email_entry.get()
    password=pass_entry.get()

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any fields empty.")
    else:
        is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered: \nEmail: {email} "
                                                              f"\nPassword: {password} \nIs it ok to save?")
        if is_ok:

            with open("password.txt","a") as file:
                file.write(f"{website}|{email}|{password}\n")
            web_entry.delete(0, END)
            pass_entry.delete(0, END)


add_button=Button(text="Add",width=25,command=save_password)
add_button.grid(row=4, column=1, columnspan=2)

gen_pass_button=Button(text="Generate Password",command=password_gen)
gen_pass_button.grid(row=3, column=2, columnspan=2)








window.mainloop()