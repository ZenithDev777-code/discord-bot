import discord
from discord.ext import commands
import os
from flask import Flask
from threading import Thread

# --- WEB SUNUCUSU (FLASK) KISMI ---
app = Flask('')

@app.route('/')
def home():
    return "Bot 7/24 Aktif!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()
# ----------------------------------

TOKEN = os.getenv('TOKEN')

JOIN_CHANNEL_ID = 1494775498419474505
LEAVE_CHANNEL_ID = 1494775498419474506

intents = discord.Intents.default()
intents.members = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot aktif: {bot.user}")

@bot.event
async def on_member_join(member):
    channel = bot.get_channel(JOIN_CHANNEL_ID)
    guild = member.guild
    if channel:
        await channel.send(
            f"📥 **{member.name}** sunucuya katıldı!\n"
            f"👥 Şu an toplam üye: **{guild.member_count}**"
        )

@bot.event
async def on_member_remove(member):
    channel = bot.get_channel(LEAVE_CHANNEL_ID)
    guild = member.guild
    if channel:
        await channel.send(
            f"📤 **{member.name}** sunucudan ayrıldı.\n"
            f"👥 Kalan üye: **{guild.member_count}**"
        )

# Önce web sunucusunu başlatıyoruz, sonra botu
keep_alive()

if TOKEN:
    bot.run(TOKEN)
else:
    print("HATA: TOKEN bulunamadı!")
