class Restaurante:
    restaurantes = []
    def __init__(self, nome,categoria):
        # self é a referencia atual do objeto
        self.nome = nome,
        self.categoria = categoria,
        self.ativo = False
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f"{self.nome} | {self.categoria}"
    def listarRestaurante():
        for restaurante in Restaurante.restaurantes:
            print(f"{restaurante.nome} | {restaurante.categoria} |  {restaurante.ativo}")
restaurante_praca = Restaurante('Praça', 'Gourmet')
restaurante_pizza = Restaurante('Pizza Express', 'Italiano')
Restaurante.listarRestaurante()
# restaurantes = [restaurante_pizza,restaurante_praca]

# print(restaurantes)

# atributos de instânia
# restaurante_praca.nome = "Praça"
# restaurante_praca.categoria = "Gourmet"
# print(vars(restaurante_praca))