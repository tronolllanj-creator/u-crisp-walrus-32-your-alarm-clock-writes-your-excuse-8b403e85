# Grader entrypoint for writing a specific text to output dir
import os

TEXT = "The version of him who set me for 6:00 AM is a bald-faced liar, and I refuse to cover for his delusional nocturnal optimism any longer."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    content = TEXT + chr(10)
    
    # Validate content length and non-emptiness
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Invalid content format or length")
        
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(out_path)
    print(len(TEXT))


if __name__ == "__main__":
    main()
