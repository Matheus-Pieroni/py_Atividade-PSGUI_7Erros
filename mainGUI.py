# Interface gráfica do conversor de temperatura
import PySimpleGUI as psg;
from conversor import cel_fah;
from conversor import fah_cel;

frame_layout = [ #Aqui havia um erro em que os dois botões usavam grupos diferentes, então todos estes estavam atuando INDIVIDUALMENTE, ou seja, suas ações não influencivam o grupo geral.
    [psg.Radio('Celsius -> Fahrenheit', group_id=1, default=True, key='cel_fah', enable_events=True)], # Erro3
    [psg.Radio('Fahrenheit -> Celsius', group_id=1, key='fah_cel', enable_events=True)] # Erro4 // Aqui o erro era que uma mesma key era assimilada a dois objetos distintos. ( key = cel_fah --> fah_cel)
]
layout = [
    [psg.Text('Informe a temperatura em ºC: ', key='rotulo'), psg.InputText('', key='temp'), psg.Frame('Opções: ', layout=frame_layout)],
    [psg.Text('', key='resultado')], # Isso aqui é um texto vazio, e sem fundo. Ele aparece depois que o "resultado" for calculado.
    [psg.Button('Converter'), psg.Button('Limpar')],
]

janela = psg.Window('Conversor', layout) # JANELA É A CONSTANTE DA Window

while True:
    evento, valor = janela.read()

    if evento == psg.WIN_CLOSED or evento == 'Exit':
        break

        #TODOS E QUAISQUER UPDATES SERVEM PARA ATUALIZAR A INTERFACE VISUAL.

        #Esses dois fazem a mudança do texto para que fique claro o que você tá fazendo.
    elif evento == 'cel_fah':
        janela['rotulo'].update('Informe a temperatura em ºC: ')
    
    elif evento == 'fah_cel':
        janela['rotulo'].update('Informe a temperatura em ºF: ')

    #Limpa o Texto da caixa "temp" -- A CAIXA TEMP É JUSTAMENTE A ENTRADA DO USUÁRIO!!!
    elif evento == 'Limpar':
        janela['temp'].update('')
        # Erro5
        janela['temp'].set_focus() #Isso aqui retorna o cursor à "caixa de entrada"??? E foi corrigido??????

    else:
        if valor['cel_fah']:
            #O que tá acontecendo aqui??????? ;-;
            #fah = cel_fah(float(values['temp'])) # Erro aqui faz cair o programa. -- Fiz a importação das funções individualmente.
            
            #Reescrevendo a condicional.
            fah = cel_fah(float(valor['temp']))
            janela['resultado'].update('{:.2f} ºF'.format(fah)) #Passa o texto na área designada

            # Erro6
        elif valor['fah_cel']: #???

            cel = fah_cel(float(valor['temp']))
            # Erro7
            janela['resultado'].update('{:.2f} ºC'.format(cel)) #Não faço a menor ideia de como o format funfa.
        else: 
            janela.layout['resultado'].update(' Algo deu errado? :(')

        
janela.close()
