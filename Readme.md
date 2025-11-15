# 🎨 Générateur de Moodboards avec Stable Diffusion

Un outil local pour générer des moodboards à partir de descriptions textuelles, en utilisant **Stable Diffusion** et une interface **Gradio**.

---

## 📌 Fonctionnalités
- Génération d'images locales avec Stable Diffusion.
- Création automatique de moodboards (grilles d'images).
- Interface utilisateur simple avec Gradio.
- Personnalisation du nombre d'images et de la disposition de la grille.

---

## 🛠 Prérequis
- Python 3.8 ou supérieur
- Une carte graphique NVIDIA (recommandé pour de meilleures performances)
- CUDA (si tu utilises un GPU NVIDIA)

---

## 📦 Installation

1. Clone ce dépôt ou télécharge les fichiers.
2. Crée un environnement virtuel et active le
3. Installe les dépendances :
   ```bash
   pip install torch diffusers gradio pillow

Si tu utilises un GPU, installe aussi torch avec support CUDA :

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```   

## 🚀 Utilisation

Lance le script :
```bash
python index.py
```  
Génère un moodboard :

- Décris ton moodboard (ex: "salon scandinave bleu, plantes vertes, lumineux").
- Choisis le nombre d'images et le nombre de colonnes.
- Clique sur "Générer" et attends la création du moodboard.

🎛 Paramètres

| Paramètre      | Description                                  | Valeur par défaut |
|----------------|----------------------------------------------|-------------------|
| prompt         | Description textuelle du moodboard           | -                 |
| num_images     | Nombre d'images à générer (1-6)              | 4                 |
| grid_columns   | Nombre de colonnes dans le moodboard (1-3)   | 2                 |



⚠️ Notes

- GPU requis : Sans GPU, la génération sera très lente.
- Espace disque : Les images temporaires sont sauvegardées dans le dossier courant.
- Modèle : Le script utilise runwayml/stable-diffusion-v1-5 par défaut.

🔧 Personnalisation

Pour changer le modèle Stable Diffusion, modifie la ligne :
```bash
pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5", ...)
``` 
Pour ajuster la qualité des images, modifie le prompt dans la fonction generate_moodboard.


📂 Structure du projet
```bash
├── index.py   # Script principal
├── README.md          # Ce fichier
└── moodboard_*.png    # Moodboards générés (après exécution)
``` 