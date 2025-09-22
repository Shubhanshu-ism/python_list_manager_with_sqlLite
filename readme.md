
# Python List Manager with SQLite

A simple command-line application in Python to manage a list of YouTube videos stored in an SQLite database. You can add, list, update, and delete video entries via a menu-driven interface.

---

## 🧰 Features

- **Persistent storage** with SQLite — data is saved in `youTube_manager.db`.  
- **CRUD operations**:  
  1. List all videos  
  2. Add a new video (name + duration)  
  3. Update a video by its ID  
  4. Delete a video by its ID  
- Simple user-friendly interface in the terminal.

---

## 📁 Repository Contents

| File | Purpose |
|-|-|
| `video_manager_with_db.py` | Main application script that handles the menu and all database operations. |
| `youTube_manager.db` | The SQLite database file (auto-created when you run the script). |

---

## 🚀 Getting Started

### Prerequisites

- Python 3 (recommended 3.7+)
- No external libraries needed (uses built-in `sqlite3`)

### Installation & Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/Shubhanshu-ism/python_list_manager_with_sqlLite.git
   cd python_list_manager_with_sqlLite


2. Run the application:

   ```bash
   python video_manager_with_db.py
   ```

   The database `youTube_manager.db` is created automatically if it does not already exist.

---

## 📋 How to Use

When you run the program, you’ll see a menu:

```
YouTube Manager | Choose below option

1. List all YouTube videos
2. Add a YouTube video
3. Update a YouTube video
4. Delete a YouTube video
5. Exit the app
```

* Choose **1** to view all videos.
* Choose **2** to add a new video: you’ll be prompted for `Name` and `Duration`.
* Choose **3** to update a video: first you’ll see all videos, then enter the ID of the video to update, followed by new name & duration.
* Choose **4** to delete a video: select the video by its ID.
* Choose **5** to exit the program.

---



## 🛡 License

This project is licensed under the MIT License.
Feel free to use, modify, and distribute as you like.

---

## 👍 Contributing

If you’d like to contribute:

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/...`)
3. Make your changes & test
4. Submit a pull request

---

## 📬 Contact

For questions, feedback, or suggestions:
[Shubhanshu-ism](https://github.com/Shubhanshu-ism)


