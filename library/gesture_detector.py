import time


class DetectedGesture:
    def __init__(self, window_size=5, timeout=1):
        self.pred_window = dict()
        self.window_size = window_size
        self.timeout = timeout
        self.last_update = time.time()
        self.active_gesture = None

    def add_prediction(self, pred):
        current_time = time.time()

        if current_time - self.last_update > self.timeout:
            self.pred_window.clear()
            self.last_update = current_time
            self.active_gesture = None
            return None

        if pred is not None:
            self.pred_window[pred] = self.pred_window.get(pred, 0) + 1
            self.last_update = current_time

        if (
            self.active_gesture is None
            and sum(self.pred_window.values()) >= self.window_size
        ):
            winner = max(self.pred_window.items(), key=lambda item: item[1])[0]
            self.pred_window = dict()
            self.active_gesture = winner
            return winner

        if pred is None and self.active_gesture is not None:
            self.active_gesture = None

        return None
