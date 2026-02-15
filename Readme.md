# 🌧️ Rain Drops Game (Python + Pygame)

A fun and interactive **Rain Drops survival game** built using **Python and Pygame**.  
The player must dodge falling raindrops, collect power-ups, and survive as long as possible.

---

## 🎮 Gameplay Preview

- Move left and right to avoid raindrops  
- Collect power-ups to gain advantages  
- Survive longer to increase your score  
- Game gets harder over time  

---

## ✨ Features

✅ Smooth player movement  
✅ Increasing difficulty over time  
✅ Power-ups system  
- ❤️ Extra Life (max 5 lives)  
- 🛡️ Shield protection  
- 🐢 Slow motion effect  

✅ Pause / Resume system  
✅ Interactive main menu  
✅ Background music  
✅ Sound effects  
✅ Clean modular code structure  
✅ FPS-controlled game loop  

---

## 🕹️ Controls

| Key | Action |
|-----|--------|
| ⬅️ / ➡️ | Move player |
| **P** | Pause / Resume |
| **Mouse Click** | Menu & pause buttons |
| **ESC** | Back from instructions |

---

## 📁 Project Structure

Rain_Drops_Game/
│
├── main.py
├── game/
│   ├── game.py
│   ├── player.py
│   ├── raindrop.py
│   ├── powerup.py
│   ├── utils.py
│   └── menu.py
│
└── assets/
├── player.png
├── bg-image.png
├── life.png
├── shield.png
├── slow.png
├── bg-music.mp3
├── hit.wav
└── powerup.mp3

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

git clone https://github.com/YOUR-USERNAME/rain-drops-game.git
cd rain-drops-game

### 2️⃣ Install dependencies

pip install pygame

### 3️⃣ Run the game

python main.py


---

## 🧠 How the Game Works

* Raindrops spawn at random positions and fall downward
* Player collision reduces lives
* Power-ups provide temporary advantages
* Game speed increases every 15 seconds
* Game ends when lives reach zero

---

## 🚀 Future Improvements

* 🔊 Volume control
* 🏆 High score saving
* 🌧️ Particle rain effects
* 🎨 Better animations

