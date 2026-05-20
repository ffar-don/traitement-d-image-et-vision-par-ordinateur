import cv2

def seuillage_binaire(img, seuil=127):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    _, result = cv2.threshold(gray, seuil, 255, cv2.THRESH_BINARY)
    return result

def seuillage_otsu(img):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    _, result = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return result

def seuillage_adaptatif(img):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    return cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                  cv2.THRESH_BINARY, 11, 2)

def detecter_contours(img):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    return cv2.Canny(gray, 100, 200)