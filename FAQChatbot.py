from tkinter import *
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords, wordnet
from textblob import TextBlob
root = Tk()
root.title("FAQ Chatbot")

def send():
    stop_words = set(stopwords.words('english'))
    punc = string.punctuation

    #Text Preprocessing
    send = "You - " + e.get()
    txt.insert(END, "\n" + send)
    user = e.get().lower()
    no_punct_user = user.translate(str.maketrans('', '', punc))
    corrected_user = TextBlob(no_punct_user)
    tokenised_user = word_tokenize(corrected_user.correct().string)
    cleaned_user = [word for word in tokenised_user if word not in stop_words]

    #Dict of keywords used in FAQs
    keyword_dict = ["student", "accommodation", "entry", "requirements", "documents", "application", "long", "approval", "list", "campus", "fees", "facilities", "available", "internships", "placements", "companies", "medical", "leave", "research"]

    syn_master = [] #Contains set of synonyms for each word in the dictionary
    for word in keyword_dict:
        synonyms = set()
        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                synonyms.add(lemma.name())
        syn_master.append(synonyms)
        
    if any(word in cleaned_user for word in syn_master[0]) and any(word in cleaned_user for word in syn_master[1]):
        txt.insert(END, "\n" + "Bot - Accommodation for students is available for boys and girls. However, extra charges will be incured.")
    elif any(word in cleaned_user for word in syn_master[2]) and any(word in cleaned_user for word in syn_master[3]):
        txt.insert(END, "\n" + "Bot - You need atleast 65% percentile in any engineering entrance exam (JEE/State Exam).")
    elif any(word in cleaned_user for word in syn_master[4]) and any(word in cleaned_user for word in syn_master[5]):
        txt.insert(END, "\n" + "Bot - Any government-approved identification, 10th and 12th certificates, entrance exam admit cards.")
    elif any(word in cleaned_user for word in syn_master[6]) and any(word in cleaned_user for word in syn_master[7]) and any(word in cleaned_user for word in syn_master[8]):
        txt.insert(END, "\n" + "Bot - Around 15-20 days.")
    elif any(word in cleaned_user for word in syn_master[9]):
        txt.insert(END, "\n" + "Bot - The campus is lively indeed! Our campus is the second largest in SIU, with architecture inspired from the Vatican City.")
    elif any(word in cleaned_user for word in syn_master[10]) or "payment" in cleaned_user:
        txt.insert(END, "\n" + "Bot - The fees are normally around 12 lakh for the entire course, but if you have a domicile in Nagpur, the fees can be reduced by Rs. 40,000.")
    elif any(word in cleaned_user for word in syn_master[11]) and any(word in cleaned_user for word in syn_master[12]):
        txt.insert(END, "\n" + "Bot - We have a large library, a sports complex, a gym, a mess for the hostellers and a cafeteria. There is also a stationery shop near the mess.")
    elif any(word in cleaned_user for word in syn_master[13]) and any(word in cleaned_user for word in syn_master[14]):
        txt.insert(END, "\n" + "Bot - For placements, we make a lot of effort in ensuring that our students get placed at great companies. This ranges from training the students in soft skills & interviews to assigning industry-relevant projects.\n\nFor the internship, it is mandatory for students to get a summer internship after completing their second year.")
    elif any(word in cleaned_user for word in syn_master[13]):
        txt.insert(END, "\n" + "Bot - For the internship, it is mandatory for students to get a summer internship after completing their second year.")
    elif any(word in cleaned_user for word in syn_master[14]):
        txt.insert(END, "\n" + "Bot - For placements, we make a lot of effort in ensuring that our students get placed at great companies. This ranges from training the students in soft skills & interviews to assigning industry-relevant projects.")
    elif any(word in cleaned_user for word in syn_master[15]):
        txt.insert(END, "\n" + "Bot - From the giants of Accenture and Acquia to growing companies like Cognizant and GlobalLogic, a lot of reputed companies hire our prestigious students.\n\nFor more information, check out our website.")
    elif any(word in cleaned_user for word in syn_master[16]) and any(word in cleaned_user for word in syn_master[17]):
        txt.insert(END, "\n" + "Bot - To apply for a medical leave, you have to inform the HOD, Academic Incharge and Class Incharge by email atleast a day before. Then, after receiving receiving the medical certificate, submit an application with the certificate attached to the HOD.")
    elif any(word in cleaned_user for word in syn_master[18]):
        txt.insert(END, "\n" + "Bot - We do indeed cultivate research culture into students. Most of our faculty are doctorates after all. By assigning semester projects, we give students the opportunity to tackle real-life problems and engage in continuous learning. Students can use these projects to move further in the field of scientific research.")
    else:
        txt.insert(END, "\n" + "Bot - Sorry! I didn't got you.")
    e.delete(0, END)    


txt = Text(root)
txt.grid(row=0, column=0, columnspan=2)
e = Entry(root, width=100)
e.grid(row=1, column=0)
send = Button(root, text="Send", command=send).grid(row=1, column=1)
root.mainloop()