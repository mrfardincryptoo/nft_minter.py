import random

# Simulate minting probability for NFT collections
def mint_nft():
    # 5% chance to get a Legendary NFT
    rarity = random.random()
    if rarity > 0.95:
        print("Congrats! You minted a Legendary NFT.")
    else:
        print("You minted a Common NFT.")

mint_nft()
