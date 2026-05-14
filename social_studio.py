import tkinter as tk
from tkinter import messagebox

# -----------------------------
# CLASS 1: Post
# -----------------------------
class Post:
    def __init__(self, title, platform, date):
        self.title = title
        self.platform = platform
        self.date = date

    def __str__(self):
        return f"{self.title} | {self.platform} | {self.date}"


# -----------------------------
# CLASS 2: ContentManager
# -----------------------------
class ContentManager:
    def __init__(self):
        self.posts = []  # LIST collection

    def add_post(self, post):
        self.posts.append(post)

    def get_all_posts(self):
        return self.posts


# -----------------------------
# CLASS 3: App GUI
# -----------------------------
class SocialMediaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Social Media Strategy App")

        self.manager = ContentManager()

        # Labels + Inputs
        tk.Label(root, text="Post Title").pack()
        self.title_entry = tk.Entry(root)
        self.title_entry.pack()

        tk.Label(root, text="Platform").pack()
        self.platform_entry = tk.Entry(root)
        self.platform_entry.pack()

        tk.Label(root, text="Date (YYYY-MM-DD)").pack()
        self.date_entry = tk.Entry(root)
        self.date_entry.pack()

        # Buttons
        tk.Button(root, text="Add Post", command=self.add_post).pack()
        tk.Button(root, text="Show Posts", command=self.show_posts).pack()

        # Output box
        self.output = tk.Text(root, height=10, width=50)
        self.output.pack()

    def add_post(self):
        title = self.title_entry.get()
        platform = self.platform_entry.get()
        date = self.date_entry.get()

        if title == "" or platform == "" or date == "":
            messagebox.showerror("Error", "All fields are required!")
            return

        post = Post(title, platform, date)
        self.manager.add_post(post)

        messagebox.showinfo("Success", "Post added successfully!")

        self.title_entry.delete(0, tk.END)
        self.platform_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)

    def show_posts(self):
        self.output.delete(1.0, tk.END)

        posts = self.manager.get_all_posts()

        if not posts:
            self.output.insert(tk.END, "No posts yet.\n")
            return

        for post in posts:
            self.output.insert(tk.END, str(post) + "\n")


# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = SocialMediaApp(root)
    root.mainloop()