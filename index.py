import gradio as gr
from diffusers import StableDiffusionPipeline
import torch
from PIL import Image
import uuid

# --------------------------------------------------------------------
# Charger Stable Diffusion en local
# --------------------------------------------------------------------

device = "cuda" if torch.cuda.is_available() else "cpu"
print("Device utilisé :", device)

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16 if device == "cuda" else torch.float32
)
pipe.to(device)


# --------------------------------------------------------------------
# Génération d’une image locale
# --------------------------------------------------------------------
def generate_image(prompt, output_path):
    image = pipe(prompt).images[0]
    image.save(output_path)
    return output_path


# --------------------------------------------------------------------
# Création du moodboard
# --------------------------------------------------------------------
def create_moodboard(image_paths, output_path="moodboard.png", grid_size=(2, 2)):
    images = [Image.open(path) for path in image_paths]
    widths, heights = zip(*(img.size for img in images))

    max_width = max(widths)
    max_height = max(heights)

    moodboard_width = max_width * grid_size[0]
    moodboard_height = max_height * grid_size[1]

    moodboard = Image.new("RGB", (moodboard_width, moodboard_height), color=(255, 255, 255))

    for index, img in enumerate(images):
        row = index // grid_size[0]
        col = index % grid_size[0]
        x_offset = col * max_width
        y_offset = row * max_height
        moodboard.paste(img, (x_offset, y_offset))

    moodboard.save(output_path)
    return output_path


# --------------------------------------------------------------------
# Génération globale du moodboard
# --------------------------------------------------------------------
def generate_moodboard(prompt, num_images=10, grid_columns=2):
    grid_rows = (num_images + grid_columns - 1) // grid_columns

    image_paths = []

    for i in range(num_images):
        temp_path = f"temp_{uuid.uuid4().hex}.png"
        final_prompt = f"{prompt}, high quality, 4k, interior design, variant {i+1}"

        image_path = generate_image(final_prompt, temp_path)
        image_paths.append(image_path)

    moodboard_path = create_moodboard(
        image_paths,
        output_path=f"moodboard_{uuid.uuid4().hex}.png",
        grid_size=(grid_columns, grid_rows)
    )

    return moodboard_path


# --------------------------------------------------------------------
# Interface Gradio
# --------------------------------------------------------------------
with gr.Blocks(title="Générateur de Moodboard (Local)") as demo:
    gr.Markdown("# 🎨 Générateur de Moodboards ")
    gr.Markdown("Décris ton moodboard et génère des images en local avec Stable Diffusion !")

    with gr.Row():
        with gr.Column():
            prompt = gr.Textbox(
                label="Description du moodboard",
                placeholder="Ex: salon scandinave bleu, plantes vertes, lumineux...",
                lines=3
            )
            num_images = gr.Slider(
                label="Nombre d'images",
                minimum=1,
                maximum=6,
                value=4,
                step=1
            )
            grid_columns = gr.Slider(
                label="Colonnes",
                minimum=1,
                maximum=3,
                value=2,
                step=1
            )
            submit_btn = gr.Button("Générer")

        with gr.Column():
            moodboard_output = gr.Image(label="Moodboard généré")

    submit_btn.click(
        fn=generate_moodboard,
        inputs=[prompt, num_images, grid_columns],
        outputs=moodboard_output
    )

demo.launch()
