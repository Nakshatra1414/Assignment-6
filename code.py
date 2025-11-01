# song_module.py

class Song:
    """
    Simple Song class. Accepts attributes via keyword args.
    Common fields: title, artist, album, year, duration, genre, track
    """
    def __init__(self, title=None, artist=None, album=None, year=None, duration=None,
                 genre=None, track=None, **extra):
        self.title = title
        self.artist = artist
        self.album = album
        # normalize numeric-like values where sensible:
        self.year = _try_number(year)
        self.duration = _try_number(duration)   # seconds or "mm:ss" could be parsed separately
        self.genre = genre
        self.track = _try_number(track)
        # keep any other columns in a dict for flexibility
        self.extra = extra

    def __repr__(self):
        parts = [f"title={self.title!r}", f"artist={self.artist!r}"]
        if self.album: parts.append(f"album={self.album!r}")
        if self.year: parts.append(f"year={self.year!r}")
        if self.duration: parts.append(f"duration={self.duration!r}")
        if self.genre: parts.append(f"genre={self.genre!r}")
        return "Song(" + ", ".join(parts) + ")"

def _try_number(value):
    """Try to convert str numeric-like to int or float. Leave None/empty alone."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return value
    s = str(value).strip()
    if s == "":
        return None
    # try int
    try:
        return int(s)
    except Exception:
        pass
    # try float
    try:
        return float(s)
    except Exception:
        pass
    return s

# ---------- Minimal CSV parser (handles quoted fields) ----------
def parse_csv_text(text, delimiter=","):
    """
    Parse CSV text into a list of rows (each row is a list of fields).
    Handles double-quoted fields with delimiters and double-quote escaping ("").
    Does NOT depend on the csv module.
    """
    rows = []
    row = []
    field = []
    in_quotes = False
    i = 0
    text_len = len(text)
    while i < text_len:
        ch = text[i]
        if in_quotes:
            if ch == '"':
                # lookahead: double quote means escaped quote
                if i + 1 < text_len and text[i+1] == '"':
                    field.append('"')
                    i += 1  # skip next quote
                else:
                    in_quotes = False
            else:
                field.append(ch)
        else:
            if ch == '"':
                in_quotes = True
            elif ch == delimiter:
                row.append(''.join(field))
                field = []
            elif ch == '\n' or ch == '\r':
                # handle \r\n or single \r
                # consume following \n if windows CRLF
                # finish field and row
                row.append(''.join(field))
                field = []
                # add row only if not a completely empty final line
                if not (len(row) == 1 and row[0] == ''):
                    rows.append(row)
                row = []
                # if it's CRLF, skip the LF
                if ch == '\r' and i + 1 < text_len and text[i+1] == '\n':
                    i += 1
            else:
                field.append(ch)
        i += 1
    # flush last field/row
    if field or row:
        row.append(''.join(field))
        rows.append(row)
    return rows

# ---------- Helpers to load from a file path or a text string ----------
def songs_from_csv_text(csv_text):
    rows = parse_csv_text(csv_text, delimiter=",")
    if not rows:
        return []
    header = [h.strip() for h in rows[0]]
    song_list = []
    for r in rows[1:]:
        # if a row has fewer fields than header, fill with empty strings
        if len(r) < len(header):
            r = r + [''] * (len(header) - len(r))
        # map header->value
        row_map = { header[i]: r[i].strip() for i in range(len(header)) }
        # create Song by passing only valid python identifiers as kwargs
        # normalize header keys to simple names (lowercase, no spaces)
        normalized = {}
        for k, v in row_map.items():
            key = k.strip().lower().replace(' ', '_')
            normalized[key] = v
        song = Song(**normalized)
        song_list.append(song)
    return song_list

def songs_from_csv_file(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return songs_from_csv_text(text)

# ---------- Example usage with inline sample data ----------
if __name__ == "__main__":
    sample = """Title,Artist,Album,Year,Duration,Genre
    Yesterday,The Beatles,Help!,1965,123,Rock
    Billie Jean,Michael Jackson,Thriller,1982,293,Pop
    "Gimme Shelter",The Rolling Stones,Let It Bleed,1969,270,Rock
    "Song with, comma",Some Artist,Album X,2020,200,Indie
    Quoted ""inner"" quote,Artist B,Album Q,2010,180,Alt
    """

    songs = songs_from_csv_text(sample)
    for s in songs:
        print(s)

    # If you have a file called songs.csv in the same directory:
    # songs_from_file = songs_from_csv_file("songs.csv")
    # print(len(songs_from_file), "songs loaded.")
