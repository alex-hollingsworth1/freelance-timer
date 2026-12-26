"""Visual layer for Freelance Timer. No timekeeping or storage logic."""

import tkinter as tk
from dataclasses import dataclass
from tkinter import ttk
from typing import Callable

# Brand palette — matches the indigo and orange Dock icon.
BACKGROUND = "#15122A"
PANEL = "#221C40"
CONTROL = "#30284D"
CONTROL_HOVER = "#42355E"
BORDER = "#3C345B"
TEXT = "#FAF6EE"
MUTED = "#ADA5C4"
DISABLED = "#827A99"
ACCENT = "#FF885C"
ACCENT_HOVER = "#FFA37D"


@dataclass
class TimerUI:
    text_box: tk.Text
    start_button: ttk.Button
    stop_button: ttk.Button
    pause_button: ttk.Button
    resume_button: ttk.Button
    save_button: ttk.Button
    load_button: ttk.Button


def build_ui(
    window: tk.Tk,
    *,
    on_start: Callable,
    on_stop: Callable,
    on_pause: Callable,
    on_resume: Callable,
    on_save: Callable,
    on_load: Callable,
) -> TimerUI:
    """Build the interface and expose the widgets used by main.py."""

    window.title("Freelance Timer")
    window.geometry("500x400")
    window.minsize(460, 380)
    window.configure(bg=BACKGROUND)
    window.grid_columnconfigure(0, weight=1)
    window.grid_rowconfigure(0, weight=1)

    # The macOS native theme ignores some custom button colours.
    # Clam gives us reliable control over the full colour palette.
    style = ttk.Style(window)
    style.theme_use("clam")

    def style_button(name, background, foreground, hover, padding):
        style.configure(
            name,
            background=background,
            foreground=foreground,
            bordercolor=BORDER,
            lightcolor=background,
            darkcolor=background,
            focuscolor=ACCENT,
            relief="flat",
            borderwidth=1,
            padding=padding,
            font=("Helvetica Neue", 12, "bold"),
        )
        style.map(
            name,
            background=[
                ("disabled", PANEL),
                ("pressed", hover),
                ("active", hover),
            ],
            foreground=[("disabled", DISABLED)],
            bordercolor=[("disabled", PANEL), ("focus", ACCENT)],
            lightcolor=[("disabled", PANEL), ("active", hover)],
            darkcolor=[("disabled", PANEL), ("active", hover)],
            relief=[("pressed", "flat")],
        )

    style_button("Timer.Primary.TButton", ACCENT, BACKGROUND, ACCENT_HOVER, (16, 12))
    style_button("Timer.Secondary.TButton", CONTROL, TEXT, CONTROL_HOVER, (16, 12))
    style_button("Timer.File.TButton", BACKGROUND, TEXT, CONTROL, (12, 8))

    body = tk.Frame(window, bg=BACKGROUND, padx=24, pady=20)
    body.grid(row=0, column=0, sticky="nsew")
    body.grid_columnconfigure(0, weight=1)
    body.grid_rowconfigure(1, weight=1)

    header = tk.Frame(body, bg=BACKGROUND)
    header.grid(row=0, column=0, sticky="ew", pady=(0, 18))
    header.grid_columnconfigure(0, weight=1)

    status = tk.Label(
        header,
        text="●  Ready",
        bg=BACKGROUND,
        fg=MUTED,
        font=("Helvetica Neue", 13, "bold"),
    )
    status.grid(row=0, column=0, sticky="w")

    card = tk.Frame(
        body,
        bg=PANEL,
        highlightthickness=1,
        highlightbackground=BORDER,
        highlightcolor=BORDER,
        padx=16,
        pady=18,
    )
    card.grid(row=1, column=0, sticky="nsew")
    card.grid_columnconfigure(0, weight=1)
    card.grid_rowconfigure(0, weight=1)
    card.grid_rowconfigure(2, weight=1)

    tk.Label(
        card,
        text="Elapsed time",
        font=("Helvetica Neue", 13),
        bg=PANEL,
        fg=MUTED,
    ).grid(row=0, column=0, sticky="s", pady=(0, 12))

    # Keep the original Text widget interface: main.py calls delete(),
    # insert() and the "center" tag, so it needs no timer logic changes.
    text_box = tk.Text(
        card,
        width=12,
        height=1,
        font=("Menlo", 32, "bold"),
        relief="flat",
        borderwidth=0,
        highlightthickness=0,
        bg=PANEL,
        fg=TEXT,
        insertbackground=ACCENT,
        selectbackground=CONTROL_HOVER,
        selectforeground=TEXT,
        cursor="arrow",
        wrap="none",
        takefocus=False,
    )
    text_box.tag_configure("center", justify="center")
    text_box.grid(row=1, column=0, sticky="ew")

    # A small live status indicator reflecting existing button states.
    # Refresh after each action, not by running a second timer.
    def refresh_status():
        if pause_button.instate(["!disabled"]):
            label, colour = "●  Tracking time", ACCENT
        elif resume_button.instate(["!disabled"]):
            if stop_button.instate(["!disabled"]):
                label, colour = "●  Paused", MUTED
            else:
                label, colour = "●  Session loaded", ACCENT
        else:
            label, colour = "●  Ready", MUTED
        status.configure(text=label, fg=colour)

    def action(callback):
        def run():
            try:
                return callback()
            finally:
                refresh_status()

        return run

    load_button = ttk.Button(
        header, text="Load", style="Timer.File.TButton", command=action(on_load)
    )
    load_button.grid(row=0, column=1, padx=(8, 4))
    save_button = ttk.Button(
        header, text="Save", style="Timer.File.TButton", command=action(on_save)
    )
    save_button.grid(row=0, column=2)

    controls = tk.Frame(body, bg=BACKGROUND)
    controls.grid(row=2, column=0, sticky="ew", pady=(18, 0))
    controls.grid_columnconfigure((0, 1), weight=1, uniform="control")

    start_button = ttk.Button(
        controls, text="Start", style="Timer.Primary.TButton", command=action(on_start)
    )
    resume_button = ttk.Button(
        controls,
        text="Resume",
        style="Timer.Primary.TButton",
        command=action(on_resume),
    )
    pause_button = ttk.Button(
        controls,
        text="Pause",
        style="Timer.Secondary.TButton",
        command=action(on_pause),
    )
    stop_button = ttk.Button(
        controls, text="Stop", style="Timer.Secondary.TButton", command=action(on_stop)
    )

    start_button.grid(row=0, column=0, sticky="ew", padx=(0, 5), pady=(0, 8))
    resume_button.grid(row=0, column=1, sticky="ew", padx=(5, 0), pady=(0, 8))
    pause_button.grid(row=1, column=0, sticky="ew", padx=(0, 5))
    stop_button.grid(row=1, column=1, sticky="ew", padx=(5, 0))

    window.after_idle(refresh_status)

    return TimerUI(
        text_box,
        start_button,
        stop_button,
        pause_button,
        resume_button,
        save_button,
        load_button,
    )
