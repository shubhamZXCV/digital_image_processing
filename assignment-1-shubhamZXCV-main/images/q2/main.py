import cv2

# Load the image
image = cv2.imread("bright.jpg")  # replace with your image path

# Set new width and height
new_width = 810
new_height = 400

# Resize the image
resized_image = cv2.resize(image, (new_width, new_height))

# Save the resized image
cv2.imwrite("output.jpg", resized_image)

print("Image resized and saved as output.jpg")
