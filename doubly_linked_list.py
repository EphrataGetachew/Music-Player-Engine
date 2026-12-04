
from song import Song


class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.previous = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    
    def _get_size(self):
        count = 0
        current_node = self.head

        while current_node is not None:
            count += 1
            current_node = current_node.next

        return count

    
    def _check_duplicate(self, song):
        current_node = self.head

        while current_node is not None:
            if current_node.song.song_id == song.song_id:
                raise ValueError("A song with this ID already exists.")

            current_node = current_node.next


    def add_song(self, song):
        if not isinstance(song, Song):
            raise TypeError("A Song object is required.")

        self._check_duplicate(song)
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node

        else:
            new_node.previous = self.tail
            self.tail.next = new_node
            self.tail = new_node

    
    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool):
            raise ValueError("Position must be an integer.")

        size = self._get_size()

        if position < 0 or position > size:
            raise IndexError("Insertion position is out of range.")

        if not isinstance(song, Song):
            raise TypeError("A Song object is required.")

        self._check_duplicate(song)
        new_node = Node(song)

        # Insert at the beginning
        if position == 0:
            new_node.next = self.head

            if self.head is not None:
                self.head.previous = new_node

            self.head = new_node

            if self.tail is None:
                self.tail = new_node
                self.current = new_node

        else:
            previous_node = self.head
            count = 0

            # Find the node before the insertion position
            while count < position - 1:
                previous_node = previous_node.next
                count += 1

            next_node = previous_node.next

            # Connect the new node in both directions
            new_node.previous = previous_node
            new_node.next = next_node

            previous_node.next = new_node

            if next_node is not None:
                next_node.previous = new_node

            else:
                self.tail = new_node

    
    def remove_song(self, song_id):
        current_node = self.head

        while current_node is not None:

            if current_node.song.song_id == song_id:

                previous_node = current_node.previous
                next_node = current_node.next

                # Update the selected song if necessary
                if self.current is current_node:
                    if next_node is not None:
                        self.current = next_node
                    else:
                        self.current = previous_node

                # Update the previous node
                if previous_node is None:
                    self.head = next_node
                else:
                    previous_node.next = next_node

                # Update the next node
                if next_node is None:
                    self.tail = previous_node
                else:
                    next_node.previous = previous_node

                # Disconnect the removed node
                current_node.next = None
                current_node.previous = None

                # Reset all references if the list is empty
                if self.head is None:
                    self.tail = None
                    self.current = None

                return True

            current_node = current_node.next

        print(f"Song with ID {song_id} was not found.")
        return False

    
    def search_song(self, title):
        if not isinstance(title, str):
            raise TypeError("Search title must be a string.")

        matches = []
        current_node = self.head

        while current_node is not None:

            if current_node.song.title.casefold() == title.casefold():
                matches.append(current_node.song)

            current_node = current_node.next

        return matches

    
    def current_song(self):
        if self.current is None:
            return None

        return self.current.song

    
    def next_song(self):
        if self.current is None:
            print("The playlist is empty.")
            return None

        if self.current.next is None:
            print("You are already at the last song.")
            return None

        self.current = self.current.next
        return self.current.song

    
    def previous_song(self):
        if self.current is None:
            print("The playlist is empty.")
            return None

        if self.current.previous is None:
            print("You are already at the first song.")
            return None

        self.current = self.current.previous
        return self.current.song

    
    def display_playlist(self):
        if self.head is None:
            print("The playlist is empty.")
            return

        current_node = self.head
        position = 0

        while current_node is not None:

            marker = " <-- CURRENT" if current_node is self.current else ""

            print(f"{position}. {current_node.song}{marker}")

            current_node = current_node.next
            position += 1

    
    def total_duration(self):
        total = 0
        current_node = self.head

        while current_node is not None:
            total += current_node.song.duration_seconds
            current_node = current_node.next

        return total

    
    def reverse_playlist(self):
        current_node = self.head

        while current_node is not None:
            next_node = current_node.next

            current_node.next = current_node.previous
            current_node.previous = next_node

            current_node = next_node

        old_head = self.head

        self.head = self.tail
        self.tail = old_head
