class Restaurante:
    nome = ""
    categora = ""
    ativo = False

restaurante_praca = Restaurante()
restaurante_pizza = Restaurante()

restaurantes = [restaurante_pizza,restaurante_praca]

print(restaurantes)

# atributos de instânia

restaurante_praca.nome = "Praça"
restaurante_praca.categoria = "Gourmet"
print(vars(restaurante_praca))