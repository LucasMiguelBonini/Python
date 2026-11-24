salario = float(input('Qual é o seu salário? R$'))
novo = salario + (salario * 6/100)
print('O salário atual de R${}, com o aumento fica R${}'.format(salario, novo))