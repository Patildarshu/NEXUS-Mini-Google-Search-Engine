"""
Pre-seeded document corpus for Mini Google Search Engine.
Simulates crawled web pages across multiple topics.
"""

DOCUMENTS = [
    {
        "id": "doc_001",
        "url": "https://en.wikipedia.org/wiki/Artificial_intelligence",
        "title": "Artificial Intelligence - Wikipedia",
        "content": """Artificial intelligence (AI) is intelligence demonstrated by machines, 
        as opposed to the natural intelligence displayed by animals including humans. 
        AI research has been defined as the field of study of intelligent agents, which refers to 
        any system that perceives its environment and takes actions that maximize its chance of 
        achieving its goals. The term artificial intelligence had previously been used to describe 
        machines that mimic and display human cognitive skills associated with the human mind, 
        such as learning and problem-solving. Machine learning is a subset of AI that enables 
        systems to learn from data without being explicitly programmed. Deep learning uses neural 
        networks with many layers to analyze various factors of data. Natural language processing 
        allows computers to understand and generate human language. Computer vision enables 
        machines to interpret visual information from the world.""",
        "links": ["doc_002", "doc_005", "doc_010"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_002",
        "url": "https://en.wikipedia.org/wiki/Machine_learning",
        "title": "Machine Learning - Wikipedia",
        "content": """Machine learning (ML) is a field of inquiry devoted to understanding and 
        building methods that let machines learn, that is, methods that leverage data to improve 
        performance on some set of tasks. Machine learning algorithms build a model based on 
        sample data, known as training data, in order to make predictions or decisions without 
        being explicitly programmed to do so. Machine learning algorithms are used in a wide 
        variety of applications, such as in medicine, email filtering, speech recognition, 
        agriculture, and computer vision, where it is difficult or unfeasible to develop 
        conventional algorithms to perform the needed tasks. Supervised learning uses labeled 
        training data. Unsupervised learning finds patterns in unlabeled data. Reinforcement 
        learning trains agents through reward and punishment systems. Neural networks are 
        computing systems inspired by biological neural networks. Gradient descent optimizes 
        model parameters during training.""",
        "links": ["doc_001", "doc_003", "doc_006"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_003",
        "url": "https://en.wikipedia.org/wiki/Deep_learning",
        "title": "Deep Learning - Wikipedia",
        "content": """Deep learning is part of a broader family of machine learning methods 
        based on artificial neural networks with representation learning. Learning can be 
        supervised, semi-supervised or unsupervised. Deep learning architectures such as 
        deep neural networks, recurrent neural networks, long short-term memory networks, 
        convolutional neural networks, transformers and others have been applied to fields 
        including computer vision, speech recognition, natural language processing, machine 
        translation, bioinformatics, drug design, medical image analysis, climate science, 
        material inspection and board game programs, where they have produced results 
        comparable to and in some cases surpassing human expert performance. The transformer 
        architecture revolutionized NLP. GPT models use transformer architecture for text 
        generation. BERT uses bidirectional transformers for understanding language context.""",
        "links": ["doc_002", "doc_004", "doc_007"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_004",
        "url": "https://en.wikipedia.org/wiki/Natural_language_processing",
        "title": "Natural Language Processing - Wikipedia",
        "content": """Natural language processing (NLP) is a subfield of linguistics, computer 
        science, and artificial intelligence concerned with the interactions between computers 
        and human language, in particular how to program computers to process and analyze large 
        amounts of natural language data. The goal is a computer capable of understanding the 
        contents of documents, including the contextual nuances of the language within them. 
        Sentiment analysis determines the emotional tone behind a series of words. Named entity 
        recognition identifies and classifies named entities in text. Text summarization produces 
        a concise summary of a longer document. Machine translation converts text from one 
        language to another. Chatbots use NLP to simulate human conversation. Large language 
        models like GPT-4 and Claude are trained on massive text datasets. Tokenization splits 
        text into individual tokens for processing.""",
        "links": ["doc_003", "doc_001", "doc_008"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_005",
        "url": "https://en.wikipedia.org/wiki/Python_(programming_language)",
        "title": "Python Programming Language - Wikipedia",
        "content": """Python is a high-level, general-purpose programming language. Its design 
        philosophy emphasizes code readability with the use of significant indentation. Python 
        is dynamically typed and garbage-collected. It supports multiple programming paradigms, 
        including structured, object-oriented and functional programming. It is often described 
        as a batteries included language due to its comprehensive standard library. Python 
        consistently ranks as one of the most popular programming languages. Python is widely 
        used in data science, machine learning, web development, automation, and scientific 
        computing. Libraries like NumPy, Pandas, Scikit-learn, TensorFlow and PyTorch make 
        Python the language of choice for AI research. Flask and Django are popular Python 
        web frameworks. Python was created by Guido van Rossum and first released in 1991.""",
        "links": ["doc_001", "doc_006", "doc_009"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_006",
        "url": "https://en.wikipedia.org/wiki/Search_engine",
        "title": "Search Engine - Wikipedia",
        "content": """A web search engine or Internet search engine is a software system designed 
        to carry out web searches. They search the World Wide Web in a systematic way for 
        particular information specified in a textual web search query. The search results are 
        generally presented in a line of results, often referred to as search engine results 
        pages (SERPs). Google, Bing and Yahoo are the most widely used search engines. Web 
        crawlers automatically traverse the web to collect pages. Indexing organizes collected 
        pages for fast retrieval. Ranking algorithms determine the order of search results. 
        PageRank was the original algorithm used by Google. TF-IDF measures term importance 
        in documents. Inverted indexes map terms to documents for fast lookup. Query processing 
        interprets user intent and retrieves relevant results. Search engines handle billions 
        of queries every day across the world.""",
        "links": ["doc_001", "doc_002", "doc_007"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_007",
        "url": "https://en.wikipedia.org/wiki/PageRank",
        "title": "PageRank Algorithm - Wikipedia",
        "content": """PageRank (PR) is an algorithm used by Google Search to rank web pages in 
        their search engine results. It is named after both the term web page and co-founder 
        Larry Page. PageRank is a way of measuring the importance of website pages. PageRank 
        works by counting the number and quality of links to a page to determine a rough 
        estimate of how important the website is. The underlying assumption is that more 
        important websites are likely to receive more links from other websites. A damping 
        factor of 0.85 is typically used in the algorithm. The algorithm iterates until 
        convergence is reached. Higher PageRank scores indicate more authoritative pages. 
        Inbound links from high-authority pages are worth more than links from low-authority 
        pages. The algorithm was first described by Larry Page and Sergey Brin in 1998 at 
        Stanford University.""",
        "links": ["doc_006", "doc_008", "doc_001"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_008",
        "url": "https://en.wikipedia.org/wiki/Information_retrieval",
        "title": "Information Retrieval - Wikipedia",
        "content": """Information retrieval (IR) in computing and information science is the 
        process of obtaining information system resources that are relevant to an information 
        need from a collection of those resources. Searches can be based on full-text or other 
        content-based indexing. Information retrieval is the science of searching for 
        information in a document, searching for documents themselves, and also searching for 
        the metadata that describes data, and for databases of texts, images or sounds. 
        Automated information retrieval systems are used to reduce what has been called 
        information overload. Precision measures the fraction of retrieved documents that are 
        relevant. Recall measures the fraction of relevant documents that are retrieved. 
        F1 score is the harmonic mean of precision and recall. NDCG measures the quality 
        of ranked results. Boolean retrieval uses logical operators for queries.""",
        "links": ["doc_006", "doc_007", "doc_009"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_009",
        "url": "https://en.wikipedia.org/wiki/Data_science",
        "title": "Data Science - Wikipedia",
        "content": """Data science is an interdisciplinary field that uses scientific methods, 
        processes, algorithms and systems to extract knowledge and insights from noisy, 
        structured and unstructured data, and apply knowledge and actionable insights from 
        data across a broad range of application domains. Data science is related to data 
        mining, machine learning and big data. Data scientists use statistics, programming, 
        and domain knowledge. Python and R are the most popular data science languages. 
        Data visualization communicates findings through charts and graphs. Feature engineering 
        transforms raw data into useful inputs for machine learning models. Cross-validation 
        evaluates model generalization. Exploratory data analysis reveals patterns in data. 
        Big data technologies like Hadoop and Spark process massive datasets. Cloud platforms 
        like AWS, GCP and Azure provide scalable data infrastructure.""",
        "links": ["doc_002", "doc_005", "doc_010"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_010",
        "url": "https://en.wikipedia.org/wiki/Neural_network",
        "title": "Neural Network - Wikipedia",
        "content": """A neural network (also artificial neural network or ANN) is a computational 
        model inspired by the structure and functions of biological neural networks. A neural 
        network consists of layers of interconnected nodes or neurons that process information. 
        Input layers receive raw data. Hidden layers transform the data through learned weights. 
        Output layers produce the final result. Activation functions introduce non-linearity. 
        Backpropagation trains the network by adjusting weights. Convolutional neural networks 
        excel at image recognition tasks. Recurrent neural networks handle sequential data 
        like text and time series. Transformers use attention mechanisms for parallel processing. 
        Dropout regularization prevents overfitting. Batch normalization stabilizes training. 
        Transfer learning reuses pretrained models for new tasks. GPUs accelerate neural 
        network training significantly.""",
        "links": ["doc_003", "doc_002", "doc_004"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_011",
        "url": "https://en.wikipedia.org/wiki/Elasticsearch",
        "title": "Elasticsearch - Wikipedia",
        "content": """Elasticsearch is a search engine based on the Lucene library. It provides 
        a distributed, multitenant-capable full-text search engine with an HTTP web interface 
        and schema-free JSON documents. Elasticsearch is developed in Java and is dual-licensed 
        under the source-available Server Side Public License and the Elastic License, while 
        other parts fall under the proprietary Elastic License. Elasticsearch is used as the 
        underlying engine for platforms that index, search, and analyze large volumes of data. 
        It is commonly used for log analytics, full-text search, security intelligence, 
        business analytics, and operational intelligence use cases. The ELK Stack combines 
        Elasticsearch with Logstash and Kibana. BM25 is the default ranking algorithm. 
        Sharding distributes data across multiple nodes for scalability.""",
        "links": ["doc_006", "doc_008", "doc_012"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_012",
        "url": "https://en.wikipedia.org/wiki/Web_crawler",
        "title": "Web Crawler - Wikipedia",
        "content": """A Web crawler, sometimes called a spider or spiderbot and often shortened 
        to crawler, is an Internet bot that systematically browses the World Wide Web and that 
        is typically operated by search engines for the purpose of Web indexing. Web crawlers 
        copy pages for processing by a search engine, which indexes the downloaded pages so 
        users can search more efficiently. Crawlers consume resources on visited systems and 
        often visit sites without explicit permission. Issues of schedule, load, and politeness 
        come into play when large collections of pages are accessed. Robots.txt files tell 
        crawlers which pages to avoid. Breadth-first search explores pages level by level. 
        Depth-first search goes deep into a site before backtracking. Politeness policies 
        prevent overloading servers. URL deduplication avoids crawling the same page twice.""",
        "links": ["doc_006", "doc_007", "doc_011"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_013",
        "url": "https://en.wikipedia.org/wiki/TF-IDF",
        "title": "TF-IDF - Term Frequency Inverse Document Frequency",
        "content": """In information retrieval, tf-idf (also TF*IDF, TFIDF, TF-IDF, or Tf-idf), 
        short for term frequency-inverse document frequency, is a numerical statistic that is 
        intended to reflect how important a word is to a document in a collection or corpus. 
        It is often used as a weighting factor in searches of information retrieval, text mining, 
        and user modeling. The tf-idf value increases proportionally to the number of times a 
        word appears in the document and is offset by the number of documents in the corpus 
        that contain the word, which adjusts for the fact that some words appear more frequently 
        in general. TF-IDF is used in search engines, text classification, and document 
        clustering. Term frequency counts how often a term appears in a document. Inverse 
        document frequency penalizes common words. The product TF x IDF gives each term a 
        relevance weight.""",
        "links": ["doc_008", "doc_006", "doc_007"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_014",
        "url": "https://en.wikipedia.org/wiki/Computer_vision",
        "title": "Computer Vision - Wikipedia",
        "content": """Computer vision is an interdisciplinary scientific field that deals with 
        how computers can gain high-level understanding from digital images or videos. From 
        the perspective of engineering, it seeks to automate tasks that the human visual 
        system can do. Computer vision tasks include methods for acquiring, processing, 
        analyzing and understanding digital images, and extraction of high-dimensional data 
        from the real world in order to produce numerical or symbolic information, e.g. in 
        the forms of decisions. Image classification assigns labels to entire images. Object 
        detection identifies and locates objects within images. Image segmentation partitions 
        images into meaningful regions. Facial recognition identifies individuals from photos. 
        YOLO is a popular real-time object detection algorithm. OpenCV is widely used for 
        computer vision tasks. Self-driving cars rely heavily on computer vision.""",
        "links": ["doc_001", "doc_003", "doc_010"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_015",
        "url": "https://en.wikipedia.org/wiki/Cloud_computing",
        "title": "Cloud Computing - Wikipedia",
        "content": """Cloud computing is the on-demand availability of computer system resources, 
        especially data storage and computing power, without direct active management by the 
        user. Large clouds often have functions distributed over multiple locations, each 
        location being a data center. Cloud computing relies on sharing of resources to achieve 
        coherence and economies of scale. Amazon Web Services, Microsoft Azure and Google Cloud 
        Platform are the three largest cloud providers. Infrastructure as a Service provides 
        virtualized computing resources. Platform as a Service offers development tools and 
        environments. Software as a Service delivers applications over the internet. 
        Containerization with Docker and Kubernetes enables scalable deployments. Serverless 
        computing runs code without managing servers. DevOps practices integrate development 
        and operations for faster deployments. Microservices architecture breaks applications 
        into small independent services.""",
        "links": ["doc_009", "doc_011", "doc_005"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_016",
        "url": "https://arxiv.org/abs/1706.03762",
        "title": "Attention Is All You Need - Transformer Paper",
        "content": """The dominant sequence transduction models are based on complex recurrent 
        or convolutional neural networks that include an encoder and a decoder. The best 
        performing models also connect the encoder and decoder through an attention mechanism. 
        We propose a new simple network architecture, the Transformer, based solely on 
        attention mechanisms, dispensing with recurrence and convolutions entirely. The 
        Transformer uses multi-head attention to process sequences in parallel. Self-attention 
        relates different positions of a single sequence to compute a representation. The model 
        achieves new state of the art on machine translation tasks. Positional encoding adds 
        position information to token embeddings. The encoder processes input sequences. 
        The decoder generates output sequences autoregressively. Transformers became the 
        foundation for BERT, GPT, and modern large language models.""",
        "links": ["doc_003", "doc_004", "doc_010"],
        "domain": "arxiv.org"
    },
    {
        "id": "doc_017",
        "url": "https://en.wikipedia.org/wiki/Reinforcement_learning",
        "title": "Reinforcement Learning - Wikipedia",
        "content": """Reinforcement learning (RL) is an area of machine learning concerned with 
        how intelligent agents ought to take actions in an environment in order to maximize 
        the notion of cumulative reward. Reinforcement learning is one of three basic machine 
        learning paradigms, alongside supervised learning and unsupervised learning. The agent 
        learns by interacting with the environment and receiving feedback in the form of 
        rewards or penalties. Q-learning is a model-free reinforcement learning algorithm. 
        Deep Q-Networks combine deep learning with Q-learning. Policy gradient methods 
        optimize the policy directly. AlphaGo used reinforcement learning to master the game 
        of Go. OpenAI Gym provides environments for RL research. Actor-critic methods combine 
        value and policy learning. Proximal Policy Optimization is widely used for training 
        language models through RLHF.""",
        "links": ["doc_002", "doc_001", "doc_010"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_018",
        "url": "https://en.wikipedia.org/wiki/Database",
        "title": "Database - Wikipedia",
        "content": """A database is an organized collection of data or a type of data store based 
        on the use of a database management system (DBMS), the software that interacts with end 
        users, applications, and the database itself to capture and analyze the data. The DBMS 
        additionally encompasses the core facilities provided to administer the database. 
        Relational databases use tables with rows and columns. SQL is the standard language for 
        relational databases. NoSQL databases handle unstructured data at scale. PostgreSQL and 
        MySQL are popular open-source relational databases. MongoDB is a popular document-oriented 
        NoSQL database. Redis is an in-memory key-value store used for caching. Indexing speeds 
        up query performance. ACID properties ensure database reliability. CAP theorem describes 
        trade-offs in distributed databases. Sharding partitions data across multiple database 
        servers.""",
        "links": ["doc_011", "doc_009", "doc_015"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_019",
        "url": "https://en.wikipedia.org/wiki/Cybersecurity",
        "title": "Cybersecurity - Wikipedia",
        "content": """Computer security, cybersecurity, digital security or information technology 
        security (IT security) is the protection of computer systems and networks from attacks 
        by malicious actors that may result in unauthorized information disclosure, theft of, 
        or damage to hardware, software, or data, as well as from the disruption or misdirection 
        of the services they provide. Firewalls block unauthorized network access. Encryption 
        protects data confidentiality. Authentication verifies user identity. Multi-factor 
        authentication adds extra security layers. Penetration testing finds vulnerabilities 
        before attackers do. SQL injection is a common web application attack. XSS attacks 
        inject malicious scripts into web pages. Ransomware encrypts files and demands payment. 
        Zero-day vulnerabilities are unknown to vendors. HTTPS secures web communication 
        using TLS encryption.""",
        "links": ["doc_015", "doc_018", "doc_005"],
        "domain": "wikipedia.org"
    },
    {
        "id": "doc_020",
        "url": "https://en.wikipedia.org/wiki/Blockchain",
        "title": "Blockchain Technology - Wikipedia",
        "content": """A blockchain is a system of recording information in a way that makes it 
        difficult or impossible to change, hack, or cheat the system. A blockchain is essentially 
        a digital ledger of transactions that is duplicated and distributed across the entire 
        network of computer systems on the blockchain. Each block in the chain contains a number 
        of transactions, and every time a new transaction occurs on the blockchain, a record of 
        that transaction is added to every participant's ledger. Bitcoin uses blockchain for 
        decentralized digital currency. Ethereum enables smart contracts on blockchain. 
        Consensus mechanisms validate transactions without central authority. Proof of work 
        requires computational effort to validate blocks. Proof of stake uses ownership as 
        validation power. Decentralized finance (DeFi) builds financial services on blockchain. 
        NFTs represent unique digital ownership on blockchain.""",
        "links": ["doc_019", "doc_015", "doc_009"],
        "domain": "wikipedia.org"
    }
]
