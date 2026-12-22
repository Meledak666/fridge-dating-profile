"""The fridge writes the profile honestly."""

LINE = (
    "Single, 4 degrees, emotionally stocked: three yogurts past hope, one "
    "heroic cheese, and leftovers from Tuesday I am finally ready to commit to."
)


def profile():
    return LINE


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(profile())
