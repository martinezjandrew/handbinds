import time


class DetectedGesture:
    """
    Tracks gestures detected voer time and determines whether a gesture
    is active once enough consistent detections have been observed within a timout period.

    Attributes:
        candidates (dict): Stores detected gestures and their counts.
        candidates_size (int): Minimum number of detections needed to confirm a gesture.
        timeout (float): Maximum time (in seconds) to accumulate detections before resetting.
        last_update (float): Timestamp of the last detected gesture.
        active_gesture (bool): Confirms whether there's an active gesture, which further gestures being considered.
    """

    def __init__(self, candidates_size=5, timeout=1):
        self.candidates = dict()
        self.candidates_size = candidates_size
        self.timeout = timeout
        self.last_update = time.time()
        self.active_gesture = None

    def add_detected_gesture(self, detected_gesture: str | None) -> str | None:
        """
        Adds a newly detected gesture and determines if a stable gesture has emerged.

        This method determines a count of recently detected gestures. If a gesture
        is consistently detected enough times (>= candidates_size) without a timeout,
        it is marked as the active gesture. If no gesture is detected for longer than
        the timeout, the history is reset.

        Args:
            detected_gesture (str or None): The newly detected gesture, or None if no gesture was detected.
        """

        # Reset candidates if timeout has passed
        current_time = time.time()

        if current_time - self.last_update > self.timeout:
            self.candidates.clear()
            self.last_update = current_time
            self.active_gesture = None
            return None

        # Increment count for the detected gesture
        if detected_gesture is not None:
            self.candidates[detected_gesture] = (
                self.candidates.get(detected_gesture, 0) + 1
            )
            self.last_update = current_time

        # Determined winner if enough detections have been observed
        if (
            self.active_gesture is None
            and sum(self.candidates.values()) >= self.candidates_size
        ):
            winner = max(self.candidates.items(), key=lambda item: item[1])[0]
            self.candidates = dict()
            self.active_gesture = True
            return winner

        # Clear active gesture if no gesture is currently detected
        if detected_gesture is None and self.active_gesture is not None:
            self.active_gesture = None

        return None
