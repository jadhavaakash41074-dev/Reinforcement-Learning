# 🐦 Flappy Bird AI – Deep Q-Network (DQN) Reinforcement Learning

An AI agent that learns to play **Flappy Bird** using Deep Reinforcement Learning (DRL) and the Deep Q-Network (DQN) algorithm, implemented with PyTorch.

The agent interacts with the Flappy Bird environment, learns from its actions and rewards, and gradually improves its gameplay through experience replay and Q-learning.

## 🚀 Project Overview

This project demonstrates how an intelligent agent can learn optimal actions through trial and error without being explicitly programmed with game-playing rules.

Using **Deep Q-Learning**, the agent learns when to flap and when to avoid flapping based on the current game state.

## ✨ Key Features

- **Deep Q-Network (DQN):** Neural network-based Q-value estimation.
- **Target Network:** Improves training stability by periodically synchronizing network weights.
- **Experience Replay:** Stores past experiences in a FIFO replay buffer and samples random batches for training.
- **Epsilon-Greedy Exploration:** Balances exploration and exploitation during learning.
- **Configurable Hyperparameters:** Training settings managed through `parameters.yaml`.
- **Multiple Device Support:** PyTorch CPU, CUDA and Apple MPS support where available.
- **Human Gameplay:** Play Flappy Bird manually using keyboard controls.
- **Model Evaluation:** Load and test the trained agent in the game environment.

## 🧠 Reinforcement Learning Architecture

The agent follows the Deep Q-Network learning process:

1. Observe the current state of the game.
2. Select an action using an epsilon-greedy policy.
3. Perform the action in the environment.
4. Receive the next state, reward and termination signal.
5. Store the experience in the replay buffer.
6. Sample a random mini-batch and train the Q-network.
7. Periodically synchronize the target network.

### DQN Network Architecture

| Component | Configuration |
|---|---|
| Input Layer | 12 State Features |
| Hidden Layer | 256 Neurons |
| Activation | ReLU |
| Output Layer | 2 Q-values |
| Actions | No Flap / Flap |
| Algorithm | Deep Q-Network |

**Learning Components:**
- Policy Network – Predicts Q-values for available actions.
- Target Network – Provides stable target Q-value estimates.
- Replay Buffer – Stores and samples previous experiences.
- Epsilon-Greedy Policy – Controls random exploration.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyTorch | Deep learning and neural networks |
| Gymnasium | Reinforcement learning environment API |
| Flappy Bird Gymnasium | Game simulation |
| Pygame | Game rendering and keyboard interaction |
| NumPy | Numerical operations |
| PyYAML | Hyperparameter configuration |

## 📂 Project Structure

```text
FlappyBird_PL/
│
├── agent.py
│   └── DQN agent, training and testing logic
│
├── dqn.py
│   └── Neural network architecture
│
├── experience_replay.py
│   └── FIFO experience replay buffer
│
├── Game_Flappy_bird.py
│   └── Manual gameplay implementation
│
├── parameters.yaml
│   └── Training hyperparameters
│
├── requirements.txt
│   └── Project dependencies
│
└── runs/
    ├── flappybirdv0.pt
    └── flappybirdv0.log
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/jadhavaakash41074-dev/Reinforcement-Learning.git
```

**2. Navigate to the project directory**

```bash
cd Reinforcement-Learning/FlappyBird_PL
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install torch torchvision torchaudio
pip install gymnasium flappy-bird-gymnasium pygame pyyaml numpy
```

## 🎮 Usage

### 1. Play the Game Manually

Run the game and control the bird using the keyboard.

```bash
python Game_Flappy_bird.py
```

### 2. Train the DQN Agent

Start training using the configured hyperparameters:

```bash
python agent.py flappybirdv0 --train
```

During training:
- The agent explores different actions.
- Experiences are stored in replay memory.
- The neural network learns from sampled experiences.
- The target network is periodically synchronized.
- Model checkpoints and training logs are saved in the `runs/` directory.

### 3. Test the Trained Agent

Run the trained model:

```bash
python agent.py flappybirdv0
```

**Note:** Make sure the trained model checkpoint exists at the expected location before testing.

## 📊 Hyperparameter Configuration

Training parameters are managed through `parameters.yaml`.

| Parameter | Value | Description |
|---|---:|---|
| env_id | FlappyBird-v0 | Environment ID |
| epsilon_init | 1.0 | Initial exploration rate |
| epsilon_min | 0.05 | Minimum exploration rate |
| epsilon_decay | 0.995 | Exploration decay rate |
| replay_memory_size | 100000 | Replay buffer capacity |
| mini_batch_size | 32 | Training batch size |
| network_sync_rate | 10 | Target network sync interval |
| alpha | 0.0001 | Learning rate |
| gamma | 0.99 | Discount factor |
| reward_threshold | 1000 | Episode reward threshold |

## 📈 Training Output

The project saves training-related files in the `runs/` directory.

- `flappybirdv0.pt` – Saved model checkpoint.
- `flappybirdv0.log` – Training reward and progress logs.

## 🔮 Future Improvements

- Add training reward and episode performance visualizations.
- Experiment with Double DQN and Dueling DQN.
- Implement prioritized experience replay.
- Compare different network architectures and hyperparameters.
- Improve training efficiency and agent performance.

## 🎯 Learning Outcomes

Through this project, I explored:

- Fundamentals of Reinforcement Learning.
- Deep Q-Learning and Bellman equation concepts.
- Experience Replay and Target Networks.
- Exploration vs. Exploitation strategies.
- Building and training neural networks with PyTorch.
- Integrating AI agents with Gymnasium environments.

## 👨‍💻 Author

**Aakash Jadhava**

B.E. Computer Engineering | AI/ML & Deep Learning Enthusiast

- GitHub: [jadhavaakash41074-dev](https://github.com/jadhavaakash41074-dev)

---

⭐ If you find this project interesting, feel free to explore the repository and give it a star!
