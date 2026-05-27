**PROJECT TITLE:**
Dual-Path FPGA-Based Image Processing System

---

**PROJECT OVERVIEW:**
This project implements a dual-path image processing architecture on FPGA, designed to balance computational accuracy and hardware efficiency for real-time edge AI applications.

The system consists of two complementary processing pipelines:

1. CNN-Based Feature Extraction Pipeline
2. Lightweight Inference Pipeline (Pixel-Difference Based)

Both pipelines operate on the same input image data and can be evaluated independently, while also allowing future integration for hybrid processing.

---

**PIPELINE DESCRIPTIONS:**

**1. CNN-Based Feature Extraction Pipeline:**

* Implements a 3×3 convolution operation followed by ReLU activation
* Extracts spatial features such as edges and structural patterns
* Designed using hand-coded RTL Verilog modules
* Output: Feature map highlighting important regions in the image

**2. Lightweight Inference Pipeline:**

* Computes pixel-to-pixel intensity differences
* Applies threshold-based decision logic
* Generates fast binary outputs (0/1)
* Optimized for low-latency and minimal hardware usage

---

**TOOLS AND TECHNOLOGIES USED:**

* Verilog HDL (RTL Design)
* Vivado Design Suite (Simulation)
* Python (Image preprocessing and postprocessing)
* OpenCV, NumPy (for image handling)

---

**PROJECT STRUCTURE:**

/Pipeline_CNN_FeatureExtraction
→ Verilog modules for convolution and activation
→ Testbench for simulation

/Pipeline_Lightweight_Inference
→ Verilog modules for pixel-difference logic
→ Testbench for simulation

/Common_Resources
→ Python scripts (image to memory conversion, output reconstruction)
→ Sample input image

/Results
→ Simulation outputs
→ Waveform screenshots
→ Output images

/Report
→ Final report and presentation

---

**EXECUTION INSTRUCTIONS:**

Step 1: Generate Memory File

* Run `imggen.py` to convert input image into `image.mem`

Step 2: Run CNN Pipeline

* Open Vivado project
* Run simulation using testbench (e.g., `tb_image.v`)
* Output stored in `output.txt`

Step 3: Run Lightweight Inference Pipeline

* Run corresponding testbench (e.g., `tb_ml.v`)
* Output stored in `output.txt`

Step 4: Convert Output to Image

* Run `output_to_image.py` to reconstruct processed image

---

**KEY FEATURES:**

* Dual-path architecture for performance trade-off analysis
* Real-time image processing capability
* FPGA-friendly design using fixed-point arithmetic
* Modular and scalable implementation

---

**FUTURE SCOPE:**

* Integration of both pipelines for hybrid decision-making
* Implementation of multiple convolution filters
* Deployment on physical FPGA hardware
* Application in portable medical imaging systems (e.g., X-ray analysis in remote regions)

---

**NOTE:**
This project is implemented using hand-coded RTL Verilog (not HLS) to ensure fine-grained control over hardware resources and dataflow.

---