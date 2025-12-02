import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from dotenv import load_dotenv

# load the .env file variables
load_dotenv()

# Get credential values
client_id = os.environ.get("CLIENT_ID")
client_secret = os.environ.get("CLIENT_SECRET")


import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
auth_manager = SpotifyClientCredentials(client_id=client_id, client_secret=client_secret)
spotify = spotipy.Spotify(auth_manager=auth_manager)

ArianaGrande="66CXWjxzNUsdJxJ2JdwvnR"
Top10=spotify.artist_top_tracks(ArianaGrande)
dicc=[]
for cancion in Top10["tracks"]:
    dicc.append({
        "Nombre": cancion["name"],
        "Duracion": round(cancion["duration_ms"]/60000,2),
        "Popularidad": cancion["popularity"],
        "Album": cancion["album"]["name"],
        "Explicit": cancion["explicit"]
    })
print(dicc)
df = pd.DataFrame(dicc)
print(df)

fig, ax=plt.subplots(figsize=(5, 5))
sns.scatterplot(data=df, x="Duracion", y="Popularidad",hue="Nombre",legend=False)
ax.set_title("Relación Duración y Popularidad")
ax.set_xlabel("Duración")
ax.set_ylabel("Popularidad")
ax.grid(True)
plt.tight_layout()
plt.show()
#Como se ve no hay relacion entre la duración y la popularidad
