super = (input('digite algo: '))

print('o tipo primitivo da seu texto é:', type(super)) #diz o tipo
print('esse texto é maiusculo?', super.isupper()) # diz que é maisculo
print('esse texto é minusculo?', super.islower()) # diz se é minusculo
print('é capitalizado?', super.istitle()) # diz se o texto é um titulo
print('esse texto só contem numero?', super.isnumeric()) # diz se só contem numeros
print('é alfabetico?', super.isalpha()) # diz se o texto só contem letras
print('é alfanumerico?', super.isalnum()) # diz se o texto contem letras e numeros
print('só contem spaço', super.isspace()) # diz se o texto só contem spaço