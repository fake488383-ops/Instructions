"""Desktop UI interaction helper for QA Testing Engineer.

Uses the installed pyautogui package to interact with the active desktop.
Run only in an authorized interactive desktop session. OS security prompts,
locked desktops, remote-session restrictions and missing permissions can block
input capture; this tool reports those limits instead of claiming success.
"""
from __future__ import annotations
import argparse, json, sys, time
from datetime import datetime, timezone
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description="QA desktop UI interaction and evidence capture")
    sub=p.add_subparsers(dest="action",required=True)
    sub.add_parser("capabilities")
    s=sub.add_parser("screenshot"); s.add_argument("--output",default="qa-evidence/manual/screen.png")
    c=sub.add_parser("click"); c.add_argument("--x",type=int,required=True); c.add_argument("--y",type=int,required=True); c.add_argument("--button",choices=["left","right","middle"],default="left")
    k=sub.add_parser("key"); k.add_argument("--keys",nargs="+",required=True)
    t=sub.add_parser("type"); t.add_argument("--text",required=True); t.add_argument("--interval",type=float,default=0.02)
    m=sub.add_parser("move"); m.add_argument("--x",type=int,required=True); m.add_argument("--y",type=int,required=True); m.add_argument("--duration",type=float,default=0.2)
    sc=sub.add_parser("scroll"); sc.add_argument("--clicks",type=int,required=True); sc.add_argument("--x",type=int); sc.add_argument("--y",type=int)
    a=p.parse_args()
    try:
        import pyautogui as ui
    except ImportError:
        print(json.dumps({"status":"BLOCKED","reason":"pyautogui is not installed in this QA Testing environment"})); return 3
    ui.FAILSAFE=True
    if a.action=="capabilities":
        try:
            size=ui.size(); pos=ui.position()
            print(json.dumps({"status":"AVAILABLE","screen_size":list(size),"pointer":list(pos),"failsafe":True,"timestamp":datetime.now(timezone.utc).isoformat()}))
            return 0
        except Exception as e:
            print(json.dumps({"status":"BLOCKED","reason":str(e)})); return 4
    try:
        if a.action=="screenshot":
            out=Path(a.output).resolve(); out.parent.mkdir(parents=True,exist_ok=True); ui.screenshot().save(out)
            print(json.dumps({"status":"CAPTURED","path":str(out),"size":list(ui.size())})); return 0
        if a.action=="click": ui.click(a.x,a.y,button=a.button)
        elif a.action=="key": ui.hotkey(*a.keys) if len(a.keys)>1 else ui.press(a.keys[0])
        elif a.action=="type": ui.write(a.text,interval=max(0,a.interval))
        elif a.action=="move": ui.moveTo(a.x,a.y,duration=max(0,a.duration))
        elif a.action=="scroll":
            if a.x is not None and a.y is not None: ui.moveTo(a.x,a.y)
            ui.scroll(a.clicks)
        print(json.dumps({"status":"ACTION_SENT","action":a.action,"timestamp":datetime.now(timezone.utc).isoformat()})); return 0
    except Exception as e:
        print(json.dumps({"status":"BLOCKED","action":a.action,"reason":str(e)})); return 4
if __name__=="__main__": raise SystemExit(main())
