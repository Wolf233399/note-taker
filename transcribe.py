# Class Note Taker, piece 1: turn an audio file into written text        # comment: what this file is
# The text is printed on the screen and also saved in transcript.txt    # comment: what it does

from faster_whisper import WhisperModel  # import: bring in the Whisper tool

print("Loading the Whisper brain, please wait...")  # print: tell the user what is happening
model = WhisperModel("small", device="cpu", compute_type="int8")  # variable: the Whisper brain, small size, runs on the normal processor

audio_file = input("Type the name of your audio file and press Enter: ")  # input: ask the user for the file name and save the answer in a variable

print("Listening to the recording, this can take a few minutes...")  # print: warn the user it takes time
segments, info = model.transcribe(audio_file)  # function call: Whisper listens to the file and gives back pieces of text, one piece at a time

full_text = ""  # variable: an empty box where we collect all the text

for piece in segments:  # loop: take one piece of text at a time
    print(piece.text)  # print: show this piece on the screen
    full_text = full_text + piece.text + " "  # calculation: add this piece to the box, with a space after it

file = open("transcript.txt", "w", encoding="utf-8")  # function call: open (or make) the file transcript.txt for writing
file.write(full_text)  # function call: write all the collected text into the file
file.close()  # function call: close the file so it saves right

print("Done. The transcript is saved in transcript.txt")  # print: tell the user it finished
