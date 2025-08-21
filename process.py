from threading import Thread
from random import randint
import time

from coordinator import Coordinator


class Process:
    def __init__(self, id: str) -> None:
        self.id = id
        self.coordinator: Coordinator = None
        Thread(target=self.run_process()).start()

    def run_process(self):
        time.sleep(randint(10, 25))
        self.request_resource_access()

    def request_resource_access(self) -> None:
        if self.coordinator:
            self.coordinator.receive_request(self)

    def process_resource(self) -> None:
        print(f"Processo {self.id} consumindo recurso...")
        time.sleep(randint(5, 15))
        print(f"Processo {self.id} liberou o recurso...")
        self.coordinator.receive_ok() 
