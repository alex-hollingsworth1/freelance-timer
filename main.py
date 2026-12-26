from pathlib import Path
import tkinter as tk
from tkinter import simpledialog, filedialog, messagebox
import project as p
import os


def start_time_reset():
    global start_time

    start_time = {"hour": 00, "minute": 00, "second": 00}


def write_to_file(info_dict):

    project = p.Project(
        name=simpledialog.askstring("Project", "Enter the project name:"),
        time="00h:00m:00s",
    )

    data_folder = Path(
        "/Users/alexhollingsworth/SOFTWARE_DEVELOPMENT/PROJECTS/freelance-timer/freelance-timer-files"
    )

    target = data_folder / f"{project.name}.txt"

    saved_time = info_dict.copy()

    if (
        saved_time["hour"] == 00
        and saved_time["minute"] == 00
        and saved_time["second"] == 00
    ):
        pass
    elif saved_time["second"] == 00:
        saved_time["second"] = 59
        if saved_time["minute"] == 00:
            saved_time["minute"] = 59
            saved_time["hour"] -= 1
        else:
            saved_time["minute"] -= 1
    else:
        saved_time["second"] -= 1

    if project.name is None:
        text_box.delete("1.0", "end")
        text_box.insert(
            "end",
            "{:02d}h:{:02d}m:{:02d}s".format(
                saved_time["hour"],
                saved_time["minute"],
                saved_time["second"],
            ),
            "center",
        )
        return False

    if not target.exists():
        file_to_open = data_folder / f"{project.name}.txt"
        with open(file_to_open, "w+") as f:
            f.write(
                "{:02d}h:{:02d}m:{:02d}s".format(
                    saved_time["hour"],
                    saved_time["minute"],
                    saved_time["second"],
                )
            )
    elif target.exists():
        answer = messagebox.askyesno(
            title="Title", message="This project already exists - overwrite?"
        )
        if answer == True:
            file_to_open = data_folder / f"{project.name}.txt"
            with open(file_to_open, "w+") as f:
                f.write(
                    "{:02d}h:{:02d}m:{:02d}s".format(
                        saved_time["hour"],
                        saved_time["minute"],
                        saved_time["second"],
                    )
                )
        if answer == False:
            text_box.delete("1.0", "end")
            text_box.insert(
                "end",
                "{:02d}h:{:02d}m:{:02d}s".format(
                    saved_time["hour"],
                    saved_time["minute"],
                    saved_time["second"],
                ),
                "center",
            )


def load_from_file():
    global load

    data_folder = Path(
        "/Users/alexhollingsworth/SOFTWARE_DEVELOPMENT/PROJECTS/freelance-timer/freelance-timer-files"
    )

    tmp_file = data_folder / f"tmp.txt"

    path = filedialog.askopenfilename()

    if path:
        load = True

        with open(path, "r") as f:
            c = f.read()
            hour = int(c[0:2])
            minute = int(c[4:6])
            second = int(c[8:10])

            archived_time["hour"] = hour
            archived_time["minute"] = minute
            archived_time["second"] = second

            text_box.delete("1.0", "end")

            text_box.insert(
                "end",
                "{:02d}h:{:02d}m:{:02d}s".format(
                    archived_time["hour"],
                    archived_time["minute"],
                    archived_time["second"],
                ),
                "center",
            )

            if path == tmp_file:
                os.remove(tmp_file)

        resume_button.config(state=tk.NORMAL)
        start_button.config(state=tk.DISABLED)
    else:
        hour_count = 0
        minute_count = 0
        seconds = 0

        text_box.delete("1.0", "end")

        text_box.insert(
            "end",
            "{:02d}h:{:02d}m:{:02d}s".format(hour_count, minute_count, seconds),
            "center",
        )
        start_button.config(state=tk.NORMAL)
        resume_button.config(state=tk.DISABLED)


# =============== COUNTING =============== #


def start_counting(hour_count, minute_count, seconds, text_box, start_time):
    global keep_feeding
    global pause
    global load

    start_button.config(state=tk.DISABLED)
    stop_button.config(state=tk.NORMAL)
    resume_button.config(state=tk.DISABLED)
    pause_button.config(state=tk.NORMAL)
    load_button.config(state=tk.DISABLED)
    save_button.config(state=tk.DISABLED)

    data_folder = Path(
        "/Users/alexhollingsworth/SOFTWARE_DEVELOPMENT/PROJECTS/freelance-timer/freelance-timer-files"
    )

    tmp_file = data_folder / f"tmp.txt"

    if tmp_file.exists():
        os.remove(tmp_file)

    if pause:
        hour_count = start_time["hour"]
        minute_count = start_time["minute"]
        seconds = start_time["second"]
    if load:
        hour_count = archived_time["hour"]
        minute_count = archived_time["minute"]
        seconds = archived_time["second"]
        load = False

    text_box.delete("1.0", "end")

    if seconds <= 59:
        text_box.insert(
            "end",
            "{:02d}h:{:02d}m:{:02d}s".format(hour_count, minute_count, seconds),
            "center",
        )
        seconds += 1

    if seconds > 59:
        seconds = 0
        minute_count += 1

    if minute_count > 59:
        hour_count += 1
        minute_count = 0

    start_time["hour"] = hour_count
    start_time["minute"] = minute_count
    start_time["second"] = seconds

    with open(tmp_file, "w+") as f:
        f.write(
            "{:02d}h:{:02d}m:{:02d}s".format(
                start_time["hour"],
                start_time["minute"],
                start_time["second"],
            )
        )

    keep_feeding = window.after(
        1000,
        start_counting,
        hour_count,
        minute_count,
        seconds,
        text_box,
        start_time,
    )


def stop_counting(hour_count, minute_count, seconds, text_box):
    global keep_feeding
    global load
    global pause

    start_button.config(state=tk.NORMAL)
    stop_button.config(state=tk.DISABLED)
    resume_button.config(state=tk.DISABLED)
    pause_button.config(state=tk.DISABLED)
    load_button.config(state=tk.NORMAL)
    save_button.config(state=tk.DISABLED)

    start_time_reset()
    load = False
    pause = False

    window.after_cancel(keep_feeding)
    text_box.delete("1.0", "end")

    hour_count = 0
    minute_count = 0
    seconds = 0

    text_box.insert(
        "end",
        "{:02d}h:{:02d}m:{:02d}s".format(hour_count, minute_count, seconds),
        "center",
    )


def pause_counting(hour_count, minute_count, seconds, text_box):
    global pause
    global keep_feeding
    global start_time

    start_button.config(state=tk.DISABLED)
    stop_button.config(state=tk.NORMAL)
    resume_button.config(state=tk.NORMAL)
    load_button.config(state=tk.DISABLED)
    save_button.config(state=tk.NORMAL)
    pause_button.config(state=tk.DISABLED)

    pause = True
    paused_time = {
        "hour": start_time["hour"],
        "minute": start_time["minute"],
        "second": start_time["second"],
    }
    start_time = paused_time

    window.after_cancel(keep_feeding)

    hour_count = hour_count
    minute_count = minute_count
    seconds = seconds

    return paused_time


# =============== DEFAULTS =============== #

second_count = 00
minute_count = 00
hour_count = 00
pause = False
load = False
keep_feeding = None
start_time = {"hour": 00, "minute": 00, "second": 00}
archived_time = {"hour": 00, "minute": 00, "second": 00}

# =============== PANEL & BUTTONS =============== #

window = tk.Tk()

window.geometry("500x400")
window.title("Freelance Timer")

window.grid_columnconfigure(0, weight=1, uniform="buttons")
window.grid_columnconfigure(1, weight=1, uniform="buttons")
window.grid_rowconfigure(2, weight=1)


text_box = tk.Text(
    window,
    width=12,
    height=1,
    font=("Menlo", 28),
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
    bg=window.cget("bg"),
    cursor="arrow",
)
text_box.tag_configure("center", justify="center")
text_box.grid(row=2, column=0, columnspan=2)

start_button = tk.Button(
    window,
    text="Start",
    command=lambda: (
        start_counting(hour_count, minute_count, second_count, text_box, start_time)
    ),
)
start_button.grid(row=3, column=0, sticky="ew", padx=(12, 4), pady=(0, 4))

stop_button = tk.Button(
    window,
    text="Stop",
    command=lambda: stop_counting(hour_count, minute_count, second_count, text_box),
)
stop_button.grid(row=4, column=0, sticky="ew", padx=(12, 4), pady=(0, 12))

pause_button = tk.Button(
    window,
    text="Pause",
    command=lambda: (
        pause_counting(
            hour_count,
            minute_count,
            second_count,
            text_box,
        )
    ),
)
pause_button.grid(row=4, column=1, sticky="ew", padx=(4, 12), pady=(0, 12))

resume_button = tk.Button(
    window,
    text="Resume",
    command=lambda: (
        start_counting(hour_count, minute_count, second_count, text_box, start_time)
    ),
)
resume_button.grid(row=3, column=1, sticky="ew", padx=(4, 12), pady=(0, 4))

save_button = tk.Button(
    window,
    text="Save",
    command=lambda: (write_to_file(start_time)),
)
save_button.grid(row=0, column=1, sticky="ne", padx=(4, 12), pady=(12, 0))

load_button = tk.Button(
    window,
    text="Load",
    command=lambda: (load_from_file()),
)
load_button.grid(row=1, column=1, sticky="ne", padx=(4, 12), pady=(4, 0))

# =============== PROGRAM START UP =============== #

if keep_feeding is None:
    text_box.insert(
        "end",
        "{:02d}h:{:02d}m:{:02d}s".format(hour_count, minute_count, second_count),
        "center",
    )
    resume_button.config(state=tk.DISABLED)
    pause_button.config(state=tk.DISABLED)
    stop_button.config(state=tk.DISABLED)

window.mainloop()
