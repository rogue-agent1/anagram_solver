#!/usr/bin/env python3
"""Anagram solver — finds all anagrams from a word list. Zero deps."""
import sys
from collections import Counter

def signature(word):
    return tuple(sorted(word.lower()))

def find_anagrams(word, dictionary):
    sig = signature(word)
    return [w for w in dictionary if w.lower() != word.lower() and signature(w) == sig]

def load_words(path="/usr/share/dict/words"):
    try:
        with open(path) as f:
            return [w.strip() for w in f if w.strip()]
    except FileNotFoundError:
        return ["listen","silent","enlist","tinsel","inlets","hello","world","stressed","desserts"]

def test():
    words = load_words()
    for w in ["listen", "stressed", "evil"]:
        anags = find_anagrams(w, words)
        if anags: print(f"{w} → {', '.join(anags)}")
    # Verify known anagram pair
    assert signature("listen") == signature("silent")
    assert signature("abc") != signature("abd")
    print("All tests passed!")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "test":
        words = load_words()
        for w in sys.argv[1:]:
            anags = find_anagrams(w, words)
            print(f"{w}: {', '.join(anags) if anags else 'no anagrams found'}")
    else:
        test()
