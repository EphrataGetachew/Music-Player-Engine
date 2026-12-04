import unittest

from song import Song
from singly_linked_list import SinglyLinkedList
from doubly_linked_list import DoublyLinkedList
from circular_linked_list import CircularLinkedList


class PlaylistTestBase:

    playlist_class = None
    circular = False
    doubly = False

    def setUp(self):
        self.playlist = self.playlist_class()

        self.song1 = Song(1, "Sew Mehone", "Aster Aweke", "Sugar", 441)
        self.song2 = Song(2, "Yene Hasab", "Girma Negash", "Mnew Teleyeshgn", 227)
        self.song3 = Song(3, "Amsalu", "Tilahun Gessesse", "Andand Negeroch", 319)
        self.song4 = Song(4, "Example Song", "Example Artist", "Example Album", 180)

    def test_song_rejects_invalid_id(self):

        with self.assertRaises(ValueError):
            Song([], "Title", "Artist", "Album", 180)

        with self.assertRaises(ValueError):
            Song(True, "Title", "Artist", "Album", 180)

        with self.assertRaises(ValueError):
            Song(1.5, "Title", "Artist", "Album", 180)

    def test_song_rejects_invalid_duration(self):

        with self.assertRaises(ValueError):
            Song(1, "Title", "Artist", "Album", 0)

        with self.assertRaises(ValueError):
            Song(1, "Title", "Artist", "Album", -1)

        with self.assertRaises(ValueError):
            Song(1, "Title", "Artist", "Album", 1.5)

        with self.assertRaises(ValueError):
            Song(1, "Title", "Artist", "Album", True)

    def add_three_songs(self):
        self.playlist.add_song(self.song1)
        self.playlist.add_song(self.song2)
        self.playlist.add_song(self.song3)

    def get_song_ids(self):
        result = []
        node = self.playlist.head

        if node is None:
            return result

        while True:
            result.append(node.song.song_id)
            node = node.next

            if self.circular:
                if node is self.playlist.head:
                    break
            elif node is None:
                break

        return result

    def check_invariants(self):
        playlist = self.playlist

        if playlist.head is None:
            self.assertIsNone(playlist.tail)
            self.assertIsNone(playlist.current)
            return

        self.assertIsNotNone(playlist.tail)
        self.assertIsNotNone(playlist.current)

        if self.circular:
            self.assertIs(playlist.tail.next, playlist.head)
        else:
            self.assertIsNone(playlist.tail.next)

        node = playlist.head
        previous = None

        while True:
            if self.doubly:
                self.assertIs(node.previous, previous)

            previous = node
            node = node.next

            if self.circular:
                if node is playlist.head:
                    break
            elif node is None:
                break

        if self.doubly:
            self.assertIsNone(playlist.head.previous)
            self.assertIs(playlist.tail, previous)

    def test_add_songs(self):
        self.add_three_songs()

        self.assertEqual(self.get_song_ids(), [1, 2, 3])
        self.assertIs(self.playlist.current, self.playlist.head)
        self.check_invariants()

    def test_first_insertion_selects_current(self):
        self.playlist.add_song(self.song1)

        self.assertIs(self.playlist.current.song, self.song1)
        self.check_invariants()

    def test_insert_at_beginning(self):
        self.add_three_songs()

        self.playlist.insert_song(0, self.song4)

        self.assertEqual(self.get_song_ids(), [4, 1, 2, 3])
        self.assertIs(self.playlist.current.song, self.song1)
        self.check_invariants()

    def test_insert_at_beginning_preserves_selected_song_b(self):
        self.add_three_songs()

        self.playlist.next_song()
        selected = self.playlist.current

        self.playlist.insert_song(0, self.song4)

        self.assertEqual(self.get_song_ids(), [4, 1, 2, 3])
        self.assertIs(self.playlist.current, selected)
        self.assertIs(self.playlist.current.song, self.song2)
        self.check_invariants()

    def test_insert_in_middle(self):
        self.add_three_songs()

        self.playlist.insert_song(1, self.song4)

        self.assertEqual(self.get_song_ids(), [1, 4, 2, 3])
        self.assertIs(self.playlist.current.song, self.song1)
        self.check_invariants()

    def test_insert_at_end(self):
        self.add_three_songs()

        self.playlist.insert_song(3, self.song4)

        self.assertEqual(self.get_song_ids(), [1, 2, 3, 4])
        self.assertEqual(self.playlist.tail.song.song_id, 4)
        self.check_invariants()

    def test_insert_into_empty_playlist(self):
        self.playlist.insert_song(0, self.song1)

        self.assertEqual(self.get_song_ids(), [1])
        self.assertIs(self.playlist.head, self.playlist.tail)
        self.assertIs(self.playlist.current, self.playlist.head)
        self.check_invariants()

    def test_invalid_insert_positions(self):
        self.add_three_songs()

        with self.assertRaises(IndexError):
            self.playlist.insert_song(-1, self.song4)

        with self.assertRaises(IndexError):
            self.playlist.insert_song(4, self.song4)

        self.assertEqual(self.get_song_ids(), [1, 2, 3])
        self.check_invariants()

    def test_duplicate_song_id_rejected(self):
        self.add_three_songs()

        duplicate = Song(1, "Different Title", "Artist", "Album", 200)

        with self.assertRaises(ValueError):
            self.playlist.add_song(duplicate)

        self.assertEqual(self.get_song_ids(), [1, 2, 3])
        self.check_invariants()

    def test_duplicate_id_rejected_during_insertion(self):
        self.add_three_songs()

        duplicate = Song(2, "Another Title", "Artist", "Album", 200)

        with self.assertRaises(ValueError):
            self.playlist.insert_song(1, duplicate)

        self.assertEqual(self.get_song_ids(), [1, 2, 3])
        self.check_invariants()

    def test_search_case_insensitive(self):
        self.add_three_songs()

        result = self.playlist.search_song("yene hasab")

        self.assertEqual(len(result), 1)
        self.assertIs(result[0], self.song2)

    def test_search_missing_song(self):
        self.add_three_songs()

        result = self.playlist.search_song("Unknown Song")

        self.assertEqual(result, [])

    def test_search_duplicate_titles(self):
        self.add_three_songs()

        another_song = Song(4, "Sew Mehone", "Another Artist", "Album", 200)
        self.playlist.add_song(another_song)

        result = self.playlist.search_song("SEW MEHONE")

        self.assertEqual(len(result), 2)

    def test_current_song(self):
        self.add_three_songs()

        self.assertIs(self.playlist.current_song(), self.song1)

    def test_next_song(self):
        self.add_three_songs()

        result = self.playlist.next_song()

        self.assertIs(result, self.song2)
        self.assertIs(self.playlist.current_song(), self.song2)

    def test_remove_head(self):
        self.add_three_songs()

        self.playlist.remove_song(1)

        self.assertEqual(self.get_song_ids(), [2, 3])
        self.check_invariants()

    def test_remove_middle(self):
        self.add_three_songs()

        self.playlist.remove_song(2)

        self.assertEqual(self.get_song_ids(), [1, 3])
        self.check_invariants()

    def test_remove_tail(self):
        self.add_three_songs()

        self.playlist.remove_song(3)

        self.assertEqual(self.get_song_ids(), [1, 2])
        self.assertEqual(self.playlist.tail.song.song_id, 2)
        self.check_invariants()

    def test_remove_current_selects_successor(self):
        self.add_three_songs()

        self.playlist.next_song()
        self.playlist.remove_song(2)

        self.assertIs(self.playlist.current_song(), self.song3)
        self.assertEqual(self.get_song_ids(), [1, 3])
        self.check_invariants()

    def test_remove_only_song(self):
        self.playlist.add_song(self.song1)

        self.playlist.remove_song(1)

        self.assertIsNone(self.playlist.head)
        self.assertIsNone(self.playlist.tail)
        self.assertIsNone(self.playlist.current)
        self.check_invariants()

    def test_remove_missing_id(self):
        self.add_three_songs()

        result = self.playlist.remove_song(99)

        self.assertFalse(result)
        self.assertEqual(self.get_song_ids(), [1, 2, 3])
        self.check_invariants()

    def test_total_duration(self):
        self.add_three_songs()

        self.assertEqual(self.playlist.total_duration(), 987)

    def test_reverse_playlist(self):
        self.add_three_songs()

        selected = self.playlist.current

        self.playlist.reverse_playlist()

        self.assertEqual(self.get_song_ids(), [3, 2, 1])
        self.assertIs(self.playlist.current, selected)
        self.check_invariants()

    def test_reverse_playlist_preserves_selected_song_b(self):
        self.add_three_songs()

        self.playlist.next_song()
        selected = self.playlist.current

        self.playlist.reverse_playlist()

        self.assertEqual(self.get_song_ids(), [3, 2, 1])
        self.assertIs(self.playlist.current, selected)
        self.assertIs(self.playlist.current.song, self.song2)
        self.check_invariants()

    def test_empty_playlist_operations(self):
        self.assertIsNone(self.playlist.current_song())
        self.assertEqual(self.playlist.total_duration(), 0)
        self.assertEqual(self.playlist.search_song("Unknown"), [])

        self.assertFalse(self.playlist.remove_song(99))

        self.playlist.reverse_playlist()

        self.assertEqual(self.get_song_ids(), [])
        self.check_invariants()

    def test_single_song_reverse(self):
        self.playlist.add_song(self.song1)

        self.playlist.reverse_playlist()

        self.assertEqual(self.get_song_ids(), [1])
        self.check_invariants()

    def test_single_song_navigation(self):
        self.playlist.add_song(self.song1)

        result = self.playlist.next_song()

        if self.circular:
            self.assertIs(result, self.song1)
        else:
            self.assertIsNone(result)

        self.assertIs(self.playlist.current_song(), self.song1)
        self.check_invariants()

    def test_delete_current_head(self):
        self.add_three_songs()

        self.playlist.remove_song(1)

        self.assertIs(self.playlist.current_song(), self.song2)
        self.check_invariants()

    def test_delete_current_tail(self):
        self.add_three_songs()

        self.playlist.next_song()
        self.playlist.next_song()
        self.playlist.remove_song(3)

        if self.circular:
            self.assertIs(self.playlist.current_song(), self.song1)
        else:
            self.assertIs(self.playlist.current_song(), self.song2)

        self.check_invariants()


class TestSinglyLinkedList(PlaylistTestBase, unittest.TestCase):
    playlist_class = SinglyLinkedList


class TestDoublyLinkedList(PlaylistTestBase, unittest.TestCase):
    playlist_class = DoublyLinkedList
    doubly = True

    def test_previous_song(self):
        self.add_three_songs()

        self.playlist.next_song()

        result = self.playlist.previous_song()

        self.assertIs(result, self.song1)
        self.assertIs(self.playlist.current_song(), self.song1)

    def test_previous_at_head_does_not_change_current(self):
        self.add_three_songs()

        original = self.playlist.current

        self.playlist.previous_song()

        self.assertIs(self.playlist.current, original)

    def test_previous_from_tail(self):
        self.add_three_songs()

        self.playlist.next_song()
        self.playlist.next_song()

        result = self.playlist.previous_song()

        self.assertIs(result, self.song2)


class TestCircularLinkedList(PlaylistTestBase, unittest.TestCase):
    playlist_class = CircularLinkedList
    circular = True

    def test_circular_tail_points_to_head(self):
        self.add_three_songs()

        self.assertIs(self.playlist.tail.next, self.playlist.head)

    def test_navigation_wraps_to_head(self):
        self.add_three_songs()

        self.playlist.next_song()
        self.playlist.next_song()

        result = self.playlist.next_song()

        self.assertIs(result, self.song1)
        self.assertIs(self.playlist.current_song(), self.song1)

    def test_remove_current_tail_selects_circular_successor(self):
        self.add_three_songs()

        self.playlist.next_song()
        self.playlist.next_song()

        self.playlist.remove_song(3)

        self.assertIs(self.playlist.current_song(), self.song1)
        self.assertEqual(self.get_song_ids(), [1, 2])
        self.check_invariants()

    def test_circular_traversal_terminates(self):
        self.add_three_songs()

        self.assertEqual(self.get_song_ids(), [1, 2, 3])
        self.assertIs(self.playlist.tail.next, self.playlist.head)


if __name__ == "__main__":
    unittest.main()