from bs4 import BeautifulSoup
import requests
import tkinter as tk
from tkinter import ttk
from PIL import ImageTk
import matplotlib.pyplot as plt
import pandas as pd

root = tk.Tk()
root.geometry("640x360")
root.title("Today's Featured Content on Wikipedia")

url_main = 'https://en.wikipedia.org/wiki/Main_Page'
url_table = 'https://en.wikipedia.org/wiki/List_of_Wikipedias'

# Wikimedia requires a User-Agent header:
# https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy
headers = {'User-Agent': 'LearningProject/0.1 (https://github.com/ibrahimsasln/visual-programming-project)'}

response_main = requests.get(url_main, headers=headers)
response_table = requests.get(url_table, headers=headers)

soup_main = BeautifulSoup(response_main.content, "html.parser")
soup_table = BeautifulSoup(response_table.content, "html.parser")


def get_article(section_id, tag):
    page = tk.Tk()

    container = soup_main.find("div", id=section_id)
    text = container.find(tag).get_text()

    label = tk.Label(page, text=text, wraplength=800, justify="left", font=("Arial", 20))
    label.pack()

    page.mainloop()

def get_todays_picture():
    page = tk.Tk()
    
    todays_picture_container = soup_main.find("div", id="mp-tfp")
    todays_picture_text = todays_picture_container.find("p").get_text() # gets only paragraph

    img_url = "https:" + todays_picture_container.find("img").get("src") # gets src attribute from img and adds https to beginnig of src
    img_data = requests.get(img_url, headers=headers).content # returns binary data for image
    img = ImageTk.PhotoImage(data=img_data, master=page)

    todays_picture_label = tk.Label(page, text=todays_picture_text, wraplength=800, justify="left", font=("Arial", 20), image= img, compound="top")
    todays_picture_label.pack()

    page.mainloop()

def get_table(): # wikipedia article count by language
    page = tk.Tk()
    page.geometry("1080x740")


    table = soup_table.find("table", class_="wikitable")
    data = []

    for row in table.find_all("tr")[1:]:
        cells = row.find_all("td")
        language = cells[2].get_text()
        articles = int(cells[5].get_text().replace(",", "")) # int() can't parse ","
        data.append((language, articles))

    data.sort()
    data_frame = pd.DataFrame(data, columns=["language", "articles"])

    def get_pie_chart():
        top10 = data_frame.nlargest(10, "articles").set_index("language")
        top10.plot.pie(y="articles", legend=False)
        plt.show()

    pie_chart_button = ttk.Button(page, text="Pie Chart for Top 10", command=get_pie_chart)
    pie_chart_button.pack(pady=15)
    
    listbox = tk.Listbox(page, font=("Courier", 20)) # used courier font for line up
    listbox.pack(fill="both", expand=True)

    listbox.insert(tk.END, f"{'Language':<45}{'Article Count'}")
    for language, articles in data:
        listbox.insert(tk.END, f"{language:<45}{articles}")

    

    page.mainloop()

todays_article_button = ttk.Button(root, text="Today's Featured Article", command=lambda : get_article("mp-tfa", "p"))
todays_article_button.pack(pady=15)

did_you_know_button = ttk.Button(root, text="Did you know ...", command=lambda : get_article("mp-dyk", "ul"))
did_you_know_button.pack(pady=15)

in_the_news_button = ttk.Button(root, text="In The News", command=lambda : get_article("mp-itn", "ul"))
in_the_news_button.pack(pady=15)

todays_picture_button = ttk.Button(root, text="Today's Featured Picture", command=get_todays_picture)
todays_picture_button.pack(pady=15)

list_of_wikipedias = ttk.Button(root, text="List of Wikipedias", command=get_table)
list_of_wikipedias.pack(pady=15)

exit_button = ttk.Button(root, text="Exit", command=root.destroy)
exit_button.pack(pady=15)

root.mainloop()