import unittest
from backend.vm_manager import VMManager

class TestVMManager(unittest.TestCase):
    def setUp(self):
        self.vm = VMManager()

    def test_create_vm(self):
        vm_id = self.vm.create_vm({"os": "Linux"})
        self.assertIn(vm_id, self.vm.vms)

    def test_start_stop_vm(self):
        vm_id = self.vm.create_vm({"os": "Windows"})
        self.assertTrue(self.vm.start_vm(vm_id))
        self.assertEqual(self.vm.vms[vm_id]["status"], "running")
        self.assertTrue(self.vm.stop_vm(vm_id))
        self.assertEqual(self.vm.vms[vm_id]["status"], "stopped")

if __name__ == "__main__":
    unittest.main()