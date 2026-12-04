
from song import Song


class Node:
    def __init__(self, song):
        self.song = song
        self.next = None


class CircularLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def _get_size(self):
        if self.head is None:
            return 0

        count = 1
        current_node = self.head.next

        while current_node is not self.head:
            count += 1
            current_node = current_node.next

        return count

    def _check_duplicate(self, song):
        if self.head is None:
            return

        current_node = self.head

        while True:
            if current_node.song.song_id == song.song_id:
                raise ValueError("A song with this ID already exists.")

            current_node = current_node.next

            if current_node is self.head:
                break

    def add_song(self, song):
        if not isinstance(song, Song):
            raise TypeError("A Song object is required.")

        self._check_duplicate(song)

        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
            self.current = new_node

        else:
            new_node.next = self.head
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

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
            self.current = new_node

        elif position == 0:
            new_node.next = self.head
            self.tail.next = new_node
            self.head = new_node

        else:
            previous_node = self.head
            count = 0

            while count < position - 1:
                previous_node = previous_node.next
                count += 1

            new_node.next = previous_node.next
            previous_node.next = new_node

            if position == size:
                self.tail = new_node

    def remove_song(self, song_id):
        if self.head is None:
            print("The playlist is empty.")
            return False

        current_node = self.head
        previous_node = self.tail

        while True:

            if current_node.song.song_id == song_id:

                if self.head is self.tail:
                    self.head = None
                    self.tail = None
                    self.current = None

                else:
                    next_node = current_node.next

                    if self.current is current_node:
                        self.current = next_node

                    if current_node is self.head:
                        self.head = next_node
                        self.tail.next = self.head

                    elif current_node is self.tail:
                        previous_node.next = self.head
                        self.tail = previous_node

                    else:
                        previous_node.next = next_node

                current_node.next = None

                return True

            previous_node = current_node
            current_node = current_node.next

            if current_node is self.head:
                break

        print(f"Song with ID {song_id} was not found.")
        return False

    def search_song(self, title):
        if not isinstance(title, str):
            raise TypeError("Search title must be a string.")

        matches = []

        if self.head is None:
            return matches

        current_node = self.head

        while True:

            if current_node.song.title.casefold() == title.casefold():
                matches.append(current_node.song)

            current_node = current_node.next

            if current_node is self.head:
                break

        return matches

    def current_song(self):
        if self.current is None:
            return None

        return self.current.song

    def next_song(self):
        if self.current is None:
            print("The playlist is empty.")
            return None

        self.current = self.current.next

        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("The playlist is empty.")
            return

        current_node = self.head
        position = 0

        while True:

            marker = " <-- CURRENT" if current_node is self.current else ""

            print(f"{position}. {current_node.song}{marker}")

            current_node = current_node.next
            position += 1

            if current_node is self.head:
                break

    def total_duration(self):
        total = 0

        if self.head is None:
            return total

        current_node = self.head

        while True:

            total += current_node.song.duration_seconds

            current_node = current_node.next

            if current_node is self.head:
                break

        return total

    def reverse_playlist(self):
        if self.head is None or self.head is self.tail:
            return

        previous_node = self.tail
        current_node = self.head

        while current_node is not self.tail:

            next_node = current_node.next

            current_node.next = previous_node

            previous_node = current_node
            current_node = next_node

        self.tail.next = previous_node

        old_head = self.head

        self.head = self.tail
        self.tail = old_head

