# escreva um programa que transforme C⁰ para ⁰F. extra: que transforme para kelvin também

celsius = float(input('coloque a temperatura em ⁰C '))
fahrenheit = (celsius*9/5)+32
kelvin = (celsius + 273.15)

print(f'nesse exato momento está {celsius}⁰C, em fahrenheit são: {fahrenheit:.2f}⁰F e kelvin é: {kelvin:.2f}K')