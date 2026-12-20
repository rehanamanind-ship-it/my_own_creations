import json
import os
import matplotlib.pyplot as plt


FILE_PATH = 'ss.json'

if not os.path.exists(FILE_PATH) or os.stat(FILE_PATH).st_size == 0:
    with open(FILE_PATH, 'w', encoding='utf-8') as file:
        json.dump([0, []], file)
else:
    print('Starting the program...')
fig, ax = plt.subplots()    

with open(FILE_PATH, 'r', encoding='utf-8') as file:
    ye = json.load(file)

sda = ye[0] if isinstance(ye[0], (int, float)) else 0
sd = ye[1] if isinstance(ye[1], list) else []

def balance(sj=0):
    global sda
    balan = sda - sj
    while True:
        sf = input('write what do you want to dbo (e=exit, view=show, set=set balance, or enter to add): ').strip()

        if sf == 'e':
            break
        elif sf == 'view':
            print(balan)
        elif sf == 'set':
            try:
                balan = float(input('write new balance value: ').strip())
                print(f'Balance set to: {balan}')
            except ValueError:
                print('for setting kindly write a number not letter')
        elif sf == '':
            pass
        else:
            try:
                vf = float(input('write how much you want to add: ').strip())
                balan = balan + vf
            except ValueError:
                print('for adding kindly write a number not letter')   

    sda = balan
    return balan


def tui(expenses):

    """do all the main functions"""
    old_expenses = [entry.copy() for entry in expenses]

    while True:
        item = input('Write where you spent the money '
        '(e=exit, s_c_m=show, d_e=clear, calc=total, bal=balance): ').strip()

        if item == 'e':
            break
        elif item == 's_c_m':
            print(expenses)
        elif item == 'd_e':
            expenses.clear()
            print('All entries cleared.')
        elif item == 'bal':
            balance(0)
        elif item == 'calc':
            if expenses == old_expenses:
                print('List not modified.')
            else:
                changed = [
                    expenses[i] for i in range(len(expenses))
                    if i >= len(old_expenses) or expenses[i] != old_expenses[i]
                ]
                if len(old_expenses) > 0 and len(changed) == len(expenses):
                    total_price = sum(amount for entry in expenses for amount in entry.values())
                    print(f'Total spent (full list changed): {total_price}')
                else:
                    total_price = sum(amount for entry in changed for amount in entry.values())
                    print(f'Total spent (added/changed items): {total_price}')

        else:
            try:
                amount = float(input('Write the amount you spent: ').strip())
                expenses.append({item: amount})
                balance(amount)
            except ValueError:
                print('Error: cannot run, you typed a letter instead of a number!')

    with open(FILE_PATH, 'w', encoding='utf-8') as file:
        json.dump([sda, expenses], file, indent=4)

    return expenses

def visual(fr):

    """creates a bar grapeh"""    

    s = []
    t = []
   

    for item in fr:
        for key, value in item.items():
            s.append(key)
            t.append(value)

    ax.bar(s, t,  linewidth=12, color='green')
   
    plt.show()








sd = tui(sd)
print('Saved data:', sd)

visual(sd)
