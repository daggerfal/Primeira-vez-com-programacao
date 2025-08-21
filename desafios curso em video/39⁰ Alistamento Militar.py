# faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:
# 
# - se ele ainda vai se alistar ao serviço militar
# - se é a hora de se aliastar
# - se já passou o tempo do alistamento
# 
# seu programa também deverá mostrar o tempo que falta ou que passou.

from datetime import date

ano_atual = date.today().year
nascimento = int(input('coloque sua data de nascimento: '))

ano_que_ele_tem = ano_atual - nascimento

print(f'você nasceu em {nascimento} e você tem {ano_atual-nascimento} em {ano_atual}')

if ano_que_ele_tem == 18:
    print(f'ALISTE-SE JÁ')
elif ano_que_ele_tem < 18:
    print(f'você só pode se alistar daqui a {18-ano_que_ele_tem}')
else:
    print(f'VOCÊ DEVERIA TER SE ALISTADO ANTES: {ano_que_ele_tem-18}')