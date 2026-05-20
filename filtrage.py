import cv2

def flou_gaussien(img, taille=15):
    return cv2.GaussianBlur(img, (taille, taille), 0)

def filtre_median(img, taille=5):
    return cv2.medianBlur(img, taille)

def detection_bords_sobel(img):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    sx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    return cv2.magnitude(sx, sy).astype('uint8')

def filtre_laplacien(img):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    return cv2.Laplacian(gray, cv2.CV_64F).astype('uint8')