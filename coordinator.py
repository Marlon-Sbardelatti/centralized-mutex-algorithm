from process import Process


class Coordinator(Process):
    def __init__(self, id: str) -> None:
        super().__init__(id)
        self.queue = []
        self.accessing_resource = False

    def allow_resource_access(self) -> None:
        self.accessing_resource = True
        self.queue[0].process_resource()
        self.queue.pop(0)

    def receive_request(self, process: Process):
        self.queue.append(process)
        if not self.accessing_resource:
            self.allow_resource_access()

    def receive_ok(self):
        self.accessing_resource = False
        if self.queue:
            self.allow_resource_access()
