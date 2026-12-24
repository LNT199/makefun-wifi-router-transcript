from pathlib import Path

ENTRY = "Sorry, I dropped your call — but I delivered your muttered 'fine, I'll quit Friday' to Priya first; she's booked your exit interview."

if __name__ == "__main__":
    print(ENTRY)
    try:
        Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass
