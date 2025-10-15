# O usuário informa sua categoria de cliente (bronze, prata, ouro, diamante) e o valor da compra.

# Bronze: sem desconto

# Prata: 5%

# Ouro: 10%

# Diamante: 15%
# Calcule e mostre o valor final com desconto.
categoria = input("digite sua categoria (bronze,prata,ouro,diamante):")
valor_compra = float(input("digite o valor da compra:"))
if categoria == "prata":
    desconto = 0.05
elif categoria == "ouro":
    desconto = 0.10
elif categoria == "diamante":
    desconto = 0.15
else:
   desconto =0.0
   valor_final = valor_compra* (1- desconto)
   print(f"valor final com desconto:R${valor_final}")
   