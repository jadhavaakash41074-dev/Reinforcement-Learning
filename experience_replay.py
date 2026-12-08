from collections import deque
import random


class ReplayMemory:

    # Create FIFO queue - experience replay
    def __init__(self, maxlen, seed=None):
        self.memory = deque([], maxlen=maxlen)

        if seed is not None:
            random.seed(seed)

    # Add new experience
    def append(self, new_exp):
        self.memory.append(new_exp)

    # Sample random experiences
    def sample(self, sample_size):
        return random.sample(self.memory, sample_size)

    # Current buffer size
    def __len__(self):
        return len(self.memory)