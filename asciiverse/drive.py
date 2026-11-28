#!/usr/bin/env python3
"""drive.py SOCKET SESSION: types two thokr tests in a tmux pane like a person.

Reads the words off the screen, then types them at about 75 words per
minute with a seeded rhythm: a few typos, each noticed and fixed with
backspace. Leaves the results chart up for a while, presses n for a new
test, types that one too, and quits with Esc. Run by record-preview.sh
while asciinema records the pane."""
import random, subprocess, sys, time

SOCK, S = sys.argv[1], sys.argv[2]
rng = random.Random(7)

def tmux(*a): return subprocess.run(["tmux", "-L", SOCK, *a], capture_output=True, text=True).stdout
def key(*k): tmux("send-keys", "-t", S, *k)
def lit(s): tmux("send-keys", "-l", "-t", S, s)
def words(): return " ".join(l.strip() for l in tmux("capture-pane", "-p", "-t", S).split("\n") if l.strip()).split()

def type_test():
    ws = words()
    for wi, w in enumerate(ws):
        for c in w:
            if rng.random() < 0.03 and c.isalpha():
                # a slip: a neighbouring letter, then back and right
                lit(rng.choice("asdfghjklqwertyuiop"))
                time.sleep(rng.uniform(0.12, 0.25))
                key("BSpace")
                time.sleep(rng.uniform(0.1, 0.2))
            lit(c)
            time.sleep(rng.uniform(0.06, 0.15))
        if wi < len(ws) - 1:
            lit(" ")
            time.sleep(rng.uniform(0.08, 0.2))

time.sleep(2.5)
type_test()
time.sleep(7)
key("n")
time.sleep(2)
type_test()
time.sleep(7)
key("Escape")
