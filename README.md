# Music Playlist Project

This project is a Python program that uses linked-list data structures to manage songs in a playlist. It demonstrates how different types of linked lists can be implemented and used to perform playlist operations.

Three linked-list implementations are included:

- Singly Linked List
- Doubly Linked List
- Circular Linked List

Each implementation supports adding, inserting, removing, searching, displaying, and reversing songs in a playlist. They also support navigation between songs and calculating the total playlist duration.

## Project Structure

Music_Playlist_Project/
│
├── song.py
├── singly_linked_list.py
├── doubly_linked_list.py
├── circular_linked_list.py
├── main.py
├── test_playlist.py
├── README.md
└── .gitignore


## Requirements

- Python 3.x
- No external libraries are required.

## Running the Project

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the demonstration:


`python3 main.py`


## Running the Tests

To execute the automated tests, run:

`python3 -m unittest discover -s . -p "test_*.py"`


The test suite completed successfully with 88 passing tests.

## Key Features

- Add songs to a playlist.
- Insert songs at a specified position.
- Remove songs using their IDs.
- Search for songs by title.
- Navigate between songs.
- Display playlist contents.
- Calculate the total playlist duration.
- Reverse the playlist.
- Handle edge cases, including empty and single-song playlists.
- Prevent duplicate song IDs.

## Author

Music Playlist Project – Data Structures and Algorithms Project.
