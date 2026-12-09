import customtkinter as ctk  # import line: brings in the window tool that makes modern dark windows
from tkinter import filedialog  # import line: brings in the file picker so the user can click and choose a file
from PIL import Image  # import line: brings in the picture tool so the window can show the artwork
from faster_whisper import WhisperModel  # import line: brings in the Whisper listening brain
from google import genai  # import line: brings in the Gemini tool so Python can talk to Gemini
from docx import Document  # import line: brings in the Word document tool

ctk.set_appearance_mode("dark")  # setting line: makes the window use the dark look

model = None  # variable line: holds the Whisper brain, empty until the first transcribe click loads it


def transcribe_clicked():  # function line: runs when the Transcribe picture button is clicked
    global model  # global line: says this function can change the model variable that lives outside it
    file_path = filedialog.askopenfilename(filetypes=[("Audio and video files", "*.m4a *.mp3 *.wav *.mp4 *.mov *.webm")])  # picker line: opens the file picker and saves the path of the file the user picked
    if file_path == "":  # if line: checks if the user closed the picker without picking anything
        status_label.configure(text="No file picked. Click Transcribe and pick a recording.")  # label line: tells the user no file was picked
        return  # return line: stops the function here because there is nothing to transcribe
    status_label.configure(text="Loading the Whisper brain, please wait...")  # label line: tells the user the brain is loading
    window.update()  # update line: makes the window redraw now so the message shows before the long work starts
    if model is None:  # if line: checks if the brain is not loaded yet
        model = WhisperModel("small", device="cpu", compute_type="int8")  # object line: loads the small Whisper brain, set to run on the normal processor
    status_label.configure(text="Listening to your recording, please wait...")  # label line: tells the user the listening started
    window.update()  # update line: makes the window redraw now so the new message shows
    segments, info = model.transcribe(file_path)  # call line: sends the picked file to Whisper and gets the spoken pieces back
    full_text = ""  # variable line: starts an empty piece of text that will hold the whole transcript
    for segment in segments:  # loop line: goes through the spoken pieces one at a time
        full_text = full_text + segment.text + " "  # add line: adds this piece of spoken text to the full transcript
    transcript_file = open("transcript.txt", "w")  # open line: opens the transcript file for writing
    transcript_file.write(full_text)  # write line: writes the full transcript into the file
    transcript_file.close()  # close line: closes the transcript file so the writing is saved
    status_label.configure(text="Done. The transcript is saved in transcript.txt")  # label line: tells the user the transcript is saved


def summarize_clicked():  # function line: runs when the Summarize picture button is clicked
    status_label.configure(text="Sending the transcript to Gemini, please wait...")  # label line: tells the user the sending started
    window.update()  # update line: makes the window redraw now so the message shows before the wait
    key_file = open("gemini_key.txt", "r")  # open line: opens the file that holds the secret key
    my_key = key_file.read().strip()  # read line: reads the key and cuts off any spaces or blank lines around it
    key_file.close()  # close line: closes the key file because we are done with it
    client = genai.Client(api_key=my_key)  # object line: makes the connection to Gemini using the key
    transcript_file = open("transcript.txt", "r")  # open line: opens the saved transcript file
    class_text = transcript_file.read()  # read line: reads the whole transcript into one piece of text
    transcript_file.close()  # close line: closes the transcript file because we are done with it
    prompt = "You are helping a college student study. Here is a transcript of a class recording. Write a clean summary in simple, clear English. First write a short summary paragraph. Then write a list called Key Points with the most important ideas. Then write a list called Words and Ideas to Study with a short plain meaning for each one. Here is the transcript: " + class_text  # variable line: builds the full instruction we send to Gemini, with the transcript added at the end
    response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)  # call line: sends our instruction to the Gemini brain and gets the answer back
    summary_file = open("summary.txt", "w")  # open line: opens a new file to hold the summary
    summary_file.write(response.text)  # write line: writes the summary into that file
    summary_file.close()  # close line: closes the summary file so the writing is saved
    status_label.configure(text="Done. The summary is saved in summary.txt")  # label line: tells the user the summary is saved


def make_doc_clicked():  # function line: runs when the Save as Word picture button is clicked
    summary_file = open("summary.txt", "r")  # open line: opens the summary file
    summary_text = summary_file.read()  # read line: reads the whole summary into one piece of text
    summary_file.close()  # close line: closes the summary file because we are done with it
    transcript_file = open("transcript.txt", "r")  # open line: opens the transcript file
    transcript_text = transcript_file.read()  # read line: reads the whole transcript into one piece of text
    transcript_file.close()  # close line: closes the transcript file because we are done with it
    doc = Document()  # object line: starts a brand new empty Word document
    doc.add_heading("Class Notes", level=0)  # heading line: puts the big title at the top of the document
    doc.add_heading("Summary", level=1)  # heading line: puts the Summary section title
    for line in summary_text.splitlines():  # loop line: goes through the summary one line at a time
        clean_line = line.strip()  # variable line: cuts spaces off the ends of this line
        if clean_line == "":  # if line: checks if the line is empty
            continue  # skip line: jumps to the next line, empty lines do not go in the document
        if clean_line.startswith("**") and clean_line.endswith("**"):  # if line: checks if the line is a bold section title like **Key Points**
            doc.add_heading(clean_line.replace("**", ""), level=2)  # heading line: adds it as a smaller title, with the star marks removed
        elif clean_line.startswith("* "):  # else if line: checks if the line is a bullet point that starts with a star
            doc.add_paragraph(clean_line[2:].replace("**", ""), style="List Bullet")  # bullet line: adds it as a bullet, star and bold marks removed
        else:  # else line: the line is plain text
            doc.add_paragraph(clean_line.replace("**", ""))  # paragraph line: adds it as a normal paragraph, bold marks removed
    doc.add_heading("Full Transcript", level=1)  # heading line: puts the Full Transcript section title
    doc.add_paragraph(transcript_text)  # paragraph line: adds the whole transcript under that title
    doc.save("class_notes.docx")  # save line: saves the finished document with the name class_notes.docx
    status_label.configure(text="Done. Your Word document is saved as class_notes.docx")  # label line: tells the user the document is saved


window = ctk.CTk(fg_color="#000000")  # object line: makes the main window with a pure black background so the artwork blends in
window.title("Lone Wolf Note Taker")  # title line: puts the app name on the top bar of the window
window.geometry("560x700")  # size line: sets how big the window is, width by height

wolf_image = ctk.CTkImage(light_image=Image.open("wolf.png"), dark_image=Image.open("wolf.png"), size=(120, 134))  # image line: loads the wolf picture and sets how big it shows in the window
wolf_label = ctk.CTkLabel(window, image=wolf_image, text="")  # label line: makes the spot that holds the wolf picture
wolf_label.pack(pady=(18, 0))  # pack line: places the wolf picture at the top of the window

title_label = ctk.CTkLabel(window, text="Lone Wolf Note Taker", font=("Arial", 28, "bold"))  # label line: makes the big app name text inside the window
title_label.pack(pady=8)  # pack line: places the app name under the wolf

transcribe_image = ctk.CTkImage(light_image=Image.open("btn_transcribe.png"), dark_image=Image.open("btn_transcribe.png"), size=(360, 105))  # image line: loads the Transcribe button picture and sets its size
transcribe_button = ctk.CTkButton(window, image=transcribe_image, text="", fg_color="transparent", hover_color="#000000", command=transcribe_clicked)  # button line: makes the Transcribe picture into a real button and connects it to its function
transcribe_button.pack(pady=10)  # pack line: places the Transcribe picture button in the window

summarize_image = ctk.CTkImage(light_image=Image.open("btn_summarize.png"), dark_image=Image.open("btn_summarize.png"), size=(360, 107))  # image line: loads the Summarize button picture and sets its size
summarize_button = ctk.CTkButton(window, image=summarize_image, text="", fg_color="transparent", hover_color="#000000", command=summarize_clicked)  # button line: makes the Summarize picture into a real button and connects it to its function
summarize_button.pack(pady=10)  # pack line: places the Summarize picture button in the window

word_image = ctk.CTkImage(light_image=Image.open("btn_word.png"), dark_image=Image.open("btn_word.png"), size=(360, 134))  # image line: loads the Save as Word button picture and sets its size
word_button = ctk.CTkButton(window, image=word_image, text="", fg_color="transparent", hover_color="#000000", command=make_doc_clicked)  # button line: makes the Save as Word picture into a real button and connects it to its function
word_button.pack(pady=10)  # pack line: places the Save as Word picture button in the window

status_label = ctk.CTkLabel(window, text="Pick a step to start. Transcribe is step 1.", font=("Arial", 14), wraplength=500)  # label line: makes the message line at the bottom that talks to the user
status_label.pack(pady=18)  # pack line: places the message line in the window

window.mainloop()  # call line: keeps the window open and waiting for clicks until the user closes it
