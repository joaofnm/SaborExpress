class Restaurante:
    def __init__(self, nome,categoria):
        # self é a referencia atual do objeto
        self.nome = nome
        self.categoria = categoria
        self.ativo = False
    def __str__(self):
        return f"{self.nome} | {self.categoria}"
restaurante_praca = Restaurante('Praça', 'Gourmet')
restaurante_pizza = Restaurante('Pizza Express', 'Italiano')

# restaurantes = [restaurante_pizza,restaurante_praca]

# print(restaurantes)

# atributos de instânia
# restaurante_praca.nome = "Praça"
# restaurante_praca.categoria = "Gourmet"
# print(vars(restaurante_praca))



# Construtor
    # __init__
# argumentos nome e categora

print(restaurante_praca)
print(restaurante_pizza)