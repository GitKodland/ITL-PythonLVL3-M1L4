import aiohttp  # Libreria per richieste HTTP asincrone
import random

class Pokemon:
    pokemons = {}
    # Inizializzazione dell'oggetto (costruttore)
    def __init__(self, pokemon_trainer):
        self.pokemon_trainer = pokemon_trainer
        self.pokemon_number = random.randint(1, 1000)
        self.name = None
        if pokemon_trainer not in Pokemon.pokemons:
            Pokemon.pokemons[pokemon_trainer] = self
        else:
            self = Pokemon.pokemons[pokemon_trainer]

    async def get_name(self):
        # Metodo asincrono per ottenere il nome di un Pokémon tramite PokeAPI
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'  # URL API per la richiesta
        async with aiohttp.ClientSession() as session:  # Apertura di una sessione HTTP
            async with session.get(url) as response:  # Invio di una richiesta GET
                if response.status == 200:
                    data = await response.json()  # Ricezione e decodifica della risposta JSON
                    return data['forms'][0]['name']  # Restituisce il nome del Pokémon
                else:
                    return "Pikachu"  # Restituisce il nome predefinito se la richiesta fallisce

    async def info(self):
        # Metodo che restituisce informazioni sul Pokémon
        if not self.name:
            self.name = await self.get_name()  # Recupera il nome se non è stato ancora caricato
        return f"Il nome del tuo Pokémon: {self.name}"  # Restituisce la stringa con il nome del Pokémon

    async def show_img(self):
        # Metodo asincrono per recuperare l'URL dell'immagine di un Pokémon tramite PokeAPI