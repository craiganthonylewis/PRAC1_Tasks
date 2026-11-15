import hashlib
import time


class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # The block's hash depends on its own data AND the previous block's hash
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        # Proof-of-Work: Find a hash starting with a specific number of zeros
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(f"Block {self.index} mined with nonce {self.nonce}: {self.hash}")


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 4  # Requires the hash to start with "0000"

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    def add_block(self, new_block):
        new_block.previous_hash = self.chain[-1].hash
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            # Verify the current block hasn't been tampered with directly
            if current_block.hash != current_block.calculate_hash():
                return False

            # Verify the cryptographic link to the previous block remains intact
            if current_block.previous_hash != previous_block.hash:
                return False
        return True


if __name__ == "__main__":
    print("--- INITIALIZING BLOCKCHAIN ---")
    my_blockchain = Blockchain()

    print("\n--- MINING NEW BLOCKS (Proof of Work) ---")
    my_blockchain.add_block(Block(1, "Log Entry: User Authenticated", ""))
    my_blockchain.add_block(Block(2, "Log Entry: File Accessed", ""))

    print(f"\nIs the blockchain mathematically valid? {my_blockchain.is_chain_valid()}")

    print("\n--- INITIATING TAMPERING ATTACK ---")
    print("Attacker alters Block 1 data to: 'Log Entry: Admin Privileges Escalated'")

    # The attacker changes the data in an earlier block
    my_blockchain.chain[1].data = "Log Entry: Admin Privileges Escalated"

    print(f"\nIs the blockchain valid after tampering? {my_blockchain.is_chain_valid()}")
    if not my_blockchain.is_chain_valid():
        print("TAMPER EVIDENCE DETECTED: The hash chain is broken!")