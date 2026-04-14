from fastapi import FastAPI

app = FastAPI()

songs = []

@app.post("/songs")
def add_song(song: dict):
    songs.append(song)
    return {"message": "Song added", "song": song}

@app.get("/songs")
def get_songs():
    return songs