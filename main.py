LINE = (
    "6 a.m., star bending my neck, lights toasting one side, tinsel itching, macaroni ornament stabbing me, "
    "unwatered since Tuesday: Merry Christmas, I am the only one here not getting a present."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
