from tkinter import *
from PIL import Image, ImageTk
import requests
import os
from dotenv import load_dotenv
from tkinter import messagebox
load_dotenv()
github_Token= os.getenv("GITHUB_TOKEN")
BACKGROUND_COLOR = "#B1DDC6"
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
IMAGE_MAX_WIDTH = 300
IMAGE_MAX_HEIGHT = 300
windows=Tk()
windows.title("GitHub Profile Viewer")
windows.config(bg=BACKGROUND_COLOR, padx=20, pady=20)
windows_label=Label(text="GitHub Profile Viewer",bg=BACKGROUND_COLOR,font=("Courier", 20, "bold"))
windows_label.grid(row=0, column=1,padx=150, sticky="w")

new_image=Image.open(r"D:\python\My codeeess\pratice\8c1099752f298716980a78f9634c2df8.png")
new_image.thumbnail((IMAGE_MAX_WIDTH, IMAGE_MAX_HEIGHT))

datas = new_image.getdata()
new_data = []
for item in datas:
    if item[0] > 240 and item[1] > 240 and item[2] > 240:
        new_data.append((255, 255, 255, 0))
    else:
        new_data.append(item)

new_image.putdata(new_data)

logo_img = ImageTk.PhotoImage(new_image)

canvas = Canvas(width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.create_image(WINDOW_WIDTH//2, 50, image=logo_img, anchor="n")
canvas.grid(row=1, column=1)

user_name_label=Label(text="User Name", bg=BACKGROUND_COLOR, font=("Courier", 14, "bold"))
user_name_label.grid(row=2, column=0, sticky="w")

user_entry=Entry(width=35)
user_entry.focus()
user_entry.grid(row=2, column=1, columnspan=2, sticky="w")

status_label = Label(text="", bg=BACKGROUND_COLOR, font=("Courier", 12, "bold"), fg="green")
status_label.grid(row=5, column=1, columnspan=2, sticky="w")

def search():
    user = user_entry.get().strip()
    if not user:
        status_label.config(text="Please enter a GitHub username", fg="red")
        return

    base_url = "https://api.github.com/users/"
    headers = {
    "Authorization": f"token {os.getenv('GITHUB_TOKEN')}"
}


    try:
        profile_response = requests.get(base_url + user, headers=headers)
        if profile_response.status_code == 404:
            status_label.config(text="User not found", fg="red")
            return
        profile_data = profile_response.json()
        name = profile_data.get("name", "N/A")
        bio = profile_data.get("bio", "N/A")
        location = profile_data.get("location", "N/A")
        public_repos = profile_data.get("public_repos", 0)
        followers_count = profile_data.get("followers", 0)
        repos_response = requests.get(base_url + f"{user}/repos", headers=headers)
        repos_data = repos_response.json()
        top_repos = [repo["name"] for repo in repos_data[:5]]
        if not top_repos:
            top_repos=["No Repositories found!"]
        followers_response = requests.get(base_url + f"{user}/followers", headers=headers)
        followers_data = followers_response.json()
        follower_names = [f["login"] for f in followers_data[:5]]
        if not follower_names:
            follower_names=["No followers Yet"]
        events_response = requests.get(base_url + f"{user}/events/public", headers=headers)
        events_data = events_response.json()
        event_types = [e["type"] for e in events_data[:5]]
        if not event_types:
            event_types=["No recent Events!"]
        info = (
            f"👤 Name: {name}\n"
            f"📖 Bio: {bio}\n"
            f"📍 Location: {location}\n"
            f"📦 Public Repos: {public_repos}\n"
            f"👥 Followers: {followers_count}\n\n"
            f"⭐ Top 5 Repositories: {', '.join(top_repos)}\n"
            f"🙋 Followers (sample): {', '.join(follower_names)}\n"
            f"📝 Recent Activity: {', '.join(event_types)}"
        )

        status_label.config(text=info, fg="green", justify="left")

    except Exception as e:
        status_label.config(text=f"Error: {e}", fg="red")


lyrics_button=Button(text="Get Username Info",bg="#4CAF50", fg="white",width=20,command=search)
lyrics_button.grid(row=4,column=1,columnspan=2, sticky="w")

windows.mainloop()