#!/usr/bin/env python3
import os
import subprocess
import requests

# --- COLORS ---
GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"

def print_banner():
    print(f"""
{CYAN}{BOLD}┌──────────────────────────────────────────────────────────┐
│             KALI {RESET}{RED}AI{RESET}{CYAN}{BOLD} INTEGRATED TERMINAL                │
│       {RESET}{BLUE}Multi-Step Reasoning Engine v1.4{RESET}{CYAN}{BOLD}           │
└──────────────────────────────────────────────────────────┘{RESET}
""")

# 🔁 API CALL (UPDATED)
def get_ai_response(prompt):
    try:
        res = requests.post(
            "https://ai-terminal-server.onrender.com/ai",
            json={"input": prompt}
        )
        return res.json()
    except Exception as e:
        print(f"{RED}[!] Server Error: {e}{RESET}")
        return None

def execute_command(command):
    print(f"{YELLOW}[*] Running: {BOLD}{command}{RESET}\n")

    try:
        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )

        for line in process.stdout:
            print(line, end="")

        process.wait()

        if process.returncode == 0:
            print(f"\n{GREEN}[+] Success{RESET}")
        else:
            print(f"\n{RED}[!] Failed (Exit Code: {process.returncode}){RESET}")

    except Exception as e:
        print(f"{RED}[!] Execution error: {e}{RESET}")

def main():
    print_banner()

    while True:
        try:
            print(f"{GREEN}┌──({BOLD}root㉿kali{RESET}{GREEN})-[{CYAN}~{GREEN}]")
            user_input = input(f"└─{BOLD}${RESET} ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["exit", "quit", "clear"]:
                if user_input.lower() == "clear":
                    os.system("clear")
                    print_banner()
                    continue
                break

            print(f"{BLUE}[~] Thinking step-by-step...{RESET}")

            result = get_ai_response(user_input)

            # 🔍 DEBUG (optional)
            print("DEBUG:", result)

            if not result:
                print(f"{RED}[!] No response from server{RESET}")
                continue

            command = result.get("command")

            if not command:
                print(f"{RED}[!] No command received{RESET}")
                continue

            execute_command(command)

            print("")

        except KeyboardInterrupt:
            print(f"\n{YELLOW}[!] Use 'exit' to quit{RESET}")
        except Exception as e:
            print(f"{RED}[!] Error: {e}{RESET}")

    print(f"{CYAN}Session ended{RESET}")

if __name__ == "__main__":
    main()
