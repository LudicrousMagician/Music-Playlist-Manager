import random


song_library = [
    {"title": "Bad Guy", "artist": "Billie Eilish"},
    {"title": "Uptown Funk", "artist": "Mark Ronson ft. Bruno Mars"},
    {"title": "Happy", "artist": "Pharrell Williams"},
    {"title": "Rolling in the Deep", "artist": "Adele"},
    {"title": "Roar", "artist": "Katy Perry"},
    {"title": "Shake It Off", "artist": "Taylor Swift"},
    {"title": "Counting Stars", "artist": "OneRepublic"},
    {"title": "Radioactive", "artist": "Imagine Dragons"},
    {"title": "Wake Me Up", "artist": "Avicii"},
    {"title": "Can't Stop the Feeling!", "artist": "Justin Timberlake"}
]

def display_library():
    print("\n🎵 Song Library:")
    for i, song in enumerate(song_library, 1):
        print(f"{i}. {song['title']} - {song['artist']}")

def filter_by_artist(artist):
    print(f"\nSongs by {artist}:")
    found = False
    for song in song_library:
        if song["artist"].lower() == artist.lower():
            print(f"- {song['title']}")
            found = True
    if not found:
        print("No songs found.")


def recursive_shuffle(songs, shuffled=None):
    if shuffled is None:
        shuffled = []
    if not songs:
        return shuffled
    index = random.randint(0, len(songs) - 1)
    shuffled.append(songs[index])
    remaining = songs[:index] + songs[index+1:]
    return recursive_shuffle(remaining, shuffled)


class SongNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class Playlist:
    def __init__(self):
        self.head = None
        self.current = None

    def add_song(self, song):
        new_node = SongNode(song)
        if not self.head:
            self.head = self.current = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
            new_node.prev = temp
        print(f"Added to playlist: {song['title']}")

    def play_current(self):
        if self.current:
            print(f"🎶 Now Playing: {self.current.song['title']} - {self.current.song['artist']}")
        else:
            print("Playlist is empty.")

    def next_song(self):
        if self.current and self.current.next:
            self.current = self.current.next
            self.play_current()
        else:
            print("No next song.")

    def prev_song(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            self.play_current()
        else:
            print("No previous song.")

    def display(self):
        temp = self.head
        print("\nPlaylist:")
        while temp:
            marker = " <= current" if temp == self.current else ""
            print(f"- {temp.song['title']} - {temp.song['artist']}{marker}")
            temp = temp.next


class Node:
    def __init__(self, song):
        self.song = song
        self.next = None

# Queue: Play Next
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, song):
        new_node = Node(song)
        if not self.rear:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        print(f"Added to Play Next: {song['title']}")

    def dequeue(self):
        if not self.front:
            print("Queue is empty.")
            return None
        song = self.front.song
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return song

    def display(self):
        temp = self.front
        print("\nPlay Next Queue:")
        if not temp:
            print("(empty)")
            return
        while temp:
            print(f"- {temp.song['title']} - {temp.song['artist']}")
            temp = temp.next


class PriorityNode:
    def __init__(self, song, priority):
        self.song = song
        self.priority = priority
        self.next = None

class PriorityQueue:
    def __init__(self):
        self.front = None

    def enqueue(self, song, priority):
        new_node = PriorityNode(song, priority)
        if not self.front or self.front.priority < priority:
            new_node.next = self.front
            self.front = new_node
        else:
            temp = self.front
            while temp.next and temp.next.priority >= priority:
                temp = temp.next
            new_node.next = temp.next
            temp.next = new_node
        print(f"Added to Party Mode: {song['title']} (priority {priority})")

    def dequeue(self):
        if not self.front:
            print("Party Queue empty.")
            return None
        song = self.front.song
        self.front = self.front.next
        return song

    def display(self):
        temp = self.front
        print("\nParty Mode Queue:")
        if not temp:
            print("(empty)")
            return
        while temp:
            print(f"- {temp.song['title']} (p={temp.priority})")
            temp = temp.next


class Stack:
    def __init__(self):
        self.top = None

    def push(self, song):
        new_node = Node(song)
        new_node.next = self.top
        self.top = new_node

    def display(self):
        temp = self.top
        print("\nListening History:")
        if not temp:
            print("(empty)")
            return
        while temp:
            print(f"- {temp.song['title']} - {temp.song['artist']}")
            temp = temp.next


playlist = Playlist()
history = Stack()
play_next = Queue()
party_mode = PriorityQueue()
now_playing = None

def choose_song():
    display_library()
    choice = input("Enter song number: ")
    if choice.isdigit() and 1 <= int(choice) <= len(song_library):
        return song_library[int(choice)-1]
    else:
        print("Invalid selection.")
        return None

def play_song(song):
    global now_playing
    now_playing = song
    history.push(song)
    print(f"\n🎶 Now Playing: {song['title']} - {song['artist']}")


def playlist_menu():
    while True:
        print("\n--- Playlist Menu ---")
        print("1. Show Playlist")
        print("2. Add Song to Playlist")
        print("3. Play Next in Playlist")
        print("4. Play Previous in Playlist")
        print("5. Back")
        choice = input("Choose: ")
        if choice == "1":
            playlist.display()
        elif choice == "2":
            song = choose_song()
            if song:
                playlist.add_song(song)
        elif choice == "3":
            playlist.next_song()
        elif choice == "4":
            playlist.prev_song()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

def queue_menu():
    while True:
        print("\n--- Play Next Menu ---")
        print("1. Show Queue")
        print("2. Add Song to Queue")
        print("3. Play Next Song from Queue")
        print("4. Back")
        choice = input("Choose: ")
        if choice == "1":
            play_next.display()
        elif choice == "2":
            song = choose_song()
            if song:
                play_next.enqueue(song)
        elif choice == "3":
            song = play_next.dequeue()
            if song:
                play_song(song)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

def party_menu():
    while True:
        print("\n--- Party Mode Menu ---")
        print("1. Show Party Queue")
        print("2. Add Song with Votes")
        print("3. Play Highest Priority Song")
        print("4. Back")
        choice = input("Choose: ")
        if choice == "1":
            party_mode.display()
        elif choice == "2":
            song = choose_song()
            if song:
                votes = input("Enter priority (higher = more votes): ")
                if votes.isdigit():
                    party_mode.enqueue(song, int(votes))
                else:
                    print("Invalid votes.")
        elif choice == "3":
            song = party_mode.dequeue()
            if song:
                play_song(song)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


def main():
    global now_playing
    while True:
        print("\n==== Music Playlist Manager ====")
        if now_playing:
            print(f"🎵 Now Playing: {now_playing['title']} - {now_playing['artist']}")
        else:
            print("🎵 Now Playing: (none)")
        print("1. View Library")
        print("2. Filter by Artist")
        print("3. Shuffle Songs")
        print("4. Playlist Menu")
        print("5. Play Next Queue")
        print("6. Party Mode")
        print("7. Listening History")
        print("8. Play a Song")
        print("9. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            display_library()
        elif choice == "2":
            artist = input("Enter artist: ")
            filter_by_artist(artist)
        elif choice == "3":
            shuffled = recursive_shuffle(song_library)
            print("\nShuffled Songs:")
            for song in shuffled:
                print(f"- {song['title']} - {song['artist']}")
        elif choice == "4":
            playlist_menu()
        elif choice == "5":
            queue_menu()
        elif choice == "6":
            party_menu()
        elif choice == "7":
            history.display()
        elif choice == "8":
            song = choose_song()
            if song:
                play_song(song)
        elif choice == "9":
            print("Exiting Music Playlist Manager...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
