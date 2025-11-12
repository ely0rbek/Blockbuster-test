import spotipy
import json
from spotipy.oauth2 import SpotifyClientCredentials

from spotipy.oauth2 import SpotifyOAuth
import pandas as pd
import time


# sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
#     client_id="f68266bfcaff4a878ddcad2f0cca718a",
#     client_secret="1d3d1f0f6cfd4148afaa511517301b29"
# ))



sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="f68266bfcaff4a878ddcad2f0cca718a",
    client_secret="1d3d1f0f6cfd4148afaa511517301b29",
    redirect_uri="http://127.0.0.1:9090/callback",
    scope="user-library-read"
))

all_features = []
results_80s = sp.search(q='year:2020-2024', type='track', limit=50)

# Har bir trekdan ID ni olish
tracks = results_80s['tracks']['items']  # to‘g‘ri joy
track_ids = [track['id'] for track in tracks if track['id'] is not None]

# print(len(tracks))

for i in range(0, len(track_ids), 100):
    batch = track_ids[i:i+100]  # 100 tadan bo‘lib yuborish
    features = sp.audio_features(batch)
    all_features.extend(features)
    time.sleep(0.2)  # API limitiga tushmaslik uchun ozgina kutish

df = pd.DataFrame(all_features)
print(df.head())





# track = sp.search(q='Thriller Michael Jackson', type='track', limit=1)
# print(track['tracks']['items'][0].keys())

# print(sp.audio_features())

# results_80s = sp.search(q='year:1980-1989', type='track', limit=50)
# results_2020s = sp.search(q='year:2020-2024', type='track', limit=50)

# results = sp.search(q='year:1980-1989', type='track', limit=50)
# track_ids = [t['id'] for t in results['tracks']['items'] if t['id'] is not None]

# print(sp.audio_features(track_ids))

# with open("musics_80s.json",'w') as f:
#     # musics=results_80s['tracks']['items'][4]
#     json.dump(track_ids,f,indent=4)

# print(results_80s['tracks']['items'][0])
