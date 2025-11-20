import qrcode
import json
import time
from datetime import datetime
data={}
data["accounts"]={}
user_name=[]
transaction=[]

Categories= ["Food", "Travel", "Bills", "Shopping", "Education", "Health", "Other"]


def main_menu():
    print("""
====| Welcome |====
1. Create Account
2. Login
0. Exit
""")

def user_menu():
    print("""
    ========| DIGITAL WALLET |=======
    1.  Add Money (Deposit)
    2.  Withdraw Money
    3.  Show Balance
    4.  Transfer (UPI)
    5.  Generate QR to Receive Payment
    6.  Pay via QR (scan/paste payload)
    7.  Transaction History
    8.  Report: Spend by Category
    9.  Report: Monthly In/Out
    10. Report: Top Payees
    11. Change PIN
    0.  Logout
    """
         )
    
    

def create_account():
    print("-"*80)
    name=input("Enter your User name: ").capitalize()
    pin=input(f"Hello, please create and enter your 4-digit pincode: ")
    while len(pin)!=4:
        pin=input("Invalid pincode! Please enter a VALID 4-DIGIT pincode:")
    print(f"Congratulations {name}! Your account is successfully created.")
    balance=float(input("Enter your initial Bank Balance: "))
    print("-"*80)
    b=balance
    user_name.append(name)
    account_details = {  
        "pin":pin,
        "initial_balance":b,
        "balance":balance,
        "transaction":transaction,
        }
    data["accounts"][name]=account_details
  
   
    
def deposit(n): 
  print("-"*80)   
  deposit=float(input(f"Hi {n}, Please enter amount you wish to deposit: "))
  data["accounts"][n]["balance"]=data["accounts"][n]["balance"]+deposit
  print(f"Avalable categories:{(',').join(Categories)}")
  category=input("Enter category: ").capitalize()
  note=input("Enter note if any or else type None:")
  print(f"Your account is deposited with amount {deposit}.")
  print("-"*80)
  tran_details={
        "username":n,
        "id": str(int(time.time() * 1000)),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": "deposit",
        "amount": round(float(deposit), 2),
        "note": note,
        "category": category,
        "counterparty":n
    } 
  transaction.append(tran_details)



def withdraw(n):
 print("-"*80)
 withdraw=float(input(f"Hi {n}, Please enter amount you wish to withdraw: "))
 if withdraw>data["accounts"][n]["balance"]:
    print("Insufficient balance!") 
    return
 data["accounts"][n]["balance"]=data["accounts"][n]["balance"]-withdraw
 print(f"Avalable categories:{(',').join(Categories)}")
 category=input("Enter category: ").capitalize()
 note=input("Enter note if any or else type None:")
 print(f"Amount {withdraw} is debited from your account.")
 print("-"*80)
 tran_details={
        "username":n,
        "id": str(int(time.time() * 1000)),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": "withdraw",
        "amount": round(float(withdraw), 2),
        "note": note,
        "category": category,
        "counterparty":n
    } 
 transaction.append(tran_details)

def change_pin(n,p):
    print("-"*80)
    new=input("Enter your new 4-digit pincode: ")  
    while len(p)!=4:
        pin=input("Invalid pincode! Please enter a VALID 4-DIGIT pincode:")
    new1=input("Please enter your new 4-digit pincode again to confirm: ")  
    if new==new1:             
        data["accounts"][n]["pin"]=new
        print("Your pin-code is changed.")
    else:
       print("Incorrect pincode!Try again.")
       while new!=new1:
        new=input("Enter your new 4-digit pincode: ")  
        while len(p)!=4:
          pin=input("Invalid pincode! Please enter a VALID 4-DIGIT pincode:")
        new1=input("Please enter your new 4-digit pincode again to confirm: ")  
    print("-"*80)                
    

def transfer(n):
    print("-"*80)
    payee=input("Enter the name of the payee: ").capitalize()
    amt=float(input("Enter amount you wish to transfer: "))
    if amt>data["accounts"][n]["balance"]:
        print("Insufficient balance!")
        return
    data["accounts"][n]["balance"]=data["accounts"][n]["balance"]-amt
    data["accounts"][payee]["balance"]=data["accounts"][payee]["balance"]+amt
    print(f"Avalable categories:{(',').join(Categories)}")
    category=input("Enter category: ").capitalize()
    note=input("Enter note if any or else type None:")
    print(f"Amount {amt} is transfered to {payee}")
    print("-"*80)
    tran_details={
        "username":n,
        "id": str(int(time.time() * 1000)),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": "transfer",
        "amount": round(float(amt), 2),
        "note": note,
        "category": category,
        "counterparty": payee
     } 
    transaction.append(tran_details) 

def tran_hist(n):
   print("-"*80)
   print("Transaction History")
   print("-"*80)
   for i in transaction:
    if i["username"]==n or i["counterparty"]==n:
      print(f"{i}\n") 
   print("-"*80)       
      

def cat_spent(n):
    print("-"*80)
    print("Report: Spend by Category")
    print("-"*80)
    for i in Categories:
        sum=0
        for j in transaction:
         if j["category"]==i:
            if j["username"]==n and (j["type"]=="withdraw" or j["counterparty"]!=n):    
                sum=j["amount"]+sum
                if sum==0: 
                   continue
                else:
                   print(f"{i} : {sum}") 
    print("-"*80)                


def monthly_report(n):
    print("-"*80)
    print("Monthly Report")
    print("-"*80) 
    s=0
    t=0
    for i in transaction:
       if i["username"]==n and (i["type"]=="deposit"):
           s=i["amount"]+s
       if i["username"]==n and (i["type"]=="withdraw" or i["counterparty"]!=n):
           t=i["amount"]+t           
    print(f"Total spendings this month : {t}")          
    print(f"Total earnings this month : {s}")
    print("-"*80)


def top_payee(n):
    from collections import defaultdict
    totals = defaultdict(float) 

    for i in transaction:
        cp = i.get("counterparty")
        if not cp or cp == n:
         continue
        amt = float(i.get("amount", 0))
        totals[cp]=totals[cp]+ amt
    if not totals:
        print("No payees found for this user.")
        return
    max_amt = max(totals.values())
    top_payees = [payee for payee, amt in totals.items() if amt == max_amt]

    if len(top_payees) == 1:
        print(f"Top payee is {top_payees[0]} with total amount {max_amt}.")
    else:
        print(f"Top payees (tie) are: {', '.join(top_payees)} with total amount {max_amt} each.")

def qrcode_pay(n):
    import qrcode
    from qrcode.constants import ERROR_CORRECT_H
    print("-"*80)
    payee=input("Enter name of the payee: ").capitalize()
    amt=float(input(f"Enter the amount you wish to pay to {payee}: "))
    amount=str(amt)
    data["accounts"][n]["balance"]=data["accounts"][n]["balance"]-amt
    data["accounts"][payee]["balance"]=data["accounts"][payee]["balance"]+amt
    print(f"Avalable categories:{(',').join(Categories)}")
    category=input("Enter category: ").capitalize()
    note=input("Enter note if any or else type None:") 
    print("-"*80)      
    tran_details={
            "username":n,
            "id": str(int(time.time() * 1000)),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": "qr_pay",
            "amount": round(float(amt), 2),
            "note": note,
            "category": category,
            "counterparty":payee
        } 
    transaction.append(tran_details)
    pay="Amount "+amount+" is transfered to "+payee
    qr = qrcode.QRCode(
        version=1, 
        error_correction=ERROR_CORRECT_H,  
        box_size=10,  
        border=4,  
    )
    qr.add_data(pay)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save("pay_qrcode.png")
    


def qrcode_recieve(n):
    import qrcode
    from qrcode.constants import ERROR_CORRECT_H
    print("-"*80)
    amt=float(input(f"Enter the amount you wish to send to {n}: "))
    amount=str(amt)
    payer=input("Enter your name: ").capitalize()
    data["accounts"][n]["balance"]=data["accounts"][n]["balance"]+amt
    data["accounts"][payer]["balance"]=data["accounts"][payer]["balance"]-amt
    print(f"Avalable categories:{(',').join(Categories)}")
    category=input("Enter category: ").capitalize()
    note=input("Enter note if any or else type None:") 
    print("-"*80)      
    tran_details={
            "username":payer,
            "id": str(int(time.time() * 1000)),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": "qr_receive",
            "amount": round(float(amt), 2),
            "note": note,
            "category": category,
            "counterparty":n
        } 
    transaction.append(tran_details)
    recieve="Your account is credited with amount "+amount+" from "+payer
    qr = qrcode.QRCode(
        version=1, 
        error_correction=ERROR_CORRECT_H,  
        box_size=10,  
        border=4,  
    )
    qr.add_data(recieve)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save("recieve_qrcode.png")


def login():
  print("-"*80)   
  a=0
  while a!=1:
    name=input("Enter your User name: ").capitalize()
    if name in user_name:
        a=1
    else:
         print("Invalid User name! Please enter a VALID REGISTERED user name.")
        
  pin=input("Enter your 4-digit pincode: ")
  x=0
  y=0
  while x!=1:
        if pin==data["accounts"][name]["pin"]:
            print(f"Login successful,Welcome back {name}!")
            x=1
        else:
            pin=input("Invalid pincode! Please enter a VALID 4-DIGIT pincode:")
            y=y+1
            if y==2:
                print("Access denied! You have reached maximum number of trials.")
                exit() 
  print("-"*80)                 
  while True:
    user_menu()
    choice=int(input("Choose: "))
    if choice==1:
       deposit(name)
    elif choice==2:
       withdraw(name)
    elif choice==3:
       print("-"*80)  
       print(f"Your current bank balance is {data["accounts"][name]["balance"]}")
       print("-"*80)     
    elif choice==4:
       transfer(name)
    elif choice==5:
       qrcode_recieve(name)
    elif choice==6:
       qrcode_pay(name)
    elif choice==7:
       tran_hist(name)  
    elif choice==8:
       cat_spent(name) 
    elif choice==9:
       monthly_report(name) 
    elif choice==10:
       top_payee(name)     
    elif choice==11:
       change_pin(name,pin)    
    elif choice==0:
        print("-"*80)   
        print("You have logged out successfully.")    
        print("-"*80)  
        break     
    else:
        print("Invalid choice.")
   

 

def main():
    while True:
        main_menu()
        choice = input("Choose: ").strip()
        if choice == "1":
            try:
                create_account()
            except NotImplementedError as e:
                print(e)
        elif choice == "2":
            try:
                login()
                
            except NotImplementedError as e:
                    print(e)

        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()