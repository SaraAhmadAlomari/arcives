import sys


def stream_management() -> None:
    sys.stdout.write("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

    sys.stdout.write("Input Stream active. Enter archivist ID: ")
    sys.stdout.flush()
    archivist_id = sys.stdin.readline()

    sys.stdout.write("Input Stream active. Enter status report: ")
    sys.stdout.flush()
    status_report = sys.stdin.readline()

    sys.stdout.write(
        f"\n[STANDARD] Archive status from "
        f"{archivist_id[:-1]}: {status_report}"
    )

    sys.stderr.write(
        "[ALERT] System diagnostic: Communication channels verified\n"
        )

    sys.stdout.write("[STANDARD] Data transmission complete\n")

    sys.stdout.write("\nThree-channel communication test successful.")


if __name__ == "__main__":
    stream_management()
