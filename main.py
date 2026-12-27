import os

LINE = (
    "Relax \u2014 99% is basically done. I just spared you watching your "
    "file meet the folder named FINAL_final2 and enter witness protection."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
