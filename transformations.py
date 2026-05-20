import cv2
import numpy as np

def en_niveaux_gris(img):
    return cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

def rotation(img, angle=90):
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w//2, h//2), angle, 1.0)
    return cv2.warpAffine(img, M, (w, h))

def redimensionner(img, largeur=300):
    ratio = largeur / img.shape[1]
    return cv2.resize(img, (largeur, int(img.shape[0]*ratio)))

def retourner(img):
    return cv2.flip(img, 1)