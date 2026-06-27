import cv2 as cv

print('\n1. ----------------------')

# cv2.getRotationMatrix2D() generates a 2×3 affine transformation matrix used to rotate an image around a specific point (usually the center).
# You then pass that matrix to cv2.warpAffine() to actually perform the rotation.

# M = cv2.getRotationMatrix2D(center, angle, scale)

# Image rotation using .warpAffine() function.


def rotate(img, angle, rotPoint=None):
    width = img.shape[1]
    height = img.shape[0]

    if rotPoint is None:
        rotPoint = (width//2, height//2)  # center of image

    rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0)
    dimensions = (width, height)

    return cv.warpAffine(img, rotMat, dimensions)


img = cv.imread('resources/park.jpg')
rotated_img = rotate(img, -50)

cv.imshow('Original Image', img)
cv.imshow('Rotated Image', rotated_img)

cv.waitKey(0)
cv.destroyAllWindows()


print('\n2. ----------------------')
