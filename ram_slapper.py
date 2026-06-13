import time

def stress_ram(size_gb):
    print(f"[+] Starting RAM stress: {size_gb} GB")

    block_size = 1024 * 1024
    num_blocks = size_gb * 1024

    data = []

    for i in range(num_blocks):
        block = bytearray(block_size)

        # force write
        for j in range(0, len(block), 4096):
            block[j] = 1

        data.append(block)

        if i % 512 == 0:
            print(f"[+] Allocated {i // 1024} GB")

    print("[+] Allocation complete - stressing...")

    while True:
        for block in data:
            block[0] = (block[0] + 1) % 256

        time.sleep(0.1)


if __name__ == "__main__":
    stress_ram(32)
