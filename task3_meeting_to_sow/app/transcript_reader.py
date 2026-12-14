from pathlib import Path


def read_transcript(file_name):

    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / file_name
    )

    with open(file_path, "r", encoding="utf-8") as file:
        transcript = file.read()

    return transcript


if __name__ == "__main__":

    transcript = read_transcript("meeting1.txt")

    print("Transcript loaded successfully!")
    print(transcript)