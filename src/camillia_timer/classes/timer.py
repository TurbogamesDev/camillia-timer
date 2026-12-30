import time


class Timer:
    def __init__(self) -> None:
        self.running: bool = False
        self.pre_pause_seconds: float = 0.0
        self.resume_timestamp: float = 0.0

    def resume(self):
        self.resume_timestamp = time.perf_counter()

        self.running = True

    def pause(self):
        self.pre_pause_seconds += (time.perf_counter() - self.resume_timestamp)

        self.running = False

    def toggle_playstate(self):
        if self.running:
            self.pause()

        else:
            self.resume()

    def get_elapsed_seconds(self) -> float:
        total_seconds: float = self.pre_pause_seconds

        if self.running:
            total_seconds += (time.perf_counter() - self.resume_timestamp)

        return total_seconds

    def get_timer_text(self) -> str:
        return time.strftime(
            "%H:%M:%S",
           time.gmtime(
               self.get_elapsed_seconds()
           )
        )
