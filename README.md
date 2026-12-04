# Music Playlist Engine

This project is a Python program that uses linked-list data structures to manage songs in a playlist. It demonstrates how different types of linked lists can be implemented and used to perform playlist operations.

Three linked-list implementations are included:

- Singly Linked List
- Doubly Linked List
- Circular Linked List

Each implementation supports adding, inserting, removing, searching, displaying, and reversing songs in a playlist. They also support navigation between songs and calculating the total playlist duration.

## Project Structure
Music_Playlist_Engine/
│
├── song.py
├── singly_linked_list.py
├── doubly_linked_list.py
├── circular_linked_list.py
├── main.py
├── test_playlist.py
├── README.md
├── report.pdf
└── .gitignore


## Requirements

- Python 3.x
- No external libraries are required.

## Running the Project

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the demonstration:


`python3 main.py`

## Selecting a Playlist Demonstration

The `main.py` file contains three demonstration functions, one for each linked-list implementation.

To choose which implementation to demonstrate, change the function call at the bottom of `main.py`:

- `test_singly_playlist()` – Runs the Singly Linked List demonstration.
- `test_doubly_playlist()` – Runs the Doubly Linked List demonstration.
- `test_circular_playlist()` – Runs the Circular Linked List demonstration.

Only one function call should be active at a time. The selected demonstration can then be executed using:

`python3 main.py`


## Running the Tests

To execute the automated tests, run:

`python3 -m unittest discover -s . -p "test_*.py"`

Test Results: 88 tests passed successfully.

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

Music Playlist Engine – Data Structures and Algorithms Project.
