SKILLS = {
    "programming": [
        "python", "java", "javascript", "typescript", "c++", "c#", "go", "rust",
        "ruby", "swift", "kotlin", "scala", "r", "matlab", "bash", "shell",
        "php", "html", "css", "dart", "flutter"
    ],
    "ml_ai": [
        "machine learning", "deep learning", "neural networks", "nlp",
        "computer vision", "reinforcement learning",
        "transformers", "llm", "gpt", "bert", "pytorch", "tensorflow", "keras",
        "scikit-learn", "xgboost", "lightgbm", "catboost",
        "hugging face", "langchain", "openai", "stable diffusion", "rag",
        "fine-tuning", "transfer learning",
        "object detection", "image segmentation", "yolo", "resnet", "vgg",
        "attention mechanism", "embedding", "vector database", "pinecone", "faiss",
        "mlflow", "weights & biases"
    ],
    "data": [
        "pandas", "numpy", "matplotlib", "seaborn", "plotly", "tableau", "power bi",
        "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
        "data analysis", "data science", "data engineering", "etl",
        "apache spark", "pyspark", "hadoop", "airflow", "dbt",
        "data visualization", "statistics", "a/b testing", "feature engineering"
    ],
    "cloud_devops": [
        "aws", "azure", "gcp", "docker", "kubernetes",
        "ci/cd", "github actions", "jenkins", "terraform", "ansible",
        "linux", "git", "github", "gitlab", "bitbucket", "microservices",
        "rest api", "graphql", "fastapi", "flask", "django", "node.js",
        "serverless", "lambda", "ec2", "s3", "sagemaker"
    ],
    "soft_skills": [
        "communication", "teamwork", "leadership", "problem solving",
        "critical thinking", "project management", "agile", "scrum",
        "collaboration", "time management", "mentoring", "research"
    ]
}

# Other ways of writing a skill, mapped to its name in SKILLS, so that
# "sklearn" in a resume matches "scikit-learn" in a job description.
ALIASES = {
    "sklearn": "scikit-learn",
    "scikit learn": "scikit-learn",
    "natural language processing": "nlp",
    "retrieval augmented generation": "rag",
    "retrieval-augmented generation": "rag",
    "large language model": "llm",
    "transformer": "transformers",
    "neural network": "neural networks",
    "fine tuning": "fine-tuning",
    "huggingface": "hugging face",
    "wandb": "weights & biases",
    "powerbi": "power bi",
    "postgres": "postgresql",
    "spark": "apache spark",
    "k8s": "kubernetes",
    "google cloud": "gcp",
    "google cloud platform": "gcp",
    "amazon web services": "aws",
    "microservice": "microservices",
    "nodejs": "node.js",
    "golang": "go",
    "rstudio": "r",
    "r programming": "r",
    "r language": "r",
    "swiftui": "swift",
}

# Skills that are also everyday words, initials or other things ("go to the
# meeting", "John R. Smith", "swift delivery", "rag trade"). They are matched
# only in the exact spellings listed here, never lower-case. Aliases above
# (e.g. "golang") still match normally.
#   context=True  -> must also sit in a list or after "in"/"with"/... ("Python, Go")
#   context=False -> the spelling alone is enough (all-caps "RAG" is an acronym)
AMBIGUOUS = {
    "go":    {"forms": ["Go", "GO"], "context": True},
    "r":     {"forms": ["R"], "context": True},
    "swift": {"forms": ["Swift"], "context": True},
    "rust":  {"forms": ["Rust"], "context": True},
    "dart":  {"forms": ["Dart"], "context": True},
    "rag":   {"forms": ["RAG", "RAGs"], "context": False},
}

ALL_SKILLS = []
for category_skills in SKILLS.values():
    ALL_SKILLS.extend(category_skills)

CATEGORY_LABELS = {skill: cat for cat, skills in SKILLS.items() for skill in skills}
