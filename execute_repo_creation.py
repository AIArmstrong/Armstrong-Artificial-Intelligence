import subprocess
import os

# Change to the Repo-Seed directory
os.chdir(r"C:\Users\Brandon\AAI\Repo-Seed")

# Execute git commands
commands = [
    "git init",
    'git config user.name "AI-Armstrong"',
    'git config user.email "ai-armstrong@example.com"',
    "git add .",
    'git commit -m "Initial commit: AAI Repo-Seed Template System"',
    'gh repo create AI-Armstrong/Repo-Seed --public --description "AAI Repository Seed Template - Intelligent project initialization system" --source=. --remote=origin --push'
]

for cmd in commands:
    print(f"Executing: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        
print("\nRepository should be available at: https://github.com/AI-Armstrong/Repo-Seed")