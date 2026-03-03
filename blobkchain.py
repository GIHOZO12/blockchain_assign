import hashlib
import datetime
import json


# ----------------------------
# Transaction Class
# ----------------------------
class Transaction:
    def __init__(self, sender, receiver, amount):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount

    def to_dict(self):
        return {
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount
        }


# ----------------------------
# Block Class
# ----------------------------
class Block:
    def __init__(self, index, timestamp, transactions, previous_hash=""):
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions  # list of transactions
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = (
            str(self.index) +
            str(self.timestamp) +
            json.dumps([tx.to_dict() for tx in self.transactions], sort_keys=True) +
            str(self.previous_hash) +
            str(self.nonce)
        )
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        print(f" Mining block {self.index}...")
        target = "0" * difficulty

        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()

        print(f" Block mined!")
        print(f"Hash: {self.hash}")
        print(f"Nonce: {self.nonce}\n")


# ----------------------------
# Blockchain Class
# ----------------------------
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 4
        self.pending_transactions = []

    def create_genesis_block(self):
        return Block(0, datetime.datetime.now(), [], "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_transaction(self, transaction):
        self.pending_transactions.append(transaction)

    def mine_pending_transactions(self):
        block = Block(
            len(self.chain),
            datetime.datetime.now(),
            self.pending_transactions,
            self.get_latest_block().hash
        )

        block.mine_block(self.difficulty)
        self.chain.append(block)

        # Clear pending transactions
        self.pending_transactions = []

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            # Check if current hash is correct
            if current.hash != current.calculate_hash():
                print(" Current hash is invalid!")
                return False

            # Check previous hash reference
            if current.previous_hash != previous.hash:
                print(" Previous hash mismatch!")
                return False

        print(" Blockchain is valid.")
        return True


# ----------------------------
# Main Simulation
# ----------------------------
if __name__ == "__main__":

    my_blockchain = Blockchain()

    # Add transactions
    my_blockchain.add_transaction(Transaction("Alice", "Bob", 50))
    my_blockchain.add_transaction(Transaction("Bob", "Charlie", 25))

    # Mine block
    my_blockchain.mine_pending_transactions()

    # Add more transactions
    my_blockchain.add_transaction(Transaction("Charlie", "David", 10))

    # Mine another block
    my_blockchain.mine_pending_transactions()

    print("Checking blockchain validity...")
    my_blockchain.is_chain_valid()

    # ----------------------------
    # Simulate Tampering
    # ----------------------------
    print("\n Tampering with blockchain...")
    my_blockchain.chain[1].transactions[0].amount = 1000

    print("Re-checking blockchain validity after tampering...")
    my_blockchain.is_chain_valid()