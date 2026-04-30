"""
Sample Dataset Generator
Creates a realistic 500+ row research paper dataset
"""

import os
import random
import csv

SAMPLE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "sample_dataset.csv")


def get_sample_dataset_path():
    return SAMPLE_PATH


CATEGORIES = {
    "Artificial Intelligence": [
        ("Deep Reinforcement Learning for Autonomous Decision Making", "This paper presents a novel deep reinforcement learning framework for autonomous decision-making in complex environments. We propose a hierarchical policy architecture that combines model-based planning with model-free learning to achieve superior performance in continuous control tasks."),
        ("Explainable AI: A Survey of Interpretable Machine Learning Methods", "We provide a comprehensive survey of explainable artificial intelligence methods, covering post-hoc explanations, inherently interpretable models, and evaluation metrics for explainability."),
        ("Neural Architecture Search with Efficient Transformers", "We propose an efficient neural architecture search method leveraging transformer-based controllers to discover optimal architectures for various computer vision and NLP tasks."),
        ("Multi-Agent Cooperation through Communication Learning", "This work investigates how artificial agents can learn to communicate and cooperate in partially observable multi-agent environments using emergent language protocols."),
        ("Knowledge Graph Embedding with Relational Attention Networks", "We introduce a relational attention network for knowledge graph embedding that captures complex multi-hop reasoning patterns through hierarchical attention mechanisms."),
        ("Causal Inference in Machine Learning: Bridging Theory and Practice", "This paper bridges causal inference theory with practical machine learning applications, proposing methods for discovering causal relationships from observational data."),
        ("Automated Machine Learning: A Comprehensive Benchmark Study", "We present a large-scale benchmark comparing AutoML systems across diverse datasets, analyzing their strengths and limitations in automated model selection and hyperparameter tuning."),
        ("Few-Shot Learning with Meta-Learned Feature Representations", "Our approach to few-shot classification uses meta-learning to discover task-agnostic feature representations that generalize across domains with minimal labeled examples."),
    ],
    "Machine Learning": [
        ("Federated Learning with Differential Privacy Guarantees", "We propose a federated learning framework that provides formal differential privacy guarantees while maintaining model utility across heterogeneous client data distributions."),
        ("Transfer Learning for Low-Resource Domain Adaptation", "This paper addresses domain adaptation in low-resource settings using progressive transfer learning strategies that minimize negative transfer effects."),
        ("Gradient-Free Optimization for Neural Network Training", "We explore evolutionary and population-based optimization methods as alternatives to gradient descent for training deep neural networks."),
        ("Bayesian Deep Learning for Uncertainty Quantification", "Our framework combines Bayesian inference with deep learning architectures to provide calibrated uncertainty estimates for safety-critical applications."),
        ("Self-Supervised Contrastive Learning for Visual Representations", "We present a self-supervised contrastive learning framework that learns robust visual representations without labeled data using novel augmentation strategies."),
        ("Graph Neural Networks for Molecular Property Prediction", "This work applies graph neural networks with attention-based message passing to predict molecular properties for drug discovery applications."),
        ("Continual Learning without Catastrophic Forgetting", "We propose a memory-efficient continual learning method that prevents catastrophic forgetting through selective parameter consolidation and experience replay."),
        ("Ensemble Methods with Diversity-Promoting Training", "Our approach trains diverse ensemble members through adversarial diversity promotion, achieving improved generalization and uncertainty estimation."),
    ],
    "Natural Language Processing": [
        ("Large Language Models for Scientific Text Understanding", "We fine-tune large language models on scientific corpora and evaluate their ability to extract structured information from research papers."),
        ("Cross-lingual Transfer with Multilingual Transformers", "This paper investigates zero-shot cross-lingual transfer capabilities of multilingual transformer models across 100+ languages."),
        ("Abstractive Summarization with Faithful Generation", "We address the hallucination problem in abstractive summarization by proposing faithfulness-aware training objectives and evaluation metrics."),
        ("Question Answering over Knowledge Bases with Neural Symbolic Reasoning", "Our hybrid approach combines neural retrieval with symbolic reasoning for complex multi-hop question answering over large knowledge bases."),
        ("Sentiment Analysis in Low-Resource Languages", "We develop sentiment analysis systems for low-resource languages using cross-lingual embeddings and data augmentation techniques."),
        ("Named Entity Recognition with Span-Based Models", "This work proposes span-based architectures for named entity recognition that handle nested and discontinuous entities effectively."),
        ("Text Generation with Controllable Attributes", "We present methods for controlling style, tone, and content attributes in neural text generation systems using conditional transformers."),
        ("Document-Level Relation Extraction with Graph Transformers", "Our graph transformer architecture captures long-range dependencies for extracting relations that span multiple sentences in documents."),
    ],
    "Computer Vision": [
        ("Vision Transformers for Dense Prediction Tasks", "We adapt vision transformer architectures for dense prediction including semantic segmentation, depth estimation, and object detection."),
        ("3D Object Detection from Point Clouds", "This paper presents efficient methods for 3D object detection using sparse convolutions on LiDAR point cloud data."),
        ("Video Understanding with Temporal Attention Networks", "We propose temporal attention mechanisms for video classification that capture long-range temporal dependencies efficiently."),
        ("Image Generation with Diffusion Models", "Our diffusion-based generative model achieves state-of-the-art image synthesis quality with improved training stability and sample diversity."),
        ("Self-Supervised Depth Estimation from Monocular Video", "We present a self-supervised framework for monocular depth estimation that leverages temporal consistency across video frames."),
        ("Real-Time Instance Segmentation with Efficient Architectures", "This work develops lightweight architectures for real-time instance segmentation on edge devices with minimal accuracy degradation."),
        ("Medical Image Analysis with Foundation Models", "We investigate the application of foundation models pre-trained on natural images for medical image analysis tasks."),
        ("Scene Graph Generation for Visual Relationship Detection", "Our approach generates structured scene graphs from images capturing objects and their spatial and semantic relationships."),
    ],
    "Cybersecurity": [
        ("Deep Learning for Network Intrusion Detection Systems", "We develop deep learning-based intrusion detection systems that identify novel attack patterns in network traffic with high accuracy."),
        ("Adversarial Machine Learning: Attacks and Defenses", "This survey covers adversarial attacks on machine learning models and defense mechanisms including adversarial training and certified robustness."),
        ("Malware Detection using Behavioral Analysis", "Our approach uses dynamic behavioral analysis with recurrent neural networks to detect previously unseen malware variants."),
        ("Privacy-Preserving Machine Learning with Secure Computation", "We implement privacy-preserving machine learning protocols using homomorphic encryption and secure multi-party computation."),
        ("Blockchain-Based Identity Management Systems", "This paper proposes a decentralized identity management framework built on blockchain technology for secure authentication."),
        ("Automated Vulnerability Detection with Static Analysis", "We combine traditional static analysis with deep learning to automatically detect software vulnerabilities in source code."),
        ("Zero Trust Architecture for Cloud Security", "Our framework implements zero trust security principles for cloud-native applications using micro-segmentation and continuous verification."),
        ("Ransomware Detection and Prevention using AI", "This work develops AI-based systems for early detection and prevention of ransomware attacks through behavioral monitoring."),
    ],
    "Cloud Computing": [
        ("Serverless Computing: Performance and Cost Optimization", "We analyze serverless computing platforms and propose optimization strategies for reducing cold start latency and execution costs."),
        ("Container Orchestration with Intelligent Scheduling", "This paper presents ML-driven scheduling algorithms for container orchestration systems that optimize resource utilization."),
        ("Edge-Cloud Collaborative Computing Framework", "Our framework enables efficient task offloading between edge devices and cloud infrastructure for latency-sensitive applications."),
        ("Multi-Cloud Resource Management with Reinforcement Learning", "We apply reinforcement learning to optimize resource allocation and workload placement across multiple cloud providers."),
        ("Cloud-Native Database Systems for Modern Workloads", "This work surveys cloud-native database architectures and evaluates their performance for OLTP, OLAP, and streaming workloads."),
        ("Microservices Reliability and Fault Tolerance Patterns", "We study reliability patterns for microservice architectures including circuit breakers, bulkheads, and chaos engineering approaches."),
        ("Auto-Scaling Strategies for Dynamic Cloud Workloads", "Our predictive auto-scaling algorithm uses time-series forecasting to anticipate demand spikes and pre-provision cloud resources."),
        ("Green Cloud Computing: Energy-Efficient Resource Management", "This paper proposes energy-aware resource management strategies for cloud data centers to reduce carbon footprint."),
    ],
    "Internet of Things": [
        ("Edge Intelligence for Real-Time IoT Analytics", "We propose edge intelligence architectures that enable real-time analytics on IoT devices with limited computational resources."),
        ("Smart City Infrastructure with IoT Sensor Networks", "This paper presents a comprehensive smart city platform integrating various IoT sensor networks for urban monitoring."),
        ("Predictive Maintenance using IoT Sensor Data", "Our machine learning pipeline processes IoT sensor streams for predictive maintenance in industrial manufacturing settings."),
        ("IoT Security: Lightweight Cryptographic Protocols", "We develop lightweight cryptographic protocols suitable for resource-constrained IoT devices while maintaining security guarantees."),
        ("Digital Twin Technology for Industrial IoT", "This work implements digital twin frameworks that mirror physical IoT systems for simulation and optimization purposes."),
        ("Wireless Sensor Networks for Environmental Monitoring", "Our energy-efficient wireless sensor network design enables long-term environmental monitoring in remote locations."),
        ("Smart Healthcare with Wearable IoT Devices", "We develop a healthcare monitoring system using wearable IoT devices with on-device machine learning for anomaly detection."),
        ("IoT Data Management: Stream Processing Architectures", "This paper surveys stream processing architectures for managing high-velocity IoT data with quality-of-service guarantees."),
    ],
    "Blockchain": [
        ("Scalable Consensus Mechanisms for Blockchain Networks", "We propose a novel consensus mechanism that achieves high throughput and low latency while maintaining Byzantine fault tolerance."),
        ("Smart Contract Security: Formal Verification Methods", "This paper applies formal verification techniques to ensure the correctness and security of smart contracts on blockchain platforms."),
        ("Decentralized Finance: Risk Analysis and Regulation", "We analyze the risks associated with DeFi protocols and propose regulatory frameworks for decentralized financial systems."),
        ("Cross-Chain Interoperability Protocols", "Our protocol enables seamless asset transfers and communication between heterogeneous blockchain networks."),
        ("NFT Marketplaces: Economic Analysis and Design", "This work studies the economics of NFT marketplaces and proposes mechanism designs for fair pricing and royalty distribution."),
        ("Blockchain for Supply Chain Transparency", "We implement a blockchain-based supply chain management system that ensures product traceability and authenticity."),
        ("Energy-Efficient Blockchain with Proof of Stake", "This paper compares energy consumption of various consensus mechanisms and proposes optimizations for proof-of-stake systems."),
        ("Decentralized Autonomous Organizations: Governance Models", "We study governance models for DAOs and propose voting mechanisms that balance efficiency with democratic participation."),
    ],
    "Quantum Computing": [
        ("Quantum Machine Learning Algorithms for Classification", "We develop quantum machine learning algorithms that demonstrate potential speedup for classification tasks on near-term quantum hardware."),
        ("Quantum Error Correction with Topological Codes", "This paper proposes improved topological quantum error correction codes with higher fault tolerance thresholds."),
        ("Variational Quantum Algorithms for Optimization Problems", "Our variational quantum eigensolver variants tackle combinatorial optimization problems on noisy intermediate-scale quantum computers."),
        ("Quantum Cryptography: Post-Quantum Security Standards", "We evaluate post-quantum cryptographic algorithms proposed for NIST standardization and analyze their security guarantees."),
        ("Quantum Computing for Drug Discovery Simulations", "This work demonstrates quantum computing applications in simulating molecular interactions for pharmaceutical drug discovery."),
        ("Quantum Neural Networks: Architecture and Training", "We propose quantum neural network architectures and training methods that leverage quantum entanglement for enhanced learning."),
        ("Quantum Key Distribution Networks", "This paper designs practical quantum key distribution networks for secure communication in metropolitan areas."),
        ("Hybrid Classical-Quantum Computing Frameworks", "Our framework seamlessly integrates classical and quantum computing resources for solving hybrid optimization problems."),
    ],
    "Data Science": [
        ("Automated Feature Engineering for Tabular Data", "We develop automated feature engineering methods that discover informative features from raw tabular data using deep feature synthesis."),
        ("Time Series Forecasting with Attention-Based Models", "Our attention-based architecture for time series forecasting captures multi-scale temporal patterns and cross-variate dependencies."),
        ("Causal Discovery from Observational Data", "This paper proposes constraint-based and score-based methods for discovering causal relationships from observational datasets."),
        ("Fairness in Machine Learning: Metrics and Mitigation", "We survey fairness metrics and bias mitigation techniques for machine learning systems deployed in high-stakes decision-making."),
        ("Data Augmentation Strategies for Imbalanced Datasets", "Our data augmentation framework addresses class imbalance through synthetic sample generation and curriculum learning."),
        ("Interactive Data Visualization for Exploratory Analysis", "This work presents interactive visualization tools that enable exploratory data analysis through linked views and dynamic queries."),
        ("Anomaly Detection in High-Dimensional Data Streams", "We develop online anomaly detection algorithms for high-dimensional streaming data using autoencoder-based representations."),
        ("Privacy-Preserving Data Analysis with Synthetic Data", "This paper generates high-fidelity synthetic datasets that preserve statistical properties while protecting individual privacy."),
    ],
}

YEAR_WEIGHTS = {
    2015: 0.05, 2016: 0.06, 2017: 0.08, 2018: 0.10, 2019: 0.12,
    2020: 0.13, 2021: 0.14, 2022: 0.14, 2023: 0.10, 2024: 0.08
}

TOPIC_YEAR_BIAS = {
    "Quantum Computing": {2015: 0.3, 2016: 0.4, 2017: 0.5, 2018: 0.7, 2019: 0.9, 2020: 1.0, 2021: 1.3, 2022: 1.8, 2023: 2.2, 2024: 2.5},
    "Blockchain": {2015: 0.2, 2016: 0.3, 2017: 0.8, 2018: 2.0, 2019: 1.5, 2020: 1.2, 2021: 1.8, 2022: 1.5, 2023: 1.0, 2024: 0.8},
    "Artificial Intelligence": {2015: 0.6, 2016: 0.7, 2017: 0.8, 2018: 1.0, 2019: 1.2, 2020: 1.4, 2021: 1.5, 2022: 1.6, 2023: 1.8, 2024: 2.0},
    "Machine Learning": {2015: 0.7, 2016: 0.8, 2017: 1.0, 2018: 1.2, 2019: 1.3, 2020: 1.4, 2021: 1.5, 2022: 1.5, 2023: 1.6, 2024: 1.7},
}

MODIFIERS = [
    "A Novel Approach to", "Advancing", "Revisiting", "Towards Efficient",
    "Scalable", "Robust", "Adaptive", "Practical", "Lightweight", "Improved",
    "Enhanced", "Unified Framework for", "A Survey of", "Benchmarking",
    "On the Effectiveness of", "Progressive", "Hierarchical", "Attention-Based",
    "End-to-End", "Multi-Task", "Cross-Domain", "Generalized", "Context-Aware",
]

ABSTRACT_EXTRAS = [
    " Extensive experiments on benchmark datasets validate our approach.",
    " We achieve state-of-the-art results on multiple evaluation benchmarks.",
    " Our method outperforms existing baselines by a significant margin.",
    " Experimental results demonstrate the effectiveness of the proposed method.",
    " The proposed framework shows promising results in real-world applications.",
    " Ablation studies confirm the importance of each component in our system.",
    " We release our code and datasets for reproducibility.",
    " Human evaluation confirms the quality of our generated outputs.",
]


def generate_sample_dataset():
    """Generate a sample dataset with 500+ research papers"""
    os.makedirs(os.path.dirname(SAMPLE_PATH), exist_ok=True)

    random.seed(42)
    rows = []

    for category, papers in CATEGORIES.items():
        bias = TOPIC_YEAR_BIAS.get(category, {y: 1.0 for y in range(2015, 2025)})
        years = list(YEAR_WEIGHTS.keys())

        for base_title, base_abstract in papers:
            # Generate multiple variants per base paper
            num_variants = random.randint(4, 8)
            for _ in range(num_variants):
                year = random.choices(
                    years,
                    weights=[YEAR_WEIGHTS[y] * bias.get(y, 1.0) for y in years]
                )[0]

                if random.random() < 0.4:
                    modifier = random.choice(MODIFIERS)
                    title = f"{modifier} {base_title}"
                else:
                    title = base_title

                abstract = base_abstract + random.choice(ABSTRACT_EXTRAS)
                rows.append({
                    "title": title,
                    "abstract": abstract,
                    "year": year,
                    "category": category
                })

    # Add extra varied entries to reach 500+
    extra_titles = [
        ("Transformer Models for Time Series Analysis", "Data Science"),
        ("Generative Adversarial Networks for Data Augmentation", "Machine Learning"),
        ("Reinforcement Learning in Robotics", "Artificial Intelligence"),
        ("Autonomous Vehicles: Perception and Planning", "Computer Vision"),
        ("Federated Learning for Healthcare Applications", "Machine Learning"),
        ("Quantum Supremacy Experiments and Benchmarks", "Quantum Computing"),
        ("Decentralized Identity on Blockchain", "Blockchain"),
        ("5G Network Slicing with Edge Computing", "Internet of Things"),
        ("Zero-Day Vulnerability Detection with AI", "Cybersecurity"),
        ("Kubernetes Cluster Optimization", "Cloud Computing"),
        ("Prompt Engineering for Large Language Models", "Natural Language Processing"),
        ("Diffusion Models for Image Synthesis", "Computer Vision"),
        ("Homomorphic Encryption for Privacy", "Cybersecurity"),
        ("Sustainable Computing in Data Centers", "Cloud Computing"),
        ("Swarm Intelligence for Optimization", "Artificial Intelligence"),
        ("Neural Radiance Fields for 3D Reconstruction", "Computer Vision"),
        ("Attention Mechanisms in Sequence Models", "Natural Language Processing"),
        ("Adversarial Robustness in Deep Networks", "Machine Learning"),
        ("Smart Grid with IoT Integration", "Internet of Things"),
        ("Token Economics in Blockchain Ecosystems", "Blockchain"),
    ]

    for title, cat in extra_titles:
        for _ in range(random.randint(3, 7)):
            year = random.choices(
                list(YEAR_WEIGHTS.keys()),
                weights=list(YEAR_WEIGHTS.values())
            )[0]
            modifier = random.choice(MODIFIERS) if random.random() < 0.5 else ""
            full_title = f"{modifier} {title}".strip() if modifier else title
            abstract = f"This paper investigates {title.lower()} and proposes novel methods for addressing key challenges in the field. {random.choice(ABSTRACT_EXTRAS)}"
            rows.append({
                "title": full_title,
                "abstract": abstract,
                "year": year,
                "category": cat
            })

    random.shuffle(rows)

    with open(SAMPLE_PATH, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["title", "abstract", "year", "category"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated sample dataset with {len(rows)} papers at {SAMPLE_PATH}")
    return SAMPLE_PATH
