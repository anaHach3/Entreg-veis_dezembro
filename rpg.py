from abc import ABC, abstractmethod

class Personagem(ABC):
    def __init__(self, nome, vida, nivel): 
        self.nome = nome
        self.vida = vida
        self.nivel = nivel

    """Parâmetros que estarão presentes nas classes filhas"""

    def __str__(self):
        return f"Nome:{self.nome} | Vida:{self.vida} | Nível:{self.nivel}"

    def __repr__(self):
        return f"Personegem({self.nome!r}, {self.vida!r}, {self.nivel!r})"

    def __lt__(self, outro):
        return self.nivel > outro.nivel

    def __eq__(self, outro):
        return self.nome == outro.nome and self.nivel == outro.nivel
    
    @abstractmethod
    def atacar(self, alvo): 
        pass

    """Define quem vai levar o golpe"""

    @property 
    def vida(self):
        return self._vida

    @vida.setter
    def vida(self, valor):
        if valor < 0:
            raise ValueError("Vida não pode ser negativa.")
        self._vida = valor

    """Valida se a vida é negativa"""

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if valor.strip() == "":
            raise ValueError("Nome não pode ser vazio.")
        self._nome = valor

    """Valida se o nome está vazio"""

    @property
    def nivel(self):
        return self._nivel

    @nivel.setter
    def nivel(self, valor):
        if valor < 1:
            raise ValueError("Nível não pode ser menor que 1")
        self._nivel = valor

    """Valida se o valor do nivel é menor que 1"""
        

###################################################

# -- Inimigo -- #

class Inimigo: # não herda de ninguem
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida

    def __str__(self):
        return f"Nome:{self.nome} | Vida:{self.vida}"

    """Define os parametros para os inimigos"""

    def receber_dano(self, dano):
        self.vida = max(0, self.vida - dano) # o max olha os 2 valores e fica c o maior, impedindo a vida de ficar negativa
    # o = pega o resultado do max e guarda de volta na vida do inimigo
    # o self.vida aparece duas vezes pra ler a vida antiga e pra gravar a vida nova

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if valor.strip() == "":
            raise ValueError("Nome não pode ser vazio.")
        self._nome = valor

    """Valida se o nome está vazio"""

    @property
    def vida(self):
        return self._vida

    @vida.setter
    def vida(self, valor):
        if valor < 0:
            raise ValueError("Vida não pode ser negativa.")
        self._vida = valor

    def __repr__(self):
        return f"Inimigo ({self.nome!r}, {self.vida!r})"


###################################################

# Classe filha - herda tudo que a mãe (Personagem) tem

# -- GUERREIRO -- #

class Guerreiro(Personagem):
    def __init__(self, nome, vida, nivel, energia):
        super().__init__(nome, vida, nivel)
        self.energia = energia

    def __str__(self):
        return f"{super().__str__()} | Energia: {self.energia}"

    """Define oque é exibido quando se dá print no Guerreiro, adicionando o parâmetro energia"""

    def atacar(self, alvo):
        if self.energia < 5:
            print("Energia Insuficiente!")
            return
        self.energia = self.energia - 5
        alvo.receber_dano(10)
        print("Atacou usando espada! Causou 10 de dano. Consumiu 5 de energia")

        """Ao atacar um inimigo, o parametro energia é reduzido, e a vida do inimigo é reduzida também"""

    def __repr__(self):
        return f"Guerreiro ({self.nome!r}, {self.vida!r}, {self.nivel!r}, {self.energia!r})"

    @property 
    def energia(self):
        return self._energia

    @energia.setter
    def energia(self, valor):
        if valor < 0:
            raise ValueError("Energia não pode ser negativa.")
        self._energia = valor

        """Impede que a energia fique negativa"""


# -- MAGO -- #

class Mago(Personagem):
    def __init__(self, nome, vida, nivel, mana):
        super().__init__(nome, vida, nivel)
        self.mana = mana

    def __str__(self):
        return f"{super().__str__()} | Mana: {self.mana}"

    """Define oque é exibido quando se dá print no Mago, adicionando o parâmetro mana"""

    def atacar(self, alvo):
        if self.mana < 5:
            print("Mana Insuficiente!")
            return
        self.mana = self.mana - 5
        alvo.receber_dano(15)
        print("Atacou com magia! Causou 15 de dano. Consumiu 5 de mana")

        """Ao atacar um inimigo, o parametro mana é reduzido, e a vida do inimigo é reduzida também"""

    def __repr__(self):
        return f"Mago ({self.nome!r}, {self.vida!r}, {self.nivel!r}, {self.mana!r})"

    @property
    def mana(self):
        return self._mana

    @mana.setter
    def mana(self, valor):
        if valor < 0:
            raise ValueError("Mana não pode ser negativa.")
        self._mana = valor

    """Impede que a mana fique negativa após certa quantidade de usos"""

# -- ARQUEIRO -- #

class Arqueiro(Personagem):
    def __init__(self, nome, vida, nivel, flechas):
        super().__init__(nome, vida, nivel)
        self.flechas = flechas

    def __str__(self):
        return f"{super().__str__()} | Flechas: {self.flechas}"

    """Define oque é exibido quando se dá print no Arqueiro, adicionando o parâmetro flechas"""

    def atacar(self, alvo):
        if self.flechas < 1:
            print("Sem Flechas!")
            return
        self.flechas = self.flechas - 1
        alvo.receber_dano(15)
        print("Atirou uma flecha! Causou 15 de dano. Consumiu 1 flecha.")

        """Ao atacar um inimigo, o parametro flechas é reduzido, e a vida do inimigo é reduzida também"""

    def __repr__(self):
        return f"Arqueiro ({self.nome!r}, {self.vida!r}, {self.nivel!r}, {self.flechas!r})"

    @property 
    def flechas(self):
        return self._flechas

    @flechas.setter
    def flechas(self, valor):
        if valor < 0:
            raise ValueError("Flechas não poedm ser negativas.")
        self._flechas = valor

    """Impede que as flechhas fiquem negativas após certa quantidade de usos"""