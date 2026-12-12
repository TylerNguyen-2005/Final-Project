import time

def add_contact(contact_book, name, number):
    """
    Add a name/number pair to the contact_book dictionary.
    contact_book: dict mapping name -> phone number
    """
    contact_book[name] = number


def lookup_contact(contact_book, name):
    """
    Look up a name in the contact_book.
    Return the phone number if found, or the string "Not found" if missing.
    """
    return contact_book.get(name, "Not found")


def check_voter(voted_dict, name):
    """
    Check whether 'name' has already voted.
    voted_dict: dict mapping name -> True (if they voted)
    Returns a string message: "Allowed to vote" or "Already voted!"
    Also should mark the name as voted the first time.
    """
    if name in voted_dict:
        return "Already voted!"
    else:
        voted_dict[name] = True
        return "Allowed to vote"


def simulate_server_call(url):
    """
    Pretend this is an expensive network/server call.
    This helper is already implemented for you - do not modify.
    """
    time.sleep(0.01)  # short sleep so the demo runs quickly
    return "Contents of " + url


def get_page(cache, url):
    """
    Return the page contents for 'url', using 'cache' (a dict) to avoid
    repeating expensive simulate_server_call() calls.
    Should print whether this request was a "HIT" or "MISS" before returning.
    """
    if url in cache:
        print("HIT:", url)
        return cache[url]
    else:
        print("MISS:", url)
        result = simulate_server_call(url)
        cache[url] = result
        return result
    

def simple_hash(key, num_slots):
    """
    A simple hash function: sum the character codes of key,
    then mod by num_slots to fit it into the array.
    """
    total = 0
    for char in key:
        total += ord(char)
    return total % num_slots


class MiniHashTable:
    """
    A simplified hash table built on a plain Python list.
    Collisions are handled via chaining: each slot holds a list of
    (key, value) pairs.
    """
    def __init__(self, num_slots):
        self.num_slots = num_slots
        # Each slot starts as an empty list (chain) for collision resolution
        self.slots = [[] for _ in range(num_slots)]
        self.num_items = 0


    def insert(self, key, value):
        """
        Insert key/value into the table using simple_hash to find the slot.
        If key already exists in that slot's chain, update its value.
        Otherwise, append (key, value) to the chain and increase num_items.
        """
        index = simple_hash(key, self.num_slots)
        chain = self.slots[index]
    
        for i in range(len(chain)):
            existing_key, existing_value = chain[i]
            if existing_key == key:
                chain[i] = (key, value)
                return
    
        chain.append((key, value))
        self.num_items += 1


    def get(self, key):
        """
        Retrieve the value associated with key, or None if not found.
        """
        index = simple_hash(key, self.num_slots)
        chain = self.slots[index]
    
        for existing_key, existing_value in chain:
            if existing_key == key:
                return existing_value
    

    def load_factor(self):
        """
        Return the current load factor: num_items / num_slots.
        """
        return self.num_items / self.num_slots


def bad_hash(key, num_slots):
    """
    A deliberately weak hash function: uses only the length of the key.
    This is already implemented for you - it is meant to perform poorly!
    """
    return len(key) % num_slots


def investigate_hash_quality(hash_func, keys, num_slots):
    """
    Build a small array of chains using hash_func on each key in keys.
    Return a tuple: (total_collisions, longest_chain_length)

    A "collision" happens each time a key lands in a slot that already
    has at least one key in it before this key is added.
    """
    chains = [[] for _ in range(num_slots)]
    total_collisions = 0

    for key in keys:
        index = hash_func(key, num_slots)
        if len(chains[index]) >= 1:
            total_collisions += 1
        chains[index].append(key)

    longest_chain_length = 0
    for chain in chains:
        if len(chain) > longest_chain_length:
            longest_chain_length = len(chain)

    return total_collisions, longest_chain_length


if __name__ == "__main__":
    # ---- Part 1 Demo: Contact Book ----
    contact_book = {}
    add_contact(contact_book, "Maggie", "555-1234")
    add_contact(contact_book, "Sam", "555-5678")
    print("Maggie's number:", lookup_contact(contact_book, "Maggie"))
    print("Looking up Sam:", lookup_contact(contact_book, "NotInBook"))

    # ---- Part 1 Demo: Voter Check ----
    voted_dict = {}
    voters_to_check = ["Tom", "Tom", "Lisa"]
    duplicate_attempts = 0
    for voter in voters_to_check:
        result = check_voter(voted_dict, voter)
        print(voter, "->", result)
        if result == "Already voted!":
            duplicate_attempts += 1
    print("Total duplicate vote attempts:", duplicate_attempts)

    page_cache = {}
    urls_to_fetch = [
        "http://site.test/home",
        "http://site.test/about",
        "http://site.test/home",
        "http://site.test/contact",
        "http://site.test/home",
    ]
    for url in urls_to_fetch:
        page = get_page(page_cache, url)
        print(page)

    mini_table = MiniHashTable(5)
    mini_table.insert("apple", 10)
    mini_table.insert("avocado", 20)  # may force a collision with "apple"
    mini_table.insert("banana", 30)
    print("apple ->", mini_table.get("apple"))
    print("avocado ->", mini_table.get("avocado"))
    print("missing key ->", mini_table.get("missing_key"))
    print("Load factor:", mini_table.load_factor())

    sample_keys = [
        "Maggie", "Tom", "Lisa", "Sam", "Ella",
        "Noah", "Ava", "Liam", "Mia", "Ethan",
        "Grace", "Oliver",
    ]
    num_slots = 8

    good_collisions, good_longest = investigate_hash_quality(simple_hash, sample_keys, num_slots)
    print("Simple hash -> collisions:", good_collisions, "longest chain:", good_longest)

    bad_collisions, bad_longest = investigate_hash_quality(bad_hash, sample_keys, num_slots)
    print("Bad hash -> collisions:", bad_collisions, "longest chain:", bad_longest)
