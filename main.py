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

def get_article(section_id, tag):
    page = tk.Tk()

    container = soup.find("div", id=section_id)
    text = container.find(tag).get_text()

    label = tk.Label(page, text=text, wraplength=800, justify="left", font=("Arial", 20))
    label.pack()

    page.mainloop()

def get_todays_picture():
    page = tk.Tk()
    
    todays_picture_container = soup.find("div", id="mp-tfp")
    todays_picture_text = todays_picture_container.find("p").get_text() # gets only paragraph

    img_url = "https:" + todays_picture_container.find("img").get("src") # gets src attribute from img and adds https to beginnig of src
    img_data = requests.get(img_url, headers=headers).content # returns binary data for image
    img = ImageTk.PhotoImage(data=img_data, master=page)

    todays_picture_label = tk.Label(page, text=todays_picture_text, wraplength=800, justify="left", font=("Arial", 20), image= img, compound="top")
    todays_picture_label.pack()

    page.mainloop()

todays_article_button = ttk.Button(root, text="Today's Featured Article", command=lambda : get_article("mp-tfa", "p"))
todays_article_button.pack(pady=15)

did_you_know_button = ttk.Button(root, text="Did you know ...", command=lambda : get_article("mp-dyk", "ul"))
did_you_know_button.pack(pady=15)

in_the_news_button = ttk.Button(root, text="In The News", command=lambda : get_article("mp-itn", "ul"))
in_the_news_button.pack(pady=15)

todays_picture_button = ttk.Button(root, text="Today's Featured Picture", command=get_todays_picture)
todays_picture_button.pack(pady=15)

exit_button = ttk.Button(root, text="Exit", command=root.destroy)
exit_button.pack(pady=15)

root.mainloop()