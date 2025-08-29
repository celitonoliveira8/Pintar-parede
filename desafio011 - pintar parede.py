#while True:
welcome = input('Vamos pintar sua parede? Digite sim para continuar e não para encerrar ')
if welcome.lower() == 'sim':
    while True:
        try:
            largura = float(input(f'Digite a largura da sua parede: '))
            break
        except ValueError:
            print('Digite apenas número camarada.')
    while True:
        try:
            altura = float(input(f'Agora digite a altura da sua parede: '))
            break
        except ValueError:
            print('Digite apenas número camarada.')

    calculo = largura*altura
    resultado = print(f'Sua parede tem {calculo:.2f}m², então precisará de {calculo/2:.2f} litros de tinta')
else:
    print('Se não quer... não quer...')
    exit()
