class Song:
    
    def __init__(self, song_id, title, artist, album, duration_seconds):
        if not isinstance(song_id, (int, str)) or isinstance(song_id, bool):
            raise ValueError("Song ID must be an integer or string.")

        if not isinstance(duration_seconds, int) or isinstance(duration_seconds, bool) or duration_seconds <= 0:
            raise ValueError("Duration must be a positive integer in seconds.")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration_seconds = duration_seconds
    
    def __str__(self):
        return (
            f"ID: {self.song_id} | "
            f"Title: {self.title} | "
            f"Artist: {self.artist} | "
            f"Album: {self.album} | "
            f"Duration: {self.duration_seconds}s"
        )
