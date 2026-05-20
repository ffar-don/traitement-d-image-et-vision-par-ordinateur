import cv2
import numpy as np
import matplotlib.pyplot as plt

def histogramme(img):
    plt.figure()
    couleurs = ('r', 'g', 'b')
    for i, c in enumerate(couleurs):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(hist, color=c)
    plt.title("Histogramme RGB")
    plt.show()


def moments_image(img, parent):
    import tkinter as tk
    from tkinter.scrolledtext import ScrolledText
    import cv2

    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    m = cv2.moments(gray)

    texte = ""
    for key, value in m.items():
        texte += f"{key} : {value:.2f}\n"

    fenetre = tk.Toplevel(parent)
    fenetre.title("Moments de l'image")
    fenetre.geometry("400x400")

    txt = ScrolledText(fenetre)
    txt.pack(expand=True, fill="both")

    txt.insert("end", texte)
    txt.config(state="disabled")

    fenetre.lift()
    fenetre.focus_force()
def morphologie(img):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    kernel = np.ones((5,5), np.uint8)

    erosion = cv2.erode(gray, kernel)
    dilatation = cv2.dilate(gray, kernel)

    cv2.imshow("Erosion", erosion)
    cv2.imshow("Dilatation", dilatation)
    cv2.waitKey(0)
    cv2.destroyAllWindows()