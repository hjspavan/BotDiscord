import discord
from discord.ext import commands
import groq
import yt_dlp
from dotenv import load_dotenv
import os

load_dotenv()

cliente_groq = groq.Groq(api_key=os.getenv("GROQ_API_KEY"))
bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")

@bot.command()
async def oi(ctx):
    # o que o bot responde aqui?
   await ctx.send("Oi fi, vai querer o que?")

@bot.command()
async def piada(ctx):
    resposta = cliente_groq.chat.completions.create(
        model= "llama-3.3-70b-versatile",
        messages=[{"role" : "user", "content" : "me conta uma piada"}]
       
    ) 
    await ctx.send(resposta.choices[0].message.content)


@bot.command()
async def tocar(ctx, url):
    canal = ctx.author.voice.channel
    vc = await canal.connect()
    opcoes = {
    'format': 'bestaudio/best',
    'quiet': True,
    'noplaylist': True,
    'extractor_args': {'youtube': {'player_client': ['tv_embedded']}},
}
    with yt_dlp.YoutubeDL(opcoes) as ydl:
        info = ydl.extract_info(url, download=False)
        audio_url = info['url']
        vc.play(discord.FFmpegPCMAudio(audio_url, executable=r"C:\Users\mcspa\OneDrive\Área de Trabalho\ffmpeg-8.1.1-essentials_build\bin\ffmpeg.exe"))
    await ctx.send("Tocando agora!")

@bot.command()
async def pausar(ctx):
    vc = ctx.voice_client
    vc.pause()
    await ctx.send("Pausado!")

@bot.command()
async def retomar (ctx):
    vc = ctx.voice_client
    vc.resume()
    await ctx.send("Retomar a música")

@bot.command()
async def pular (ctx):
    vc = ctx.voice_client
    vc.stop()
    await ctx.send("Pular para a próxima")
    
    
bot.run(os.getenv("DISCORD_TOKEN"))

