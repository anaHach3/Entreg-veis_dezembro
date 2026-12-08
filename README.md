# Sistema de RPG

```mermaid
classDiagram
    Personagem <|-- Guerreiro
    Personagem <|-- Mago
    Personagem <|-- Arqueiro
    Personagem ..> Inimigo : ataca

    class Personagem {
        <<abstract>>
        +nome
        +vida
        +nivel
        +atacar(alvo)
        +__str__()
        +__repr__()
        +__lt__(outro)
        +__eq__(outro)
    }
    class Guerreiro {
        +energia
        +atacar(alvo)
        +__str__()
        +__repr__()
    }
    class Mago {
        +mana
        +atacar(alvo)
        +__str__()
        +__repr__()
    }
    class Arqueiro {
        +flechas
        +atacar(alvo)
        +__str__()
        +__repr__()
    }
    class Inimigo {
        +nome
        +vida
        +receber_dano(dano)
        +__str__()
        +__repr__()
    }
```

-------------

## Decisão de modelagem

- As classes filhas 'Guerreiro', "Mago', 'Arqueiro', herdam os parametros, nome, vida e nivel de 'Personagem', pois são pontos em comum em todos eles. Para que não haja necessidade de repetir ao criar as diferentes classificações do personagem. 

- Nesse sistema não existe um "personagem genérico", todos precisam obrigatoriamente ser um guerreiro, mago ou arqueiro, por isso a decisão de criar a classe abstrata Personagem, para que as demais classes filhas herdem os pontos em comum e adicionem suas características próprias.

- Inimigo é uma classe que não herda de nenhuma outra, pois o seu objetivo é servir como 'alvo' do 'atacar'


## Exemplos de uso

```
p1 = Guerreiro("Luke", 30, 2, 35)
i1 = Inimigo("Slime", 45)

print(p1)
print(i1)

p1.atacar(i1)

print(p1)
print(i1)

```

## Validações com @property

Os atributos abaixo são protegidos com `@property`. O setter recusa valores inválidos com `ValueError`, e como o `__init__` grava pelo setter (`self.nome = nome`), a validação roda já na criação do objeto.

| Classe | Atributo | Recusa | Mensagem do erro |
|---|---|---|---|
| `Personagem` | `nome` | texto vazio ou só espaços | Nome não pode ser vazio. |
| `Personagem` | `vida` | valores negativos | Não pode ser negativa. |
| `Personagem` | `nivel` | valores menores que 1 | Nível não pode ser menor que 1. |
| `Guerreiro` | `energia` | valores negativos | Energia não pode ser negativa. |
| `Mago` | `mana` | valores negativos | Mana não pode ser negativa. |
| `Arqueiro` | `flechas` | valores negativos | Sem flechas. |
| `Inimigo` | `nome` | texto vazio ou só espaços | Nome não pode ser vazio. |
| `Inimigo` | `vida` | valores negativos | Vida não pode ser negativa. |

As classes filhas herdam as validações de `nome`, `vida` e `nivel` do `Personagem`.