from random import randint
import time
from typing import List
from process import Process
from threading import Thread
from datetime import datetime


class CentralizedMutex:
    def __init__(self) -> None:
        self.process_list: List[Process] = []
        self.coordinator: Process = None
        Thread(target=self.init_process_generator).start()
        Thread(target=self.init_coordinator_killer).start()

    def init_process_generator(self):
        print("Gerador de processos iniciado")
        while(True):
            self.create_process()
            time.sleep(40)

    def create_process(self) -> None:
        id = randint(100, 999)

        while self.process_id_already_exists(id):
            id = randint(100, 999)
    
        process = Process(id=id)
        self.process_list.append(process)
        print(f"[+] Novo processo gerado: {process.id}. Processos vivos: {len(self.process_list)}")

        if self.coordinator:
            process.set_coordinator(self.coordinator)

    def init_coordinator_killer(self):
        print("Matador de coordenadores iniciado")
        while(True):
            time.sleep(60)
            self.kill_coordinator()

    def kill_coordinator(self) -> None:
        for process in self.process_list:
            if process.is_coordinator():
                self.process_list.remove(process)
                print(f"[!] Coordenador morto: {process.id}. Processos vivos: {len(self.process_list)}")
                break
        self.elect_coordinator()
    
    def elect_coordinator(self) -> Process:
        index = randint(0, (len(self.process_list) - 1))
        self.coordinator = self.process_list[index]

        self.set_new_coordinator(self.coordinator)

    def set_new_coordinator(self, new_coordinator):
        for process in self.process_list:
            if process.id == new_coordinator.id:
                process.become_coordinator(self.process_list)
                print(f"[!] Novo coordenador: {process.id}")
                break
      
    def process_id_already_exists(self, id) -> bool:
        for p in self.process_list:
            if p.id == id:
                return True
        
        return False