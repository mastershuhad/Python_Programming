#Account transaction & balance Validation

from datetime import datetime

print("="*60)
print("---INVESTMENT ACCOUNT OPENING SYSTEM---")
print("="*60)

accountHolderName = "John Doe"
accountNo = "ACC20240001"
investmentGoal = "Retirement Planning"
initialBalance = 1000.00

accCreateDate = datetime.now().strftime("%Y-%m-%d")
annualInterestRate = 4.5
minBalanceRequired = 1000.00

annualInterestEarned = initialBalance * (annualInterestRate/100)
balanceAfterOneYear = initialBalance + annualInterestEarned

print("\n======ACCOUNT SUMMARY=====\n")
print(f"Account Holder:             {accountHolderName}")
print(f"Account Number:             {accountNo}")
print(f"Initial Balance:            ${initialBalance:,.2f}")
print(f"Investment Goal:            {investmentGoal}")
print(f"Account Created Date:       {accCreateDate}")
print(f"Annual Interest Rate:       {annualInterestRate}%")
print(f"Minimum balance:            ${minBalanceRequired:,.2f}")
print(f"Estimated Annual Interest:  ${annualInterestEarned:,.2f}")
print(f"Projected Balance (1 year): ${balanceAfterOneYear:,.2f}")
print()

print("="*60)
print("Account successfully opened! Welcome to our platform.")
print("="*60)

accBalance = initialBalance


while(True):
    print("\n===Account Transaction Menu===\n")
    print(" 1 - Deposit")
    print(" 2 - Withdraw")
    print(" 3 - Dividend")
    print(" 4 - Check Balance")
    print(" 5 - View History")
    print(" 6 - exit\n")

    transactionType = int(input("Enter Transaction Type : "))
    if (transactionType == 1):
        deposit = float(input("Enter the amount to Deposit : "))
        accBalance += deposit

    elif(transactionType == 2):
        minWithdraw = 500.0
        withdraw = float(input("Enter amount to withdraw : "))
        if ((withdraw < accBalance) and (withdraw > minWithdraw)):
            accBalance -= withdraw
            
    elif(transactionType == 4):
        print(f"Account Balance : ${accBalance:,.2f}\n")

    elif(transactionType == 6):
        exit()





