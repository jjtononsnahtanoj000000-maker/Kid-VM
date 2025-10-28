import unittest
from backend.compression import compress_state, decompress_state

class TestCompression(unittest.TestCase):
    def test_compress_decompress(self):
        data = b"hello world"
        compressed = compress_state(data)
        decompressed = decompress_state(compressed)
        self.assertEqual(decompressed, data)

if __name__ == "__main__":
    unittest.main()