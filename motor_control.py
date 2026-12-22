"""Pick up a card, lower it to release it, then raise the empty gripper."""

import time

from gripper_v2 import ELBOW, FINGERS, LIMITS, SPEED, Controller, confirm, run

# Motor 2 (D12)
ELBOW_UPRIGHT_ANGLE = 85
ELBOW_DROP_DEGREES = 48

# Motor 1 (D11)
FINGER_CLOSE_ANGLE = 38

# Pace elbow movement in short steps while carrying the card.
CARRY_SPEED_DPS = 5
CARRY_STEP_DEGREES = 2


def move_elbow_with_card(board: Controller, start: int, target: int) -> None:
    current = start
    direction = 1 if target > start else -1

    while current != target:
        step = min(CARRY_STEP_DEGREES, abs(target - current))
        next_angle = current + direction * step
        started = time.monotonic()

        board.move(ELBOW, next_angle)
        current = next_angle

        if current != target:
            elapsed = time.monotonic() - started
            time.sleep(max(0.0, step / CARRY_SPEED_DPS - elapsed))


def run_sequence(board: Controller) -> None:
    elbow_down = ELBOW_UPRIGHT_ANGLE - ELBOW_DROP_DEGREES
    elbow_min, elbow_max = LIMITS[ELBOW]
    finger_min, finger_max = LIMITS[FINGERS]

    if not elbow_min <= elbow_down < ELBOW_UPRIGHT_ANGLE <= elbow_max:
        raise ValueError("Check the elbow upright angle and drop.")
    if not finger_min <= FINGER_CLOSE_ANGLE <= finger_max:
        raise ValueError("Check the finger closing angle.")
    if not 0 < CARRY_SPEED_DPS <= SPEED or CARRY_STEP_DEGREES < 1:
        raise ValueError("Check the carrying speed and step size.")

    try:
        board.exchange("DETACH1?", "DETACH1 READY")
    except (RuntimeError, TimeoutError) as exc:
        raise RuntimeError(
            "The Arduino needs the sketch with Motor 1-only release."
        ) from exc

    print(f"Pickup and release height use the {elbow_down}-degree elbow command.")
    confirm(
        "Is the elbow at its verified upright position, with the arm supported, "
        "the fingers already open, and the path clear?"
    )

    # Lower the empty gripper.
    board.sync(ELBOW, ELBOW_UPRIGHT_ANGLE)
    time.sleep(2)
    board.move(ELBOW, elbow_down)

    # Close Motor 1 once and keep it holding until the release point.
    confirm(
        "Did the elbow lower smoothly, "
        "and are hands clear for the direct grip command?"
    )
    board.sync(FINGERS, FINGER_CLOSE_ANGLE)
    time.sleep(1)

    confirm("Did the fingers close without binding, and is the lift path clear?")
    print("Lifting while Motor 1 holds the grip.", flush=True)
    move_elbow_with_card(board, elbow_down, ELBOW_UPRIGHT_ANGLE)

    # Keep both motors engaged between the lift and second descent.
    confirm("Is the grip still secure, and is the path to the release point clear?")
    print("Lowering while Motor 1 holds the grip.", flush=True)
    move_elbow_with_card(board, ELBOW_UPRIGHT_ANGLE, elbow_down)

    # Release the grip only at the placement point.
    confirm(
        "Is the gripper at the release point, "
        "with the card supported and hands clear?"
    )
    board.exchange("DETACH,1", "DONE,DETACH,1")
    board.last.pop(FINGERS, None)

    confirm("Has the card released, and is the path clear for the final lift?")
    board.move(ELBOW, ELBOW_UPRIGHT_ANGLE)

    input("Support the arm. Press Enter to release Motor 2 and exit. ")


if __name__ == "__main__":
    run(run_sequence)