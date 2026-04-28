num1=float(input('digite um número: '))
num2=float(input('digite um número: '))
operacao=input('digite a operação que deseja realizar: ')

if operacao == '+':
    resultado = num1 + num2

elif operacao == '-':
    resultado = num1 -num2
  
elif operacao == '*':
    resultado=num1*num2
  
elif operacao == '/':
    resultado=num1/num2

print('resultado:', resultado)