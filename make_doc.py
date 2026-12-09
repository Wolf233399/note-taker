from docx import Document  # import line: brings in the Word document tool

summary_file = open("summary.txt", "r")  # open line: opens the summary file that the second script saved
summary_text = summary_file.read()  # read line: reads the whole summary into one piece of text
summary_file.close()  # close line: closes the summary file because we are done with it

transcript_file = open("transcript.txt", "r")  # open line: opens the transcript file that the first script saved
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

print("Done. Your Word document is saved as class_notes.docx")  # print line: tells the user everything finished
