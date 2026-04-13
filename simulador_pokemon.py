import asyncio
import random
import time

# Listas simples para simular a base de dados de cada região
POKEMONS_KANTO = ["Pikachu", "Bulbasaur", "Charmander", "Squirtle"]
POKEMONS_JOHTO = ["Chikorita", "Cyndaquil", "Totodile", "Marill"]
POKEMONS_HOENN = ["Treecko", "Torchic", "Mudkip", "Ralts"]

async def busca_pokemon_kanto():
    """Simula a busca em Kanto"""
    tempo = random.uniform(1, 5)
    await asyncio.sleep(tempo) # Espera assíncrona
    pokemon = random.choice(POKEMONS_KANTO)
    print(f"[Kanto] Busca finalizada em {tempo:.2f}s!")
    return f"Kanto: {pokemon}"

async def busca_pokemon_johto():
    """Simula a busca em Johto"""
    tempo = random.uniform(1, 5)
    await asyncio.sleep(tempo)
    pokemon = random.choice(POKEMONS_JOHTO)
    print(f"[Johto] Busca finalizada em {tempo:.2f}s!")
    return f"Johto: {pokemon}"

async def busca_pokemon_hoenn():
    """Simula a busca em Hoenn"""
    tempo = random.uniform(1, 5)
    await asyncio.sleep(tempo)
    pokemon = random.choice(POKEMONS_HOENN)
    print(f"[Hoenn] Busca finalizada em {tempo:.2f}s!")
    return f"Hoenn: {pokemon}"

async def main():
    print("🚀 Iniciando buscas simultâneas em todas as regiões...\n")
    
    # Inicia o cronômetro de alta precisão
    inicio_total = time.perf_counter()

    # O asyncio.gather executa as funções concorrentemente
    # Ele "agenda" as três e espera que todas terminem
    resultados = await asyncio.gather(
        busca_pokemon_kanto(),
        busca_pokemon_johto(),
        busca_pokemon_hoenn()
    )

    fim_total = time.perf_counter()
    tempo_total = fim_total - inicio_total

    print("\n" + "="*30)
    print("🏆 RESULTADOS DA CAPTURA")
    print("="*30)
    for res in resultados:
        print(f"⭐ {res}")
    
    print(f"\n⏱️ Tempo total decorrido: {tempo_total:.2f} segundos")
    print("Nota: Como as buscas foram simultâneas, o tempo total é próximo")
    print("ao da busca individual mais demorada, e não à soma delas!")

if __name__ == "__main__":
    # Ponto de entrada para rodar a corrotina principal
    asyncio.run(main())