def menu_temperatura():
    print("Menu de temperatura")


def menu_distancia():
    print("Menu de distância")


def menu_area():
    print("Menu de área")


def menu_tempo():
    print("Menu de tempo")


def menu_conversao_unidades():
    while True:
        print("\n=== CONVERSÃO DE UNIDADES ===")
        print("1 - Temperatura")
        print("2 - Distância")
        print("3 - Área")
        print("4 - Tempo")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_temperatura()
        elif opcao == "2":
            menu_distancia()
        elif opcao == "3":
            menu_area()
        elif opcao == "4":
            menu_tempo()
        elif opcao == "5":
            print("Encerrando o programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")


menu_conversao_unidades()
def celsius_para_fahrenheit():
    celsius = float(input("Digite a temperatura em Celsius: "))
    fahrenheit = celsius * 1.8 + 32
    print("Resultado:", fahrenheit, "°F")


def fahrenheit_para_celsius():
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = (fahrenheit - 32) / 1.8
    print("Resultado:", celsius, "°C")


def celsius_para_kelvin():
    celsius = float(input("Digite a temperatura em Celsius: "))
    kelvin = celsius + 273.15
    print("Resultado:", kelvin, "K")


def kelvin_para_celsius():
    kelvin = float(input("Digite a temperatura em Kelvin: "))
    celsius = kelvin - 273.15
    print("Resultado:", celsius, "°C")


def menu_temperatura():
    while True:
        print("\n=== TEMPERATURA ===")
        print("1 - Celsius para Fahrenheit")
        print("2 - Fahrenheit para Celsius")
        print("3 - Celsius para Kelvin")
        print("4 - Kelvin para Celsius")
        print("5 - Retornar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            celsius_para_fahrenheit()
        elif opcao == "2":
            fahrenheit_para_celsius()
        elif opcao == "3":
            celsius_para_kelvin()
        elif opcao == "4":
            kelvin_para_celsius()
        elif opcao == "5":
            break
        else:
            print("Opção inválida. Tente novamente.")
            def km_para_milhas():
    km_ = float(input("Digite a distância em quilômetros: "))
    milhas = km * 0.621371
    print("Resultado:", milhas, "milhas")


def milhas_para_km():
    milhas = float(input("Digite a distância em milhas: "))
    km = milhas / 0.621371
    print("Resultado:", km, "km")


def metros_para_pes():
    metros = float(input("Digite a distância em metros: "))
    pes = metros * 3.28084
    print("Resultado:", pes, "pés")


def pes_para_metros():
    pes = float(input("Digite a distância em pés: "))
    metros = pes / 3.28084
    print("Resultado:", metros, "m")


def menu_distancia():
    while True:
        print("\n=== DISTÂNCIA ===")
        print("1 - Quilômetros para Milhas")
        print("2 - Milhas para Quilômetros")
        print("3 - Metros para Pés")
        print("4 - Pés para Metros")
        print("5 - Retornar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            km_para_milhas()
        elif opcao == "2":
            milhas_para_km()
        elif opcao == "3":
            metros_para_pes()
        elif opcao == "4":
            pes_para_metros()
        elif opcao == "5":
            break
        else:
            print("Opção inválida. Tente novamente.")