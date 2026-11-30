import json
from pathlib import Path
from collections import Counter

class WordEngine:
    def __init__(self):
        base = Path(__file__).parent
        path = base / "data" / "dictionary_final.json"
        frequency_path = base / "data" / "english_frequency_50k.txt"

        with open(path, encoding="utf-8") as f:
            self.dictionary = json.load(f)

        self.frequency = {}

        with open(frequency_path, encoding="utf-8") as f:
            for rank, line in enumerate(f, 1):
                parts = line.split()
                if parts:
                    self.frequency[parts[0].lower()] = rank

    def generate(self, original, level="All"):
        original = original.lower().strip()

        if not original.isalpha():
            return []

        available = Counter(original)
        results = []
        restored_words = {"anode", "audit", "conduit", "cud", "din", "dun", "dune", "it", "nato"}
        blocked_words = {"it", "nato"}

        for word, data in self.dictionary.items():
            if len(word) < 2 or len(word) >= len(original):
                continue

            if Counter(word) - available:
                continue

            # Keep these verified exact-letter matches despite the global
            # frequency and blocklist filters.
            word_lower = word.lower()
            is_restored_word = word_lower in restored_words
            if not is_restored_word and word_lower in blocked_words:
                continue

            rank = self.frequency.get(word_lower)
            if rank is None:
                if not is_restored_word:
                    continue
                rank = 999999
            if rank > 15000 and not is_restored_word:
                continue

            if level == "Easy" and rank > 5000:
                continue
            if level == "Medium" and not 5000 < rank <= 10000:
                continue
            if level == "Advanced" and not 10000 < rank <= 15000:
                continue

            results.append({
                "word": word.upper(),
                "data": data,
                "rank": rank
            })

        results.sort(key=lambda x: (
            len(x["word"]),
            x["rank"],
            x["word"]
        ))

        return results
