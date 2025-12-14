from block import Block
from transaction import Transaction

class Blockchain():
    def __init__(self):
        self.chain = []
        self.difficulty = 4
        self.create_genesis_block()
    
    def create_genesis_block(self):
        genesis_tx = Transaction("network_1", "network_2", 0)
        genesis_block = Block(0, [genesis_tx], "0")
        genesis_block.mine_block(self.difficulty)
        self.chain.append(genesis_block)

    def add_block(self, transactions):
        previous_block = self.chain[-1]
        new_block = Block(len(self.chain), transactions, previous_block.hash())
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
    
    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            prev = self.chain[i - 1]
            curr = self.chain[i]
            if curr.previous_hash != prev.hash():
                return False
            if curr.hash() != curr.hash():
                return False
        return True
    
    def to_dict(self):
        return [{**block.to_dict(), "hash": block.hash()} for block in self.chain]