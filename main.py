import os

def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        test_path = os.path.join(out_dir, "test.tmp")
        with open(test_path, "w") as f:
            f.write("test")
        os.remove(test_path)
    except Exception:
        out_dir = "./output"
        os.makedirs(out_dir, exist_ok=True)

    excuse = "My automated coffee maker unionized and refused to brew until I agreed to remote Fridays and dental."
    assert len(excuse) <= 160
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse)

if __name__ == "__main__":
    main()
