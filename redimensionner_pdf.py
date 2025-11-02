import os
from reportlab.pdfgen.canvas import Canvas
from pdf2image import convert_from_path
from PIL import Image

# Désactiver la sécurité Pillow pour images très grandes
Image.MAX_IMAGE_PIXELS = None

# Fichier à traiter
input_path = "fichier_modifie_bleu_en_rouge.pdf"
output_path = "fichier_1m_x_1m.pdf"

# Dimensions pour 1 mètre × 1 mètre
target_width = 2835
target_height = 2835
dpi_resolution = 600

print(f"📄 Traitement du fichier : {input_path}")

# Convertir en images à 600 DPI
images = convert_from_path(input_path, dpi=dpi_resolution)

# Créer le PDF de sortie
canvas = Canvas(output_path, pagesize=(target_width, target_height))
temp_files = []

for i, img in enumerate(images):
    img = img.resize((target_width, target_height), Image.LANCZOS)
    temp_img_path = f"temp_page_{i}.jpg"
    img.save(temp_img_path, "JPEG")
    canvas.drawImage(temp_img_path, 0, 0, width=target_width, height=target_height)
    canvas.showPage()
    temp_files.append(temp_img_path)

canvas.save()
print(f"✅ PDF généré : {output_path}")

# Supprimer les fichiers temporaires
for temp_file in temp_files:
    if os.path.exists(temp_file):
        os.remove(temp_file)

print("🧹 Fichiers temporaires supprimés.")
