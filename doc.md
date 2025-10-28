# Image Dataset Organization

This document describes the recommended structure for organizing your image dataset for the agricultural crop classification project.

## Folder Structure

The dataset should be organized in a directory named `dataset` within your project directory. This directory will contain subfolders, each representing a different crop category.

**Example:**
````
dataset/ 
├── wheat/
│ ├── wheat_001.jpg 
│ ├── wheat_002.jpg 
│ └── ... 
├── sugar_cane/ 
│ ├── sugar_cane_001.jpg 
│ ├── sugar_cane_002.jpg 
│ └── ... 
├── jute/ 
│ ├── jute_001.jpg 
│ ├── jute_002.jpg 
│ └── ... 
├── corn/ 
│ ├── corn_001.jpg 
│ ├── corn_002.jpg 
│ └── ... 
└── rice/ 
│ ├── rice_001.jpg 
│ ├── rice_002.jpg 
│ ├── ...
└──
````
## File Naming

- Each image file within a category folder should have a unique filename.
- You can use a consistent naming convention, for example:
    - `crop_name_image_number.jpg` (e.g., `wheat_001.jpg`, `sugar_cane_002.jpg`) 

## Image Requirements

- **Image Format:** Use JPEG or PNG format.
- **Resolution:**  The target resolution is `IMAGE_SIZE` defined in `app2.ipynb`.  Resize images to this size during preprocessing.
- **Quality:** Use images of good quality, clear, and well-lit.
- **Diversity:** Include images with variations in lighting, perspective, and crop growth stages to improve the model's robustness.

## Notes

- You can customize the dataset structure and naming conventions to suit your needs.
- Make sure to have a diverse dataset with a sufficient number of images per category.
- Consider using data augmentation techniques to enhance the model's performance.

