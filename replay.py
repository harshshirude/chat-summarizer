import argparse
import json
import time


def load_chat_log(path):
    """Read the chat log from a JSON file and check timestamps never go backwards."""
    with open(path, "r", encoding="utf-8") as file:
        chat_log = json.load(file)

    previous_t = 0
    for message in chat_log:
        if message["t"] < previous_t:
            raise ValueError(f"Timestamps go backwards at t={message['t']}")
        previous_t = message["t"]

    return chat_log


def print_message(message):
    """Handler for one message. This gets replaced by a database save."""
    print(f"[{message['t']:>4}s] {message['user']}: {message['text']}")


def replay(chat_log, handle_message, speed=1.0):
    """Emit each message at its scheduled time, as if the chat were live.

    Each message's due time is measured from one fixed start time, so a slow
    handler never pushes later messages back. If the handler falls behind,
    the next messages are emitted immediately until it catches up.

    speed=1 is real time, speed=10 is ten times faster.
    """
    if speed <= 0:
        raise ValueError("speed must be greater than 0")

    start_time = time.monotonic()
    for message in chat_log:
        due_time = start_time + message["t"] / speed
        wait_seconds = due_time - time.monotonic()
        if wait_seconds > 0:
            time.sleep(wait_seconds)
        handle_message(message)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Replay a saved chat log as if it were live.")
    parser.add_argument("--file", default="chat_log.json", help="path to the chat log JSON")
    parser.add_argument("--speed", type=float, default=1.0, help="playback speed multiplier")
    args = parser.parse_args()

    chat_log = load_chat_log(args.file)
    replay(chat_log, print_message, speed=args.speed)