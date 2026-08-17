import discord
from discord.ext import commands
from config import token
from logic import Pokemon

# Impostazione degli intent per il bot
intents = discord.Intents.default()  # Ottiene le impostazioni predefinite
intents.messages = True              # Permette al bot di elaborare i messaggi
intents.message_content = True       # Permette al bot di leggere il contenuto dei messaggi
intents.guilds = True                # Permette al bot di lavorare con i server (guild)

# Creazione di un bot con un prefisso dei comandi definito e intent attivati
bot = commands.Bot(command_prefix='!', intents=intents)

# Evento che viene attivato quando il bot è pronto per funzionare
@bot.event
async def on_ready():
    print(f'Accesso effettuato come {bot.user.name}')  # Stampa il nome del bot nella console

# Comando '!go'
@bot.command()
async def go(ctx):
    author = ctx.author.name  # Ottiene il nome dell'autore del messaggio
    # Verifica se l'utente ha già un Pokémon. Se non ce l'ha, allora...
    if author not in Pokemon.pokemons.keys():
        pokemon = Pokemon(author)  # Crea un nuovo Pokémon
        await ctx.send(await pokemon.info())  # Invia informazioni sul Pokémon
        image_url = await pokemon.show_img()  # Ottiene l'URL dell'immagine del Pokémon
        if image_url:
            embed = discord.Embed()  # Crea un messaggio embed
            embed.set_image(url=image_url)  # Imposta l'immagine del Pokémon
            await ctx.send(embed=embed)  # Invia un messaggio embed con l'immagine
        else:
            await ctx.send("Caricamento dell'immagine del Pokémon fallito.")
    else:
        await ctx.send("Hai già creato il tuo Pokémon.")  # Messaggio che viene stampato se un Pokémon è già stato creato
# Esecuzione del bot
bot.run(token)