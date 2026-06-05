import os
import json
from datetime import datetime


def save_chat_history(
    predicted_disease,
    question,
    answer
):

    history_file = (
        "chat_history.json"
    )

    today = datetime.now(
    ).strftime(
        "%Y-%m-%d"
    )

    current_time = (
        datetime.now()
        .strftime("%H:%M:%S")
    )

    new_chat = {
        "question":
        question,

        "answer":
        answer
    }

    # Load history
    if os.path.exists(
        history_file
    ):

        with open(
            history_file,
            "r"
        ) as f:

            try:
                history = (
                    json.load(f)
                )

            except:
                history = []

    else:
        history = []

    # New session
    if (
        len(history) == 0
        or history[-1][
            "date"
        ] != today
    ):

        session_number = (
            len(history) + 1
        )

        new_session = {

            "session":
            session_number,

            "date":
            today,

            "start_time":
            current_time,

            "disease":
            predicted_disease,

            "chats":
            [new_chat]
        }

        history.append(
            new_session
        )

    # Existing session
    else:

        history[-1][
            "chats"
        ].append(
            new_chat
        )

    # Save file
    with open(
        history_file,
        "w"
    ) as f:

        json.dump(
            history,
            f,
            indent=4
        )
