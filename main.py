import numpy as np
import tensorflow as tf
import tensorflow_hub as hub
from PIL import Image
import matplotlib.pyplot as plt

# Load the style transfer model from TensorFlow Hub
hub_model = hub.load('https://tfhub.dev/google/magenta/arbitrary-image-stylization-v1-256/2')

# Define a function to load an image
def load_image(image_path):
    img = tf.io.read_file(image_path)
    img = tf.image.decode_image(img, channels=3)
    img = tf.image.convert_image_dtype(img, tf.float32)
    img = img[tf.newaxis, :]
    return img

# Generate synthetic content and style images
def generate_synthetic_image(width, height, color):
    image = np.zeros((height, width, 3), dtype=np.float32)
    image[:, :, 0] = color[0]  # Red channel
    image[:, :, 1] = color[1]  # Green channel
    image[:, :, 2] = color[2]  # Blue channel
    image = tf.convert_to_tensor(image, dtype=tf.float32)
    image = image[tf.newaxis, :]
    return image

content_image = generate_synthetic_image(256, 256, (0.9, 0.5, 0.2)) # Light orange
style_image = generate_synthetic_image(256, 256, (0.2, 0.4, 0.7)) # Dark blue

# Perform style transfer
stylized_image = hub_model(tf.constant(content_image), tf.constant(style_image))[0]

# Define a function to display an image
def display_image(image, title):
    image = image[0]
    image = np.clip(image, 0, 1)
    plt.imshow(image)
    plt.title(title)
    plt.axis('off')

# Plot the images
plt.figure(figsize=(12, 6))
plt.subplot(1, 3, 1)
display_image(content_image, 'Content Image')
plt.subplot(1, 3, 2)
display_image(style_image, 'Style Image')
plt.subplot(1, 3, 3)
display_image(stylized_image, 'Stylized Image')
plt.tight_layout()
plt.show()