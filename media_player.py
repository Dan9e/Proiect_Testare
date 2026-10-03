from tkinter import filedialog, Tk ,Menu, Listbox, Button, Frame, PhotoImage, END
import pygame
import requests
import os

app=Tk()
app.title("Crazy Music Player")
app.geometry("500x300")
app_icon= PhotoImage(file="n3.png")
app.iconphoto(False, app_icon)

pygame.mixer.init()

SONG_END_EVENT=pygame.USEREVENT+1
pygame.mixer.music.set_endevent(SONG_END_EVENT)

menu_bar=Menu(app)
app.config(menu=menu_bar)

playlist= []
current_song= ""
is_paused=False

def load_music():
    global current_song
    app.directory=filedialog.askdirectory()

    playlist.clear()
    song_listbox.delete(0, END)

    for file in os.listdir(app.directory):
        name, ext = os.path.splitext(file)
        if ext == '.mp3':
            playlist.append(file)

    for song in playlist:
        song_listbox.insert("end", song)

    if playlist:
        song_listbox.selection_set(0)
        current_song=playlist[song_listbox.curselection()[0]]

def play_music(event=None):
    global current_song, is_paused
    if not playlist:
        return

    current_selection=song_listbox.curselection()
    if current_selection:
        current_song=playlist[current_selection[0]]

    if not is_paused:
        pygame.mixer.music.load(os.path.join(app.directory, current_song))
        pygame.mixer.music.play()
    else:
        pygame.mixer.music.unpause()
        is_paused=False

def pause_music():
    global is_paused
    if not playlist:
        return
    pygame.mixer.music.pause()
    is_paused=True

add_songs_menu=Menu(menu_bar, tearoff=False)
add_songs_menu.add_command(label="Select Folder", command=load_music)
menu_bar.add_cascade(label="Add Songs", menu=add_songs_menu)

song_listbox=Listbox(app, bg="green", fg="white", width=1000, height=13)
song_listbox.pack()

song_listbox.bind("<<ListboxSelect>>", play_music)

play_button_image=PhotoImage(file='play.png')
pause_button_image=PhotoImage(file='pause.png')

control_frame=Frame(app)
control_frame.pack()

play_button=Button(control_frame, image=play_button_image, borderwidth=0, command=play_music)
pause_button=Button(control_frame, image=pause_button_image, borderwidth=0, command=pause_music)

play_button.grid(row=0, column=1, padx=5)
pause_button.grid(row=0, column=2, padx=5)

app.mainloop()
