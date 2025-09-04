import sqlite3

con = sqlite3.connect('database.db')

cur = con.cursor()  

cur.execute('''
    CREATE TABLE IF NOT EXISTS yt_manager (
            id INTEGER PRIMARY KEY,
            video_name TEXT NOT NULL,
            video_time TEXT NOT NULL
    )
''')

def list_videos():
    cur.execute('SELECT * FROM yt_manager')
    for raw in cur.fetchall():
        print(raw)

def add_video(video_name,video_time):
    cur.execute("INSERT INTO yt_manager (video_name , video_time) VALUES (?,?)",(video_name,video_time))
    con.commit()

def update_video(id,new_name,new_time):
    cur.execute('UPDATE yt_manager SET video_name=?,video_time=? WHERE id=?',(new_name,new_time,id))
    con.commit()

def delete_video(video_id):
    cur.execute('DELETE FROM yt_manager WHERE id=?',(video_id,))
    con.commit()


def main():
    while True:
        print("\nYoutube Manager :- ")
        print("1. List all the videos")
        print("2. Add Your Youtube Video")
        print("3. Update Your Youtube Video")
        print("4. Delete Your Youtube Video")
        print("5. Exit the App")
        print("=" * 25)
        user_input = int(input("Enter Your Choice : "))

        match user_input:
            case 1:
                list_videos()
            case 2:
                video_name = input("Enter a Video Name : ")
                video_time = input("Enter a Video Time : ")
                add_video(video_name,video_time)
            case 3:
                video_id = input("Enter a Video ID to Update : ")
                new_video_name = input("Enter a New Video Name : ")
                new_video_time = input("Enter a New Video Time : ")
                update_video(video_id,new_video_name,new_video_time)
            case 4:
                video_id = input("Enter a Video ID to Delete : ")
                delete_video(video_id)
            case 5:
                break
            case _:
                print("Invalid Input. Try Again.")

    con.close()

if __name__ == "__main__":
    main()