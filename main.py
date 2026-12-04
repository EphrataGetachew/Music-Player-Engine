
from song import Song
from singly_linked_list import SinglyLinkedList
from doubly_linked_list import DoublyLinkedList
from circular_linked_list import CircularLinkedList

def test_singly_playlist():




    song1 = Song(1, "Sew Mehone", "Aster Aweke", "Sugar", 441)
    song2 = Song(2, "Yene Hasab", "Girma Negash", "Mnew Teleyeshgn", 227)
    song3 = Song(3, "Amsalu", "Tilahun Gessesse", "Andand Negeroch", 319)


    playlist = SinglyLinkedList()



    print("\n--- ADD SONGS ---")

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.display_playlist()



    print("\n--- CURRENT SONG ---")

    print(playlist.current_song())



    print("\n--- NEXT SONG ---")

    print("Next:", playlist.next_song())



    print("\n--- SEARCH SONG ---")

    results = playlist.search_song("yene hasab")

    for song in results:
        print(song)



    print("\n--- INSERT SONG ---")

    song4 = Song(4, "Example Song", "Example Artist", "Example Album", 180)

    playlist.insert_song(1, song4)

    playlist.display_playlist()



    print("\n--- TOTAL DURATION ---")

    print("Total:", playlist.total_duration(), "seconds")



    print("\n--- REMOVE SONG ---")

    playlist.remove_song(4)

    playlist.display_playlist()



    print("\n--- REVERSE PLAYLIST ---")

    playlist.reverse_playlist()

    playlist.display_playlist()



    print("\n--- NAVIGATION TO THE END ---")

    while playlist.next_song() is not None:
        print("Current:", playlist.current_song())

    print("Final current song:", playlist.current_song())


    print("\n--- TEST DELETING CURRENT SONG ---")

    playlist.remove_song(2)

    playlist.display_playlist()

    print("Current song:", playlist.current_song())

    print("\n--- TEST DELETING CURRENT LAST SONG ---")

    playlist.remove_song(1)

    playlist.display_playlist()

    print("Current song:", playlist.current_song())

    print("\n--- TEST DELETING ONLY SONG ---")

    playlist.remove_song(3)

    print("Head:", playlist.head)
    print("Tail:", playlist.tail)
    print("Current:", playlist.current)

    playlist.display_playlist()

    print("\n--- TEST INSERTION AT BEGINNING ---")

    playlist.insert_song(0, song1)

    playlist.display_playlist()


    print("\n--- TEST INSERTION AT END ---")

    playlist.insert_song(1, song2)

    playlist.display_playlist()

    print("\n--- TEST DUPLICATE SONG ID ---")

    duplicate_song = Song(
        1,
        "Another Song",
        "Another Artist",
        "Another Album",
        200
    )

    try:
        playlist.add_song(duplicate_song)

    except ValueError as error:
        print("Error:", error)

    playlist.display_playlist()

    print("\n--- TEST INVALID INSERTION POSITION ---")

    try:
        playlist.insert_song(5, song3)

    except IndexError as error:
        print("Error:", error)

    playlist.display_playlist()
    
def test_doubly_playlist():

    song1 = Song(1, "Sew Mehone", "Aster Aweke", "Sugar", 441)
    song2 = Song(2, "Yene Hasab", "Girma Negash", "Mnew Teleyeshgn", 227)
    song3 = Song(3, "Amsalu", "Tilahun Gessesse", "Andand Negeroch", 319)

    playlist = DoublyLinkedList()

    print("\n--- DOUBLY LINKED LIST: ADD SONGS ---")

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.display_playlist()

    print("\n--- CURRENT SONG ---")
    print(playlist.current_song())

    print("\n--- NEXT SONG ---")
    print("Next:", playlist.next_song())

    print("\n--- PREVIOUS SONG ---")
    print("Previous:", playlist.previous_song())

    print("\n--- SEARCH SONG ---")
    results = playlist.search_song("yene hasab")

    for song in results:
        print(song)

    print("\n--- INSERT SONG ---")
    song4 = Song(4, "Example Song", "Example Artist", "Example Album", 180)
    playlist.insert_song(1, song4)
    playlist.display_playlist()

    print("\n--- TOTAL DURATION ---")
    print("Total:", playlist.total_duration(), "seconds")

    print("\n--- REMOVE SONG ---")
    playlist.remove_song(4)
    playlist.display_playlist()

    print("\n--- REVERSE PLAYLIST ---")
    playlist.reverse_playlist()
    playlist.display_playlist()



def test_circular_playlist():

    song1 = Song(1, "Sew Mehone", "Aster Aweke", "Sugar", 441)
    song2 = Song(2, "Yene Hasab", "Girma Negash", "Mnew Teleyeshgn", 227)
    song3 = Song(3, "Amsalu", "Tilahun Gessesse", "Andand Negeroch", 319)

    playlist = CircularLinkedList()

    print("\n--- CIRCULAR LINKED LIST: ADD SONGS ---")

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.display_playlist()

    print("\n--- CURRENT SONG ---")
    print(playlist.current_song())

    print("\n--- NEXT SONG ---")
    print("Next:", playlist.next_song())

    print("\n--- SEARCH SONG ---")
    results = playlist.search_song("yene hasab")

    for song in results:
        print(song)

    print("\n--- INSERT SONG ---")

    song4 = Song(4, "Example Song", "Example Artist", "Example Album", 180)

    playlist.insert_song(1, song4)

    playlist.display_playlist()

    print("\n--- TOTAL DURATION ---")
    print("Total:", playlist.total_duration(), "seconds")

    print("\n--- REMOVE SONG ---")

    playlist.remove_song(4)

    playlist.display_playlist()

    print("\n--- REVERSE PLAYLIST ---")

    playlist.reverse_playlist()

    playlist.display_playlist()

    print("\n--- CIRCULAR NAVIGATION ---")

    print("Current:", playlist.current_song())
    print("Next:", playlist.next_song())
    print("Next:", playlist.next_song())
    print("Next (wraps to head):", playlist.next_song())

    print("\n--- TEST CIRCULAR LINK ---")

    print("Tail points to head:", playlist.tail.next is playlist.head)

    print("\n--- TEST DELETING CURRENT SONG ---")

    playlist.remove_song(2)

    playlist.display_playlist()

    print("Current song:", playlist.current_song())

    print("\n--- TEST DUPLICATE SONG ID ---")

    duplicate_song = Song(
        1,
        "Another Song",
        "Another Artist",
        "Another Album",
        200
    )

    try:
        playlist.add_song(duplicate_song)

    except ValueError as error:
        print("Error:", error)

    playlist.display_playlist()

    print("\n--- TEST INVALID INSERTION POSITION ---")

    try:
        playlist.insert_song(5, song4)

    except IndexError as error:
        print("Error:", error)

    playlist.display_playlist()

    print("\n--- TEST DELETING ALL SONGS ---")

    playlist.remove_song(3)
    playlist.remove_song(1)

    print("Head:", playlist.head)
    print("Tail:", playlist.tail)
    print("Current:", playlist.current)

    playlist.display_playlist()


test_circular_playlist()
