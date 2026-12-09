from google import genai  # import line: brings in the Gemini tool so Python can talk to Gemini

key_file = open("gemini_key.txt", "r")  # open line: opens the file that holds my secret key
my_key = key_file.read().strip()  # read line: reads the key and cuts off any spaces or blank lines around it
key_file.close()  # close line: closes the key file because we are done with it

client = genai.Client(api_key=my_key)  # object line: makes the connection to Gemini using my key

transcript_file = open("transcript.txt", "r")  # open line: opens the transcript file that the first script saved
class_text = transcript_file.read()  # read line: reads the whole transcript into one piece of text
transcript_file.close()  # close line: closes the transcript file because we are done with it

prompt = "You are helping a college student study. Here is a transcript of a class recording. Write a clean summary in simple, clear English. First write a short summary paragraph. Then write a list called Key Points with the most important ideas. Then write a list called Words and Ideas to Study with a short plain meaning for each one. Here is the transcript: " + class_text  # variable line: builds the full instruction we send to Gemini, with the transcript added at the end

print("Sending the transcript to Gemini, please wait...")  # print line: tells the user the sending started

response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)  # call line: sends our instruction to the Gemini brain and gets the answer back

summary_text = response.text  # variable line: pulls just the written answer out of the response

print(summary_text)  # print line: shows the summary on the screen

summary_file = open("summary.txt", "w")  # open line: opens a new file to hold the summary
summary_file.write(summary_text)  # write line: writes the summary into that file
summary_file.close()  # close line: closes the summary file so the writing is saved

print("Done. The summary is saved in summary.txt")  # print line: tells the user everything finished
