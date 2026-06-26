import os
import time

def clear():
    os.system("clear")

def boot():

    clear()

    logo = r"""
      ██╗ █████╗ ███╗   ███╗███████╗████████╗
      ██║██╔══██╗████╗ ████║██╔════╝╚══██╔══╝
      ██║███████║██╔████╔██║█████╗     ██║
 ██   ██║██╔══██║██║╚██╔╝██║██╔══╝     ██║
 ╚█████╔╝██║  ██║██║ ╚═╝ ██║███████╗   ██║
  ╚════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝   ╚═╝
"""

    print(logo)
    print("        🤖 JAMETS AI OS")
    print("="*45)

    modules = [
        "AI Engine",
        "Trading Engine",
        "Crypto Scanner",
        "Japanese Module",
        "Notes",
        "Calculator",
        "Database",
        "Security"
    ]

    for m in modules:
        print(f"[✓] {m}")
        time.sleep(0.3)

    print("\nSystem Ready.")
    input("\nENTER...")
