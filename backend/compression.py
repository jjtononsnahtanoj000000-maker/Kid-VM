"""
zstd compression functions for VM state
"""

import zstandard as zstd

def compress_state(data: bytes) -> bytes:
    cctx = zstd.ZstdCompressor()
    return cctx.compress(data)

def decompress_state(data: bytes) -> bytes:
    dctx = zstd.ZstdDecompressor()
    return dctx.decompress(data)