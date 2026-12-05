from bs4 import BeautifulSoup
import requests
import tkinter as tk
from tkinter import ttk
from PIL import ImageTk

root = tk.Tk()
root.geometry("640x360")
root.title("Today's Featured Content on Wikipedia")

url = 'https://en.wikipedia.org/wiki/Main_Page'

# Wikimedia requires a User-Agent header:
# https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy
headers = {'User-Agent': 'LearningProject/0.1 (https://github.com/ibrahimsasln/visual-programming-project)'}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.content, "html.parser")

def get_todays_article():
    page1 = tk.Tk()

    todays_article_container = soup.find("div", id="mp-tfa")
    todays_article_text = todays_article_container.find("p").get_text() # gets only paragraph

    todays_article_label = tk.Label(page1, text=todays_article_text, wraplength=800, justify="left", font=("Arial", 20))
    todays_article_label.pack()

    page1.mainloop()

def get_did_you_know():
    page2 = tk.Tk()

    did_you_know_container = soup.find("div", id="mp-dyk")
    did_you_know_text = did_you_know_container.find("ul").get_text() # gets only list
    
    did_you_know_label = tk.Label(page2, text=did_you_know_text, wraplength=800, justify="left", font=("Arial", 20))
    did_you_know_label.pack()

    page2.mainloop()

def get_in_the_news():
    page3 = tk.Tk()
    
    in_the_news_container = soup.find("div", id="mp-itn")
    in_the_news_text = in_the_news_container.find("ul").get_text() # gets only list
        
    in_the_news_label = tk.Label(page3, text=in_the_news_text, wraplength=800, justify="left", font=("Arial", 20))
    in_the_news_label.pack()
    
    page3.mainloop()

def get_todays_picture():
    page4 = tk.Tk()
    
    todays_picture_container = soup.find("div", id="mp-tfp")
    todays_picture_text = todays_picture_container.find("p").get_text() # gets only paragraph

    img_url = "https:" + todays_picture_container.find("img").get("src") # gets src attribute from img and adds https to beginnig of src
    img_data = requests.get(img_url, headers=headers).content # returns binary data for image
    img = ImageTk.PhotoImage(data=img_data, master=page4)

    todays_picture_label = tk.Label(page4, text=todays_picture_text, wraplength=800, justify="left", font=("Arial", 20), image= img, compound="top")
    todays_picture_label.pack()

    page4.mainloop()

todays_article_button = ttk.Button(root, text="Today's Featured Article", command=get_todays_article)
todays_article_button.pack(pady=15)

did_you_know_button = ttk.Button(root, text="Did you know ...", command=get_did_you_know)
did_you_know_button.pack(pady=15)

in_the_news_button = ttk.Button(root, text="In The News", command=get_in_the_news)
in_the_news_button.pack(pady=15)

todays_picture_button = ttk.Button(root, text="Today's Featured Picture", command=get_todays_picture)
todays_picture_button.pack(pady=15)

exit_button = ttk.Button(root, text="Exit", command=root.destroy)
exit_button.pack(pady=15)

root.mainloop()
