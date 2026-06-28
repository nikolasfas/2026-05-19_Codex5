from dataclasses import field, dataclass


@dataclass
class Track:
    TrackId: int
    Name: str
    Milliseconds: int
    AlbumId: int
    ArtistId: int
    qClient: int

    Customers: set = field(default_factory=set)

    def __hash__(self):
        return hash(self.TrackId)
    def __eq__(self, other):
        return self.TrackId == other.TrackId
    def __str__(self):
        return f"{self.Name}"