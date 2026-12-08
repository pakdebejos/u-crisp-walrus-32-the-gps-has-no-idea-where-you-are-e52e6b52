"""The GPS Has No Idea Where You Are: one-line entry for make.fun.

The program writes exactly one line - the funniest single line a GPS could say to a completely lost driver, built on its own 'you have arrived' announcement. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 125 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'You have arrived. Not at your destination, obviously, but at a version of yourself that has stopped asking me for directions.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
