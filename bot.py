import os
import sys
import discord
from discord import app_commands
from discord.ext import commands
from flask import Flask
from threading import Thread
from dotenv import load_dotenv

# Web server for keep-alive
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run():
    app.run(host='0.0.0.0', port=3000)

def keep_alive():
    t = Thread(target=run)
    t.daemon = True
    t.start()

# Bot setup
load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

if not TOKEN:
    print('❌ Error: BOT_TOKEN not found')
    sys.exit(1)

class BotClient(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        
        super().__init__(
            command_prefix='/',
            intents=intents,
            help_command=None
        )
    
    async def setup_hook(self):
        print('🔄 Loading extensions...')
        await self.load_extensions()
        
        print('🔄 Syncing commands...')
        await self.tree.sync()
        
    async def load_extensions(self):
        for filename in os.listdir('./cogs'):
            if filename.endswith('.py') and not filename.startswith('_'):
                try:
                    await self.load_extension(f'cogs.{filename[:-3]}')
                    print(f'✅ Loaded: {filename}')
                except Exception as e:
                    print(f'❌ Error loading {filename}: {e}')

    async def on_ready(self):
        print(f'🤖 Connected as {self.user}')
        print(f'📊 In {len(self.guilds)} servers')

def main():
    try:
        bot = BotClient()
        keep_alive()
        print('🌐 Web server started on port 3000')
        bot.run(TOKEN)
    except Exception as e:
        print(f'❌ Fatal error: {e}')

if __name__ == '__main__':
    main()
