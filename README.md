# Image Classifier for Agricultural Crops

This project demonstrates a simple image classifier for identifying different agricultural crops using TensorFlow and Keras. 

## How It Works

1. **Data Collection & Preparation:** The model is trained on a dataset of images representing various crops, such as wheat, sugar cane, jute, corn, and rice. The dataset is organized in a specific folder structure for easy access.  The dataset organization is documented in `doc.md`.
2. **Model Training:** The model leverages the pre-trained MobileNetV2 architecture for efficient and accurate classification. 
3. **Data Augmentation:** To improve robustness and generalization, the model incorporates data augmentation techniques during training. 
4. **Fine-Tuning:**  The model is fine-tuned specifically for the task of recognizing agricultural crops, resulting in optimized performance.
5. **Prediction:** The trained model is then used to classify new images, providing the predicted crop type and confidence score.

## Project Structure

- `app2.ipynb`: The core image classifier code using TensorFlow and Keras. Contains functions for data loading, preprocessing, model definition, training, evaluation, and prediction.
- `app.py`: A Flask web application that handles image uploads, prediction, and results display.
- `requirements.txt`: Lists all the required Python libraries for the project.
- `index.html`: The web page interface that allows users to upload images and view classification results.
- `docker-compose.yml`: The Docker Compose file for defining and managing multi-container Docker applications.
- `Dockerfile`: The Dockerfile for building the image classifier app container.
- `data`:  The directory for persisting the PostgreSQL data.
- `dataset`: The directory for storing the image dataset.

## Usage

1. **Setup:**
   - Install Docker and Docker Compose:
     - [https://docs.docker.com/get-docker/](https://docs.docker.com/get-docker/)
     - [https://docs.docker.com/compose/install/](https://docs.docker.com/compose/install/)
   - Install TensorFlow on your host:
     ```bash
     pip install tensorflow
     ```
   - Organize your image dataset in the `dataset` folder according to the structure shown in `doc.md`.
2. **Build and Run:**
   - Navigate to your project directory in your terminal.
   - Build the Docker images:
     ```bash
     docker-compose build
     ```
   - Start the Docker containers:
     ```bash
     docker-compose up -d
     ```
3. **Access the Web App:** Open a web browser and navigate to `http://127.0.0.1:5000/` to use the image classifier.

## Future Improvements

- **Dataset Expansion:**  Adding more diverse images to the dataset could enhance the model's accuracy.

