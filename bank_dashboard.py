import tkinter as tk
from tkinter import messagebox
import random

accounts = {}

# Generate Account Number
def generate_account_number():
    while True:
        acc_no = "ACC" + str(random.randint(10000, 99999))
        if acc_no not in accounts:
            return acc_no


# CREATE ACCOUNT 61841
def create_account_window():

    win = tk.Toplevel(root)
    win.title("Create Account")
    win.geometry("350x250")

    tk.Label(win, text="Name").pack(pady=5)
    name_entry = tk.Entry(win)
    name_entry.pack()

    tk.Label(win, text="UPI PIN").pack(pady=5)
    pin_entry = tk.Entry(win, show="*")
    pin_entry.pack()

    tk.Label(win, text="Initial Deposit").pack(pady=5)
    amount_entry = tk.Entry(win)
    amount_entry.pack()

    def create():

        name = name_entry.get()
        pin = pin_entry.get()

        try:
            amount = float(amount_entry.get())
        except:
            messagebox.showerror("Error", "Enter Valid Amount")
            return

        acc_no = generate_account_number()

        accounts[acc_no] = {
            "name": name,
            "pin": pin,
            "balance": amount,
            "history": ["Account Created"]
        }

        messagebox.showinfo(
            "Success",
            f"Account Created Successfully\n\nAccount Number: {acc_no}"
        )

        win.destroy()

    tk.Button(
        win,
        text="Create Account",
        bg="green",
        fg="white",
        command=create
    ).pack(pady=15)


# DEPOSIT
def deposit_window():

    win = tk.Toplevel(root)
    win.title("Deposit Money")
    win.geometry("350x220")

    tk.Label(win, text="Account Number").pack(pady=5)
    acc_entry = tk.Entry(win)
    acc_entry.pack()

    tk.Label(win, text="Amount").pack(pady=5)
    amount_entry = tk.Entry(win)
    amount_entry.pack()

    def deposit():

        acc_no = acc_entry.get()

        if acc_no not in accounts:
            messagebox.showerror("Error", "Account Not Found")
            return

        try:
            amount = float(amount_entry.get())
        except:
            messagebox.showerror("Error", "Enter Valid Amount")
            return

        accounts[acc_no]["balance"] += amount

        accounts[acc_no]["history"].append(
            f"Deposited ₹{amount}"
        )

        messagebox.showinfo(
            "Success",
            "Deposit Successful"
        )

        win.destroy()

    tk.Button(
        win,
        text="Deposit",
        command=deposit
    ).pack(pady=15)


# WITHDRAW
def withdraw_window():

    win = tk.Toplevel(root)
    win.title("Withdraw Money")
    win.geometry("350x260")

    tk.Label(win, text="Account Number").pack(pady=5)
    acc_entry = tk.Entry(win)
    acc_entry.pack()

    tk.Label(win, text="UPI PIN").pack(pady=5)
    pin_entry = tk.Entry(win, show="*")
    pin_entry.pack()

    tk.Label(win, text="Amount").pack(pady=5)
    amount_entry = tk.Entry(win)
    amount_entry.pack()

    def withdraw():

        acc_no = acc_entry.get()
        pin = pin_entry.get()

        if acc_no not in accounts:
            messagebox.showerror("Error", "Account Not Found")
            return

        if accounts[acc_no]["pin"] != pin:
            messagebox.showerror("Error", "Wrong PIN")
            return

        amount = float(amount_entry.get())

        if accounts[acc_no]["balance"] >= amount:

            accounts[acc_no]["balance"] -= amount

            accounts[acc_no]["history"].append(
                f"Withdrawn ₹{amount}"
            )

            messagebox.showinfo(
                "Success",
                "Withdrawal Successful"
            )

            win.destroy()

        else:
            messagebox.showerror(
                "Error",
                "Insufficient Balance"
            )

    tk.Button(
        win,
        text="Withdraw",
        command=withdraw
    ).pack(pady=15)


# CHECK BALANCE
def balance_window():

    win = tk.Toplevel(root)
    win.title("Check Balance")
    win.geometry("350x220")

    tk.Label(win, text="Account Number").pack(pady=5)
    acc_entry = tk.Entry(win)
    acc_entry.pack()

    tk.Label(win, text="UPI PIN").pack(pady=5)
    pin_entry = tk.Entry(win, show="*")
    pin_entry.pack()

    def check():

        acc_no = acc_entry.get()
        pin = pin_entry.get()

        if acc_no not in accounts:
            messagebox.showerror("Error", "Account Not Found")
            return

        if accounts[acc_no]["pin"] != pin:
            messagebox.showerror("Error", "Wrong PIN")
            return

        balance = accounts[acc_no]["balance"]

        messagebox.showinfo(
            "Balance",
            f"Available Balance: ₹{balance}"
        )

    tk.Button(
        win,
        text="Check Balance",
        command=check
    ).pack(pady=15)


# TRANSFER MONEY
def transfer_window():

    win = tk.Toplevel(root)
    win.title("Transfer Money")
    win.geometry("350x320")

    tk.Label(win, text="Sender Account").pack(pady=5)
    sender_entry = tk.Entry(win)
    sender_entry.pack()

    tk.Label(win, text="UPI PIN").pack(pady=5)
    pin_entry = tk.Entry(win, show="*")
    pin_entry.pack()

    tk.Label(win, text="Receiver Account").pack(pady=5)
    receiver_entry = tk.Entry(win)
    receiver_entry.pack()

    tk.Label(win, text="Amount").pack(pady=5)
    amount_entry = tk.Entry(win)
    amount_entry.pack()

    def transfer():

        sender = sender_entry.get()
        receiver = receiver_entry.get()
        pin = pin_entry.get()

        if sender not in accounts:
            messagebox.showerror(
                "Error",
                "Sender Account Not Found"
            )
            return

        if receiver not in accounts:
            messagebox.showerror(
                "Error",
                "Receiver Account Not Found"
            )
            return

        if accounts[sender]["pin"] != pin:
            messagebox.showerror(
                "Error",
                "Wrong PIN"
            )
            return

        amount = float(amount_entry.get())

        if accounts[sender]["balance"] >= amount:

            accounts[sender]["balance"] -= amount
            accounts[receiver]["balance"] += amount

            accounts[sender]["history"].append(
                f"Transferred ₹{amount} to {receiver}"
            )

            accounts[receiver]["history"].append(
                f"Received ₹{amount} from {sender}"
            )

            messagebox.showinfo(
                "Success",
                "Transfer Successful"
            )

            win.destroy()

        else:
            messagebox.showerror(
                "Error",
                "Insufficient Balance"
            )

    tk.Button(
        win,
        text="Transfer",
        command=transfer
    ).pack(pady=15)


# TRANSACTION HISTORY
def history_window():

    win = tk.Toplevel(root)
    win.title("Transaction History")
    win.geometry("400x300")

    tk.Label(win, text="Account Number").pack(pady=5)

    acc_entry = tk.Entry(win)
    acc_entry.pack()

    def show_history():

        acc_no = acc_entry.get()

        if acc_no not in accounts:
            messagebox.showerror(
                "Error",
                "Account Not Found"
            )
            return

        history_text.delete("1.0", tk.END)

        for item in accounts[acc_no]["history"]:
            history_text.insert(
                tk.END,
                item + "\n"
            )

    tk.Button(
        win,
        text="Show History",
        command=show_history
    ).pack(pady=10)

    history_text = tk.Text(
        win,
        height=10,
        width=40
    )
    history_text.pack()


# MAIN WINDOW
root = tk.Tk()
root.title("Bank Management System")
root.geometry("450x500")
root.config(bg="#f4f4f4")

title = tk.Label(
    root,
    text="BANK MANAGEMENT SYSTEM",
    font=("Arial", 18, "bold"),
    bg="#1E3A5F",
    fg="white",
    pady=10
)
title.pack(fill="x")

tk.Button(
    root,
    text="Create Account",
    width=25,
    height=2,
    command=create_account_window
).pack(pady=10)

tk.Button(
    root,
    text="Deposit Money",
    width=25,
    height=2,
    command=deposit_window
).pack(pady=10)

tk.Button(
    root,
    text="Withdraw Money",
    width=25,
    height=2,
    command=withdraw_window
).pack(pady=10)

tk.Button(
    root,
    text="Check Balance",
    width=25,
    height=2,
    command=balance_window
).pack(pady=10)

tk.Button(
    root,
    text="Transfer Money",
    width=25,
    height=2,
    command=transfer_window
).pack(pady=10)

tk.Button(
    root,
    text="Transaction History",
    width=25,
    height=2,
    command=history_window
).pack(pady=10)

tk.Button(
    root,
    text="Exit",
    width=25,
    height=2,
    bg="red",
    fg="white",
    command=root.destroy
).pack(pady=15)

root.mainloop()