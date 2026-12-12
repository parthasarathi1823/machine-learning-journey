# One-Year Machine Learning Engineering Apprenticeship

## Our commitment

This is the teaching curriculum for a one-year apprenticeship. It preserves the three established learning tracks:

1. **Machine Learning** — the primary track.
2. **Mathematics for Machine Learning** — the mathematical foundation.
3. **Data skills** — NumPy, pandas, data visualization, and exploratory data analysis.

The tracks progress together. Mathematics supports the ML concepts being studied, while data skills support practical work with datasets.

### Study capacity

- Working days: up to 3 hours.
- Sunday: 4–5 hours.
- Difficult days: minimum 1 hour.

These are flexible targets, not deadlines that force us to rush. The pace is governed by mastery.

---

# Part I — Machine Learning (primary track)

## Phase 1 — Understanding Machine Learning

**Approximate period: Months 1–2**

| Topic | What we will learn |
|---|---|
| Introduction to ML | What ML is, why it exists, and real-world applications |
| Types of ML | Supervised, unsupervised, semi-supervised, and reinforcement learning |
| ML terminology | Features, targets, observations, parameters, and predictions |
| Learning process | Training, validation, testing, and inference |
| Generalization | Overfitting, underfitting, and generalization |
| Model complexity | Bias–variance trade-off |
| ML workflow | Problem definition through model evaluation |
| Problem formulation | Converting business problems into ML problems |

**Engineering outcome:** Given a real-world problem, determine whether ML is appropriate, identify the problem type, and explain how to approach it.

## Phase 2 — Regression

**Approximate period: Months 2–3**

| Topic | What we will learn |
|---|---|
| Linear regression | Simple and multiple linear regression |
| Mathematical model | Weights, bias, and prediction equations |
| Cost functions | Mean Squared Error and Mean Absolute Error |
| Optimization | Gradient descent and learning rate |
| Polynomial regression | Modelling nonlinear relationships |
| Regularization | Ridge and Lasso regression |
| Evaluation | MAE, MSE, RMSE, and coefficient of determination (R²) |
| Diagnostics | Residual analysis and regression assumptions |

**Engineering outcome:** Build, evaluate, and explain regression models, including why a particular model is appropriate.

## Phase 3 — Classification

**Approximate period: Months 3–4**

| Topic | What we will learn |
|---|---|
| Classification fundamentals | Binary and multiclass classification |
| Logistic regression | Sigmoid function and decision boundaries |
| K-Nearest Neighbors | Distance-based classification |
| Naive Bayes | Probability-based classification |
| Decision trees | Splitting, entropy, and information gain |
| Support Vector Machines | Margins, hyperplanes, and kernels |
| Evaluation | Precision, recall, F1-score, and confusion matrix |
| Thresholds | Probability thresholds and classification decisions |
| Imbalanced data | Class imbalance and appropriate evaluation |

**Engineering outcome:** Choose classification metrics based on the actual business cost of different mistakes.

## Phase 4 — Model improvement and advanced classical ML

**Approximate period: Months 4–6**

| Topic | What we will learn |
|---|---|
| Ensemble learning | Bagging and boosting |
| Random forests | Ensemble decision trees |
| Gradient boosting | Learning through sequential corrections |
| Advanced boosting | XGBoost, LightGBM, and related methods |
| Cross-validation | Reliable model evaluation |
| Hyperparameter tuning | Grid search and randomized search |
| Feature engineering | Creating meaningful features |
| Feature selection | Identifying useful inputs |
| Data leakage | Recognizing and preventing leakage |
| Pipelines | Reproducible preprocessing and modelling |
| Error analysis | Investigating why predictions fail |

**Engineering outcome:** Develop a systematic approach to improving models rather than randomly changing parameters.

## Phase 5 — Unsupervised learning

**Approximate period: Months 6–7**

| Topic | What we will learn |
|---|---|
| Clustering | Grouping similar observations |
| K-Means | Centroids and clustering |
| Hierarchical clustering | Agglomerative and divisive approaches |
| DBSCAN | Density-based clustering |
| Dimensionality reduction | Why and when to reduce dimensions |
| PCA | Principal Component Analysis |
| Anomaly detection | Finding unusual observations |
| Cluster evaluation | Silhouette score and cluster interpretation |

**Engineering outcome:** Recognize when unsupervised learning is appropriate and assess whether discovered patterns are meaningful.

## Phase 6 — Deep Learning foundations

**Approximate period: Months 7–9**

| Topic | What we will learn |
|---|---|
| Neural networks | Neurons, layers, and architectures |
| Perceptron | The basic computational unit |
| Activation functions | ReLU, sigmoid, tanh, and softmax |
| Forward propagation | How predictions are calculated |
| Loss functions | Measuring prediction errors |
| Backpropagation | How gradients flow through networks |
| Optimization | SGD, momentum, and Adam |
| Training | Epochs, batches, and learning rates |
| Regularization | Dropout, weight decay, and early stopping |
| Framework | Practical implementation using PyTorch |

Additional foundations:

- Convolutional Neural Networks (CNNs).
- Image classification.
- Transfer learning.
- Sequence modelling foundations.
- Recurrent Neural Networks (RNNs) and Long Short-Term Memory (LSTM) networks.
- Attention and Transformer fundamentals.

**Engineering outcome:** Understand neural-network training and build practical deep-learning models rather than treating frameworks as black boxes.

## Phase 7 — ML specialization and applied projects

**Approximate period: Months 9–10**

Topics include:

- Recommendation systems.
- Natural Language Processing (NLP) foundations.
- Text classification and embeddings.
- Time-series forecasting foundations.
- Transfer learning and pretrained models.
- Selecting appropriate approaches for real problems.

The goal is a strong foundation and the ability to investigate a specialization independently, not superficial mastery of every research field.

---

# Part II — Mathematics for Machine Learning

Mathematics will not be an isolated course. We will connect each mathematical concept to the ML algorithms that use it.

| Stage | Topics |
|---|---|
| 1. Mathematical foundations | Variables, functions, equations, graphs, exponents, logarithms |
| 2. Linear algebra | Scalars, vectors, matrices, matrix operations, dot products, matrix multiplication |
| 3. Linear algebra for ML | Linear transformations, norms, distances, eigenvalues, and eigenvectors |
| 4. Calculus | Limits, derivatives, differentiation rules, and partial derivatives |
| 5. Multivariable calculus | Gradients, chain rule, and gradients of multivariable functions |
| 6. Optimization | Loss surfaces, gradient descent, learning rates, local and global minima |
| 7. Probability | Events, conditional probability, Bayes' theorem, and independence |
| 8. Random variables | Discrete and continuous variables, probability distributions, and expectation |
| 9. Statistics | Mean, median, variance, standard deviation, and covariance |
| 10. Statistical reasoning | Sampling, estimation, confidence intervals, and hypothesis testing |
| 11. ML mathematics | Likelihood, maximum likelihood estimation, entropy, and information gain |
| 12. Deeper connections | Bias–variance, regularization, probabilistic modelling, and optimization |

**Expected standard:** Understand what an equation represents, why it is used, and what happens when its values change.

For example, we will not merely memorize:

`w := w - α × ∂J/∂w`

We will understand the weight, learning rate, loss function, derivative, and why this update can improve a model.

---

# Part III — NumPy, pandas, and Data Skills

| Stage | Topics |
|---|---|
| 1. NumPy revision | Arrays, dimensions, shapes, and data types |
| 2. NumPy operations | Indexing, slicing, broadcasting, and vectorization |
| 3. Numerical computing | Aggregations, random numbers, and linear algebra operations |
| 4. pandas revision | Series, DataFrames, indexing, and selection |
| 5. Data manipulation | Filtering, sorting, grouping, and aggregation |
| 6. Data combination | Merging, joining, and concatenation |
| 7. Data cleaning | Missing values, duplicates, incorrect types, and inconsistent records |
| 8. Data transformation | Encoding, scaling, normalization, and transformations |
| 9. Data visualization | Matplotlib and Seaborn |
| 10. Exploratory Data Analysis | Univariate, bivariate, and multivariate analysis |
| 11. Statistical exploration | Distributions, correlations, and outliers |
| 12. Data preparation | Train/test splits, preprocessing, and validation |
| 13. Practical data workflow | Reproducible notebooks, reusable transformations, and data validation |

We will introduce practical SQL when it supports real data workflows, without turning this into a separate database course.

**Engineering outcome:** Given an unfamiliar dataset, inspect it, identify problems, explore patterns, prepare it, and justify your decisions.

---

# Part IV — Engineering practices throughout the year

These are integrated into the three tracks as we become ready for them. They are not separate additional learning tracks.

## Version control

- Git and GitHub.
- Commits and branches.
- Meaningful commit messages.
- Collaboration workflows.

## Software engineering

- Python project structure.
- Modular code.
- Functions and classes where appropriate.
- Clean code.
- Debugging and testing.

## Data engineering foundations

- Data ingestion.
- Data validation.
- Preprocessing.
- Data quality.
- Reproducibility.

## ML engineering

- Scikit-learn pipelines.
- Experiment tracking.
- Model serialization.
- Configuration.
- Reproducible training.

## Deployment and MLOps

- APIs and FastAPI foundations.
- Docker.
- Deployment.
- Model serving.
- Monitoring.
- Model drift and maintenance.

---

# Part V — Practical projects

We will progressively build practical work that demonstrates understanding. These will not be copy-and-paste tutorials: you will receive requirements, make design decisions, implement, test, debug, and explain your results.

## Project 1 — Regression

House-price prediction.

- Data exploration.
- Mathematical modelling.
- Training and evaluation.

## Project 2 — Classification

Customer churn or fraud-risk classification.

- Metrics.
- Class imbalance.
- Feature engineering.
- Error analysis.

## Project 3 — Unsupervised learning

Customer segmentation.

- Clustering.
- Dimensionality reduction.
- Interpretation.

## Project 4 — Deep learning

A practical neural-network project.

- PyTorch.
- Training experiments.
- Evaluation.

## Project 5 — End-to-end ML engineering

A complete project involving:

- Problem definition.
- Data preparation.
- Experiments.
- Model pipeline.
- API.
- Deployment.
- Monitoring.

---

# How every topic will be taught

Our consistent learning cycle:

1. **Concept:** Understand the problem and the idea.
2. **Mathematical reasoning:** Understand the mathematics wherever relevant.
3. **Workflow:** Learn how an engineer approaches the problem.
4. **Implementation:** Write code when implementation is pedagogically appropriate.
5. **Experimentation:** Change inputs, parameters, and assumptions; observe what happens.
6. **Debugging:** Investigate incorrect results and understand why they occurred.
7. **Engineering assessment:** Explain decisions, trade-offs, and limitations.

Questions will have answer boxes directly below them. Each session will end with a learning takeaway and a clear indication of what has been mastered and what comes next.

---

# What you should be capable of after one year

The target is to develop the ability to:

- Independently approach a machine-learning problem.
- Understand and implement important classical ML algorithms.
- Explain the mathematics behind major ML techniques.
- Work confidently with real-world datasets.
- Evaluate models correctly and investigate their failures.
- Build practical deep-learning models.
- Develop reproducible ML workflows.
- Build and deploy an ML application.
- Read technical documentation and investigate unfamiliar concepts.
- Explain and defend engineering decisions.

This curriculum cannot guarantee a job or mastery of every advanced specialization in twelve months. With consistent work, meaningful projects, and honest assessments, it can build a substantial foundation for an ML engineering career.

---

# Rules for managing the year

1. **The curriculum is fixed in direction.** We will not repeatedly replace it with new roadmaps.
2. **The pace is governed by mastery.** We will spend extra time where necessary and progress faster where understanding is strong.
3. **No blind coding.** Understand the problem before implementing.
4. **No memorization-only learning.** Explain why a method works and when it fails.
5. **Practice matters.** Concepts must be applied to experiments and projects.
6. **Mistakes are part of the process.** We investigate them instead of hiding them.
7. **Build independence.** The goal is to make you capable of solving unfamiliar problems without depending on a tutor.

## Current starting position

- **Current ML topic:** Overfitting and underfitting.
- **Mathematics:** Functions and model complexity.
- **Data skills:** NumPy and pandas assessment/revision.

We continue from the current session. This curriculum does not restart the lessons.

**The goal is not to measure progress by how many algorithms you have heard of. It is to measure how independently you can solve problems you have not encountered before.**
