import sqlite3
import subprocess
import os
from datetime import datetime

class StrixForgeAI:
    def __init__(self):
        self.db_path = "strix_memory.db"
        self.setup_database()
    
    def setup_database(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS memory
                    (id INTEGER PRIMARY KEY, key TEXT, value TEXT, timestamp TEXT)''')
        conn.commit()
        conn.close()
        print("🦉 StrixForgeAI Ready!")
    
    def learn(self, key, value):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        c.execute('''INSERT OR REPLACE INTO memory (key, value, timestamp) VALUES (?, ?, ?)''',
                 (key, value, timestamp))
        conn.commit()
        conn.close()
        print(f"✅ Learned: {key} = {value}")
    
    def recall(self, key):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT value FROM memory WHERE key = ?", (key,))
        result = c.fetchone()
        conn.close()
        return result[0] if result else None
    
    def run_cmd(self, command):
        try:
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True, 
                timeout=10
            )
            return result.stdout.strip() if result.returncode == 0 else f"Error: {result.stderr.strip()}"
        except Exception as e:
            return f"Error: {str(e)}"

def main():
    ai = StrixForgeAI()
    print("🦉 STRIXFORGE AI - PERSONAL ASSISTANT")
    print("Type 'quit' to exit")
    
    while True:
        user_input = input("\n🎯 StrixForge> ").strip()
        
        if user_input.lower() == 'quit':
            print("👋 Goodbye!")
            break
        elif user_input.startswith('learn ') and ' is ' in user_input:
            parts = user_input[6:].split(' is ', 1)
            ai.learn(parts[0].strip(), parts[1].strip())
        elif user_input.startswith('recall '):
            key = user_input[7:].strip()
            answer = ai.recall(key)
            print(f"💡 {answer}" if answer else "🤔 I don't know that yet")
        elif user_input.startswith('run '):
            command = user_input[4:].strip()
            result = ai.run_cmd(command)
            print(f"📋 {result}")
        else:
            print("Commands: learn <key> is <value>, recall <key>, run <command>, quit")

if __name__ == "__main__":
    main()
