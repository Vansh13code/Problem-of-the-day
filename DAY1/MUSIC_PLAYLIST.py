class Track:
    def __init__(self, title, artist, time):
        self.title = title
        self.artist = artist
        
        m, s = map(int, time.split(":"))
        self.sec = m * 60 + s   
    def format(self):
        m = self.sec // 60
        s = self.sec % 60
        return f"{m}:{str(s).zfill(2)}"

    def __str__(self):
        return f"{self.title} by {self.artist} [{self.format()}]"


class Playlist:
    def __init__(self, name):
        self.name = name
        self.tracks = []

    def add(self, t):
        self.tracks.append(t)

    def total_duration(self):
        total = sum(t.sec for t in self.tracks)
        m = total // 60
        s = total % 60
        return f"{m}:{str(s).zfill(2)}"

    def longest_track(self):
        return max(self.tracks, key=lambda t: t.sec)

    def shortest_track(self):
        return min(self.tracks, key=lambda t: t.sec)

    def average_duration(self):
        total = sum(t.sec for t in self.tracks)
        avg = total // len(self.tracks)
        m = avg // 60
        s = avg % 60
        return f"{m}:{str(s).zfill(2)}"

    def tracks_under(self, limit):
        return [t.title for t in self.tracks if t.sec < limit]

    def summary(self):
        print(f"{self.name} | {len(self.tracks)} tracks | Total: {self.total_duration()} | Avg: {self.average_duration()}")

tracks = [
  Track("Blinding Lights", "The Weeknd", "3:20"),
  Track("Levitating", "Dua Lipa", "3:23"),
  Track("Stay", "Kid LAROI", "2:21"),
  Track("Peaches", "Justin Bieber", "3:18"),
  Track("Good 4 U", "Olivia Rodrigo", "2:58"),
]

playlist = Playlist("Evening Vibes")

for t in tracks:
    playlist.add(t)

print(str(tracks[0]))           
print(tracks[0].sec)            

print(playlist.total_duration())   
print(playlist.longest_track())    
print(playlist.shortest_track())   
print(playlist.average_duration()) 
print(playlist.tracks_under(200))  

playlist.summary()