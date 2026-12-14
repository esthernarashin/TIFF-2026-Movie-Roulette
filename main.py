
from tkinter import *
import random

# Movie list
movies = [
    {
        "title": "Being Heumann",
        "director": "Sian Heder",
        "year": 2026,
        "genres": ["Drama", "Biography"],
        "section": "Gala Presentation",
        "poster": "posters/being_heumann.png"
    },
    {
        "title": "Prima Facie",
        "director": "Susanna White",
        "year": 2026,
        "genres": ["Drama"],
        "section": "Gala Presentation",
        "poster": "posters/prima_facie.png"
    },
    {
        "title": "The Assassin(s)",
        "director": "Hur Jin-ho",
        "year": 2026,
        "genres": ["Thriller", "Crime"],
        "section": "Gala Presentation",
        "poster": "posters/the_assassins.png"
    },
    {
        "title": "Misty Green",
        "director": "Chris Rock",
        "year": 2026,
        "genres": ["Drama"],
        "section": "Gala Presentation",
        "poster": "posters/misty_green.png"
    },
    {
        "title": "I Play Rocky",
        "director": "Peter Farrelly",
        "year": 2026,
        "genres": ["Drama", "Biography"],
        "section": "Gala Presentation",
        "poster": "posters/i_play_rocky.png"
    },
    {
        "title": "Evil Genius",
        "director": "Courteney Cox",
        "year": 2026,
        "genres": ["Crime", "Drama"],
        "section": "Gala Presentation",
        "poster": "posters/evil_genius.png"
    },
    {
        "title": "Tenzing",
        "director": "Jennifer Peedom",
        "year": 2026,
        "genres": ["Biography", "Adventure"],
        "section": "Gala Presentation",
        "poster": "posters/tenzing.png"
    },
    {
        "title": "A Long Winter",
        "director": "Andrew Haigh",
        "year": 2026,
        "genres": ["Drama"],
        "section": "Special Presentations",
        "poster": "posters/a_long_winter.png"
    },
    {
        "title": "All of a Sudden",
        "director": "Ryusuke Hamaguchi",
        "year": 2026,
        "genres": ["Drama"],
        "section": "Special Presentations",
        "poster": "posters/all_of_a_sudden.png"
    },
    {
        "title": "Look Back",
        "director": "Hirokazu Kore-eda",
        "year": 2026,
        "genres": ["Animation", "Drama"],
        "section": "Special Presentations",
        "poster": "posters/look_back.png"
    },
    {
        "title": "Possible Love",
        "director": "Lee Chang-dong",
        "year": 2026,
        "genres": ["Drama", "Romance"],
        "section": "Special Presentations",
        "poster": "posters/possible_love.png"
    },
    {
        "title": "Paradise Lost",
        "director": "Yeon Sang-ho",
        "year": 2026,
        "genres": ["Thriller", "Mystery"],
        "section": "Special Presentations",
        "poster": "posters/paradise_lost.png"
    },
    {
        "title": "Bad Lieutenant: Tokyo",
        "director": "Takashi Miike",
        "year": 2026,
        "genres": ["Crime", "Thriller"],
        "section": "Special Presentations",
        "poster": "posters/bad_lieutenant_tokyo.png"
    },
    {
        "title": "Ink",
        "director": "Danny Boyle",
        "year": 2026,
        "genres": ["Drama", "Thriller"],
        "section": "Special Presentations",
        "poster": "posters/ink.png"
    },
    {
        "title": "Fjord",
        "director": "Cristian Mungiu",
        "year": 2026,
        "genres": ["Drama"],
        "section": "Special Presentations",
        "poster": "posters/fjord.png"
    },
    {
        "title": "The Only Living Pickpocket in New York",
        "director": "Noah Segan",
        "year": 2026,
        "genres": ["Crime", "Comedy"],
        "section": "Gala Presentation",
        "poster": "posters/the_only_living_pickpocket.png"
    }
]


# Genre list
genres = [
    "Drama",
    "Comedy",
    "Thriller",
    "Crime",
    "Romance",
    "Mystery",
    "Biography",
    "Adventure",
    "Animation"
]


# Find movies based on selected genre
def findMovies(selectedGenre):

    matchingMovies = []

    for movie in movies:

        if selectedGenre in movie["genres"]:
            matchingMovies.append(movie)

    return matchingMovies


class TIFF2026:

    def __init__(self):

        window = Tk()
        window.title("TIFF 2026")
        window.geometry("500x750")
        window.resizable(False,False)
        window.configure(bg="white")

        # Create header
        header = Frame(window, bg="black", height=100)
        header.pack(fill=X)

        titleLabel = Label(
            header,
            text="TIFF 2026",
            font=("Arial", 28, "bold"),
            fg="white",
            bg="black"
        )
        titleLabel.pack(pady=25)

        # Create genre selection
        selectionFrame = Frame(window, bg="white")
        selectionFrame.pack(pady=15)

        self.selectedGenre = StringVar()
        self.selectedGenre.set("Select Genre")

        comboBox = OptionMenu(
            selectionFrame,
            self.selectedGenre,
            *genres,
            command=self.processSelection
        )

        comboBox.config(
            font=("Arial", 12),
            width=20,
            bg="white"
        )

        comboBox.pack(pady=5)
               # Recommend Me Button
        recommendButton = Label(
            selectionFrame,
            text="RECOMMEND ME",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#E21C40",
            width=22,
            height=2,
            cursor="hand2"
        )

        recommendButton.pack(pady=10)

        recommendButton.bind(
            "<Button-1>",
            lambda event: self.recommendMovie()
        )

        # Create PhotoImage objects
        self.posterImages = {}

        for movie in movies:

            try:
                image = PhotoImage(file=movie["poster"])

                # Resize image
                resize = 1

                while image.width() / resize > 220 or image.height() / resize > 280:
                    resize = resize + 1

                image = image.subsample(resize, resize)

                self.posterImages[movie["title"]] = image

            except TclError:
                print("Image not found:", movie["poster"])

        # Create a canvas to display image
        self.canvas = Canvas(
            window,
            width=220,
            height=280,
            bg="white",
            highlightthickness=0
        )

        self.canvas.pack(pady=(40,10))

        # Create movie title label
        self.movieTitleLabel = Label(
            window,
            text="",
            font=("Arial", 18, "bold"),
            fg="black",
            bg="white",
            wraplength=420
        )

        self.movieTitleLabel.pack(pady=(20,5))

        # Create movie information label
        self.movieInfoLabel = Label(
            window,
            text="",
            font=("Arial", 11),
            fg="black",
            bg="white",
            justify=CENTER
        )

        self.movieInfoLabel.pack(pady=(10,5))

        window.mainloop()

    # Process genre selection
    def processSelection(self, selectedItem):

        self.selectedGenre.set(selectedItem)

    # Display movie poster
    def displayPoster(self, selectedMovie):

        self.canvas.delete("image")

        movieTitle = selectedMovie["title"]

        if movieTitle in self.posterImages:

            self.canvas.create_image(
                110,
                140,
                image=self.posterImages[movieTitle],
                tag="image"
            )

        else:

            self.canvas.create_text(
                110,
                140,
                text="Poster not available",
                fill="gray",
                font=("Arial", 12),
                tag="image"
            )

    # Recommend a movie
    def recommendMovie(self):

        selectedGenre = self.selectedGenre.get()

        if selectedGenre == "Select Genre":

            self.movieTitleLabel.config(
                text="Please select a genre first."
            )

            self.movieInfoLabel.config(text="")
            self.canvas.delete("image")

            return

        matchingMovies = findMovies(selectedGenre)

        if len(matchingMovies) > 0:

            selectedMovie = random.choice(matchingMovies)

            # Display movie poster
            self.displayPoster(selectedMovie)

            # Display movie title
            self.movieTitleLabel.config(
                text=selectedMovie["title"]
            )

            # Display movie information
            information = (
                "Director: " + selectedMovie["director"] +
                "\nYear: " + str(selectedMovie["year"]) +
                "\nGenre: " + ", ".join(selectedMovie["genres"]) +
                "\nSection: " + selectedMovie["section"]
            )

            self.movieInfoLabel.config(text=information)


TIFF2026()
