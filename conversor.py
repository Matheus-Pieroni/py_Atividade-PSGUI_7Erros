# Sistema de conversão de temperatura ºC <-> ºF


# Método de conversão ºC para ºF
def cel_fah(cel):
    return (cel * 9 / 5) + 32  #Erro1 // Aqui eu reescrevi a equação para uma versão que funciona   ;]

# teste

#print(f'{0}ºC = {cel_fah(0)}ºF')
#print(f'{-40}ºC = {cel_fah(-40)}ºF')
#print(f'{38}ºC = {cel_fah(38)}ºF')

# CELSIUS PARA FAHRENHEIT CORRIGIDO

def fah_cel(fah):
    return (fah - 32) * 5 / 9 #Erro2 // Reformatei a equação

#test3

# Aqui o print inteiro estava invertido. Coloquei o valor "hard-coded" primeiro e depois passei a função.

#print(f'{32}ºF = {fah_cel(32)}ºC')
#print(f'{-40}ºF = {fah_cel(-40)}ºC')
#print(f'{100.4}ºF = {fah_cel(100.4)}ºC')

# FAHRENHEIT PARA CELSIUS CORRIGIDO!


#CONVERSOR CORRIGIDO! :D