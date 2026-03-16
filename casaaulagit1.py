nome_motorista = (input("Qual seu nome? :"))
1partida = (input("Qual ponto de partida? :"))
2destino = (input("Qual o destino? :"))
distancia = float(input("Qual a distância que será percorrida? (km):"))
consumo_carro = float(imput("Qual o consumo médio do veiculo? (km/l):"))
preco_litro = float(input("Qual o preço do litro do combustivel? (R$):"))
Litros_necessario = distancia / consumo_carro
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