#Account Opening & Basic Information
from datetime import datetime
print("="*60)
print("---INVESTMENT ACCOUNT OPENING SYSTEM---")
print("="*60)

accountHolderName = input("\nEnter your full name: ").strip()
accountNo = input("Enter desired account number : ").strip()

initialBalance = float(input("Enter your initial deposit amount ($) : "))

investmentGoal = input("Enter your investment goal (e.g., Retirement, Education ) : ")

print()

accCreateDate = datetime.now().strftime("%Y-%m-%d")
annualInterestRate = 4.5
minBalanceRequired = 1000.00

annualInterestEarned = initialBalance * (annualInterestRate/100)
balanceAfterOneYear = initialBalance + annualInterestEarned

print()
print("======ACCOUNT SUMMARY=====")
print()
print()
print(f"Account Holder:       {accountHolderName}")
print(f"Account Number:       {accountNo}")
print(f"Initial Balance:      ${initialBalance:,.2f}")
print(f"Investment Goal:      {investmentGoal}")
print(f"Account Created Date: {accCreateDate}")
print(f"Annual Interest Rate: {annualInterestRate}%")
print(f"Minimum balance:      ${minBalanceRequired:,.2f}")

print(f"Estimated Annual Interest:  ${annualInterestEarned:,.2f}")
print(f"Projected Balance (1 year): ${balanceAfterOneYear:,.2f}")
print()

print("="*60)
print("Account successfully opened! Welcome to our platform.")
print("="*60)