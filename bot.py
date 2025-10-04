import discord
from discord.ext import commands
from discord import app_commands
import os

intents = discord.Intents.default()
intents.members = True
intents.message_content = True  # for future text-based commands

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"🔧 Synced {len(synced)} slash commands")
    except Exception as e:
        print(f"❌ Error syncing commands: {e}")

# Example /startup command
@bot.tree.command(name="startup", description="Starts a session with auto reaction")
async def startup(interaction: discord.Interaction):
    await interaction.response.send_message("🚗 Session startup initiated! React below to join.")
    message = await interaction.original_response()
    await message.add_reaction("✅")

# Example /ticket command
@bot.tree.command(name="ticket", description="Issue a ticket to a user")
async def ticket(interaction: discord.Interaction, user: discord.Member, offense: str, price: int, issuer: str):
    embed = discord.Embed(title="🚨 Ticket Issued", color=discord.Color.red())
    embed.add_field(name="User", value=user.mention, inline=False)
    embed.add_field(name="Offense", value=offense, inline=False)
    embed.add_field(name="Price", value=f"${price}", inline=False)
    embed.add_field(name="Issuer", value=issuer, inline=False)
    await interaction.response.send_message(embed=embed)

bot.run(os.getenv("BOT_TOKEN"))
