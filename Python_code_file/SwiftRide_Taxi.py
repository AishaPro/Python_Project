from tkinter import Frame, IntVar, messagebox, Radiobutton, simpledialog
import tkinter as tk
from PIL import ImageTk, Image
import json
import os
import re

Customer_file = 'Customer.json'
Booking_file = 'Bookings.json'
Drivers_file = 'Drivers.json'
Admin_file = 'Admin.json'

def initialize_files():
    if not os.path.exists(Customer_file):
        with open(Customer_file, "w") as f:
            json.dump([], f)
    if not os.path.exists(Booking_file):
        with open(Booking_file, "w") as f:
            json.dump([], f)
    if not os.path.exists(Drivers_file):
        with open(Drivers_file, "w") as f:
            json.dump([], f)
    if not os.path.exists(Admin_file):
        with open(Admin_file, "w") as f:
            json.dump([], f)

def load_data(file_path):
    try:
        with open(file_path, 'r') as f:
            return json.load(f)  
    except FileNotFoundError:
        return []  
    except json.JSONDecodeError:
        return []

        
def save_data(file_name, data):
    with open(file_name, 'w') as f:
        json.dump(data, f, indent=4)

# Main window setup
root = tk.Tk()
root.title('SwiftRide Taxi Booking System')

Icon = tk.PhotoImage(file='car.png')  # Ensure car.png is in the correct path
root.iconphoto(False, Icon)
label = tk.Label(root, text='Welcome to SwiftRide\nTaxi Booking System', font=('Cooper Black', 24, 'bold'), fg='#4B3F35', bg='#E3DAC1')
label.grid(row=0, column=0, pady=0, sticky='nsew')

# Car 
car_frame = tk.Frame(root, bg='#F5F5DC')
car_frame.grid(row=1, column=0, pady=0, sticky='nsew')

car = ImageTk.PhotoImage(Image.open('car.png'))
my_car = tk.Label(car_frame, image=car, bg='#F5F5DC')
my_car.pack(expand=True)

frame = tk.Frame(root, bg='#E3DAC1')
frame.grid(row=2, column=0, pady=0, sticky='nsew')

frame.grid_columnconfigure(0, weight=1)
frame.grid_columnconfigure(1, weight=2)
frame.grid_columnconfigure(2, weight=1)
frame.grid_columnconfigure(3, weight=1)
frame.grid_columnconfigure(4, weight=2)
frame.grid_columnconfigure(5, weight=1)
frame.grid_columnconfigure(6, weight=1)

frame.grid_rowconfigure(0, weight=1)

lbl1 = tk.Label(frame, text='Please select who you are to get started:', font=('Cambria', 16, 'bold'), fg='#4B3F35', bg='#E3DAC1')

btn1 = tk.Button(frame, text="Customer", bg='#C1BDB4', fg='#4B3F35', width=15, font=('Arial black', 13, 'bold'), command=lambda:main_homepage())
btn2 = tk.Button(frame, text="Driver", bg='#C1BDB4', fg='#4B3F35', width=15, font=('Arial black', 13, 'bold'), command=lambda:Driver())
btn3 = tk.Button(frame, text="Admin", bg='#C1BDB4', fg='#4B3F35', width=15, font=('Arial black', 13, 'bold'), command=lambda:Admin())

lbl1.grid(row=0, column=0, columnspan=6, padx=1, pady=1, sticky='nsew')
btn1.grid(row=1, column=2, padx=15, pady=5, sticky='nsew')
btn2.grid(row=1, column=3, padx=15, pady=5, sticky='nsew')
btn3.grid(row=1, column=4, padx=15, pady=5, sticky='nsew')

def main_homepage():
    for widget in root.winfo_children():
            widget.destroy()

    left_frame = tk.Frame(root, bg='#E3DAC1', width=300, height=500)
    left_frame.grid(row=0, column=0, sticky='NSEW')
    left_frame.grid_propagate(False)

    right_frame = tk.Frame(root, bg='#F5F5DC', width=700, height=500)
    right_frame.grid(row=0, column=1, sticky='NSEW')
    right_frame.grid_propagate(False)

    root.grid_columnconfigure(1, weight=1)
    root.grid_rowconfigure(0, weight=1)

    left_frame.grid_columnconfigure(0, weight=1)
    left_frame.grid_columnconfigure(1, weight=1)
    left_frame.grid_columnconfigure(2, weight=1)

    right_frame.grid_columnconfigure(0, weight=1)
    right_frame.grid_columnconfigure(1, weight=1)
    right_frame.grid_columnconfigure(2, weight=1)

    def validate_email(email):
        return bool(re.search(r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,6}$", email))

    def Show_registration_form():
        for widget in right_frame.winfo_children():
            widget.destroy()

        tk.Label(right_frame, text = 'Customer Registration', font=('Arial black',14,'bold')).grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(right_frame, text='Username', font=('Helvetica',12, 'bold')).grid(row=1, column=0, pady=7, sticky='E')
        entry_username=tk.Entry(right_frame)
        entry_username.grid(row = 1, column=1, sticky="ew", padx=10, pady=10)
        
        tk.Label(right_frame, text='Password', font=('Helvetica',12, 'bold')).grid(row=2, column=0, pady=7, sticky='E')
        entry_password=tk.Entry(right_frame, show='*')
        entry_password.grid(row = 2, column=1, sticky="ew", padx=10, pady=10)

        tk.Label(right_frame, text='Name', font=('Helvetica',12, 'bold')).grid(row=3, column=0, pady=7, sticky='E')
        entry_name=tk.Entry(right_frame)
        entry_name.grid(row = 3, column=1, sticky="ew", padx=10, pady=10)

        tk.Label(right_frame, text='Address', font=('Helvetica',12, 'bold')).grid(row=4, column=0, pady=7, sticky='E')
        entry_address=tk.Entry(right_frame)
        entry_address.grid(row = 4, column=1, sticky="ew", padx=10, pady=10)

        tk.Label(right_frame, text='Email', font=('Helvetica',12, 'bold')).grid(row=5, column=0, pady=7, sticky='E')
        entry_email=tk.Entry(right_frame)
        entry_email.grid(row = 5, column=1, sticky="ew", padx=10, pady=10)

        tk.Label(right_frame, text='Phone number', font=('Helvetica',12, 'bold')).grid(row=6, column=0, pady=7, sticky='E')
        entry_phone=tk.Entry(right_frame)
        entry_phone.grid(row = 6, column=1, sticky="ew", padx=10, pady=10)

        def save_customer():
            if not validate_email(entry_email.get()):
                    tk.messagebox.showerror('Error', 'Invalid email')
                    return
            if not(entry_username.get() and entry_password.get() and entry_name.get() and entry_address.get() and entry_phone.get() and entry_email.get()):
                tk.messagebox.showerror('Error', 'All fields required')
                return
            else:
                customers = load_data(Customer_file)
                if any(customer['email'] == entry_email.get() for customer in customers):
                    tk.messagebox.showerror('Duplicate data', 'Customer already registered')
                else:
                    messagebox.showinfo('Success', 'Registration Successful')
                    register_customer(entry_username.get(), entry_password.get(), entry_name.get(), entry_address.get(), entry_email.get(),entry_phone.get())

                    # Clearing the fields after successful registration
                    """entry_username.delete(0, tk.END)
                    entry_password.delete(0, tk.END)
                    entry_name.delete(0, tk.END)
                    entry_address.delete(0, tk.END)
                    entry_email.delete(0, tk.END)
                    entry_phone.delete(0, tk.END)"""
                    
        tk.Button(right_frame, text='Register', width =10, height=0, bg= '#E3DAC1', command=save_customer, font=('Arial black',12,'bold')).grid(row=7, column=1, pady=5)

    def show_login_form():
        for widget in right_frame.winfo_children():
            widget.destroy()
        global login_email
        tk.Label(right_frame, text = 'Customer Login', font=('Arial black',14,'bold')).grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(right_frame, text='Email', font=('Helvetica',12, 'bold')).grid(row=1, column=0, pady=7, sticky='E')
        login_email=tk.Entry(right_frame)
        login_email.grid(row = 1, column=1, sticky="ew", padx=10, pady=10)

        tk.Label(right_frame, text='Username', font=('Helvetica',12, 'bold')).grid(row=2, column=0, pady=7, sticky='E')
        login_username=tk.Entry(right_frame)
        login_username.grid(row = 2, column=1, sticky="ew", padx=10, pady=10)
        
        def verify_data():
            customers = load_data(Customer_file)
            for customer in customers:
                if customer['Username'] ==login_username.get() and customer['email'] == login_email.get():
                    messagebox.showinfo('Success', 'Login successful')
                    Homepage(login_email.get(), login_username.get())
                    return
            messagebox.showerror('Error', 'Data not found')
            
            login_username.delete(0, tk.END)
            login_email.delete(0, tk.END)

        tk.Button(right_frame, text='Login', width=10, height=0, bg= '#E3DAC1',command=verify_data, font=('Arial black',12,'bold')).grid(row=3, column=1, pady=10)

    frame1 = tk.Frame(left_frame, bg='#E3DAC1')
    frame1.grid(row = 1, column=0, padx=10,pady=25, columnspan = 3)
    frame2 = tk.Frame(left_frame, bg='#E3DAC1')
    frame2.grid(row = 2, column=0, padx=10,pady=25, columnspan = 3)

    Homepage_left_label1 = tk.Label(left_frame, text='Please choose an option:',font=("Arial black", 14, 'bold'), fg='black', bg='#E3DAC1')
    Homepage_left_label2 = tk.Label(frame1, text='New Customer?',font=("Montserrat", 12, 'bold'), fg='#4B3F35', bg='#E3DAC1')
    Homepage_left_label3 = tk.Label(frame2, text='Already have an account?',font=("Montserrat", 12, 'bold'), bg='#E3DAC1', fg='#4B3F35')

    Homepage_left_label1.grid(row = 0, column=0, padx=20, pady=5, columnspan = 3)
    Homepage_left_label2.grid(row = 0, column=0, padx=10,pady=1, columnspan = 3)
    Homepage_left_label3.grid(row = 0, column=0, padx=10,pady=1, columnspan = 3)

    btn1 = tk.Button(frame1, text= 'Register', font= ('Arial Black', 12), bg = '#E3DAC1', command=Show_registration_form)
    btn2 = tk.Button(frame2, text= 'Login', font= ('Arial Black', 12), bg = '#E3DAC1', command=show_login_form)

    btn1.grid(row = 1, column=1, pady = 5, ipadx = 10, ipady=1)
    btn2.grid(row = 1, column=1, pady = 5, ipadx = 10, ipady=1)

    button_quit = tk.Button(left_frame, text = 'Exit Program', font= ('Tahoma', 14,'bold'), bg = '#D16A36', command = root.quit)
    button_quit.grid(row = 5, column = 1, pady = 25, ipadx=10, ipady=1, sticky = '')


    def Homepage(email, username):
        top = tk.Toplevel(root)
        top.title('SwiftRide Taxi Booking System - Customer dashboard')
        top.geometry('1000x500')
        Icon = tk.PhotoImage(file='car.png')
        top.iconphoto(False , Icon)
        
        #global right_frame
        top_left_frame= tk.Frame(top, bg='#E3DAC1', width = 300,  height = 500)
        top_left_frame.grid(row = 0, column= 0, sticky = 'NS')
        top_left_frame.grid_propagate(False)

        top_right_frame = tk.Frame(top, bg='#F5F5DC', width = 700, height = 500)
        top_right_frame.grid(row = 0, column = 1, sticky = 'NSEW')
        top_right_frame.grid_propagate(False)

        top.grid_columnconfigure(1,weight=1)
        top.grid_rowconfigure(0,weight=1)

        top_left_frame.grid_rowconfigure(0, weight=0)
        top_left_frame.grid_rowconfigure(1, weight=0)
        top_left_frame.grid_rowconfigure(2, weight=0)
        top_left_frame.grid_rowconfigure(3, weight=0)
        top_left_frame.grid_rowconfigure(4, weight=0)
        top_left_frame.grid_rowconfigure(5, weight=1)
    #  left_frame.grid_rowconfigure(6, weight=1)
        top_left_frame.grid_columnconfigure(0, weight=1)

        top_right_frame.grid_columnconfigure(0, weight=1)
        top_right_frame.grid_columnconfigure(1, weight=1)
        top_right_frame.grid_columnconfigure(2, weight=1)

        customers = load_data(Customer_file)
        for customer in customers:
            if customer['email']==email:
                label1 = tk.Label(top_right_frame, text=(f"Welcome back {customer['Name']}"), font=("Arial black", 14, 'bold'),  bg='#F5F5DC').grid(row=0,column=1, sticky='ew')
        label2 = tk.Label(top_left_frame, text='Please choose an option:', font=("Arial black", 14, 'bold'), fg='black', bg='#E3DAC1')

        btn1 = tk.Button(top_left_frame, text="View Profile", command=lambda:view_profile(username), font= ('Arial Black', 12), bg = '#E3DAC1')
        btn2 = tk.Button(top_left_frame, text="Book a Ride", command=lambda:book_taxi(), font= ('Arial Black', 12), bg = '#E3DAC1')
        btn3 = tk.Button(top_left_frame, text= 'View & Edit booking', command=lambda:edit_booking(email), font= ('Arial Black', 12), bg = '#E3DAC1')#command=edit_booking,
        btn4 = tk.Button(top_left_frame, text= 'Cancel booking', command=lambda: del_booking(), font= ('Arial Black', 12), bg = '#E3DAC1')
        btn5 = tk.Button(top_left_frame, text="Logout", command=top.destroy, width=10, font= ('Tahoma', 16,'bold'),  bg = '#D16A36')

        label2.grid(row=0, column=0, pady=15, ipadx=10, ipady=5)

        btn1.grid(row=2, column=0, pady=15, ipadx=10, ipady=5)
        btn2.grid(row=4, column=0, pady=15, ipadx=10,ipady=5)
        btn3.grid(row=5, column=0, pady=15, ipadx=10,ipady=5)
        btn4.grid(row=6, column=0, pady=15, ipadx=10,ipady=5)
        btn5.grid(row=7, column=0, pady=15, ipadx=10,ipady=5)

        def view_profile(username):
            def destroy_widget():
                for widget in top_right_frame.winfo_children():
                    widget.destroy()
            destroy_widget()
            frame = tk.Frame(top_right_frame)
            frame.grid(row = 1, column=1, sticky='nsew')
            
            customers = load_data(Customer_file)
            for customer in customers:
                if customer['Username'] == username:
                    tk.Label(frame, text="Your Details:", font=("Arial black", 12, "bold")).grid(row=0, column=0, columnspan=2, padx=10, pady=10)

                    tk.Label(frame, text="Username:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=1, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=customer['Username'], anchor='w', font=("Montserrat", 12)).grid(row=1, column=1, padx=10, pady=5, sticky='w')

                    tk.Label(frame, text="Password:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=2, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=customer['Password'], anchor='w', font=("Montserrat", 12)).grid(row=2, column=1, padx=10, pady=5, sticky='w')

                    tk.Label(frame, text="Name:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=3, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=customer['Name'], anchor='w', font=("Montserrat", 12)).grid(row=3, column=1, padx=10, pady=5, sticky='w')

                    tk.Label(frame, text="Address:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=4, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=customer['address'], anchor='w', font=("Montserrat", 12)).grid(row=4, column=1, padx=10, pady=5, sticky='w')

                    tk.Label(frame, text="Phone number:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=5, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=customer['phone_number'], anchor='w', font=("Montserrat", 12)).grid(row=5, column=1, padx=10, pady=5, sticky='w')

                    tk.Label(frame, text="Email:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=6, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=customer['email'], anchor='w', font=("Montserrat", 12)).grid(row=6, column=1, padx=10, pady=5, sticky='w')

                    tk.Button(frame, text="Close", command= destroy_widget, width=20, bg="#D16A36", font=("Airial black", 14, 'bold')).grid(row=7, column=0, columnspan=2, padx=10, pady=20)
                    return
            messagebox.showerror("Error", "Profile not found", parent=top)


        def book_taxi():
            for widget in top_right_frame.winfo_children():
                widget.destroy()

            new_frame=tk.Frame(top_right_frame)
            new_frame.grid(row=0, column=1, pady=7)
            tk.Label(new_frame, text='Book a Taxi', font=('Arial black',20,'bold')).grid(row=0, column=1, padx=5, ipadx=7, ipady=10, sticky='nsew')

            tk.Label(top_right_frame, text='Username:', font=('Helvetica',12, 'bold')).grid(row=1, column=0, pady=7, sticky='E')
            entry_username=tk.Entry(top_right_frame)
            entry_username.grid(row = 1, column=1, sticky="ew", padx=10, pady=10, ipadx=50)

            tk.Label(top_right_frame, text='Email:', font=('Helvetica',12, 'bold')).grid(row=2, column=0, pady=7, sticky='E')
            entry_email=tk.Entry(top_right_frame)
            entry_email.grid(row = 2, column=1, sticky="ew", padx=10, pady=10, ipadx=50)

            tk.Label(top_right_frame, text='Pick-up Location:', font=('Helvetica',12, 'bold')).grid(row=3, column=0, pady=7, sticky='E')
            entry_pickup=tk.Entry(top_right_frame)
            entry_pickup.grid(row = 3, column=1, sticky="ew", padx=10, pady=10)

            tk.Label(top_right_frame, text='Drop-off Location:', font=('Helvetica',12, 'bold')).grid(row=4, column=0, pady=7, sticky='E')
            entry_dropoff=tk.Entry(top_right_frame)
            entry_dropoff.grid(row = 4, column=1, sticky="ew", padx=10, pady=10)

            tk.Label(top_right_frame, text='Date (YYYY-MM-DD):', font=('Helvetica',12, 'bold')).grid(row=5, column=0, pady=7, sticky='E')
            entry_date=tk.Entry(top_right_frame)
            entry_date.grid(row = 5, column=1, sticky="ew", padx=10, pady=10)

            tk.Label(top_right_frame, text='Time(HH:MM):', font=('Helvetica',12, 'bold')).grid(row=6, column=0, pady=7, sticky='E')
            entry_time=tk.Entry(top_right_frame)
            entry_time.grid(row = 6, column=1, sticky="ew", padx=10, pady=10)

            def verify_booking():
                if not(entry_pickup.get() and entry_dropoff.get() and entry_date.get() and entry_time.get()):
                    tk.messagebox.showerror('Error', 'All fields required', parent=top)
                    return
                
                bookings=load_data(Booking_file)
                for booking in bookings:
                    if entry_email.get()==booking['Email']:
                        messagebox.showerror('Duplicate booking', 'Customer already booked', parent=top)
                        for widget in top_right_frame.winfo_children():
                            widget.destroy()
                        return

                if entry_username.get()!=username:
                    messagebox.showerror('Error', 'Username not found', parent=top)

                tk.messagebox.showinfo('Successful', 'Please proceed', parent=top)
                choose_car()
            tk.Button(top_right_frame, text='Submit', command=verify_booking, font= ('Tahoma', 16,'bold'), bg = '#E3DAC1').grid(row=7, column=0, columnspan=2, pady=10)

            def choose_car():
                username = entry_username.get()
                pickup = entry_pickup.get()
                dropoff = entry_dropoff.get()
                date = entry_date.get()
                time = entry_time.get()
                email = entry_email.get()

                for widget in top_right_frame.winfo_children():
                    widget.destroy()

                p = IntVar()
                selected_car = ''

                def clicked(price, car_name):
                    nonlocal selected_car
                    selected_car=car_name

                    for widget in top_right_frame.grid_slaves():
                        if int(widget.grid_info()["row"]) == 14:
                            widget.destroy()

                    mylabel = tk.Label(car_selection_frame, text=f'The total cost of the vehicle is £{price}', font=("Helvetica", 12, 'bold'))
                    mylabel.grid(row=14, column=0, pady=10)


                car_selection_frame = tk.Frame(top_right_frame, padx=10, pady=10)
                car_selection_frame.grid(row=8, column=1, rowspan=6, padx=10, pady=15, sticky='nsew')

                lbl1 = tk.Label(car_selection_frame, text='Please select a car for your ride:', font=('Arial black', 12, 'bold'))
                lbl1.grid(row=0, column=0, columnspan=2, pady=15)

                Rb1 = Radiobutton(car_selection_frame, text='(1.) Toyota Prius', variable=p, value=25, command=lambda: clicked(p.get(), 'Toyota Prius'), anchor='w', font=("Helvetica", 12))
                Rb1.grid(row=1, column=0, columnspan=2, pady=5, sticky='w')

                Rb2 = Radiobutton(car_selection_frame, text='(2.) Honda Civic', variable=p, value=30, command=lambda: clicked(p.get(), 'Honda Civic'), anchor='w', font=("Helvetica", 12))
                Rb2.grid(row=2, column=0, columnspan=2, pady=5, sticky='w')

                Rb3 = Radiobutton(car_selection_frame, text='(3.) Ford Focus', variable=p, value=28, command=lambda: clicked(p.get(), 'Ford Focus'), anchor='w', font=("Helvetica", 12))
                Rb3.grid(row=3, column=0, columnspan=2, pady=5, sticky='w')

                Rb4 = Radiobutton(car_selection_frame, text='(4.) Chevrolet Malibu', variable=p, value=32, command=lambda: clicked(p.get(), 'Cevrolet Malibu'), anchor='w', font=("Helvetica", 12))
                Rb4.grid(row=4, column=0, columnspan=2, pady=5, sticky='w')

                Rb5 = Radiobutton(car_selection_frame, text='(5.) Tesla Model 3', variable=p, value=40, command=lambda: clicked(p.get(), 'Tesla Model 3'), anchor='w', font=("Helvetica", 12))
                Rb5.grid(row=5, column=0, columnspan=2, pady=5, sticky='w')

                button = tk.Button(top_right_frame, text='Proceed to pay', command=lambda: payment(p.get(), selected_car, username, email, pickup, dropoff, date, time), font= ('Tahoma', 16,'bold'), bg = '#E3DAC1')
                button.grid(row=15, column=0, columnspan=2, pady=10)

            def payment(price,selected_car, username, email, pickup, dropoff, date, time):
                for widget in top_right_frame.winfo_children():
                    widget.destroy()
                car_selection_frame2 = tk.Frame(top_right_frame, padx=10, pady=10, width=100)
                car_selection_frame2.grid(row=16, column=1, rowspan=6, padx=10, pady=15, sticky='nsew')

                tk.Label(car_selection_frame2, text='Payment', font=('Arial black', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=5)
                tk.Label(car_selection_frame2, text='To pay, Please type out the exact amount above', font=('Helvetica', 12)).grid(row=1, column=0, columnspan=2, pady=5)
                tk.Label(car_selection_frame2, text='£', font=('Helvetica', 14, 'bold')).grid(row=2, column=0, pady=25)

                entry = tk.Entry(car_selection_frame2)
                entry.grid(row=2, column=1, columnspan=2, pady=25)

                def confirm_payment():
                    try:
                        entered_amount = float(entry.get())
                        if entered_amount == price:
                            if not selected_car:
                                messagebox.showerror('Error', 'Please select a car', parent=top)
                                return

                            messagebox.showinfo('Payment Successful', 'Booking confirmed', parent=top)
                            save_booking(username, pickup, dropoff, date, time, email, selected_car)
                            for widget in top_right_frame.winfo_children():
                                widget.destroy()
                        else:
                            messagebox.showerror('Error', 'Amount entered does not match the price', parent=top)
                    except ValueError:
                        messagebox.showerror('Error', 'Please enter a valid amount', parent=top)

                confirm_button = tk.Button(car_selection_frame2, text="Confirm Payment", command=confirm_payment, font=('Tahoma', 14, 'bold'), bg='#E3DAC1')
                confirm_button.grid(row=3, column=0, columnspan=2, pady=10)


        def save_booking(username, pickup, dropoff, date, time,email, selected_car):
            bookings = load_data(Booking_file)
            if not isinstance(bookings, list):
                bookings = []
            new_booking ={
                'Username':username,
                'Email': email,
                'Pickup':pickup,
                'Dropoff':dropoff,
                'Date':date,
                'Time':time,
                'Car':selected_car
            }
            bookings.append(new_booking)
            save_data(Booking_file,bookings)
            messagebox.showinfo('Success', 'Booking saved successfully', parent=top)
            for widget in top_right_frame.winfo_children():
                widget.destroy()
            return
        
        def complete_trip(booking_email):
            bookings = load_data(Booking_file)
            booking_found = False
            for booking in bookings:
                if booking['Email'] == booking_email:
                    #booking['Status'] = 'Completed'
                    bookings.remove(booking)
                    booking_found = True
                    break
            
            if booking_found:
                save_data(Booking_file, bookings)
                messagebox.showinfo("Trip Completed", "Your trip has been marked as completed.", parent=top)
                for widget in top_right_frame.winfo_children():
                    widget.destroy()
            else:
                messagebox.showerror("Error", "No booking found with this email", parent=top)
        
        def edit_booking(email):
            for widget in top_right_frame.winfo_children():
                widget.destroy()

            new_frame1=tk.Frame(top_right_frame)
            new_frame1.grid(row=0, column=1, pady=7)

            bookings = load_data(Booking_file)
            row = 0
            for booking in bookings:
                # Display booking details
                if booking['Email'] == email:
                    tk.Label(new_frame1, text="Edit your Taxi booking:", anchor='center', font=("Helvetica", 12, 'bold')).grid(row=row, column=0, columnspan=2, padx=10, pady=15, sticky='nsew')
                    row += 1

                    tk.Label(new_frame1, text="Username:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky='w')
                    tk.Label(new_frame1, text=booking["Username"], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=8, sticky='w')
                    row += 1
                
                    tk.Label(new_frame1, text="Email:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky='w')
                    tk.Label(new_frame1, text=booking["Email"], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=8, sticky='w')
                    row += 1

                    tk.Label(new_frame1, text="Pickup address:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky='w')
                    pickup_entry = tk.Entry(new_frame1, font=("Montserrat", 12))
                    pickup_entry.insert(0, booking['Pickup'])
                    pickup_entry.grid(row=row, column=1, padx=10, pady=8, sticky='w')
                    row += 1

                    tk.Label(new_frame1, text="Drop-off address:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky='w')
                    dropoff_entry = tk.Entry(new_frame1, font=("Montserrat", 12))
                    dropoff_entry.insert(0, booking['Dropoff'])
                    dropoff_entry.grid(row=row, column=1, padx=10, pady=8, sticky='w')
                    row += 1

                    tk.Label(new_frame1, text="Date:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky='w')
                    date_entry = tk.Entry(new_frame1, font=("Montserrat", 12))
                    date_entry.insert(0, booking['Date'])
                    date_entry.grid(row=row, column=1, padx=10, pady=8, sticky='w')
                    row += 1

                    tk.Label(new_frame1, text="Time:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky='w')
                    time_entry = tk.Entry(new_frame1, font=("Montserrat", 12))
                    time_entry.insert(0, booking['Time'])
                    time_entry.grid(row=row, column=1, padx=10, pady=8, sticky='w')
                    row += 1
                    
                    tk.Label(new_frame1, text="Driver:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=row, column=0, padx=10, pady=8, sticky='w')
                    tk.Label(new_frame1, text=booking["Driver"]["name"], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=8, sticky='w')
                    row += 1

                    # Save Button
                    tk.Button(new_frame1, text="Save Changes", font=("Arial black", 12), bg= '#E3DAC1', command=lambda b=booking, p=pickup_entry, d=dropoff_entry, da=date_entry, t=time_entry: save_changes(bookings, b, p, d, da, t)
                    ).grid(row=row, column=0, columnspan=2, pady=25)
                    row += 2

                    btn_complete_trip = tk.Button(new_frame1, text="Complete Trip", command=lambda: complete_trip(email), font=('Arial Black', 12), bg='#E3DAC1')
                    btn_complete_trip.grid(row=row, column=0, columnspan=2, pady=10, ipadx=10)
                    row +=1
                    return
                
            tk.Label(new_frame1, text="No bookings found.", anchor='center', font=("Helvetica", 12)).grid(row=row, column=0, columnspan=2)
            row+=1
            return


        def save_changes(bookings, booking, pickup_entry, dropoff_entry, date_entry, time_entry):
            booking['Pickup'] = pickup_entry.get()
            booking['Dropoff'] = dropoff_entry.get()
            booking['Date'] = date_entry.get()
            booking['Time'] = time_entry.get()

            save_data(Booking_file, bookings)
            messagebox.showinfo("Success", "Booking updated successfully!", parent = top_left_frame)

        def del_booking():
            username_to_cancel = tk.simpledialog.askstring("Cancel Booking", "Enter your username to cancel the booking:")
            
            if username_to_cancel:
                bookings = load_data(Booking_file)
                
                booking_found = False
                for booking in bookings:
                    if booking['Username'] == username_to_cancel:
                        bookings.remove(booking)  # Remove the booking
                        booking_found = True
                        break
                
                if booking_found:
                    save_data(Booking_file, bookings)
                    tk.messagebox.showinfo("Booking Cancelled", f"Your booking for {username_to_cancel} has been cancelled successfully.", parent=top)
                    for widget in top_right_frame.winfo_children():
                        widget.destroy()
                else:
                    tk.messagebox.showerror("Error", "No booking found for this username.", parent=top)
            else:
                tk.messagebox.showwarning("No Username", "You must enter a username to cancel a booking.",parent=top)

    #Creating the function for the customer to register
    def register_customer(username, password, name, address, email, phone):
        try:
            customers = load_data(Customer_file)
            new_customer ={
                'Username':username,
                'Password':password,
                'Name':name,
                'address':address,
                'phone_number':phone,
                'email':email
                }
            customers.append(new_customer)
            save_data(Customer_file,customers)
            show_login_form()
        except Exception as e:
            tk.messagebox.showerror('Error', f"An error occurred while saving the booking: {str(e)}")


def Driver():
    for widget in root.winfo_children():
        widget.destroy()

    left_frame = tk.Frame(root, bg='#E3DAC1', width=300, height=500)
    left_frame.grid(row=0, column=0, sticky='NSEW')
    left_frame.grid_propagate(False)

    right_frame = tk.Frame(root, bg='#F5F5DC', width=700, height=500)
    right_frame.grid(row=0, column=1, sticky='NSEW')
    right_frame.grid_propagate(False)

    root.grid_columnconfigure(1, weight=1)
    root.grid_rowconfigure(0, weight=1)

    left_frame.grid_columnconfigure(0, weight=1)
    left_frame.grid_columnconfigure(1, weight=1)
    left_frame.grid_columnconfigure(2, weight=1)

    right_frame.grid_columnconfigure(0, weight=1)
    right_frame.grid_columnconfigure(1, weight=1)
    right_frame.grid_columnconfigure(2, weight=1)

    #frame1 = tk.Frame(left_frame, bg='#E3DAC1')
    #frame1.grid(row = 1, column=0, padx=10,pady=10, columnspan = 3)
    frame2 = tk.Frame(left_frame, bg='#E3DAC1')
    frame2.grid(row = 2, column=0, padx=10,pady=10, columnspan = 3)

    lbl1 = tk.Label(frame2, text= 'Please Choose an option:', font= ('Arial Black', 12, 'bold'), bg = '#E3DAC1')
    lbl1.grid(row = 0, column=1, pady = 5, ipadx = 10, ipady=1)

    btn1 = tk.Button(frame2, text= 'Login', font= ('Arial Black', 12), bg = '#E3DAC1', command=lambda:driver_login_form())
    btn1.grid(row = 1, column=1, pady = 5, ipadx = 10, ipady=1)

    button_quit = tk.Button(left_frame, text = 'Exit Program', font= ('Tahoma', 14,'bold'), bg = '#D16A36', command = root.quit)
    button_quit.grid(row = 4, column = 1, pady = 25, ipadx=10, ipady=1, sticky = '')

    def driver_login_form():
        for widget in right_frame.winfo_children():
            widget.destroy()

        """new_drivers = [ 
            {"name": "John Smith", "username":"John", "id": "dr001"},
            {"name": "Lisa Johnson", "username":"Lisa",  "id": "dr002"},
            {"name": "Michael Brown", "username":"Michael",  "id": "dr003"},
            {"name": "Sarah Davis", "username":"Sarah",  "id": "dr004"}
            ]
        drivers = load_data(Drivers_file)
        for driver in new_drivers:
            drivers.append(driver)
        save_data(Drivers_file, drivers)"""

        tk.Label(right_frame, text = 'Driver Login', font=('Arial black',14,'bold')).grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(right_frame, text='Username', font=('Helvetica',12, 'bold')).grid(row=1, column=0, pady=7, sticky='E')
        login_username=tk.Entry(right_frame)
        login_username.grid(row = 1, column=1, sticky="ew", padx=10, pady=10)

        tk.Label(right_frame, text='ID', font=('Helvetica',12, 'bold')).grid(row=2, column=0, pady=7, sticky='E')
        login_id=tk.Entry(right_frame)
        login_id.grid(row = 2, column=1, sticky="ew", padx=10, pady=10)

        def verify_data():
            if not login_username.get() or not login_id.get():
                messagebox.showerror('Error', 'Please fill in all fields')
                return
    
            drivers = load_data(Drivers_file)
            for driver in drivers:
                if driver['username'] ==login_username.get() and driver['id'] == login_id.get():
                    messagebox.showinfo('Success', 'Login successful')
                    drivers_homepage()
                    return
            messagebox.showerror('Error', 'Data not found')
            
            login_username.delete(0, tk.END)
            login_id.delete(0, tk.END)

        tk.Button(right_frame, text='Login', width=10, height=0, bg= '#E3DAC1',command=verify_data, font=('Arial black',12,'bold')).grid(row=3, column=1, pady=10)

        def drivers_homepage():
            top = tk.Toplevel(root)
            top.title('SwiftRide Taxi Booking System - Drivers dashboard')
            top.geometry('1000x500')
            Icon = tk.PhotoImage(file='car.png')
            top.iconphoto(False , Icon)
            
            
            top_left_frame= tk.Frame(top, bg='#E3DAC1', width = 300,  height = 500)
            top_left_frame.grid(row = 0, column= 0, sticky = 'NS')
            top_left_frame.grid_propagate(False)

            top_right_frame = tk.Frame(top, bg='#F5F5DC', width = 700, height = 500)
            top_right_frame.grid(row = 0, column = 1, sticky = 'NSEW')
            top_right_frame.grid_propagate(False)

            top.grid_columnconfigure(1,weight=1)
            top.grid_rowconfigure(0,weight=1)

            top_left_frame.grid_rowconfigure(0, weight=0)
            top_left_frame.grid_rowconfigure(1, weight=0)
            top_left_frame.grid_rowconfigure(2, weight=0)
            top_left_frame.grid_rowconfigure(3, weight=0)
            top_left_frame.grid_rowconfigure(4, weight=0)
            top_left_frame.grid_rowconfigure(5, weight=1)
        #  left_frame.grid_rowconfigure(6, weight=1)
            top_left_frame.grid_columnconfigure(0, weight=1)

            top_right_frame.grid_columnconfigure(0, weight=1)
            top_right_frame.grid_columnconfigure(1, weight=1)
            top_right_frame.grid_columnconfigure(2, weight=1)

            drivers = load_data(Drivers_file)
            for driver in drivers:
                if driver['username']==login_username.get():
                    tk.Label(top_right_frame, text=(f"Welcome back {driver['username']}"), font=("Arial black", 14, 'bold'),  bg='#F5F5DC').grid(row=0,column=1, sticky='ew')
            label2 = tk.Label(top_left_frame, text='Please choose an option:', font=("Arial black", 14, 'bold'), fg='black', bg='#E3DAC1')

            btn1 = tk.Button(top_left_frame, text="View Profile", command=lambda:view_driver_data(), font= ('Arial Black', 12), bg = '#E3DAC1')
            btn2 = tk.Button(top_left_frame, text="View assigned bookings", command=lambda:view_assigned_booking(), font= ('Arial Black', 12), bg = '#E3DAC1')
            btn4 = tk.Button(top_left_frame, text="Logout", command=top.destroy, width=10, font= ('Tahoma', 16,'bold'),  bg = '#D16A36')

            label2.grid(row=0, column=0, pady=15, ipadx=10, ipady=5)

            btn1.grid(row=2, column=0, pady=15, ipadx=10, ipady=5)
            btn2.grid(row=4, column=0, pady=15, ipadx=10,ipady=5)
            btn4.grid(row=6, column=0, pady=15, ipadx=10,ipady=5)


            def destroy_widget():
                for widget in top_right_frame.winfo_children():
                    widget.destroy()

            def view_driver_data():
                destroy_widget()
                frame = tk.Frame(top_right_frame)
                frame.grid(row = 1, column=1, sticky='nsew')
                
                drivers = load_data(Drivers_file)
                for driver in drivers:
                    if driver['username'] == login_username.get():
                        tk.Label(frame, text="Your Details:", font=("Arial black", 12, "bold")).grid(row=0, column=0, columnspan=2, padx=10, pady=10)

                        tk.Label(frame, text="Name:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=1, column=0, padx=10, pady=5, sticky='w')
                        tk.Label(frame, text=driver['name'], anchor='w', font=("Montserrat", 12)).grid(row=1, column=1, padx=10, pady=5, sticky='w')

                        tk.Label(frame, text="Userame:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=1, column=0, padx=10, pady=5, sticky='w')
                        tk.Label(frame, text=driver['username'], anchor='w', font=("Montserrat", 12)).grid(row=1, column=1, padx=10, pady=5, sticky='w')

                        tk.Label(frame, text="ID:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=6, column=0, padx=10, pady=5, sticky='w')
                        tk.Label(frame, text=driver['id'], anchor='w', font=("Montserrat", 12)).grid(row=6, column=1, padx=10, pady=5, sticky='w')

                        tk.Button(frame, text="Close", command= destroy_widget, width=20, bg="#D16A36", font=("Airial black", 14, 'bold')).grid(row=7, column=0, columnspan=2, padx=10, pady=20)
                        return
                messagebox.showerror("Error", "Profile not found", parent=top)
                
            def view_assigned_booking():
                for widget in top_right_frame.winfo_children():
                    widget.destroy()

                bookings = load_data(Booking_file)
                assigned_bookings = []

                for booking in bookings:
                    if booking.get('Driver', {}).get('id') == login_id.get():
                        assigned_bookings.append(booking)

                if not assigned_bookings:
                    messagebox.showinfo("No Bookings", "You have no assigned bookings.", parent=top)
                    return

                assigned_frame = tk.Frame(top_right_frame)
                assigned_frame.grid(row=1, column=1, sticky='nsew')

                row = 0
                tk.Label(assigned_frame, text="Assigned Bookings:", font=("Arial Black", 12, "bold")).grid(row=row, column=0, columnspan=2, padx=10, pady=10)
                row += 1

                for booking in assigned_bookings:
                    tk.Label(assigned_frame, text=f"Booking Email: {booking['Email']}", anchor='w', font=("Helvetica", 12, "bold")).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                    row += 1
                    tk.Label(assigned_frame, text=f"Username: {booking['Username']}", anchor='w', font=("Montserrat", 12)).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                    row += 1
                    tk.Label(assigned_frame, text=f"Pickup location: {booking['Pickup']}", anchor='w', font=("Montserrat", 12)).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                    row += 1
                    tk.Label(assigned_frame, text=f"Drop-off location: {booking['Dropoff']}", anchor='w', font=("Montserrat", 12)).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                    row += 1
                    complete_button = tk.Button(assigned_frame, text="Mark as Completed", command=lambda: complete_trip(booking['Email']), bg='#D16A36', font=("Arial", 12))
                    complete_button.grid(row=row, column=1, padx=10, pady=5, sticky='w')
                    row += 1

                    # Add a button to mark the trip as completed
                def complete_trip(booking_email):
                    for booking in bookings:
                        if booking['Email'] == booking_email:
                            booking['status'] = 'completed'  
                            save_data(Booking_file, bookings)
                            messagebox.showinfo("Trip Completed", "The trip has been marked as completed.", parent=top)
                            for widget in top_right_frame.winfo_children():
                                widget.destroy()
                            return

                



    
def Admin():
    for widget in root.winfo_children():
        widget.destroy()

    left_frame = tk.Frame(root, bg='#E3DAC1', width=300, height=500)
    left_frame.grid(row=0, column=0, sticky='NSEW')
    left_frame.grid_propagate(False)

    right_frame = tk.Frame(root, bg='#F5F5DC', width=700, height=500)
    right_frame.grid(row=0, column=1, sticky='NSEW')
    right_frame.grid_propagate(False)

    root.grid_columnconfigure(1, weight=1)
    root.grid_rowconfigure(0, weight=1)

    left_frame.grid_columnconfigure(0, weight=1)
    left_frame.grid_columnconfigure(1, weight=1)
    left_frame.grid_columnconfigure(2, weight=1)

    right_frame.grid_columnconfigure(0, weight=1)
    right_frame.grid_columnconfigure(1, weight=1)
    right_frame.grid_columnconfigure(2, weight=1)

    #frame1 = tk.Frame(left_frame, bg='#E3DAC1')
    #frame1.grid(row = 1, column=0, padx=10,pady=10, columnspan = 3)
    frame2 = tk.Frame(left_frame, bg='#E3DAC1')
    frame2.grid(row = 2, column=0, padx=10,pady=10, columnspan = 3)

    lbl1 = tk.Label(frame2, text= 'Please Choose an option:', font= ('Arial Black', 12, 'bold'), bg = '#E3DAC1')
    lbl1.grid(row = 0, column=1, pady = 5, ipadx = 10, ipady=1)

    btn1 = tk.Button(frame2, text= 'Login', font= ('Arial Black', 12), bg = '#E3DAC1', command=lambda:admin_login_form())
    btn1.grid(row = 1, column=1, pady = 5, ipadx = 10, ipady=1)

    button_quit = tk.Button(left_frame, text = 'Exit Program', font= ('Tahoma', 14,'bold'), bg = '#D16A36', command = root.quit)
    button_quit.grid(row = 4, column = 1, pady = 25, ipadx=10, ipady=1, sticky = '')

    def admin_login_form():
        for widget in right_frame.winfo_children():
            widget.destroy()

        global login_username
        tk.Label(right_frame, text = 'Admin Login', font=('Arial black',14,'bold')).grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(right_frame, text='Username', font=('Helvetica',12, 'bold')).grid(row=1, column=0, pady=7, sticky='E')
        login_username=tk.Entry(right_frame)
        login_username.grid(row = 1, column=1, sticky="ew", padx=10, pady=10)

        tk.Label(right_frame, text='ID', font=('Helvetica',12, 'bold')).grid(row=2, column=0, pady=7, sticky='E')
        login_id=tk.Entry(right_frame)
        login_id.grid(row = 2, column=1, sticky="ew", padx=10, pady=10)
        
        def verify_data():
            if not login_username.get() or not login_id.get():
                messagebox.showerror('Error', 'Please fill in all fields')
                return
    
            admins = load_data(Admin_file)
            for admin in admins:
                if admin['username'] ==login_username.get() and admin['id'] == login_id.get():
                    messagebox.showinfo('Success', 'Login successful')
                    admin_homepage()
                    return
            messagebox.showerror('Error', 'Data not found')
            
            login_username.delete(0, tk.END)
            login_id.delete(0, tk.END)

        tk.Button(right_frame, text='Login', width=10, height=0, bg= '#E3DAC1',command=verify_data, font=('Arial black',12,'bold')).grid(row=3, column=1, pady=10)

    def admin_homepage():
        top = tk.Toplevel(root)
        top.title('SwiftRide Taxi Booking System - Admin dashboard')
        top.geometry('1000x500')
        Icon = tk.PhotoImage(file='car.png')
        top.iconphoto(False , Icon)
        
        
        top_left_frame= tk.Frame(top, bg='#E3DAC1', width = 300,  height = 500)
        top_left_frame.grid(row = 0, column= 0, sticky = 'NS')
        top_left_frame.grid_propagate(False)

        top_right_frame = tk.Frame(top, bg='#F5F5DC', width = 700, height = 500)
        top_right_frame.grid(row = 0, column = 1, sticky = 'NSEW')
        top_right_frame.grid_propagate(False)

        top.grid_columnconfigure(1,weight=1)
        top.grid_rowconfigure(0,weight=1)

        top_left_frame.grid_rowconfigure(0, weight=0)
        top_left_frame.grid_rowconfigure(1, weight=0)
        top_left_frame.grid_rowconfigure(2, weight=0)
        top_left_frame.grid_rowconfigure(3, weight=0)
        top_left_frame.grid_rowconfigure(4, weight=0)
        top_left_frame.grid_rowconfigure(5, weight=1)
    #  left_frame.grid_rowconfigure(6, weight=1)
        top_left_frame.grid_columnconfigure(0, weight=1)

        top_right_frame.grid_columnconfigure(0, weight=1)
        top_right_frame.grid_columnconfigure(1, weight=1)
        top_right_frame.grid_columnconfigure(2, weight=1)

        admins = load_data(Admin_file)
        for admin in admins:
            if admin['username']==login_username:
                tk.Label(top_right_frame, text=(f"Welcome back {admin['username']}"), font=("Arial black", 14, 'bold'),  bg='#F5F5DC').grid(row=0,column=1, sticky='ew')
        label2 = tk.Label(top_left_frame, text='Please choose an option:', font=("Arial black", 14, 'bold'), fg='black', bg='#E3DAC1')

        btn1 = tk.Button(top_left_frame, text="View Profile", command=lambda:view_admin_data(), font= ('Arial Black', 12), bg = '#E3DAC1')
        btn2 = tk.Button(top_left_frame, text="View and assign\nbooked Trips", command=lambda:view_bookings(), font= ('Arial Black', 12), bg = '#E3DAC1')
        btn3 = tk.Button(top_left_frame, text="Logout", command=top.destroy, width=10, font= ('Tahoma', 16,'bold'),  bg = '#D16A36')

        label2.grid(row=0, column=0, pady=15, ipadx=10, ipady=5)

        btn1.grid(row=2, column=0, pady=15, ipadx=10, ipady=5)
        btn2.grid(row=4, column=0, pady=15, ipadx=10,ipady=5)
        btn3.grid(row=6, column=0, pady=15, ipadx=10,ipady=5)

        def destroy_widget():
                for widget in top_right_frame.winfo_children():
                    widget.destroy()

        def view_admin_data():
            destroy_widget()
            frame = tk.Frame(top_right_frame)
            frame.grid(row = 1, column=1, sticky='nsew')
            
            admins = load_data(Admin_file)
            for admin in admins:
                if admin['username'] == login_username.get():
                    tk.Label(frame, text="Your Details:", font=("Arial black", 12, "bold")).grid(row=0, column=0, columnspan=2, padx=10, pady=10)

                    tk.Label(frame, text="Name:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=1, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=admin['name'], anchor='w', font=("Montserrat", 12)).grid(row=1, column=1, padx=10, pady=5, sticky='w')

                    tk.Label(frame, text="Userame:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=1, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=admin['username'], anchor='w', font=("Montserrat", 12)).grid(row=1, column=1, padx=10, pady=5, sticky='w')

                    tk.Label(frame, text="ID:", anchor='w', font=("Helvetica", 12, 'bold')).grid(row=6, column=0, padx=10, pady=5, sticky='w')
                    tk.Label(frame, text=admin['id'], anchor='w', font=("Montserrat", 12)).grid(row=6, column=1, padx=10, pady=5, sticky='w')

                    tk.Button(frame, text="Close", command= destroy_widget, width=20, bg="#D16A36", font=("Airial black", 14, 'bold')).grid(row=7, column=0, columnspan=2, padx=10, pady=20)
                    return
            messagebox.showerror("Error", "Profile not found", parent=top)

        def view_bookings():
            destroy_widget()
            bookings = load_data(Booking_file)
            if not bookings:
                messagebox.showinfo("Empty", "No bookings yet", parent=top)
                return

            bookings_frame = tk.Frame(top_right_frame)
            bookings_frame.grid(row=1, column=1, sticky='nsew')

            row = 0
            tk.Label(bookings_frame, text="Available Bookings:", font=("Arial Black", 12, "bold")).grid(row=row, column=0, columnspan=2, padx=10, pady=10)
            row += 1

            for booking in bookings:
                tk.Label(bookings_frame, text="Username:", anchor='w', font=("Helvetica", 12, "bold")).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                tk.Label(bookings_frame, text=booking['Username'], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=5, sticky='w')
                row += 1

                tk.Label(bookings_frame, text="Email:", anchor='w', font=("Helvetica", 12, "bold")).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                tk.Label(bookings_frame, text=booking['Email'], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=5, sticky='w')
                row += 1

                tk.Label(bookings_frame, text="Pickup location:", anchor='w', font=("Helvetica", 12, "bold")).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                tk.Label(bookings_frame, text=booking['Pickup'], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=5, sticky='w')
                row += 1

                tk.Label(bookings_frame, text="Drop-off location:", anchor='w', font=("Helvetica", 12, "bold")).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                tk.Label(bookings_frame, text=booking['Dropoff'], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=5, sticky='w')
                row += 1

                tk.Label(bookings_frame, text="Date:", anchor='w', font=("Helvetica", 12, "bold")).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                tk.Label(bookings_frame, text=booking['Date'], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=5, sticky='w')
                row += 1

                tk.Label(bookings_frame, text="Time:", anchor='w', font=("Helvetica", 12, "bold")).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                tk.Label(bookings_frame, text=booking['Time'], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=5, sticky='w')
                row += 1

                tk.Label(bookings_frame, text="Car:", anchor='w', font=("Helvetica", 12, "bold")).grid(row=row, column=0, padx=10, pady=5, sticky='w')
                tk.Label(bookings_frame, text=booking['Car'], anchor='w', font=("Montserrat", 12)).grid(row=row, column=1, padx=10, pady=5, sticky='w')
                row += 1

                tk.Button(bookings_frame, text="Assign Booking", command=lambda b=booking: assign_booking(b), width=20, bg="#D16A36", font=("Arial Black", 14, "bold")).grid(row=row, column=0, columnspan=2, padx=10, pady=20)
                row += 1

                def assign_booking(booking):
                    destroy_widget()
                    bookings = load_data(Booking_file)
                    if not bookings:
                        messagebox.showinfo("Empty", "No bookings available", parent=top)
                        return

                    drivers = [
                        {"name": "John Smith", "id": "dr001"},
                        {"name": "Lisa Johnson", "id": "dr002"},
                        {"name": "Michael Brown", "id": "dr003"},
                        {"name": "Sarah Davis", "id": "dr004"}
                    ]

                    assign_frame = tk.Frame(top_right_frame)
                    assign_frame.grid(row=1, column=1, sticky='nsew')

                    tk.Label(assign_frame, text="Select Driver:", font=("Arial Black", 12, "bold")).grid(row=1, column=0, padx=10, pady=10, sticky='w')
                    selected_driver = tk.StringVar(assign_frame)
                    driver_options = [f"{d['name']} ({d['id']})" for d in drivers]
                    selected_driver.set(driver_options[0])
                    tk.OptionMenu(assign_frame, selected_driver, *driver_options).grid(row=1, column=1, padx=10, pady=10)

                    def assign_to_driver():
                        driver_index = driver_options.index(selected_driver.get())
                        
                        # Find the index of the booking in the bookings list
                        booking_index = bookings.index(booking)
                        
                        # Update the driver for the booking at the correct index
                        bookings[booking_index]['Driver'] = drivers[driver_index]
                        
                        # Save the updated bookings list
                        save_data(Booking_file, bookings)
                        
                        messagebox.showinfo("Success", f"Booking assigned to {drivers[driver_index]['name']}!", parent=top)
                        destroy_widget()

                    tk.Button(assign_frame, text="Assign", command=assign_to_driver, width=10, bg="#D16A36", font=("Arial Black", 14, "bold")).grid(row=2, column=0, columnspan=2, padx=10, pady=20)

                    tk.Button(assign_frame, text="Close", command=destroy_widget, width=10, bg="#D16A36", font=("Arial Black", 14, "bold")).grid(row=3, column=0, columnspan=2, padx=10, pady=20)



initialize_files()
root.mainloop()