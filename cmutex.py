import time
from typing import List
from process import Process
from threading import Thread
import uuid
from random import randint
from datetime import datetime


class CentralizedMutex:
    def __init__(self) -> None:
        self.process_list: List[Process] = []
        Thread(target=self.create_process()).start()

    def handle_process_cycle(self):
        if datetime.now() - self.create_timer == 40:
            pass

    def create_process(self) -> None:
        id = str(uuid.uuid4())
        process = Process(id=id, coordinator=False)
        self.process_list.append(process)
        self.create_timer = datetime.now()

    def kill_coordinator(self) -> None:
        for p in self.process_list:
            if p.is_coordinator:
                self.process_list.remove(p)
                break

        self.kill_timer = datetime.now()
        self.elect_coordinator()

    def elect_coordinator(self) -> None:
        index = randint(0, len(self.process_list))
        coordinator = self.process_list[index]
        coordinator.is_coordinator = True
