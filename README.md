# StrixForgeAI 🤖

Your Personal AI Assistant for Android Termux

![StrixForgeAI](https://img.shields.io/badge/StrixForgeAI-Personal%20Assistant-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Termux](https://img.shields.io/badge/Android-Termux-orange)

## 🚀 Features

- 🤖 **Self-Learning AI** - Learns from your interactions using SQLite
- ⚡ **Task Automation** - Automate Termux commands and system tasks
- 💻 **Code Generation** - Create projects and generate code
- 🔒 **Complete Privacy** - Everything runs locally on your device
- 🎯 **Zero Cost** - Completely free and open source
- 📱 **Android Optimized** - Designed specifically for Termux

## 📦 Installation

### Prerequisites
- Android device with [Termux](https://termux.com) installed
- Python 3.8+

### Quick Install
```bash
# Update packages
pkg update && pkg upgrade

# Install dependencies
pkg install python git sqlite

# Clone repository
git clone https://github.com/XXVICK/strixforge-ai.git
cd strixforge-ai

# Start AI
python strix_ai.py
project create my_website web
project create my_api api
generate python web_server
generate javascript web_app
generate html landing_page
schedule backup "tar -czf backup.tar.gz ~/" 1440
trigger battery "termux-battery-status" "termux-toast Battery checked"
