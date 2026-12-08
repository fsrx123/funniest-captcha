import os
LINE = "Select all images with traffic lights, then explain to a robot with no eyes why you, a human with eyes, just clicked a fire hydrant."
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
