import pyttsx3
import discord
from discord.ext import commands


engine = pyttsx3.init()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

info = "La contaminación es la introducción de sustancias, agentes o demas cosas en el medio ambiente que provocan efectos negativos en los seres vivos, en los ecosistemas o en los recursos naturales. En palabras simples: es cuando el aire, el agua, el suelo o incluso el entorno son alterados por cosas dañinas que no deberían estar ahí o que están en cantidades mayores a lo que la naturaleza puede tolerar."
tip = "Consejos para cuidar el medio ambiente: - Separa la basura en orgánica e inorgánica.- Recicla botellas, bolsas y latas siempre que sea posible.- Evita tirar desechos en la calle o en el agua.- Reduce el consumo de plásticos de un solo uso.- Si ves contaminación, puedes participar en campañas de limpieza.- Recuerda:pequeñas acciones generan un gran impacto en el planeta"
point = 0


def speak(text: str):
    engine.say(text)
    engine.runAndWait()


@bot.command()
async def cont(ctx):
    await ctx.send(info)
    speak(info)


@bot.command()
async def tips(ctx):
    await ctx.send(tip)
    speak(tip)


@bot.command()
async def quiz(ctx):
    global point
    await ctx.send("aqui hay unas preguntas. ¿la contaminacion deja daños negativos en los ecosistemas?, si si usa el comando !true, si no usa el comando !false")
    point = 1


@bot.command()
async def true(ctx):
    global point
    if point == 1:
        await ctx.send("¡Correcto!, ahora la siguiente pregunta. ¿debemos juntar la basura organica con la inorganica?")
        point = 2
    elif point == 2:
        await ctx.send("incorrecto. Vuelve a intentarlo usando el comando !quiz")
        point = 0
    elif point == 234242:
        await ctx.send("¡Correcto!, ahora puedes redimir un premio con el comando !prize")
        point = 10000000000


@bot.command()
async def false(ctx):
    global point
    if point == 1:
        await ctx.send("incorrecto. Vuelve a intentarlo usando el comando !quiz")
        point = 0
    elif point == 2:
        await ctx.send("¡Correcto, ahora la siguiente pregunta. ¿ Hay que reciclar botellas?")
        point = 234242
    elif point == 234242:
        await ctx.send("incorrecto, Vuelve a intentarlo usando el comando !quiz")
        point = 0


@bot.command()
async def prize(ctx):
    global point
    if point == 10000000000:
        with open("diploma.jpg", "rb") as f:
            picture = discord.File(f)
        await ctx.send("¡¡¡¡¡¡FELICIDADES!!!!!!", file=picture)

bot.run("")
