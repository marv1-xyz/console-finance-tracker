try:
    with open('balance.txt', 'r') as f:
        BalanceOfP = int(f.read())
except (FileNotFoundError, ValueError):
    BalanceOfP = int(input('Введите всю свою сумму'))
total_spent = 0
def trata (pla, sumr):
    print('Введите сколько потратили и на что')
    amount = int(input(''))
    item = input('')
    if amount > pla:
        print('Недостаточно средств!')
        return pla, sumr
    else:
        pla -= amount
        sumr += amount
        print(f'Вы потратили {amount} на {item}, осталось {pla}')
        return pla, sumr
def popolnenie(pla):
    amount = int(input('Введите какое количество денег хотите положить на счет'))
    pla += amount
    print(f'Счет успешно пополнен на {amount}, теперь общая сумма{pla}')
    return pla
    
while True:
    print(BalanceOfP)
    choice = input('Введите значений 1-потратить, 2-пополнить, 3-выйти')
    if choice == '1':
         BalanceOfP, total_spent = trata(BalanceOfP, total_spent)
         with open('balance.txt', 'w') as f:
             f.write(str(BalanceOfP))
    elif choice == '2':
        BalanceOfP = popolnenie(BalanceOfP)
        with open('balance.txt', 'w') as f:
             f.write(str(BalanceOfP))
    elif choice == '3':
        break
    else:
        print('Неизвестная команда')
    
        
        
             
