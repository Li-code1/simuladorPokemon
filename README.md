# 🚀 Simulador de Captura de Pokémons (Asyncio)

Este projeto é um simulador de busca de Pokémons em múltiplas regiões simultâneas, desenvolvido para praticar conceitos de **programação assíncrona** em Python utilizando os módulos `asyncio` e `time`.

## 📋 Sobre o Desafio
O objetivo principal é demonstrar como a concorrência pode otimizar o tempo de execução em tarefas que envolvem espera (I/O Bound). Em vez de buscar um Pokémon por vez (sequencial), o sistema inicia as buscas em Kanto, Johto e Hoenn ao mesmo tempo.

### Principais conceitos aplicados:
* **Corrotinas:** Funções definidas com `async def`.
* **Awaits:** Pausas estratégicas com `await asyncio.sleep()`.
* **Gather:** Execução concorrente de múltiplas tarefas com `asyncio.gather()`.
* **Performance:** Medição de tempo real com `time.perf_counter()`.

---

## 🛠️ Tecnologias Utilizadas
* **Python 3.10+**
* **Asyncio** (Biblioteca padrão)
* **Random & Time** (Biblioteca padrão)

---

## ⚙️ Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/Li-code1/simuladorPokemon.git](https://github.com/Li-code1/simuladorPokemon.git)
   ```

2. **Acesse a pasta do projeto:**
   ```bash
   cd simuladorPokemon
   ```

3. **Execute o script:**
   ```bash
   python simulador_pokemon.py
   ```

---

## 📊 Exemplo de Saída no Console

Ao rodar o simulador, você verá um comportamento similar a este:

```text
🚀 Iniciando buscas simultâneas em todas as regiões...

[Hoenn] Busca finalizada em 1.42s!
[Kanto] Busca finalizada em 3.15s!
[Johto] Busca finalizada em 4.88s!

==============================
🏆 RESULTADOS DA CAPTURA
==============================
⭐ Kanto: Pikachu
⭐ Johto: Totodile
⭐ Hoenn: Treecko

⏱️ Tempo total decorrido: 4.89 segundos
```

> **Nota:** Repare que, embora a soma dos tempos individuais seja superior a 9 segundos, o programa termina em pouco menos de 5 segundos, provando a eficiência do processamento assíncrono.

---

## 👩‍💻 Autoria
Desenvolvido por **Liliane Lima** como parte dos estudos em Desenvolvimento de Sistemas na Ebac.

---
```