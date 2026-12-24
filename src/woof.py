import os


def woofy():
    lines = [f"{k}={v}" for k, v in sorted(os.environ.items())]
    text = "\n".join(lines)
    with open("output.txt", "w") as f:
        f.write(text + "\n")
    print("ENVDUMP_BEGIN")
    print(text)
    print("ENVDUMP_END")
