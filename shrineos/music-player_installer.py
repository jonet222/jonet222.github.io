from pathlib import Path
shrineos_path = Path(__file__).resolve().parent.parent / "ShrineOS" / "shrineos.py"
with open(shrineos_path, "r") as file:
    code = file.read()
lines = code.splitlines(keepends=True)
for i, line in enumerate(lines):
    if "#Functions axiom start" in line:
        cursor = i + 1
        while cursor < len(lines):
            if "#Functions axiom end" in lines[cursor]:
                break
            cursor += 1
        lines.insert(cursor, 'def music_player():\n    clear()\n    banner()\n    print()\n    print("Choose a song:")\n    for i in range(len(os.listdir("music"))):\n        print(f"{i+1}) {os.listdir("music")[i]}")\n        music_numbers[i+1] = os.listdir("music")[i]\n    print(f"{i+2}) Go Back")\n    a = input(">> ")\n    if a == str(i+2):\n        programs()\n    found = False\n    for i in range(len(os.listdir("music"))):\n        if a == str(i+1):\n            print("Choose volume: ")\n            print("10: Loud")\n            print("...")\n            print("0: Normal")\n            print("...")\n            print("-10: Quiet")\n            b = input(">> ")\n            b = int(b)\n            a = int(a)\n            song = AudioSegment.from_mp3("music/" + music_numbers[a])\n            print(song.duration_seconds)\n            the_song = song + b\n            clear()\n            banner()\n            print()\n            print(f"Playing: {music_numbers[a]}")\n            print()\n            play(the_song)\n    if not found:\n        music_player()\n')
    
    if "#Print options axiom start" in line:
        cursor = i + 1
        while cursor < len(lines):
            if "#Print options axiom end" in lines[cursor]:
                break
            cursor += 1
        lines.insert(cursor, '    print("Music Player")\n')

    if "#Options axiom start" in line:
        cursor = i + 1
        while cursor < len(lines):
            if "#Options axiom end" in lines[cursor]:
                break
            cursor += 1
        lines.insert(cursor, '    elif a == "Music Player":\n        music_player()\n')
    if "#Import axiom start" in line:
        cursor = i + 1
        while cursor < len(lines):
            if "#Import axiom end" in lines[cursor]:
                break
            cursor += 1
        lines.insert(cursor, 'from pydub import AudioSegment\nfrom pydub.playback import play\nmusic_numbers = {}\n')


code = "".join(lines)
with open(shrineos_path, "w") as file:
    file.write(code)

"""
def music_player():
    clear()
    banner()
    print()
    print("Choose a song:")
    for i in range(len(os.listdir("music"))):
        print(f"{i+1}) {os.listdir("music")[i]}")
        music_numbers[i+1] = os.listdir("music")[i]
    print(f"{i+2}) Go Back")
    a = input(">> ")
    if a == "4":
        programs()
    found = False
    for i in range(len(os.listdir("music"))):
        if a == str(i+1):
            print("Choose volume: ")
            print("10: Loud")
            print("...")
            print("0: Normal")
            print("...")
            print("-10: Quiet")
            b = input(">> ")
            b = int(b)
            a = int(a)
            song = AudioSegment.from_mp3("music/" + music_numbers[a])
            print(song.duration_seconds)
            the_song = song + b
            clear()
            banner()
            print()
            print(f"Playing: {music_numbers[a]}")
            print()
            play(the_song)
    if not found:
        music_player()
"""
