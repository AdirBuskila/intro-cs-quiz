# -*- coding: utf-8 -*-
"""App configuration for the video engine (tools/video/vid.py and friends)."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]

APP_NAME = "מבוא למדעי המחשב"
COURSE_CODE = ""
SITE = "https://adirbuskila.github.io/intro-cs-quiz/"
BANK = "questions.json"
SIM_PATHS = ["tools/verify/needhelp"]

# same order, names and icons as course.config.json "needHelp" (the app's course order). The guided levels are C01..
# in every course, so a video id is the course letter + the level number: S03 = c_strings/C03.
COURSES = [
    ("recursion", "רקורסיה", "🔁"),
    ("c_strings", "מחרוזות ב-C", "🔤"),
    ("matrices", "מטריצות ומערכים דו-ממדיים", "🔲"),
    ("array_algos", "אלגוריתמי מערכים יעילים וסדר גודל", "⚡"),
]
LETTER = {"R": "recursion", "S": "c_strings", "M": "matrices", "A": "array_algos"}

BONUS_GOAL = {}

SRC = ROOT / "courses"
# the level files come in two styles: JS object literals (bankId: "…", boss: true) and JSON-quoted keys
# ("bankId": "…", "boss": true); every regex below accepts both
REF = re.compile(r'"?bankId"?\s*:\s*"([^"]+)"')
BOSS = re.compile(r'"?boss"?\s*:\s*true')
GOAL = re.compile(r'"?goal"?\s*:\s*"((?:[^"\\]|\\.)*)"')


def level_file(video_id):
    return SRC / LETTER[video_id[0]] / f"C{video_id[1:3]}.js"


def quiz_ids():
    """bank ids used by any guided-course quiz (level quizzes and the boss levels): never solved in a video"""
    return {m.group(1) for f in SRC.glob("*/*.js") for m in REF.finditer(f.read_text(encoding="utf-8"))}


def boss_ids():
    return quiz_ids()


def is_boss(video_id):
    f = level_file(video_id)
    return f.exists() and BOSS.search(f.read_text(encoding="utf-8")) is not None


def level_goal(course, level_id):
    """level_id is the video id (R03) or the level id (C03)"""
    f = SRC / course / f"C{level_id[1:3]}.js"
    m = GOAL.search(f.read_text(encoding="utf-8")) if f.exists() else None
    return json.loads(f'"{m.group(1)}"') if m else ""
