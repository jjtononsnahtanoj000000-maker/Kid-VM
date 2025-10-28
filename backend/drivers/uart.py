"""
UART driver stub
"""

class UARTDriver:
    def send(self, data):
        print(f"UART send: {data}")

    def receive(self):
        return "UART data received"