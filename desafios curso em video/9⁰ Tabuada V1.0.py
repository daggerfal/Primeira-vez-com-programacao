# faça um programa que leia um número inteiro qualquer e mostre na tela a sua tabuada

n1 = int(input('coloque seu numero de tabuada: '))

print(f'{n1*0} {n1*1} {n1*2} {n1*3} {n1*4} {n1*5} {n1*6} {n1*7} {n1*8} {n1*9} {n1*10}')
print(f'{n1/1} {n1/2:.2f} {n1/3:.2f} {n1/4:.2f} {n1/5:.2f} {n1/6:.2f} {n1/7:.2f} {n1/8:.2f} {n1/9:.2f} {n1/10:.2f}')

#ou

num1 = int(input('digite seu numero: '))

print(f'''========tabuada==========

{num1*1}    {num1/1:.2f}
{num1*2}    {num1/2:.2f}
{num1*3}    {num1/3:.2f}
{num1*4}    {num1/4:.2f}
{num1*5}    {num1/5:.2f}
{num1*6}    {num1/6:.2f}
{num1*7}    {num1/7:.2f}
{num1*8}    {num1/8:.2f}
{num1*9}    {num1/9:.2f}
{num1*10}    {num1/10:.2f}

==========================''')

#ou

num1 = int(input('digite seu numero: '))

print(f'''========tabuada==========

{num1}*1 = {num1*1}     {num1}/1 = {num1/1:.2f}
{num1}*2 = {num1*2}     {num1}/2 = {num1/2:.2f}
{num1}*3 = {num1*3}     {num1}/3 = {num1/3:.2f} 
{num1}*4 = {num1*4}     {num1}/4 = {num1/4:.2f}
{num1}*5 = {num1*5}     {num1}/5 = {num1/5:.2f}
{num1}*6 = {num1*6}     {num1}/6 = {num1/6:.2f}
{num1}*7 = {num1*7}     {num1}/7 = {num1/7:.2f}
{num1}*8 = {num1*8}     {num1}/8 = {num1/8:.2f}
{num1}*9 = {num1*9}     {num1}/9 = {num1/9:.2f}
{num1}*10 = {num1*10}   {num1}/10 = {num1/10:.2f}

==========================''')











