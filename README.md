# AI Detection Web Application

A full-stack responsive web application featuring an interactive dashboard that interfaces with pre-trained Artificial Intelligence models to analyze text or image inputs and calculate predictive machine-generated probability scores.

 System Architecture & Data Flow
1. **Frontend Input:** The user drops an input body (text strings or image files) into a clean, responsive UI dashboard.
2. **API Request Pipeline:** Form data is packaged into an asynchronous HTTP POST payload and pushed to the backend platform.
3. **Model Processing Engine:** The core pipeline tokenizes the text or normalizes the image array matrix, feeding it into the inference layer to extract a classification matrix.
4. **Result Delivery:** Calculates the percentage threshold scores and updates dynamic visual meters for the client side in real time.

 Core Classification Metric
The engine calculates classifications using a standard Softmax activation function layer to output clear probability margins across candidate classes:

$$\sigma(\mathbf{z})_i = \frac{e^{z_i}}{\sum_{j=1}^{K} e^{z_j}}$$

 Technology Stack
* **Frontend UI:** HTML5, CSS3, JavaScript (ES6+)
* **Backend Application Server:** Python Flask / FastAPI or Node.js Express
* **Deep Learning Interface:** Hugging Face Transformers API / Scikit-learn / TensorFlow Lite# AI_Detection_Web
