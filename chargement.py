import cv2
from PIL import Image
import matplotlib.pyplot as plt

def charger_image(chemin):
    img = cv2.imread(chemin)
    return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

def afficher_image(img, titre="Image"):
    plt.imshow(img)
    plt.title(titre)
    plt.axis('off')
    plt.show()