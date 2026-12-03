import song


class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
    def add_song(self, song):
        current_node = self.head

        while current_node is not None:
            if current_node.song.song_id == song.song_id:
                raise ValueError("A song with this ID already exists")

            current_node = current_node.next
            
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
            return

        self.tail.next = new_node
        self.tail = new_node
    def display_playlist(self):
        current_node = self.head

        while current_node is not None:
            print(current_node.song.title)
            current_node = current_node.next
            
    def search_song(self, title):
        current_node = self.head
        results = []

        while current_node is not None:
            if current_node.song.title.lower() == title.lower():
                results.append(current_node.song)

            current_node = current_node.next

        return results 
    def current_song(self):
        if self.current is None:
            return None

        return self.current.song
    def next_song(self):
        if self.current is None:
            return None

        if self.current.next is None:
            return None

        self.current = self.current.next
        return self.current.song       
