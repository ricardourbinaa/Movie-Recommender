
import tkinter as tk
from main import recommend, get_movie_poster
from PIL import Image, ImageTk
import requests
from io import BytesIO


# colors
BG = "#141421"
CARD = "#202033"
ACCENT = "#8065F7"
TEXT = "#FFFFFF"
MUTED = "#A5A5B8"
ENTRY_BG = "#292940"


# main window
root = tk.Tk()
root.title("Movie Recommender")
root.geometry("800x600")
root.resizable(False, False)
root.configure(bg=BG)


# heading
title_label = tk.Label(
    root,
    text="Movie Recommender",
    font=("Arial", 26, "bold"),
    bg=BG,
    fg=TEXT
)
title_label.pack(pady=(35, 5))

subtitle = tk.Label(
    root,
    text="Using machine learning to find movies similar to your favorites.",
    font=("Arial", 11),
    bg=BG,
    fg=MUTED
)
subtitle.pack(pady=(0, 25))


# search section
search_frame = tk.Frame(root, bg=BG)
search_frame.pack(pady=5)

movie_entry = tk.Entry(
    search_frame,
    width=45,
    font=("Arial", 12),
    bg=ENTRY_BG,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat",
    bd=0
)
movie_entry.pack(ipady=12, padx=5)


# results section
results_frame = tk.Frame(
    root,
    bg=CARD,
    padx=20,
    pady=15
)
results_frame.pack(fill="both", expand=True, padx=35, pady=25)

results_title = tk.Label(
    results_frame,
    text="YOUR RECOMMENDATIONS",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=MUTED
)
results_title.pack(anchor="w", pady=(0, 12))


# side by side content
content_frame = tk.Frame(results_frame, bg=CARD)
content_frame.pack(fill="both", expand=True)


# left side recommendation list
list_frame = tk.Frame(content_frame, bg=CARD)
list_frame.pack(side="left", fill="both", expand=True, padx=(0, 15))

result_list = tk.Listbox(
    list_frame,
    height=7,
    font=("Arial", 11),
    bg=CARD,
    fg=TEXT,
    selectbackground=ACCENT,
    selectforeground=TEXT,
    relief="flat",
    bd=0,
    highlightthickness=0,
    activestyle="none"
)
result_list.pack(side="left", fill="both", expand=True)


# right side movie poster
poster_frame = tk.Frame(content_frame, bg=CARD, width=190)
poster_frame.pack(side="right", fill="y")
poster_frame.pack_propagate(False)

poster_title = tk.Label(
    poster_frame,
    text="TOP RECOMMENDATION",
    font=("Arial", 9, "bold"),
    bg=CARD,
    fg=MUTED
)
poster_title.pack(pady=(0, 8))

poster_name = tk.Label(
    poster_frame,
    text="",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=TEXT,
    wraplength=160,
    justify="center"
)
poster_name.pack(pady=(0, 10))

poster_label = tk.Label(
    poster_frame,
    text="Movie poster will appear here",
    bg=CARD,
    fg=MUTED,
    font=("Arial", 9),
    wraplength=150
)
poster_label.pack(expand=True, pady=(0, 5))


# keep a reference
poster_image = None


# recommendation function
def get_recommendations():
    global poster_image

    movie_title = movie_entry.get().strip()

    # clear previous results
    poster_name.config(text="")
    result_list.delete(0, tk.END)
    poster_label.config(
        image="",
        text="Movie poster will appear here"
    )
    poster_image = None

    # check for empty input
    if not movie_title:
        result_list.insert(tk.END, "Please enter a movie title.")
        return

    # get recommendations
    recommendations = recommend(movie_title)

    if not recommendations:
        result_list.insert(
            tk.END,
            "Movie not found. Try another title."
        )
        return

    # display ranked recommendations
    for rank, movie in enumerate(recommendations, start=1):
        result_list.insert(
            tk.END,
            f"   {rank}.  {movie['title']}"
        )

    # get highest-ranked recommendation
    top_movie = recommendations[0]
    poster_name.config(text=top_movie["title"])

    # retrieve poster URL
    poster_url = get_movie_poster(top_movie["movie_id"])

    if poster_url:
        # download poster
        response = requests.get(poster_url)
        response.raise_for_status()

        # convert downloaded data into an image
        image_data = BytesIO(response.content)
        image = Image.open(image_data)

        # resize poster
        image = image.resize((135, 203))

        # convert for tkinter
        poster_image = ImageTk.PhotoImage(image)

        # display poster
        poster_label.config(
            image=poster_image,
            text=""
        )
    else:
        poster_label.config(text="Poster unavailable")


# button
recommend_button = tk.Button(
    root,
    text="Find Recommendations",
    command=get_recommendations,
    font=("Arial", 11, "bold"),
    bg=ACCENT,
    fg=TEXT,
    activebackground="#6B50E8",
    activeforeground=TEXT,
    relief="flat",
    cursor="hand2",
    bd=0
)
recommend_button.pack(ipadx=25, ipady=10)


# enter key also searches
movie_entry.bind(
    "<Return>",
    lambda event: get_recommendations()
)


# run application
root.mainloop()
