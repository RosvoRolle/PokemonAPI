import requests
import tkinter as tk

from PIL import Image, ImageTk
import requests
from io import BytesIO

def hae_pokemon(): 

    # Flavor teksti
    nimi = entry.get()

    url = f"https://pokeapi.co/api/v2/pokemon-species/{nimi}"

    res = requests.get(url)

    if res.status_code == 200:
        data = res.json()
        Description = data["flavor_text_entries"][0]["flavor_text"]
    



    # Typing
    url_pokemon = f"https://pokeapi.co/api/v2/pokemon/{nimi}"

    res2 = requests.get(url_pokemon)


    if res2.status_code == 200:
        data2 = res2.json()
        typing = [t["type"]["name"] for t in data2["types"]]
        typing = "/".join(typing).title()
        sprite_url = data2["sprites"]["front_default"]



        if sprite_url:
            kuva_data = requests.get(sprite_url).content
            img = Image.open(BytesIO(kuva_data))
            img = img.resize((600, 600))
            tk_img = ImageTk.PhotoImage(img)

            sprite_label.config(image=tk_img)
            sprite_label.kuva = tk_img




    tulos_label.config(text=f"{nimi}: : {Description} Typing: {typing}")

root = tk.Tk()
root.title("Pokemon haku")


entry = tk.Entry(root, width=30, font=("Segoe UI", 13))
entry.grid(row=2, column=0, pady=5)

btn = tk.Button(root, text="Hae Pokemon", command=hae_pokemon).grid(row=0, column = 0, pady=5)


sprite_label = tk.Label(root)
sprite_label.grid(pady=30)

tulos_label = tk.Label(root, text="", wraplength=500, justify="left", font=("Segoe UI", 20))
tulos_label.grid(pady=30)






root.mainloop()