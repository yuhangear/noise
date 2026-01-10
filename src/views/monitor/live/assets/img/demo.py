import cv2

# Read the image with alpha channel
image = cv2.imread("logo.png_old", cv2.IMREAD_UNCHANGED)

# Check if the image has an alpha channel
if image.shape[2] == 4:
    # Reduce the image size
    width, height = image.shape[:2]
    new_width = int(width / 15)
    new_height = int(height / 30)
    image = cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)

    # Save the image with the alpha channel
    cv2.imwrite("/home/q/w2023/java_project/water_noise/water_theme-master/public/favicon.png", image)
    cv2.imwrite("/home/q/w2023/java_project/water_noise/water_theme-master/src/views/assets/img/logo.png", image)
else:
    print("The image does not have an alpha channel.")