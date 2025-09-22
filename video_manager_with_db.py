import sqlite3

#*******************   DB  Connection   ********************
connection_object=sqlite3.connect('youTube_manager.db')

my_cursor= connection_object.cursor()
my_cursor.execute('''
    CREATE TABLE IF NOT EXISTS  videos(
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                time TEXT NOT NULL
            )
''')

#*******************   Utility Functions   ********************

def print_line():
    print("*"*50,'\n')


def get_video_detail():
    name=input("Enter Name: ")
    duration=input("Enter duration: ")
    return name, duration

#*******************  Feature  Functions   ********************
def list_all_videos():
    my_cursor.execute("SELECT * FROM videos")
    # for row in my_cursor.fetchall():
    #     print(row)
    rows = my_cursor.fetchall()
    if not rows:
        print("No video found\n")
    else :
        for row in rows:
            print(row)


def add_video():
    (name, time)=get_video_detail()
    my_cursor.execute("INSERT INTO videos (name,time) VALUES (?,?)", (name, time))
    connection_object.commit()
    print("Video added successfully!")
    print_line()


def update_video():
    list_all_videos()
    try:
        index=int(input("Enter Index of Video to Update: "))
        name,time=get_video_detail()
        my_cursor.execute("UPDATE videos SET name = ?, time = ? WHERE id =?", (name, time, index))
        connection_object.commit()
        print(f"Video with ID {index} updated successfully!")
        print_line()
    except:
        index_error_messgage()


def index_error_messgage():
    print_line()
    print("Please Enter Valid Numer")
    print_line()

def delete_video():
    list_all_videos()
    try:
        index = int(input("Enter index of Video to delete: "))
        my_cursor.execute("DELETE FROM videos where id = ?", (index,))
        connection_object.commit()
        print(f"Video with ID {index} deleted successfully!")
        print_line()
    except:
        index_error_messgage()


#******************  Main Function *********************************

def main():
    while True:
        print("YouTube Manager | Choose below option\n")
        print("1. List all YouTube videos\n")
        print("2. Add a YouTube video\n")
        print("3. Update a YouTube video\n")
        print("4. Delete a YouTube video\n")
        print("5. Exit the app\n")

        choice = input("Enter your choice: ")
        print_line()
        if choice== "1":
                list_all_videos()
        elif choice== "2":
            add_video()
        elif choice== "3":
            update_video()
        elif choice== "4":
            delete_video()
        elif choice== "5":
            break
        else:
            print("Invalid Input")

    connection_object.close()





if __name__ == "__main__":
    main()
