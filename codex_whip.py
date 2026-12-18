"""A small, unofficial Codex companion. Run with Python 3.10+ and Tk."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import cos, hypot, pi, sin
from time import perf_counter

W, H = 560, 340
DURATION = 1.38
IMPACT = 0.62
PAPER, INK, LINE = "#f4f2ec", "#1b1d23", "#d6d5cf"
PROMPTS = {
    "Vietnamese": "Chạy nhanh hơn nhé: tập trung vào bước tiếp theo có ích nhất, vẫn giữ các kiểm thử cần thiết.",
    "English": "Pick the next useful step and keep it focused. Run the necessary checks before calling it done.",
}
# Frames are authored poses for a curved 2-D line; no external art or code.
POSES = (
    (0.00, ((58,259),(78,215),(110,192),(154,185),(191,189),(211,203),(213,226))),
    (0.23, ((67,230),(73,189),(102,135),(146,106),(194,98),(224,114),(221,152))),
    (0.41, ((73,239),(111,192),(164,150),(226,130),(271,138),(301,159),(309,185))),
    (0.52, ((73,248),(119,232),(174,234),(230,197),(294,162),(340,159),(365,175))),
    (IMPACT, ((76,273),(126,269),(194,260),(263,225),(326,201),(369,183),(395,176))),
    (0.74, ((76,281),(125,277),(197,286),(275,274),(334,248),(379,219),(377,197))),
    (0.91, ((72,279),(107,258),(161,269),(218,297),(274,299),(312,285),(325,262))),
    (1.13, ((59,262),(82,215),(120,192),(167,192),(202,213),(217,240),(214,254))),
    (DURATION, ((58,259),(78,215),(110,192),(154,185),(191,189),(211,203),(213,226))),
)
Point = tuple[float, float]


def mix(a, b, u):
    return a + (b - a) * u


def eased(t):
    v = max(0.0, min(1.0, t))
    return v * v * (3.0 - 2.0 * v)


def pose_at(t: float) -> tuple[Point, ...]:
    t = max(0.0, min(t, DURATION))
    for (a, pa), (b, pb) in zip(POSES, POSES[1:]):
        if t <= b:
            v = eased((t - a) / (b - a))
            return tuple((mix(x, X, v), mix(y, Y, v)) for (x,y),(X,Y) in zip(pa,pb))
    return POSES[-1][1]


def spline(points: tuple[Point, ...], subdivisions=7) -> list[Point]:
    """Sample a smoothly joined path through the art control points."""
    output = []
    for i, (b, c) in enumerate(zip(points, points[1:])):
        a, d = points[max(0, i-1)], points[min(len(points)-1, i+2)]
        for j in range(subdivisions):
            t = j/subdivisions
            output.append(tuple(0.5*((2*q)+(-p+r)*t+(2*p-5*q+4*r-s)*t*t
                                    +(-p+3*q-3*r+s)*t*t*t)
                                for p,q,r,s in zip(a,b,c,d)))
    return output + [points[-1]]


@dataclass
class Playback:
    started: float | None = None
    reduced: bool = False

    def start(self, now: float) -> None:
        self.started = now

    @property
    def duration(self) -> float:
        return 0.22 if self.reduced else DURATION

    def sample(self, now: float) -> tuple[float, bool]:
        if self.started is None:
            return 0.0, False
        elapsed = max(0.0, now-self.started)
        if elapsed >= self.duration:
            self.started = None
            return 0.0, False
        return (IMPACT if self.reduced else elapsed), True


def run_gui() -> int:
    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title("Codex Whip  ·  unofficial")
    root.configure(bg=PAPER)
    root.minsize(490, 475)
    root.geometry("600x515")
    shell = tk.Frame(root, bg=PAPER, padx=17, pady=14)
    shell.pack(fill="both", expand=True)
    label = lambda text, **kw: tk.Label(shell, text=text, bg=PAPER, fg=INK, **kw)
    label("SIDE TOOL   /   01", font=("TkFixedFont", 10)).pack(anchor="w")
    label("Codex Whip", font=("TkDefaultFont", 23, "bold")).pack(anchor="w")
    label("A little nudge, never a real interrupt.", font=("TkDefaultFont", 10)).pack(anchor="w", pady=(2,9))
    canvas = tk.Canvas(shell, bg="#25282e", highlightthickness=0, takefocus=True)
    canvas.pack(fill="both", expand=True)
    ctl = ttk.Frame(shell, padding=(0,10,0,0))
    ctl.pack(fill="x")
    pin = tk.BooleanVar()
    less = tk.BooleanVar()
    lang = tk.StringVar(value="Vietnamese")
    status = tk.StringVar(value="Space / click to animate · Copy to paste in Codex")
    motion = Playback()
    job = None

    def draw(t=0.0, live=False):
        canvas.delete("scene")
        width, height = canvas.winfo_width(), canvas.winfo_height()
        k = min(width/W, height/H)
        if k <= .015:
            return
        ox, oy = (width-W*k)/2, (height-H*k)/2
        def put(x,y):
            return ox+x*k, oy+y*k
        def points(seq):
            return [v for x,y in seq for v in put(x,y)]
        def stroke(seq, color, size):
            canvas.create_line(*points(seq), fill=color, width=max(1,k*size),
                               capstyle=tk.ROUND, joinstyle=tk.ROUND, tags="scene")
        def box(a,b,c,d,color,oval=False):
            (canvas.create_oval if oval else canvas.create_rectangle)(
                *put(a,b),*put(c,d),fill=color,outline="",tags="scene")
        def text(x,y,value,size,color="#f5f4ee"):
            canvas.create_text(*put(x,y),text=value,fill=color,
                               font=("TkDefaultFont",max(7,int(size*k)),"bold"),tags="scene")
        for x in range(16,W,18):
            for y in range(20,H-22,18):
                box(x,y,x+1.5,y+1.5,"#3a3e48")
        dt=t-IMPACT
        j=0 if not live or dt<0 or motion.reduced else sin(dt*19)*max(0,1-dt/.6)
        x,y=456+30*j,178-20*j
        box(x-45,250,x+45,264,"#191b20",True)
        box(x-59,y-62,x+59,y+62,"#5060c5",True)
        box(x-55,y-60,x+55,y+55,"#8291ff",True)
        stroke([(x-25,y-13),(x-8,y),(x-25,y+13)],"#fff",5)
        stroke([(x+1,y+14),(x+25,y+14)],"#fff",5)
        text(x,284,"CODEX",11)
        path=spline(pose_at(t))
        stroke(path,"#fff9f0",11)
        stroke(path[:9],"#fff9f0",16)
        stroke(path,"#111",6)
        stroke(path[:9],"#111",11)
        if live and 0<=dt<.28:
            r=19+90*dt
            for n in range(8):
                a=n*pi/4+0.18
                stroke([(397+r*cos(a),176+r*sin(a)),
                        (397+(r+7)*cos(a),176+(r+7)*sin(a))],"#ffce7b",2.6)
            text(369,109,"CHẠY NHANH HƠN" if lang.get()=="Vietnamese" else "GO FASTER",20)

    def tick():
        nonlocal job
        job = None
        t, active = motion.sample(perf_counter())
        draw(t,active)
        if active:
            job = root.after(16,tick)

    def play(_event=None):
        nonlocal job
        if job is not None:
            root.after_cancel(job)
            job = None
        motion.reduced = less.get()
        motion.start(perf_counter())
        tick()
        return "break"

    def copy():
        root.clipboard_clear()
        root.clipboard_append(PROMPTS[lang.get()])
        status.set("Copied. Paste it into Codex whenever you're ready.")

    def topmost():
        try:
            root.wm_attributes("-topmost", pin.get())
        except tk.TclError:
            pin.set(False)
            status.set("Your window manager did not accept always on top.")

    ttk.Button(ctl,text="Whip",command=play).pack(side="left")
    ttk.Button(ctl,text="Copy nudge",command=copy).pack(side="left",padx=(6,10))
    ttk.Combobox(ctl,textvariable=lang,values=tuple(PROMPTS),state="readonly",width=11).pack(side="left")
    ttk.Checkbutton(ctl,text="Pin",variable=pin,command=topmost).pack(side="right")
    ttk.Checkbutton(ctl,text="Reduce motion",variable=less).pack(side="right",padx=(0,7))
    tk.Label(shell,textvariable=status,bg=PAPER,fg=INK,anchor="w",
             font=("TkDefaultFont",9)).pack(fill="x",pady=(6,0))
    canvas.bind("<Button-1>",play)
    canvas.bind("<space>",play)
    def redraw(_event):
        if job is None:
            draw()
    canvas.bind("<Configure>",redraw)
    def space_on_root(event):
        if event.widget is root:
            return play(event)
        return None
    root.bind("<space>",space_on_root)
    root.after_idle(canvas.focus_set)
    root.mainloop()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version="Codex Whip 0.1.0")
    parser.add_argument("--check", action="store_true", help="validate without opening a window")
    args = parser.parse_args()
    if args.check:
        path=spline(pose_at(IMPACT))
        if hypot(path[-1][0]-395,path[-1][1]-176)>.01:
            raise SystemExit("Invalid impact pose")
        print("OK · animation and prompts ready")
        return 0
    try:
        return run_gui()
    except ImportError as e:
        raise SystemExit("Tk is required. Verify with: python -m tkinter") from e
    except Exception as e:
        if type(e).__name__ == "TclError":
            raise SystemExit(f"Cannot open the desktop window: {e}") from e
        raise


if __name__ == "__main__":
    raise SystemExit(main())
