from song import Song
from singly_linked_list import SinglyLinkedList

playlist = SinglyLinkedList()

song_a = Song(101, "Song A", "Artist A", "Album A", 180)
song_b = Song(102, "Song B", "Artist B", "Album B", 240)

# to test the add_song method also the duplication id check
playlist.add_song(song_a)
playlist.add_song(song_b)
song_c = Song(103, "Song C", "Artist C", "Album C", 200)
playlist.add_song(song_c) 

print("Head:", playlist.head.song.title)
print("Tail:", playlist.tail.song.title)
print("Current:", playlist.current.song.title)

# to test the display playlist method
print("\nPlaylist:")
playlist.display_playlist()

# to test the search_song method
print("\nSearch results:")
matches = playlist.search_song("Song A")

for song in matches:
    print(song.title)
    
# to test current_song
print("\nCurrently selected song:")
selected_song = playlist.current_song()

if selected_song is not None:
    print(selected_song.title)
else:
    print("No song selected")

#  Test next_song
print("\nTesting next_song():")

next_selected = playlist.next_song()
print("After moving once:", next_selected.title)

next_selected = playlist.next_song()
print("After moving twice:", next_selected.title)

next_selected = playlist.next_song()

if next_selected is None:
    print("Reached the end of the playlist.")

print("Current song:", playlist.current_song().title)