"""
Handles VM lifecycle: create, start, stop, share
"""

class VMManager:
    def __init__(self):
        self.vms = {}

    def create_vm(self, config):
        vm_id = len(self.vms) + 1
        self.vms[vm_id] = {"config": config, "status": "stopped"}
        return vm_id

    def start_vm(self, vm_id):
        if vm_id in self.vms:
            self.vms[vm_id]["status"] = "running"
            return True
        return False

    def stop_vm(self, vm_id):
        if vm_id in self.vms:
            self.vms[vm_id]["status"] = "stopped"
            return True
        return False

    def share_vm(self, vm_id, user_id):
        if vm_id in self.vms:
            self.vms[vm_id]["shared_with"] = user_id
            return True
        return False