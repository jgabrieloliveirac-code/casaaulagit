nome_motorista = (input("Qual seu nome? "))
partida = (input("Qual ponto de partida? "))
destino = (input("Qual o destino? "))
distancia = float(input("Qual a distância que será percorrida? KM "))
consumo_carro = float(input("Qual o consumo médio do veiculo? KM/L "))
preco_litro = float(input("Qual o preço do litro do combustivel? R$ "))
litros_necessario = distancia / consumo_carro
custo_total = litros_necessario * preco_litro
custo_km = distancia / custo_total

print("=" * 55)
print("Calculadora de Viagem".center(55))
print("=" * 55)
print(f"Nome do motorista:                            {nome_motorista}")
print(f"Ponto de partida:                             {partida}")
print(f"Destino:                                      {destino}")
print(f"Litros necessários para completar a viagem:   {litros_necessario:.2}L")
print(f"Custo total que será gasto na viagem:         R${custo_total:.2f}")
print(f"Custo que será gasto por quilômetro:          R${custo_km:.2}")
