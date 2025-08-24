from threading import Thread
from random import randint
import time

class Process:
    def __init__(self, id: int) -> None:
        self.id = id
        self.coordinator: Process = None
        Thread(target=self.run_process).start()

    def set_coordinator(self, coordinator):
        self.coordinator = coordinator

    def get_coordinator(self):
        if self.coordinator:
            return self.coordinator.id
        return None
    
    def is_coordinator(self):
        return self == self.coordinator

    def run_process(self):
        while True:
            time.sleep(randint(10, 25))
            if self.is_coordinator():
                break
            self.request_resource_access()

    def request_resource_access(self) -> None:
        if self.coordinator:
            print(f"Processo {self.id} requisitou recurso")
            self.coordinator.receive_request(self)

    def process_resource(self) -> None:
        print(f"Processo {self.id} consumindo recurso...")
        time.sleep(randint(5, 15))
        self.free_resource()

    def free_resource(self):
        print(f"Processo {self.id} liberou o recurso")
        self.coordinator.receive_ok()

    def become_coordinator(self, processes: list):
        for process in processes:
            process.set_coordinator(self)
        self.queue = []
        self.accessing_resource = False

    def allow_resource_access(self) -> None:
        self.accessing_resource = True
        next_process = self.queue.pop(0)
        print(f"Acesso ao recurso concedido ao processo {next_process.id}.")
        self.print_queue()
        next_process.process_resource()

    def receive_request(self, process):
        self.queue.append(process)
        if not self.accessing_resource:
            self.allow_resource_access()

    def receive_ok(self):
        self.accessing_resource = False
        if self.queue:
            self.allow_resource_access()
            
    def print_queue(self) -> None:
        if self.queue:
            ids = ", ".join(str(p.id) for p in self.queue)
            print(f"Processos {ids} estao na fila.")
        else:
            print("A fila esta vazia.")
