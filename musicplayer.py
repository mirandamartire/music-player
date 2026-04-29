import flet as ft
import flet_audio as fta

def main(page: ft.Page):
    page.title = "Music Player"
    page.window_width = 400
    page.window_height = 550

    songs = [
    {"title": "She Will Be Loved", "artist": "Maroon 5", "album": "Songs About Jane", "file": "audio/shewillbeloved.mp3"},
    {"title": "Nutshell", "artist": "Alice in Chains", "album": "Jar of Flies", "file": "audio/nutshell.mp3"},
    {"title": "Perdóname", "artist": "Gilberto Santa Rosa", "album": "Romántico", "file": "audio/perdoname.mp3"},
    {"title": "Fuera del Mercado", "artist": "Danny Ocean", "album": "Dannocean", "file": "audio/fueradelmercado.mp3"},
    {"title": "Por Si Mañana", "artist": "Omar Courtz", "album": "Single", "file": "audio/porsimanananoestoy.mp3"},
]

    current_index = 0

    audio = fta.Audio(src="assets/shewillbeloved.mp3")
    

    title_text = ft.Text(size=20, weight="bold")
    artist_text = ft.Text()
    album_text = ft.Text()

    def update_song_info():
        song = songs[current_index]
        title_text.value = f"Title: {song['title']}"
        artist_text.value = f"Artist: {song['artist']}"
        album_text.value = f"Album: {song['album']}"
        page.update()


    async def play_audio(e):
        await audio.play()

    async def pause_audio(e):
        await audio.pause()

    async def next_song(e):
        nonlocal current_index
        current_index = (current_index + 1) % len(songs)
        audio.src = songs[current_index]["file"]
        update_song_info()
        await audio.play()

    async def prev_song(e):
        nonlocal current_index
        current_index = (current_index - 1) % len(songs)
        audio.src = songs[current_index]["file"]
        update_song_info()
        await audio.play()

    def change_volume(e):
        audio.volume = volume_slider.value
        page.update()

    volume_slider = ft.Slider(min=0, max=1, value=1, on_change=change_volume)

    play_button = ft.ElevatedButton("Play", on_click=play_audio)
    pause_button = ft.ElevatedButton("Pause", on_click=pause_audio)
    next_button = ft.ElevatedButton("Next", on_click=next_song)
    prev_button = ft.ElevatedButton("Previous", on_click=prev_song)

    update_song_info()

    page.add(
        ft.Column(
            [
                title_text,
                artist_text,
                album_text,
                ft.Row([prev_button, play_button, pause_button, next_button], alignment="center"),
                ft.Text("Volume"),
                volume_slider,
            ],
            alignment="center",
            horizontal_alignment="center"
        )
    )

ft.run(main=main,assets_dir="Assets")