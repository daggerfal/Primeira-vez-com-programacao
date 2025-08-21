# elabore um programa que calcule o valor a ser pago por um produto,
# considerando o seu preço normal e condição de pagamento:
# - á vista dinheiro/pix: 10% de desconto
# - á vista no cartão: 5% de desconto
# - em até 2x no cartão: preço normal
# - 3x ou mais no cartão: 20% de juros

preco = float(input('qual o preço do produto? '))

print('''olá qual será a forma de pagamento
      [1] - á vista dinheiro/pix: 10% de desconto
      [2] - á vista no cartão: 5% de desconto
      [3] - em até 2x no cartão: preço normal
      [4] - 3x ou mais no cartão: 20% de juros''')

escolha = int(input('coloque a opção desejada: '))

if escolha == 1:
    print(f'vocé escolheu á vista no dinheiro\no valor a ser cobrado será de R${preco - (preco*10/100)}')
elif escolha == 2:
    print(f'vocé escolheu á vista no cartão\no valor a ser cobrado será de R${preco - (preco*5/100)}')
elif escolha == 3:
    parcelas2 = 2
    print(f'vocé escolheu pagar em até 2x no cartão: preço normal\no valor a ser cobrado será de R${preco}\ndivididos em duas parcelas de R${preco/parcelas2}')
elif escolha == 4:
    parcelas = int(input('qual número de parcelas desejas: '))
    print(f'vocé escolheu pagar em até 3x ou mais no cartão: 20% de juros\no valor a ser o preço era de R${preco} e o cobrado será de R${preco + (preco*20/100)}\ndividos em {parcelas} parcelas de R${preco/parcelas}')
else:
    exit()
