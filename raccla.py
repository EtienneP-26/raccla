"""
raccla - Text Expander
Usage personnel uniquement - Non commercial
Copyright © Etienne Pouille 2025
"""

import keyboard
import time
from collections import deque
from pathlib import Path

RACC_PATH = Path("hotkeys.txt")

def load_hotkeys() -> dict[str:str]:
    """
    Read the file hotkeys.txt and extract the data into a dict {keys: replacement_text}
    """
    expansions = {}
    if not RACC_PATH.exists():
        print(f"File {RACC_PATH} not found.")
        return expansions

    with open(RACC_PATH, "r", encoding="utf-8") as f:
        data = f.read().split("---")
        for bloc in data:
            lignes = [l.strip("\n") for l in bloc.strip().splitlines() if l.strip()]
            if len(lignes) >= 2:
                trigger = lignes[0].strip()
                texte = "\n".join(lignes[1:])
                expansions[trigger] = texte
    return expansions

EXPANSIONS = load_hotkeys()
MAX_TRIGGER_LEN = max((len(k) for k in EXPANSIONS), default=10) + 1

buffer = deque(maxlen=MAX_TRIGGER_LEN)
typing_in_progress = False
enabled = True
END_KEYS = {"space", "enter", "tab"}

def backspace(n: int):
    for _ in range(n + 1):
        time.sleep(0.01)
        keyboard.send("backspace")

def type_text(text: str):
        global typing_in_progress
        typing_in_progress = True
        try:
            for char in text:
                try:
                    time.sleep(0.01)
                    if char == '\n':
                        keyboard.send('enter')
                    elif char == '\t':
                        keyboard.send('tab')
                    elif char == '{':
                        keyboard.send('shift+4')
                    elif char == '}':
                        keyboard.send('shift+5')
                    elif char == ']':
                        keyboard.send('shift+minus')
                    elif char == '@':
                        keyboard.send('shift+2')
                    elif char == '~':
                        keyboard.send('shift+2')
                    elif char == '€':
                        keyboard.send('ctrl+alt+e')
                    elif char.isupper():
                        keyboard.send(f"shift+{char.lower()}")
                    else:
                        keyboard.write(char, delay=0.01)
                except Exception as e3:
                    print(f"Caractère ignoré: {repr(char)} - {e3}")
                    continue
        finally:
            typing_in_progress = False

def on_key(event: keyboard.KeyboardEvent):
    global buffer, enabled, EXPANSIONS, typing_in_progress

    if typing_in_progress:
        return True

    if not enabled or event.event_type != "down":
        return

    name = event.name

    if name in END_KEYS:
        token = "".join(buffer).split()[-1] if buffer else ""
        if token in EXPANSIONS:
            backspace(len(token))
            insertion = EXPANSIONS[token]
            type_text(insertion)
            if name == "space":
                keyboard.write(" ")
            elif name == "tab":
                keyboard.send("tab")
            elif name == "enter":
                keyboard.send("enter")
            buffer.clear()
            return
        else:
            buffer.clear()
            return

    if name == "backspace":
        if buffer:
            buffer.pop()
        return

    if len(name) == 1 or name in ["underscore", "minus"]:
        ch = {"underscore": "_", "minus": "-"}.get(name, name)
        buffer.append(ch)
    
def toggle_enabled():
    global enabled
    enabled = not enabled
    print(f"Text expander {'activated' if enabled else 'desactivated'}")

def quit_app():
    keyboard.unhook_all()
    exit(0)
    raise SystemExit

def main():
    global EXPANSIONS

    # import os, psutil #for test
    # p = psutil.Process(os.getpid()) #for test
    # tps = 0 #for test

    print("Charging HotKeys...")
    EXPANSIONS = load_hotkeys()
    keyboard.on_press(on_key)
    keyboard.add_hotkey("ctrl+shift+e", toggle_enabled)
    keyboard.add_hotkey("ctrl+shift+q", quit_app)
    print("raccla is ready (ctrl+shift+E ON/OFF, ctrl+shift+Q quit)")
    while True:
        # tps += 1 #for test
        # cpu = p.cpu_percent(interval=1)   # for test (in %)
        # mem = p.memory_info().rss / (1024 * 1024)  # for test (in Mo)
        # print(f"{tps}. CPU: {cpu}% | RAM: {mem:.2f} MB") #for test
        time.sleep(1)

if __name__=="__main__":
    main()
