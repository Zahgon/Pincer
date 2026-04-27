# Copyright Pincer 2021-Present
# Full MIT License can be found in `LICENSE` at the project root.

from time import time


class SlidingWindow:
    def __init__(self, capacity: int, time_unit: float):
        self.capacity: int = capacity
        self.time_unit: float = time_unit

        self.__cur_time: float = time()
        self.__pre_count: int = capacity
        self.__cur_count: int = 0

    def allow(self) -> bool:
        # TODO: fix docs
        """

        Returns
        -------

        """
        pass
