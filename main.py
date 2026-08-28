

import argparse
import fnmatch
import os
from pprint import pprint
from tarfile import tar_filter
import mutagen
from mutagen.flac import FLAC

file_extentions = {
    1: "mp3",
    2: "m4a",
    3: "flac"
}

# images = ['png', 'jpg', 'jpeg']
# output_dir = ""
# def get_file_ext(file):



def process_mp3(mp3_file, dir ):
    print(os.path.basename(mp3_file))


def process_m4a(m4a_file, dir):
    print(os.path.basename(m4a_file))

def process_flac(flac_file, dir):
    # art = ""
    # if flac_file in images:
    # art = os.path.basename(flac_file)
    
    audio = FLAC(flac_file)
    artist = audio['albumartist'][0]
    album = audio['album'][0]
    song_title =  audio['title'][0]
    track_number = audio['tracknumber'][0]
    # pprint(audio)
    # print(f"aritst: {artist} album: {album}  song_title: {song_title}  track_number: {track_number}\n")
    # print(os.path.basename(flac_file))
    output_dir = f"{dir}/{artist}/{album}"
    output_file = f"{track_number} {song_title}.flac"
    return output_dir, output_file
    # album_art = f"{output_dir}/{art}"
    # print(f"output file: {output_file}")
    # print(f"audio file: {output_dir}/{output_file}")
    # print(f"album art: {album_art}")



def organize_music(list_of_files, target_dir):
    for file in list_of_files:
        ext = os.path.splitext(file)[1].lower().strip(".")
        if ext == file_extentions[1]: 
            process_mp3(file, target_dir)
        elif ext == file_extentions[2]:
            process_m4a(file, target_dir)
        elif ext == file_extentions[3]:
            dir, out_file = process_flac(file, target_dir)
            print(f"preparing to move {file} to {dir}/{out_file}")
        else:
            print(f"preparing to move {file} to {dir}/{os.path.basename(file)}")


def main() :
    parser = argparse.ArgumentParser()
    parser.add_argument('-d', '--directory', nargs=1, required=True, help="")
    parser.add_argument('-o', '--output', nargs=1, required=True, help="")
    args = parser.parse_args()
    input_dir = os.path.abspath(args.directory[0])
    output_dir = os.path.abspath(args.output[0])
    # print(directory)
    # print(args.directory)
    print(f"preparing to move music files to {output_dir}")
    list_of_music_files = []

    for root, subFolders, filenames in os.walk(input_dir):
        for filename in filenames:
            if filename.lower().endswith((".mp3",".flac",".m4a",".jpg",".png")):
                list_of_music_files.append(os.path.join(root, filename))
            # print(os.path.join(root, filename))
    # print(list_of_files)
 
    organize_music(list_of_music_files, output_dir)

if __name__ == "__main__":
    main()

