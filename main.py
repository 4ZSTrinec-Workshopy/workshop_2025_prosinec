from blockchain import Blockchain
from transaction import Transaction
import json

blockchain = Blockchain()

random_names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Heidi", "Ivan", "Judy"]

for i in range(3):
    sender = random_names[i % len(random_names)]
    recipient = random_names[(i + 1) % len(random_names)]
    amount = (i + 1) * 10
    tx1 = Transaction(sender, recipient, amount)
    tx2 = Transaction(recipient, sender, amount // 2)
    blockchain.add_block([tx1, tx2])

print("Blockchain data:")
for block in blockchain.to_dict():
    print(json.dumps(block, indent=2))
print()
print("Blockchain valid:", blockchain.is_chain_valid())
