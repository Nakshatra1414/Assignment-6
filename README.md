Purpose of the Program

The purpose of this program is to:
Represent individual songs as objects using a custom Song class.
Read song data from a text file (like a CSV file) that contains song information such as title, artist, album, year, etc.
Automatically create a list of Song objects from that data — each object storing the details of one song.

What the Program Does

 The Song class

Defines attributes for each song (like title, artist, album, year, duration, genre, etc.).
Initializes those attributes when you create a new Song object.
Provides a readable string representation when you print a Song.

 The CSV Parsing Part

Reads a text file or text input that contains song information in comma-separated format (CSV).
Parses each line of text into separate values.
Creates one Song object per line of data.

 Input and Output

Input:
A CSV-formatted text or file (e.g. songs.csv) that looks like this:
Title,Artist,Album,Year,Duration,Genre
Yesterday,The Beatles,Help!,1965,123,Rock
Billie Jean,Michael Jackson,Thriller,1982,293,Pop


Output:
A list of Song objects, each containing the data for one song.
For example, printing the songs would produce:
Song(title='Yesterday', artist='The Beatles', album='Help!', year=1965, duration=123, genre='Rock')
Song(title='Billie Jean', artist='Michael Jackson', album='Thriller', year=1982, duration=293, genre='Pop')


How to Use the Program

You can use the program in two main ways:
 With sample data inside the program
Just run the file as-is (it contains example CSV data at the bottom).
Example:

python song_module.py

This will print out a list of song objects created from the sample data.
 With your own CSV file
Create a CSV file named songs.csv with your data.
Comment out or remove the sample text in the code.

Add:
songs = songs_from_csv_file("songs.csv")
for s in songs:
    print(s)


Run the file.
It will read the CSV file and create a list of Song objects automatically.