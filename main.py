import tkinter as tk
from tkinter import filedialog
import cv2, numpy as np
from PIL import Image, ImageTk
import chargement, transformations, filtrage, seuillage, analyse


class AppTraitement:
    def __init__(self, root):
        self.root = root
        self.root.title("Traitement d'Images - Python")
        self.root.geometry("1100x750")

        self.img_originale = None
        self.img_courante = None

        self.zoom_factor = 1.0  # 🔥 zoom

        self._construire_interface()

    # =========================
    # INTERFACE
    # =========================
    def _construire_interface(self):

        BG = "#1e1e2f"
        PANEL = "#2a2a3d"
        BTN = "#3a3a55"
        BTN_HOVER = "#50507a"
        TEXT = "white"

        self.root.configure(bg=BG)

        # MENU
        menu = tk.Menu(self.root)
        self.root.config(menu=menu)

        fichier = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="Fichier", menu=fichier)
        fichier.add_command(label="Ouvrir", command=self.ouvrir_image)
        fichier.add_command(label="Sauvegarder", command=self.sauvegarder)

        # =========================
        # SIDEBAR SCROLLABLE
        # =========================
        container = tk.Frame(self.root, bg=PANEL, width=230)
        container.pack(side=tk.LEFT, fill=tk.Y)

        canvas = tk.Canvas(container, bg=PANEL, highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)

        self.sidebar = tk.Frame(canvas, bg=PANEL)

        self.sidebar.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.sidebar, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # =========================
        # BOUTONS
        # =========================
        def make_button(parent, text, cmd):
            b = tk.Button(
                parent,
                text=text,
                command=cmd,
                bg=BTN,
                fg=TEXT,
                relief="flat",
                font=("Arial", 10, "bold"),
                cursor="hand2"
            )
            b.pack(fill="x", pady=4, ipady=5)
            return b

        tk.Label(self.sidebar, text="MENU", bg=PANEL, fg="white",
                 font=("Arial", 14, "bold")).pack(pady=10)

        make_button(self.sidebar, "Niveaux de gris", self.appliquer_gris)
        make_button(self.sidebar, "Rotation 90°", self.appliquer_rotation)
        make_button(self.sidebar, "Redimensionner", self.appliquer_redimensionner)
        make_button(self.sidebar, "Retourner", self.appliquer_retourner)

        tk.Label(self.sidebar, text="Filtres", bg=PANEL, fg="gray").pack()
        make_button(self.sidebar, "Flou Gaussien", self.appliquer_gaussien)
        make_button(self.sidebar, "Filtre Médian", self.appliquer_median)
        make_button(self.sidebar, "Filtre Laplacien", self.appliquer_laplacien)

        tk.Label(self.sidebar, text="Segmentation", bg=PANEL, fg="gray").pack()
        make_button(self.sidebar, "Otsu", self.appliquer_otsu)
        make_button(self.sidebar, "Adaptatif", self.appliquer_adaptatif)
        make_button(self.sidebar, "Binaire", self.appliquer_seuillage_binaire)

        tk.Label(self.sidebar, text="Contours", bg=PANEL, fg="gray").pack()
        make_button(self.sidebar, "Sobel", self.appliquer_sobel)
        make_button(self.sidebar, "Canny", self.appliquer_canny)

        tk.Label(self.sidebar, text="Analyse", bg=PANEL, fg="gray").pack()
        make_button(self.sidebar, "Histogramme", self.afficher_histogramme)
        make_button(self.sidebar, "Morphologie", self.afficher_morphologie)
        make_button(self.sidebar, "Moments", self.afficher_moments_image)

        # 🔥 ZOOM
        tk.Label(self.sidebar, text="Zoom", bg=PANEL, fg="gray").pack(pady=5)
        make_button(self.sidebar, "Zoom +", self.zoom_in)
        make_button(self.sidebar, "Zoom -", self.zoom_out)

        make_button(self.sidebar, "Réinitialiser", self.reinitialiser)
        make_button(self.sidebar, "Quitter", self.root.quit)

        # =========================
        # CANVAS IMAGE
        # =========================
        self.canvas = tk.Label(self.root, bg="#111111")
        self.canvas.pack(expand=True, fill=tk.BOTH)

        # zoom souris
        self.canvas.bind("<MouseWheel>", self.zoom_molette)

    # =========================
    # IMAGE
    # =========================
    def ouvrir_image(self):
        chemin = filedialog.askopenfilename(
            filetypes=[("Images", "*.jpg *.png *.jpeg *.bmp")]
        )
        if chemin:
            self.img_originale = chargement.charger_image(chemin)
            self.img_courante = self.img_originale.copy()
            self.zoom_factor = 1.0
            self.afficher(self.img_courante)

    def afficher(self, img):
        if img is None:
            return

        img_pil = Image.fromarray(img)

        # 🔥 appliquer zoom
        w, h = img_pil.size
        img_pil = img_pil.resize(
            (int(w * self.zoom_factor), int(h * self.zoom_factor))
        )

        photo = ImageTk.PhotoImage(img_pil)
        self.canvas.config(image=photo)
        self.canvas.image = photo

    # =========================
    # ZOOM
    # =========================
    def zoom_in(self):
        self.zoom_factor *= 1.2
        self.afficher(self.img_courante)

    def zoom_out(self):
        self.zoom_factor *= 0.8
        self.afficher(self.img_courante)

    def zoom_molette(self, event):
        if event.delta > 0:
            self.zoom_in()
        else:
            self.zoom_out()

    # =========================
    # TRAITEMENTS
    # =========================
    def appliquer_gris(self):
        if self.img_courante is not None:
            self.img_courante = transformations.en_niveaux_gris(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_rotation(self):
        if self.img_courante is not None:
            self.img_courante = transformations.rotation(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_redimensionner(self):
        if self.img_courante is not None:
            self.img_courante = transformations.redimensionner(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_retourner(self):
        if self.img_courante is not None:
            self.img_courante = transformations.retourner(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_gaussien(self):
        if self.img_courante is not None:
            self.img_courante = filtrage.flou_gaussien(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_median(self):
        if self.img_courante is not None:
            self.img_courante = filtrage.filtre_median(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_laplacien(self):
        if self.img_courante is not None:
            self.img_courante = filtrage.filtre_laplacien(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_sobel(self):
        if self.img_courante is not None:
            self.img_courante = filtrage.detection_bords_sobel(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_otsu(self):
        if self.img_courante is not None:
            self.img_courante = seuillage.seuillage_otsu(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_adaptatif(self):
        if self.img_courante is not None:
            self.img_courante = seuillage.seuillage_adaptatif(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_canny(self):
        if self.img_courante is not None:
            self.img_courante = seuillage.detecter_contours(self.img_courante)
            self.afficher(self.img_courante)

    def appliquer_seuillage_binaire(self):
        if self.img_courante is not None:
            self.img_courante = seuillage.seuillage_binaire(self.img_courante)
            self.afficher(self.img_courante)

    def afficher_histogramme(self):
        if self.img_courante is not None:
            analyse.histogramme(self.img_courante)

    def afficher_morphologie(self):
        if self.img_courante is not None:
          erosion, dilatation = analyse.morphologie(self.img_courante)

        # afficher l’érosion
        self.afficher(erosion)

        # ouvrir une 2e fenêtre pour dilatation
        import tkinter as tk
        from PIL import Image, ImageTk

        fen = tk.Toplevel()
        fen.title("Dilatation")

        img_pil = Image.fromarray(dilatation)
        img_pil.thumbnail((400, 400))

        photo = ImageTk.PhotoImage(img_pil)
        label = tk.Label(fen, image=photo)
        label.image = photo
        label.pack()
    def afficher_moments_image(self):
        if self.img_courante is not None:
         analyse.moments_image(self.img_courante, self.root)

    def reinitialiser(self):
        if self.img_originale is not None:
            self.img_courante = self.img_originale.copy()
            self.zoom_factor = 1.0
            self.afficher(self.img_courante)

    def sauvegarder(self):
        if self.img_courante is not None:
            chemin = filedialog.asksaveasfilename(defaultextension=".png")
            if chemin:
                Image.fromarray(self.img_courante).save(chemin)


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    root = tk.Tk()
    app = AppTraitement(root)
    root.mainloop()