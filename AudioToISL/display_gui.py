import tkinter as tk
from PIL import Image, ImageTk, ImageSequence
from pathlib import Path
from typing import List

class GestureViewer:
    """
    Tkinter viewer that:
    - Shows a gesture (static/animated GIF) for a delay, then closes
    - Plays a sequence of images (spelling letters) one by one
    """

    def __init__(self, title="ISL Gesture Viewer", bg=None):
        self.root = tk.Tk()
        self.root.title(title)
        if bg:
            self.root.configure(bg=bg)

        self.label = tk.Label(self.root)
        self.label.pack(padx=12, pady=12)

        self._frames = []
        self._frame_index = 0
        self._anim_after_id = None

    def _load_gif_frames(self, path: str):
        if not Path(path).exists():
            print(f"❌ Image not found: {path}")
            return [], None

        try:
            img = Image.open(path)
        except Exception as e:
            print(f"❌ Failed to open image '{path}': {e}")
            return [], None

        frames, durations = [], []
        try:
            for frame in ImageSequence.Iterator(img):
                frames.append(ImageTk.PhotoImage(frame.convert("RGBA")))
                durations.append(frame.info.get("duration", img.info.get("duration", 100)))
        except Exception:
            try:
                frames = [ImageTk.PhotoImage(img.convert("RGBA"))]
                durations = [None]
            except Exception as e:
                print(f"❌ Failed to convert image to PhotoImage: {e}")
                return [], None

        if not frames:
            return [], None

        valid_durations = [d for d in durations if isinstance(d, (int, float))]
        avg_duration = int(sum(valid_durations) / len(valid_durations)) if valid_durations else None
        return frames, avg_duration

    def _show_frames_once(self, delay_between_images_ms: int, on_done):
        if not self._frames:
            on_done()
            return

        self._frame_index = 0

        def step():
            if self._frame_index >= len(self._frames):
                on_done()
                return
            frame = self._frames[self._frame_index]
            self.label.configure(image=frame)
            self.label.image = frame
            self._frame_index += 1
            per_frame_delay = 80 if len(self._frames) > 1 else delay_between_images_ms
            self._anim_after_id = self.root.after(per_frame_delay, step)

        step()

    def show_gesture(self, path: str, hold_ms: int = 1500):
        frames, _ = self._load_gif_frames(path)
        if not frames:
            self.root.destroy()
            return

        self._frames = frames

        def on_done():
            self._anim_after_id = self.root.after(hold_ms, self.root.destroy)

        self._show_frames_once(hold_ms, on_done)
        self.root.mainloop()

    def show_spelled_word(self, paths: List[str], per_image_ms: int = 1000):
        paths = [p for p in paths if Path(p).exists()]
        if not paths:
            self.root.destroy()
            return

        current = {"i": 0}

        def next_image():
            if current["i"] >= len(paths):
                self.root.destroy()
                return

            p = paths[current["i"]]
            frames, _ = self._load_gif_frames(p)
            if not frames:
                current["i"] += 1
                self._anim_after_id = self.root.after(100, next_image)
                return

            self._frames = frames

            def on_done():
                current["i"] += 1
                self._anim_after_id = self.root.after(per_image_ms, next_image)

            self._show_frames_once(per_image_ms, on_done)

        next_image()
        self.root.mainloop()

# Convenience functions
def show_gesture(path, delay=1500):
    viewer = GestureViewer()
    viewer.show_gesture(path, hold_ms=delay)

def show_spelled_word(paths, delay=1000):
    viewer = GestureViewer()
    viewer.show_spelled_word(paths, per_image_ms=delay)