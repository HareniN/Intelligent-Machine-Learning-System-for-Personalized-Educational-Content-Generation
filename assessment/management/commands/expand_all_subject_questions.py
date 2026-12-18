
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from assessment.models import Question
from knowledge.models import KnowledgeBase


QUESTION_BANKS = {
    "Artificial Intelligence": {
        "AI Concepts": [
            {
                "text": "What is Artificial Intelligence?",
                "options": ["Making machines intelligent", "Creating websites", "Storing files", "Designing hardware"],
                "answer": "Making machines intelligent",
                "difficulty": "low",
                "explanation": "AI enables machines to perform tasks that normally require human intelligence."
            },
            {
                "text": "Which is a common goal of Artificial Intelligence?",
                "options": ["Learning and problem-solving", "Only storing data", "Increasing screen size", "Printing documents"],
                "answer": "Learning and problem-solving",
                "difficulty": "low",
                "explanation": "AI systems are designed to learn, reason and solve problems."
            },
            {
                "text": "Which of these is an example of AI?",
                "options": ["Voice assistant", "Basic electric switch", "Plain notebook", "Wooden chair"],
                "answer": "Voice assistant",
                "difficulty": "low",
                "explanation": "Voice assistants use AI techniques to understand and respond to user requests."
            },
            {
                "text": "Which field is closely related to AI?",
                "options": ["Machine Learning", "Carpentry", "Plumbing", "Painting walls"],
                "answer": "Machine Learning",
                "difficulty": "low",
                "explanation": "Machine Learning is a major subfield of Artificial Intelligence."
            },
            {
                "text": "What does an AI system use to make decisions?",
                "options": ["Data and algorithms", "Random physical objects", "Paper size", "Screen brightness"],
                "answer": "Data and algorithms",
                "difficulty": "low",
                "explanation": "AI systems process data using algorithms to produce decisions or predictions."
            },
            {
                "text": "Which ability allows an AI system to improve from experience?",
                "options": ["Learning", "Formatting", "Printing", "Copying files"],
                "answer": "Learning",
                "difficulty": "medium",
                "explanation": "Learning enables an AI system to improve its performance using experience or data."
            },
            {
                "text": "Which AI capability is used to understand human language?",
                "options": ["Natural Language Processing", "Computer Assembly", "File Compression", "Disk Formatting"],
                "answer": "Natural Language Processing",
                "difficulty": "medium",
                "explanation": "Natural Language Processing helps computers understand and generate human language."
            },
            {
                "text": "Which component helps an AI system choose an action based on available information?",
                "options": ["Decision-making mechanism", "Monitor", "Keyboard", "Power supply"],
                "answer": "Decision-making mechanism",
                "difficulty": "medium",
                "explanation": "Decision-making mechanisms evaluate information and select suitable actions."
            },
            {
                "text": "What is the main role of training data in many AI systems?",
                "options": ["Providing examples for learning", "Increasing storage capacity", "Controlling electricity", "Changing hardware size"],
                "answer": "Providing examples for learning",
                "difficulty": "medium",
                "explanation": "Training data provides examples from which an AI model learns patterns."
            },
            {
                "text": "Which statement best describes an intelligent agent?",
                "options": ["An entity that perceives its environment and takes actions", "A device that only stores files", "A program that never receives input", "A machine that only displays images"],
                "answer": "An entity that perceives its environment and takes actions",
                "difficulty": "medium",
                "explanation": "An intelligent agent senses its environment and acts to achieve goals."
            },
            {
                "text": "An AI model performs well on training data but poorly on new data. What is this problem called?",
                "options": ["Overfitting", "Compilation", "Encryption", "Normalization"],
                "answer": "Overfitting",
                "difficulty": "high",
                "explanation": "Overfitting occurs when a model learns training examples too closely and fails to generalize."
            },
            {
                "text": "Why is reasoning important in an AI system?",
                "options": ["It helps derive conclusions from available knowledge", "It increases monitor resolution", "It replaces all input data", "It prevents data storage"],
                "answer": "It helps derive conclusions from available knowledge",
                "difficulty": "high",
                "explanation": "Reasoning allows an AI system to infer new information from existing facts and rules."
            },
            {
                "text": "An AI system gives different predictions when its input features change. What does this demonstrate?",
                "options": ["Input-dependent behavior", "Permanent hardware failure", "File duplication", "Network disconnection"],
                "answer": "Input-dependent behavior",
                "difficulty": "high",
                "explanation": "AI predictions depend on the input features processed by the model."
            },
            {
                "text": "Why should an AI model be evaluated using unseen test data?",
                "options": ["To measure its ability to generalize", "To increase training time", "To remove all input features", "To guarantee perfect predictions"],
                "answer": "To measure its ability to generalize",
                "difficulty": "high",
                "explanation": "Unseen test data helps estimate performance on examples not used during training."
            },
            {
                "text": "Which issue can cause an AI system to make unfair predictions?",
                "options": ["Biased training data", "A larger monitor", "A faster keyboard", "A different file extension"],
                "answer": "Biased training data",
                "difficulty": "high",
                "explanation": "Biased training data can cause an AI model to learn and reproduce unfair patterns."
            }
        ],

        "Types of AI": [
            {
                "text": "Which type of AI is designed to perform one specific task?",
                "options": ["Narrow AI", "General AI", "Super AI", "Human AI"],
                "answer": "Narrow AI",
                "difficulty": "low",
                "explanation": "Narrow AI is designed to perform specific tasks such as voice recognition."
            },
            {
                "text": "Which type of AI is also called Weak AI?",
                "options": ["Narrow AI", "General AI", "Super AI", "Strong AI"],
                "answer": "Narrow AI",
                "difficulty": "low",
                "explanation": "Narrow AI is commonly known as Weak AI because it works within a limited task area."
            },
            {
                "text": "Which AI type aims to perform intellectual tasks like a human?",
                "options": ["Artificial General Intelligence", "Narrow AI", "Reactive AI", "Simple AI"],
                "answer": "Artificial General Intelligence",
                "difficulty": "low",
                "explanation": "Artificial General Intelligence aims to perform a wide range of intellectual tasks."
            },
            {
                "text": "Which AI type is considered more advanced than human intelligence?",
                "options": ["Super AI", "Narrow AI", "Reactive AI", "Limited AI"],
                "answer": "Super AI",
                "difficulty": "low",
                "explanation": "Super AI is a hypothetical AI that would exceed human intelligence."
            },
            {
                "text": "Which AI category includes systems that respond only to current input without storing past experiences?",
                "options": ["Reactive Machines", "Limited Memory", "Theory of Mind", "Self-Aware AI"],
                "answer": "Reactive Machines",
                "difficulty": "low",
                "explanation": "Reactive machines respond to current situations without using stored past experiences."
            },
            {
                "text": "Self-driving cars commonly use which AI classification based on memory?",
                "options": ["Limited Memory", "Reactive Machines", "Self-Aware AI", "Theory of Mind"],
                "answer": "Limited Memory",
                "difficulty": "medium",
                "explanation": "Limited-memory systems use recent observations and stored information to make decisions."
            },
            {
                "text": "Which AI classification is associated with understanding human emotions and intentions?",
                "options": ["Theory of Mind", "Reactive Machines", "Narrow AI", "Simple Reflex"],
                "answer": "Theory of Mind",
                "difficulty": "medium",
                "explanation": "Theory of Mind AI is a proposed category involving understanding emotions, beliefs and intentions."
            },
            {
                "text": "Which statement describes Narrow AI?",
                "options": ["It operates within a specific domain", "It can perform every human task", "It always exceeds human intelligence", "It has unlimited knowledge"],
                "answer": "It operates within a specific domain",
                "difficulty": "medium",
                "explanation": "Narrow AI is limited to particular tasks or domains."
            },
            {
                "text": "Which AI type is currently a theoretical concept rather than an established technology?",
                "options": ["Artificial General Intelligence", "Email spam filter", "Voice assistant", "Recommendation system"],
                "answer": "Artificial General Intelligence",
                "difficulty": "medium",
                "explanation": "Human-level general AI has not yet been achieved."
            },
            {
                "text": "What distinguishes Limited Memory AI from Reactive Machines?",
                "options": ["It uses stored or recent information for decisions", "It never receives input", "It cannot process data", "It only follows fixed hardware instructions"],
                "answer": "It uses stored or recent information for decisions",
                "difficulty": "medium",
                "explanation": "Limited Memory AI uses past or recent observations, unlike purely reactive systems."
            },
            {
                "text": "A chess program evaluates the current board and selects a move without learning from previous games. Which type best describes it?",
                "options": ["Reactive Machine", "Limited Memory", "Theory of Mind", "Self-Aware AI"],
                "answer": "Reactive Machine",
                "difficulty": "high",
                "explanation": "A purely reactive chess system selects moves from the current board state without relying on stored experience."
            },
            {
                "text": "An AI system uses recent traffic observations to predict the next traffic condition. Which memory category best describes it?",
                "options": ["Limited Memory", "Reactive Machines", "Self-Aware AI", "Super AI"],
                "answer": "Limited Memory",
                "difficulty": "high",
                "explanation": "Using recent observations to make predictions is characteristic of Limited Memory AI."
            },
            {
                "text": "Why is Super AI considered hypothetical?",
                "options": ["AI exceeding human intelligence has not been demonstrated", "It cannot process numbers", "It is used in every smartphone", "It only performs database queries"],
                "answer": "AI exceeding human intelligence has not been demonstrated",
                "difficulty": "high",
                "explanation": "Super AI remains a theoretical possibility rather than an existing demonstrated system."
            },
            {
                "text": "A system recognizes speech but cannot independently perform unrelated intellectual tasks. Which classification applies?",
                "options": ["Narrow AI", "Artificial General Intelligence", "Super AI", "Self-Aware AI"],
                "answer": "Narrow AI",
                "difficulty": "high",
                "explanation": "A speech recognition system designed for a specific task is an example of Narrow AI."
            },
            {
                "text": "Which statement correctly compares AGI and Narrow AI?",
                "options": ["AGI aims for broad intellectual abilities while Narrow AI focuses on specific tasks", "Both are already equally capable of all human tasks", "Narrow AI always exceeds human intelligence", "AGI can only perform one fixed task"],
                "answer": "AGI aims for broad intellectual abilities while Narrow AI focuses on specific tasks",
                "difficulty": "high",
                "explanation": "AGI aims for general-purpose intelligence, whereas Narrow AI is specialized."
            }
        ],

        "Applications of AI": [
            {
                "text": "Which field uses AI to identify diseases from medical images?",
                "difficulty": "low",
                "options": ["Healthcare", "Agriculture", "Sports", "Music"],
                "answer": "Healthcare",
                "explanation": "AI helps doctors identify diseases by analyzing medical images."
            },
            {
                "text": "Which AI application is commonly used for voice assistants?",
                "difficulty": "low",
                "options": ["Natural Language Processing", "Database Management", "Networking", "Cloud Storage"],
                "answer": "Natural Language Processing",
                "explanation": "Natural Language Processing helps computers understand human language."
            },
            {
                "text": "Which technology uses AI to suggest movies to users?",
                "difficulty": "low",
                "options": ["Recommendation System", "Compiler", "Operating System", "Firewall"],
                "answer": "Recommendation System",
                "explanation": "Recommendation systems suggest content based on user interests."
            },
            {
                "text": "Which industry uses AI-powered robots for manufacturing?",
                "difficulty": "low",
                "options": ["Manufacturing", "Tourism", "Literature", "Journalism"],
                "answer": "Manufacturing",
                "explanation": "AI-powered robots automate manufacturing tasks."
            },
            {
                "text": "What is a common AI application in navigation?",
                "difficulty": "low",
                "options": ["Finding the shortest route", "Creating documents", "Editing audio", "Formatting text"],
                "answer": "Finding the shortest route",
                "explanation": "AI helps navigation systems select efficient routes."
            },
            {
                "text": "How does AI help in fraud detection?",
                "difficulty": "medium",
                "options": ["Identifying unusual transaction patterns", "Increasing screen brightness", "Printing receipts", "Changing passwords automatically"],
                "answer": "Identifying unusual transaction patterns",
                "explanation": "AI analyzes transaction patterns to identify suspicious activities."
            },
            {
                "text": "Which AI technique is commonly used for email spam filtering?",
                "difficulty": "medium",
                "options": ["Machine Learning", "Disk Formatting", "File Compression", "Manual Sorting"],
                "answer": "Machine Learning",
                "explanation": "Machine learning classifies emails as spam or legitimate."
            },
            {
                "text": "How can AI support precision agriculture?",
                "difficulty": "medium",
                "options": ["Analyzing crop and soil data", "Replacing all farmland", "Stopping plant growth", "Removing irrigation systems"],
                "answer": "Analyzing crop and soil data",
                "explanation": "AI analyzes agricultural data to support better farming decisions."
            },
            {
                "text": "Which AI application helps autonomous vehicles recognize pedestrians?",
                "difficulty": "medium",
                "options": ["Computer Vision", "Word Processing", "Data Encryption", "Audio Compression"],
                "answer": "Computer Vision",
                "explanation": "Computer vision enables vehicles to identify objects and people."
            },
            {
                "text": "How are chatbots commonly used in customer service?",
                "difficulty": "medium",
                "options": ["Answering customer questions", "Manufacturing hardware", "Repairing networks", "Increasing storage capacity"],
                "answer": "Answering customer questions",
                "explanation": "AI chatbots respond to customer queries automatically."
            },
            {
                "text": "A bank wants to predict whether a transaction is fraudulent using historical transaction data. Which approach is most suitable?",
                "difficulty": "high",
                "options": ["Supervised classification", "Image compression", "Text formatting", "Manual file storage"],
                "answer": "Supervised classification",
                "explanation": "Supervised classification learns from labeled transaction examples to identify fraud."
            },
            {
                "text": "A hospital wants to predict patient readmission using patient records. Which AI application is appropriate?",
                "difficulty": "high",
                "options": ["Predictive analytics", "Text translation", "Image rendering", "Audio editing"],
                "answer": "Predictive analytics",
                "explanation": "Predictive analytics uses historical data to estimate future outcomes."
            },
            {
                "text": "A retailer wants to group customers based on purchasing behavior without predefined labels. Which technique is suitable?",
                "difficulty": "high",
                "options": ["Clustering", "Regression", "Sorting", "Encryption"],
                "answer": "Clustering",
                "explanation": "Clustering groups similar customers using patterns in their data."
            },
            {
                "text": "A self-driving car must identify road signs, vehicles, and pedestrians from camera images. Which combination is most relevant?",
                "difficulty": "high",
                "options": ["Computer Vision and Deep Learning", "Word Processing and Spreadsheets", "File Compression and Encryption", "Database Backup and Recovery"],
                "answer": "Computer Vision and Deep Learning",
                "explanation": "Computer vision and deep learning help recognize objects in camera images."
            },
            {
                "text": "An online learning platform wants to recommend lessons based on each learner's performance and interests. Which system is most appropriate?",
                "difficulty": "high",
                "options": ["Personalized Recommendation System", "Static File System", "Manual Attendance System", "Network Monitoring System"],
                "answer": "Personalized Recommendation System",
                "explanation": "Personalized recommendation systems use learner data to suggest relevant lessons."
            }
        ],
        
        "Breadth-First Search": [
            {
                "text": "What does BFS stand for?",
                "difficulty": "low",
                "options": ["Breadth-First Search", "Binary First Search", "Best First Search", "Backward First Search"],
                "answer": "Breadth-First Search",
                "explanation": "BFS stands for Breadth-First Search."
            },
            {
                "text": "Which data structure is used in BFS?",
                "difficulty": "low",
                "options": ["Queue", "Stack", "Tree", "Array"],
                "answer": "Queue",
                "explanation": "BFS uses a queue to process nodes in first-in, first-out order."
            },
            {
                "text": "How does BFS explore a graph?",
                "difficulty": "low",
                "options": ["Level by level", "Deepest node first", "Randomly", "Alphabetically only"],
                "answer": "Level by level",
                "explanation": "BFS visits all neighboring nodes before moving to the next level."
            },
            {
                "text": "Which search algorithm explores the immediate neighbors first?",
                "difficulty": "low",
                "options": ["BFS", "DFS", "Binary Search", "Linear Search"],
                "answer": "BFS",
                "explanation": "BFS explores the immediate neighbors of a node before going deeper."
            },
            {
                "text": "What is generally used to prevent revisiting nodes in BFS?",
                "difficulty": "low",
                "options": ["Visited set", "Sorting list", "Compiler", "Pointer arithmetic"],
                "answer": "Visited set",
                "explanation": "A visited set records explored nodes and prevents repeated visits."
            },
            {
                "text": "What is the time complexity of BFS using an adjacency list?",
                "difficulty": "medium",
                "options": ["O(V + E)", "O(V²)", "O(log V)", "O(E²)"],
                "answer": "O(V + E)",
                "explanation": "BFS visits each vertex and examines each edge at most a constant number of times."
            },
            {
                "text": "In an unweighted graph, what can BFS find?",
                "difficulty": "medium",
                "options": ["Shortest path in number of edges", "Minimum spanning tree with weights", "Longest path always", "Maximum edge weight"],
                "answer": "Shortest path in number of edges",
                "explanation": "BFS finds a path with the fewest edges in an unweighted graph."
            },
            {
                "text": "What is the main role of the queue in BFS?",
                "difficulty": "medium",
                "options": ["Maintain the order of nodes to visit", "Sort all vertices", "Calculate edge weights", "Store only visited edges"],
                "answer": "Maintain the order of nodes to visit",
                "explanation": "The queue ensures nodes are explored in the order they are discovered."
            },
            {
                "text": "If a graph has disconnected components, how can BFS visit every vertex?",
                "difficulty": "medium",
                "options": ["Start BFS again from each unvisited vertex", "Visit only the first component", "Remove disconnected vertices", "Use recursion only"],
                "answer": "Start BFS again from each unvisited vertex",
                "explanation": "A new BFS traversal from each unvisited vertex covers disconnected components."
            },
            {
                "text": "What is the space complexity of BFS in terms of vertices and edges when using an adjacency list?",
                "difficulty": "medium",
                "options": ["O(V)", "O(E)", "O(V + E)", "O(log V)"],
                "answer": "O(V)",
                "explanation": "The queue and visited tracking can require space proportional to the number of vertices."
            },
            {
                "text": "Starting at A, the graph has edges A-B, A-C, B-D, and C-E. What is the BFS order if neighbors are visited alphabetically?",
                "difficulty": "high",
                "options": ["A, B, C, D, E", "A, B, D, C, E", "A, C, E, B, D", "A, D, B, E, C"],
                "answer": "A, B, C, D, E",
                "explanation": "BFS visits A, then its neighbors B and C, followed by D and E."
            },
            {
                "text": "In BFS, when should a vertex normally be marked as visited to avoid duplicate queue entries?",
                "difficulty": "high",
                "options": ["When it is enqueued", "When it is removed from the queue only", "After all vertices are processed", "Before the graph is created"],
                "answer": "When it is enqueued",
                "explanation": "Marking a vertex when enqueued prevents it from being added repeatedly."
            },
            {
                "text": "A BFS traversal starts from vertex S. Which condition indicates that a target vertex is unreachable?",
                "difficulty": "high",
                "options": ["The queue becomes empty before the target is discovered", "The queue contains two vertices", "The start vertex has a neighbor", "The graph contains a cycle"],
                "answer": "The queue becomes empty before the target is discovered",
                "explanation": "If the queue empties without discovering the target, it is unreachable from S."
            },
            {
                "text": "Why does BFS guarantee a shortest path in an unweighted graph?",
                "difficulty": "high",
                "options": ["It explores vertices in increasing distance from the source", "It always selects the lowest-numbered vertex", "It sorts all edges by weight", "It explores the deepest path first"],
                "answer": "It explores vertices in increasing distance from the source",
                "explanation": "BFS processes all vertices at distance d before vertices at distance d+1."
            },
            {
                "text": "A graph is represented using an adjacency matrix. What is the typical time complexity of BFS with this representation?",
                "difficulty": "high",
                "options": ["O(V²)", "O(V + E)", "O(log V)", "O(E log V)"],
                "answer": "O(V²)",
                "explanation": "For each vertex, BFS may scan an entire row of V entries in the adjacency matrix."
            }
        ],
        
        "Depth-First Search": [
            {
                "text": "What does DFS stand for?",
                "difficulty": "low",
                "options": ["Depth-First Search", "Data-First Search", "Direct File Search", "Double-First Search"],
                "answer": "Depth-First Search",
                "explanation": "DFS stands for Depth-First Search."
            },
            {
                "text": "Which data structure is commonly used in DFS?",
                "difficulty": "low",
                "options": ["Stack", "Queue", "Heap", "Hash Table"],
                "answer": "Stack",
                "explanation": "DFS uses a stack, either explicitly or through recursion."
            },
            {
                "text": "How does DFS explore a graph?",
                "difficulty": "low",
                "options": ["As deep as possible before backtracking", "Level by level", "Only neighboring nodes", "Randomly"],
                "answer": "As deep as possible before backtracking",
                "explanation": "DFS follows one path deeply and backtracks when no unvisited neighbor remains."
            },
            {
                "text": "Which technique is commonly used to implement recursive DFS?",
                "difficulty": "low",
                "options": ["Recursion", "Sorting", "Hashing", "Binary search"],
                "answer": "Recursion",
                "explanation": "Recursive DFS uses function calls to explore neighboring vertices."
            },
            {
                "text": "What is the purpose of backtracking in DFS?",
                "difficulty": "low",
                "options": ["Return to a previous vertex when no unvisited neighbor exists", "Delete visited vertices", "Sort the graph", "Calculate edge weights"],
                "answer": "Return to a previous vertex when no unvisited neighbor exists",
                "explanation": "Backtracking allows DFS to explore other unexplored paths."
            },
            {
                "text": "What is the time complexity of DFS using an adjacency list?",
                "difficulty": "medium",
                "options": ["O(V + E)", "O(V²)", "O(log V)", "O(E²)"],
                "answer": "O(V + E)",
                "explanation": "DFS visits each vertex and examines each edge at most a constant number of times."
            },
            {
                "text": "What is the purpose of a visited array in DFS?",
                "difficulty": "medium",
                "options": ["Prevent revisiting vertices", "Sort vertices", "Store edge weights", "Find the largest vertex"],
                "answer": "Prevent revisiting vertices",
                "explanation": "A visited array prevents repeated exploration and infinite loops in cyclic graphs."
            },
            {
                "text": "Which graph problem can DFS help detect?",
                "difficulty": "medium",
                "options": ["Cycle detection", "Finding the median", "Matrix multiplication", "Sorting numbers"],
                "answer": "Cycle detection",
                "explanation": "DFS can detect cycles by examining visited vertices and traversal relationships."
            },
            {
                "text": "What happens when DFS reaches a vertex with no unvisited neighbors?",
                "difficulty": "medium",
                "options": ["It backtracks", "It stops the entire program", "It deletes the vertex", "It restarts from the same vertex"],
                "answer": "It backtracks",
                "explanation": "DFS returns to the previous vertex to continue exploring other paths."
            },
            {
                "text": "Which traversal generally explores one branch deeply before exploring another?",
                "difficulty": "medium",
                "options": ["DFS", "BFS", "Level-order traversal", "Binary search"],
                "answer": "DFS",
                "explanation": "DFS explores a branch deeply before backtracking."
            },
            {
                "text": "Starting at A, the graph has edges A-B, A-C, B-D, and C-E. What is one possible DFS order if neighbors are visited alphabetically?",
                "difficulty": "high",
                "options": ["A, B, D, C, E", "A, B, C, D, E", "A, C, B, D, E", "A, D, E, B, C"],
                "answer": "A, B, D, C, E",
                "explanation": "DFS follows A to B to D, then backtracks to A and explores C to E."
            },
            {
                "text": "Why can recursive DFS cause a stack overflow on a very deep graph?",
                "difficulty": "high",
                "options": ["Too many nested function calls", "Too many queue entries", "The graph has no edges", "The visited array is sorted"],
                "answer": "Too many nested function calls",
                "explanation": "Each recursive call uses call-stack space, which can exceed the available stack limit."
            },
            {
                "text": "Which algorithm is commonly used to find a topological ordering of a directed acyclic graph?",
                "difficulty": "high",
                "options": ["DFS", "Binary Search", "Bubble Sort", "Linear Search"],
                "answer": "DFS",
                "explanation": "DFS can produce a topological ordering using finishing times."
            },
            {
                "text": "What is the maximum auxiliary stack space used by DFS in a graph with V vertices?",
                "difficulty": "high",
                "options": ["O(V)", "O(1)", "O(log V) always", "O(V²)"],
                "answer": "O(V)",
                "explanation": "In the worst case, the DFS stack can contain up to V vertices."
            },
            {
                "text": "Which statement correctly compares DFS and BFS for finding shortest paths in an unweighted graph?",
                "difficulty": "high",
                "options": ["BFS guarantees a shortest path, but DFS does not generally guarantee one", "DFS always finds the shortest path", "Both always find the same path", "Neither can search a graph"],
                "answer": "BFS guarantees a shortest path, but DFS does not generally guarantee one",
                "explanation": "BFS explores in increasing distance order, while DFS may follow a longer path first."
            }
        ],
        
        "A* Search": [
            {
                "text": "What is A* search?",
                "difficulty": "low",
                "options": ["An informed search algorithm", "A sorting algorithm", "A database model", "A programming language"],
                "answer": "An informed search algorithm",
                "explanation": "A* uses heuristic information to guide its search toward a goal."
            },
            {
                "text": "Which formula is used by A* to evaluate a node?",
                "difficulty": "low",
                "options": ["f(n) = g(n) + h(n)", "f(n) = g(n) - h(n)", "f(n) = g(n) × h(n)", "f(n) = g(n) / h(n)"],
                "answer": "f(n) = g(n) + h(n)",
                "explanation": "A* adds the path cost so far and the estimated remaining cost."
            },
            {
                "text": "What does g(n) represent in A* search?",
                "difficulty": "low",
                "options": ["Cost from the start node to the current node", "Estimated cost to the goal", "Total number of nodes", "Depth of the search tree"],
                "answer": "Cost from the start node to the current node",
                "explanation": "g(n) is the actual path cost from the starting node to node n."
            },
            {
                "text": "What does h(n) represent in A* search?",
                "difficulty": "low",
                "options": ["Estimated cost from the current node to the goal", "Actual cost from the start", "Number of explored nodes", "Number of edges in the graph"],
                "answer": "Estimated cost from the current node to the goal",
                "explanation": "h(n) is the heuristic estimate of the remaining cost."
            },
            {
                "text": "What is a heuristic function used for in A*?",
                "difficulty": "low",
                "options": ["Estimate the remaining cost to the goal", "Store all visited nodes", "Sort the input data", "Remove graph edges"],
                "answer": "Estimate the remaining cost to the goal",
                "explanation": "A heuristic guides the search toward promising paths."
            },
            {
                "text": "Which data structure is commonly used to select the next node in A*?",
                "difficulty": "medium",
                "options": ["Priority queue", "Stack only", "Unsorted text file", "Linked list only"],
                "answer": "Priority queue",
                "explanation": "A priority queue selects the node with the lowest estimated total cost."
            },
            {
                "text": "What property should an admissible heuristic satisfy?",
                "difficulty": "medium",
                "options": ["Never overestimate the actual remaining cost", "Always overestimate the actual remaining cost", "Always return a negative value", "Ignore the goal node"],
                "answer": "Never overestimate the actual remaining cost",
                "explanation": "An admissible heuristic does not overestimate the true minimum cost to the goal."
            },
            {
                "text": "What happens when h(n) is zero for every node?",
                "difficulty": "medium",
                "options": ["A* behaves like uniform-cost search", "A* behaves like DFS", "A* becomes binary search", "A* cannot visit any node"],
                "answer": "A* behaves like uniform-cost search",
                "explanation": "When h(n) is zero, A* selects nodes using only the actual path cost g(n)."
            },
            {
                "text": "What is the main advantage of a good heuristic in A*?",
                "difficulty": "medium",
                "options": ["It can reduce unnecessary node exploration", "It removes the need for path costs", "It guarantees constant time", "It eliminates the goal test"],
                "answer": "It can reduce unnecessary node exploration",
                "explanation": "A useful heuristic directs the search toward the goal more efficiently."
            },
            {
                "text": "Under what condition is A* optimal with a tree search?",
                "difficulty": "medium",
                "options": ["When the heuristic is admissible", "When the heuristic is always negative", "When all nodes have equal names", "When the graph has no goal"],
                "answer": "When the heuristic is admissible",
                "explanation": "An admissible heuristic supports optimality for A* tree search under the standard nonnegative cost assumptions."
            },
            {
                "text": "A node has g(n) = 6 and h(n) = 4. What is its A* evaluation value?",
                "difficulty": "high",
                "options": ["10", "2", "24", "6"],
                "answer": "10",
                "explanation": "Using f(n) = g(n) + h(n), the value is 6 + 4 = 10."
            },
            {
                "text": "Two nodes have evaluation values 12 and 8. Which node does A* normally select next?",
                "difficulty": "high",
                "options": ["The node with value 8", "The node with value 12", "Both nodes always", "Neither node"],
                "answer": "The node with value 8",
                "explanation": "A* normally expands the node with the smallest f(n) value."
            },
            {
                "text": "What is a consistent heuristic?",
                "difficulty": "high",
                "options": ["One that satisfies the triangle inequality for every edge", "One that always returns zero", "One that overestimates every path", "One that ignores edge costs"],
                "answer": "One that satisfies the triangle inequality for every edge",
                "explanation": "Consistency requires h(n) to be no greater than the edge cost plus the heuristic of a neighboring node."
            },
            {
                "text": "Why can A* use large amounts of memory?",
                "difficulty": "high",
                "options": ["It stores generated nodes for exploration and path reconstruction", "It stores only one current node", "It deletes all explored nodes immediately", "It does not use a search structure"],
                "answer": "It stores generated nodes for exploration and path reconstruction",
                "explanation": "A* may retain many frontier and explored nodes, requiring substantial memory."
            },
            {
                "text": "If a heuristic overestimates the true remaining cost, what may happen?",
                "difficulty": "high",
                "options": ["A* may lose its guarantee of finding an optimal path", "A* always becomes BFS", "A* always finds the shortest path faster", "A* cannot calculate f(n)"],
                "answer": "A* may lose its guarantee of finding an optimal path",
                "explanation": "An overestimating heuristic is not admissible and can cause A* to choose a non-optimal path."
            }
        ],
        
        "Logic Representation": [
            {
                "text": "What is logic representation in Artificial Intelligence?",
                "difficulty": "low",
                "options": ["Representing knowledge using logical statements", "Storing images only", "Designing computer hardware", "Creating network cables"],
                "answer": "Representing knowledge using logical statements",
                "explanation": "Logic representation expresses facts and relationships using formal logical statements."
            },
            {
                "text": "Which logic uses statements that are either true or false?",
                "difficulty": "low",
                "options": ["Propositional Logic", "Fuzzy Logic", "Temporal Logic", "Modal Logic"],
                "answer": "Propositional Logic",
                "explanation": "Propositional logic represents statements with truth values."
            },
            {
                "text": "Which symbol commonly represents logical AND?",
                "difficulty": "low",
                "options": ["∧", "∨", "¬", "→"],
                "answer": "∧",
                "explanation": "The symbol ∧ represents logical conjunction (AND)."
            },
            {
                "text": "Which symbol represents logical OR?",
                "difficulty": "low",
                "options": ["∨", "∧", "¬", "↔"],
                "answer": "∨",
                "explanation": "The symbol ∨ represents logical disjunction (OR)."
            },
            {
                "text": "What is the opposite of a logical statement called?",
                "difficulty": "low",
                "options": ["Negation", "Conjunction", "Disjunction", "Implication"],
                "answer": "Negation",
                "explanation": "Negation reverses the truth value of a proposition."
            },
            {
                "text": "Which logic uses predicates and variables to represent objects and relationships?",
                "difficulty": "medium",
                "options": ["First-Order Logic", "Propositional Logic only", "Boolean arithmetic only", "Binary coding"],
                "answer": "First-Order Logic",
                "explanation": "First-order logic represents objects, properties, and relationships using predicates and quantifiers."
            },
            {
                "text": "What does the universal quantifier ∀ mean?",
                "difficulty": "medium",
                "options": ["For all", "There exists", "Not equal", "Implies"],
                "answer": "For all",
                "explanation": "The universal quantifier states that a property applies to every object in a domain."
            },
            {
                "text": "What does the existential quantifier ∃ mean?",
                "difficulty": "medium",
                "options": ["There exists", "For all", "Always false", "Equivalent to"],
                "answer": "There exists",
                "explanation": "The existential quantifier states that at least one object satisfies a property."
            },
            {
                "text": "What is an implication in propositional logic?",
                "difficulty": "medium",
                "options": ["If one proposition is true, another must follow", "Two propositions are always false", "A statement is always negated", "Two variables are multiplied"],
                "answer": "If one proposition is true, another must follow",
                "explanation": "Implication represents a conditional relationship between propositions."
            },
            {
                "text": "Which of the following is a compound proposition?",
                "difficulty": "medium",
                "options": ["P AND Q", "P only", "Q only", "A single variable"],
                "answer": "P AND Q",
                "explanation": "A compound proposition combines two or more propositions using logical connectives."
            },
            {
                "text": "If P is true and Q is false, what is the truth value of P ∧ Q?",
                "difficulty": "high",
                "options": ["False", "True", "Unknown", "Both true and false"],
                "answer": "False",
                "explanation": "Logical AND is true only when both propositions are true."
            },
            {
                "text": "If P is false, what is the truth value of ¬P?",
                "difficulty": "high",
                "options": ["True", "False", "Unknown", "Cannot be determined"],
                "answer": "True",
                "explanation": "Negation reverses the truth value, so the negation of false is true."
            },
            {
                "text": "Which inference rule derives Q from P and P → Q?",
                "difficulty": "high",
                "options": ["Modus Ponens", "Modus Tollens", "Resolution only", "Negation"],
                "answer": "Modus Ponens",
                "explanation": "Modus Ponens concludes Q when P and P implies Q are both known."
            },
            {
                "text": "What is the main purpose of converting logical statements into Conjunctive Normal Form (CNF)?",
                "difficulty": "high",
                "options": ["To support logical reasoning and resolution", "To compress images", "To create computer networks", "To sort database records"],
                "answer": "To support logical reasoning and resolution",
                "explanation": "CNF is a standard logical form commonly used in automated reasoning and resolution."
            },
            {
                "text": "Given P → Q and Q → R, which conclusion follows?",
                "difficulty": "high",
                "options": ["P → R", "R → P", "P AND R is always false", "Q → P"],
                "answer": "P → R",
                "explanation": "By hypothetical syllogism, the two implications combine to give P → R."
            }
        ], 

        "Semantic Networks": [
            {
                "text": "What is a semantic network?",
                "difficulty": "low",
                "options": ["A graphical representation of knowledge", "A programming language", "A database backup", "A sorting technique"],
                "answer": "A graphical representation of knowledge",
                "explanation": "Semantic networks represent knowledge using nodes and links."
            },
            {
                "text": "What do nodes represent in a semantic network?",
                "difficulty": "low",
                "options": ["Objects or concepts", "Only numbers", "Computer programs", "Network cables"],
                "answer": "Objects or concepts",
                "explanation": "Nodes represent concepts, objects, or entities."
            },
            {
                "text": "What do links represent in a semantic network?",
                "difficulty": "low",
                "options": ["Relationships between concepts", "File sizes", "Memory addresses only", "Programming errors"],
                "answer": "Relationships between concepts",
                "explanation": "Links show how concepts or objects are related."
            },
            {
                "text": "Which relationship indicates that one class is a specialized type of another?",
                "difficulty": "low",
                "options": ["IS-A", "PART-OF", "HAS-A", "NEXT-TO"],
                "answer": "IS-A",
                "explanation": "IS-A represents a category or inheritance relationship."
            },
            {
                "text": "Which relationship indicates that an object is a component of another object?",
                "difficulty": "low",
                "options": ["PART-OF", "IS-A", "EQUAL-TO", "CAUSES"],
                "answer": "PART-OF",
                "explanation": "PART-OF represents a whole-part relationship."
            },
            {
                "text": "What is inheritance in a semantic network?",
                "difficulty": "medium",
                "options": ["Passing properties from a general concept to a specific concept", "Deleting all relationships", "Changing every node into a number", "Removing parent concepts"],
                "answer": "Passing properties from a general concept to a specific concept",
                "explanation": "Inheritance allows specific concepts to receive properties from their parent concepts."
            },
            {
                "text": "In a semantic network, if a sparrow IS-A bird, what does this relationship indicate?",
                "difficulty": "medium",
                "options": ["A sparrow is a type of bird", "A bird is part of a sparrow", "A sparrow cannot fly", "A bird is a programming language"],
                "answer": "A sparrow is a type of bird",
                "explanation": "The IS-A link identifies sparrow as a specialized type of bird."
            },
            {
                "text": "Which structure is commonly used to represent a semantic network?",
                "difficulty": "medium",
                "options": ["Graph", "Stack only", "Queue only", "Linear array only"],
                "answer": "Graph",
                "explanation": "A semantic network is commonly represented as a graph with nodes and edges."
            },
            {
                "text": "What is a major advantage of semantic networks?",
                "difficulty": "medium",
                "options": ["They make relationships between concepts easy to visualize", "They eliminate all reasoning", "They require no knowledge", "They only store numerical values"],
                "answer": "They make relationships between concepts easy to visualize",
                "explanation": "Their graphical structure makes knowledge relationships easier to understand."
            },
            {
                "text": "What problem can occur when a semantic network contains conflicting inherited properties?",
                "difficulty": "medium",
                "options": ["Inheritance conflict", "Compilation success", "Data compression", "Network routing"],
                "answer": "Inheritance conflict",
                "explanation": "Conflicting inherited properties may require rules to determine which property applies."
            },
            {
                "text": "A semantic network contains Animal IS-A LivingThing and Dog IS-A Animal. What can be inferred about Dog?",
                "difficulty": "high",
                "options": ["Dog is a LivingThing", "LivingThing is a Dog", "Dog is unrelated to Animal", "Animal is a Dog"],
                "answer": "Dog is a LivingThing",
                "explanation": "The IS-A relationships allow transitive inheritance from Animal to LivingThing."
            },
            {
                "text": "If Bird has the property 'has wings' and Sparrow IS-A Bird, what can normally be inherited by Sparrow?",
                "difficulty": "high",
                "options": ["Has wings", "Is a mammal", "Lives underwater", "Has no feathers"],
                "answer": "Has wings",
                "explanation": "Sparrow can inherit the general property of Bird through the IS-A relationship."
            },
            {
                "text": "What is a challenge when representing exceptions in semantic networks?",
                "difficulty": "high",
                "options": ["A specific concept may override a general inherited property", "Nodes cannot be connected", "All concepts must have identical properties", "Relationships cannot be stored"],
                "answer": "A specific concept may override a general inherited property",
                "explanation": "Exceptions require mechanisms to handle properties that differ from general inherited rules."
            },
            {
                "text": "Which statement best describes the difference between IS-A and PART-OF?",
                "difficulty": "high",
                "options": ["IS-A describes category membership, while PART-OF describes component membership", "Both always mean the same thing", "IS-A describes location, while PART-OF describes time", "PART-OF represents inheritance only"],
                "answer": "IS-A describes category membership, while PART-OF describes component membership",
                "explanation": "IS-A connects a specific type to a general category; PART-OF connects a component to its whole."
            },
            {
                "text": "A semantic network represents Car PART-OF Vehicle. What does this relationship mean?",
                "difficulty": "high",
                "options": ["Car is a component or part of Vehicle", "Car is a type of Vehicle", "Vehicle is a type of Car", "Car and Vehicle are unrelated"],
                "answer": "Car is a component or part of Vehicle",
                "explanation": "PART-OF indicates a component relationship rather than a category relationship."
            }
        ],
        
        "Frames": [
            {
                "text": "What is a frame in Artificial Intelligence?",
                "difficulty": "low",
                "options": ["A knowledge representation structure", "A sorting algorithm", "A network cable", "A programming compiler"],
                "answer": "A knowledge representation structure",
                "explanation": "Frames organize knowledge about objects or situations using structured information."
            },
            {
                "text": "What are slots in a frame?",
                "difficulty": "low",
                "options": ["Attributes or properties", "Search algorithms", "Network devices", "Programming errors"],
                "answer": "Attributes or properties",
                "explanation": "Slots represent the attributes or properties of the object described by a frame."
            },
            {
                "text": "What are fillers in a frame?",
                "difficulty": "low",
                "options": ["Values assigned to slots", "Names of algorithms", "Types of processors", "Database tables"],
                "answer": "Values assigned to slots",
                "explanation": "Fillers provide values for the slots in a frame."
            },
            {
                "text": "Which knowledge representation method uses slots and fillers?",
                "difficulty": "low",
                "options": ["Frames", "Binary search", "Bubble sort", "TCP"],
                "answer": "Frames",
                "explanation": "Frames represent knowledge using slots and their associated fillers."
            },
            {
                "text": "What can a frame represent?",
                "difficulty": "low",
                "options": ["An object or a typical situation", "Only mathematical equations", "Only computer networks", "Only source code"],
                "answer": "An object or a typical situation",
                "explanation": "Frames can describe objects, events, and familiar situations."
            },
            {
                "text": "What is the purpose of default values in frames?",
                "difficulty": "medium",
                "options": ["Provide values when specific information is missing", "Delete all slots", "Create new programming languages", "Remove relationships"],
                "answer": "Provide values when specific information is missing",
                "explanation": "Default values supply reasonable information when an explicit value is unavailable."
            },
            {
                "text": "How can frames support inheritance?",
                "difficulty": "medium",
                "options": ["A child frame can inherit slots and values from a parent frame", "A frame must delete its parent", "All frames must contain identical values", "Frames cannot be connected"],
                "answer": "A child frame can inherit slots and values from a parent frame",
                "explanation": "Inheritance allows specialized frames to reuse information from general frames."
            },
            {
                "text": "Which of the following is an example of a slot in a Student frame?",
                "difficulty": "medium",
                "options": ["Age", "Dennis Ritchie", "25", "Computer Science"],
                "answer": "Age",
                "explanation": "Age is an attribute name, so it is a suitable slot in a Student frame."
            },
            {
                "text": "Which of the following is a filler for the slot Age?",
                "difficulty": "medium",
                "options": ["20", "Age", "Student", "Has-A"],
                "answer": "20",
                "explanation": "The value 20 can be assigned as the filler for the Age slot."
            },
            {
                "text": "What is one advantage of frame-based knowledge representation?",
                "difficulty": "medium",
                "options": ["It organizes related information in a structured form", "It removes the need for data", "It only supports numerical calculations", "It prevents inheritance"],
                "answer": "It organizes related information in a structured form",
                "explanation": "Frames group related properties and values in an organized structure."
            },
            {
                "text": "A Vehicle frame has a slot named Wheels with default value 4. A Car frame inherits Vehicle. What value can Car receive if no value is specified?",
                "difficulty": "high",
                "options": ["4", "0", "Unknown in every case", "The frame must be deleted"],
                "answer": "4",
                "explanation": "The Car frame can inherit the default Wheels value from Vehicle."
            },
            {
                "text": "A Person frame contains slots Name and Age. Which statement correctly describes the value 'Ravi'?",
                "difficulty": "high",
                "options": ["It can be a filler for the Name slot", "It must be a slot name", "It is an inheritance rule", "It is a frame type"],
                "answer": "It can be a filler for the Name slot",
                "explanation": "Ravi is a value that can fill the Name attribute."
            },
            {
                "text": "What happens when a child frame provides its own value for an inherited slot?",
                "difficulty": "high",
                "options": ["The child frame's specific value can override the inherited value", "The parent frame is always deleted", "The slot becomes invalid", "All other frames are removed"],
                "answer": "The child frame's specific value can override the inherited value",
                "explanation": "A specialized frame can provide a more specific value than its parent."
            },
            {
                "text": "Which situation is best suited for frame-based representation?",
                "difficulty": "high",
                "options": ["Representing a classroom with properties such as room number, capacity, and equipment", "Sorting an array of integers", "Calculating a network checksum", "Compressing an audio file"],
                "answer": "Representing a classroom with properties such as room number, capacity, and equipment",
                "explanation": "Frames are useful for describing objects through their attributes and values."
            },
            {
                "text": "How do frames differ from semantic networks?",
                "difficulty": "high",
                "options": ["Frames organize attributes into slots, while semantic networks emphasize relationships between nodes", "Frames only store images, while semantic networks store text", "Frames are search algorithms, while semantic networks are databases", "There is no difference in their structure"],
                "answer": "Frames organize attributes into slots, while semantic networks emphasize relationships between nodes",
                "explanation": "Frames focus on structured descriptions, while semantic networks focus on linked concepts and relationships."
            }
        ],
        
        "Expert System Architecture": [
            {
                "text": "What is an expert system?",
                "difficulty": "low",
                "options": ["An AI program that solves problems using expert knowledge", "A computer hardware component", "A network protocol", "A database language"],
                "answer": "An AI program that solves problems using expert knowledge",
                "explanation": "An expert system uses stored knowledge and reasoning to solve problems in a specific domain."
            },
            {
                "text": "Which component stores facts and rules in an expert system?",
                "difficulty": "low",
                "options": ["Knowledge Base", "User Interface", "Compiler", "Operating System"],
                "answer": "Knowledge Base",
                "explanation": "The knowledge base stores domain facts and rules."
            },
            {
                "text": "Which component applies rules to known facts?",
                "difficulty": "low",
                "options": ["Inference Engine", "Monitor", "Keyboard", "Database Backup"],
                "answer": "Inference Engine",
                "explanation": "The inference engine applies logical rules to derive conclusions."
            },
            {
                "text": "What is the purpose of the user interface in an expert system?",
                "difficulty": "low",
                "options": ["Allow users to interact with the system", "Store all hardware devices", "Compile programming code", "Control network cables"],
                "answer": "Allow users to interact with the system",
                "explanation": "The user interface receives user input and presents system responses."
            },
            {
                "text": "Who provides domain knowledge for building an expert system?",
                "difficulty": "low",
                "options": ["Domain Expert", "End User only", "Network Administrator", "Compiler Designer"],
                "answer": "Domain Expert",
                "explanation": "A domain expert provides specialized knowledge about the problem area."
            },
            {
                "text": "What is the role of the explanation facility in an expert system?",
                "difficulty": "medium",
                "options": ["Explain how a conclusion was reached", "Increase processor speed", "Store image files", "Manage network addresses"],
                "answer": "Explain how a conclusion was reached",
                "explanation": "The explanation facility describes the reasoning behind the system's conclusions."
            },
            {
                "text": "Which reasoning method starts with known facts and applies rules to reach conclusions?",
                "difficulty": "medium",
                "options": ["Forward Chaining", "Backward Chaining", "Binary Search", "Depth Sorting"],
                "answer": "Forward Chaining",
                "explanation": "Forward chaining is a data-driven method that moves from facts toward conclusions."
            },
            {
                "text": "Which reasoning method starts with a goal and works backward to check supporting facts?",
                "difficulty": "medium",
                "options": ["Backward Chaining", "Forward Chaining", "Bubble Sort", "Linear Search"],
                "answer": "Backward Chaining",
                "explanation": "Backward chaining is goal-driven and checks whether supporting conditions are satisfied."
            },
            {
                "text": "What is knowledge acquisition in an expert system?",
                "difficulty": "medium",
                "options": ["Collecting and organizing knowledge from experts and other sources", "Deleting the knowledge base", "Installing a printer", "Encrypting every user password"],
                "answer": "Collecting and organizing knowledge from experts and other sources",
                "explanation": "Knowledge acquisition gathers domain information for the knowledge base."
            },
            {
                "text": "Which part of an expert system commonly handles questions and answers with the user?",
                "difficulty": "medium",
                "options": ["User Interface", "Inference Engine only", "Knowledge Base only", "Power Supply"],
                "answer": "User Interface",
                "explanation": "The user interface manages communication between the user and the expert system."
            },
            {
                "text": "An expert system has facts about a patient and rules for diagnosing diseases. Which component uses these rules to derive a diagnosis?",
                "difficulty": "high",
                "options": ["Inference Engine", "User Interface", "Display Driver", "File Manager"],
                "answer": "Inference Engine",
                "explanation": "The inference engine evaluates rules against available facts to derive a diagnosis."
            },
            {
                "text": "A system asks whether a particular disease is present and then checks the required symptoms. Which reasoning approach is it using?",
                "difficulty": "high",
                "options": ["Backward Chaining", "Forward Chaining", "Random Search", "Sorting"],
                "answer": "Backward Chaining",
                "explanation": "Backward chaining starts from a goal and checks whether its supporting conditions hold."
            },
            {
                "text": "Why is an explanation facility important in a medical expert system?",
                "difficulty": "high",
                "options": ["It helps users understand the reasoning behind recommendations", "It replaces all medical records", "It increases screen resolution", "It automatically repairs hardware"],
                "answer": "It helps users understand the reasoning behind recommendations",
                "explanation": "Explanations improve transparency by showing how recommendations were produced."
            },
            {
                "text": "What is a limitation of a traditional rule-based expert system?",
                "difficulty": "high",
                "options": ["It may struggle with situations not covered by its stored rules", "It cannot store facts", "It never produces conclusions", "It does not need domain knowledge"],
                "answer": "It may struggle with situations not covered by its stored rules",
                "explanation": "Rule-based systems depend on the knowledge and rules provided to them."
            },
            {
                "text": "Which sequence best describes a typical expert system interaction?",
                "difficulty": "high",
                "options": ["User provides input, inference engine applies knowledge-base rules, system presents a conclusion", "Compiler creates hardware, user deletes rules, system shuts down", "Database sorts files, printer scans documents, system changes network", "User installs an operating system, monitor stores facts, keyboard derives conclusions"],
                "answer": "User provides input, inference engine applies knowledge-base rules, system presents a conclusion",
                "explanation": "The user provides facts, the inference engine reasons with stored knowledge, and the system returns a result."
            }
        ], 

        "Knowledge Base": [
            {
                "text": "What is a knowledge base in Artificial Intelligence?",
                "difficulty": "low",
                "options": ["A collection of facts and rules", "A computer monitor", "A sorting algorithm", "A network cable"],
                "answer": "A collection of facts and rules",
                "explanation": "A knowledge base stores facts and rules that an AI system uses for reasoning."
            },
            {
                "text": "What type of information is commonly stored in a knowledge base?",
                "difficulty": "low",
                "options": ["Facts and relationships", "Only pictures", "Only audio files", "Only passwords"],
                "answer": "Facts and relationships",
                "explanation": "Knowledge bases organize facts, rules, and relationships about a domain."
            },
            {
                "text": "Which AI system commonly uses a knowledge base?",
                "difficulty": "low",
                "options": ["Expert System", "Text Editor", "Calculator only", "Media Player"],
                "answer": "Expert System",
                "explanation": "Expert systems use knowledge bases to store domain-specific information."
            },
            {
                "text": "Who commonly contributes specialized information to a knowledge base?",
                "difficulty": "low",
                "options": ["Domain Expert", "Printer", "Monitor", "Keyboard"],
                "answer": "Domain Expert",
                "explanation": "Domain experts provide specialized facts and rules for the knowledge base."
            },
            {
                "text": "What is a rule in a rule-based knowledge base commonly expressed as?",
                "difficulty": "low",
                "options": ["IF-THEN statement", "A musical note", "A file extension", "A network address"],
                "answer": "IF-THEN statement",
                "explanation": "Rules commonly use IF-THEN statements to represent conditions and conclusions."
            },
            {
                "text": "What is the purpose of updating a knowledge base?",
                "difficulty": "medium",
                "options": ["Keep its information accurate and current", "Delete the inference engine", "Increase monitor brightness", "Change the programming language"],
                "answer": "Keep its information accurate and current",
                "explanation": "Regular updates help maintain the correctness and relevance of stored knowledge."
            },
            {
                "text": "Which process involves collecting knowledge from experts and documents?",
                "difficulty": "medium",
                "options": ["Knowledge Acquisition", "Memory Allocation", "Packet Switching", "File Compression"],
                "answer": "Knowledge Acquisition",
                "explanation": "Knowledge acquisition gathers information to build or improve a knowledge base."
            },
            {
                "text": "How does a knowledge base differ from a traditional database in a rule-based expert system?",
                "difficulty": "medium",
                "options": ["It stores domain facts and rules for reasoning", "It only stores operating system files", "It cannot contain structured information", "It is always a hardware device"],
                "answer": "It stores domain facts and rules for reasoning",
                "explanation": "A knowledge base is organized to support reasoning with domain knowledge."
            },
            {
                "text": "What may happen if a knowledge base contains incorrect facts?",
                "difficulty": "medium",
                "options": ["The system may produce incorrect conclusions", "The processor stops permanently", "The user interface disappears", "The network speed always increases"],
                "answer": "The system may produce incorrect conclusions",
                "explanation": "Reasoning based on incorrect information can lead to unreliable results."
            },
            {
                "text": "Which representation can be used to organize concepts and relationships in a knowledge base?",
                "difficulty": "medium",
                "options": ["Semantic Network", "Bubble Sort", "Round Robin", "Binary Arithmetic"],
                "answer": "Semantic Network",
                "explanation": "Semantic networks organize concepts as nodes connected by meaningful relationships."
            },
            {
                "text": "A knowledge base contains the rule IF fever AND cough THEN possible infection. What does this rule represent?",
                "difficulty": "high",
                "options": ["A condition-based inference rule", "A sorting operation", "A network routing table", "A database backup"],
                "answer": "A condition-based inference rule",
                "explanation": "The rule derives a possible conclusion when both stated conditions are satisfied."
            },
            {
                "text": "An AI system repeatedly gives outdated recommendations because its knowledge base is not updated. What is the most appropriate solution?",
                "difficulty": "high",
                "options": ["Review and update the stored knowledge", "Remove all inference rules", "Disable the user interface", "Increase screen resolution"],
                "answer": "Review and update the stored knowledge",
                "explanation": "Updating the knowledge base helps the system use current and accurate information."
            },
            {
                "text": "Why should a knowledge base maintain relationships between facts?",
                "difficulty": "high",
                "options": ["To support meaningful reasoning and inference", "To reduce the number of users", "To replace the operating system", "To prevent all data updates"],
                "answer": "To support meaningful reasoning and inference",
                "explanation": "Relationships help an AI system connect facts and derive new information."
            },
            {
                "text": "A knowledge base stores that all humans are mortal and that Socrates is human. What conclusion can be inferred?",
                "difficulty": "high",
                "options": ["Socrates is mortal", "Socrates is not human", "All humans are Socrates", "Mortality is unrelated to humans"],
                "answer": "Socrates is mortal",
                "explanation": "Applying the general rule to the fact about Socrates leads to the conclusion that Socrates is mortal."
            },
            {
                "text": "Which quality is most important when designing a reliable knowledge base?",
                "difficulty": "high",
                "options": ["Accuracy and consistency of knowledge", "Maximum number of duplicate facts", "Randomly changing rules", "Avoiding all relationships"],
                "answer": "Accuracy and consistency of knowledge",
                "explanation": "Accurate and consistent knowledge supports dependable reasoning and conclusions."
            }
        ],
        
        "Inference Engine": [
            {
                "text": "What is an inference engine?",
                "difficulty": "low",
                "options": ["A component that applies rules to derive conclusions", "A hardware storage device", "A programming language", "A network cable"],
                "answer": "A component that applies rules to derive conclusions",
                "explanation": "An inference engine uses stored facts and rules to generate conclusions."
            },
            {
                "text": "Which component provides facts and rules to an inference engine?",
                "difficulty": "low",
                "options": ["Knowledge Base", "Monitor", "Keyboard", "Printer"],
                "answer": "Knowledge Base",
                "explanation": "The knowledge base stores the facts and rules used during reasoning."
            },
            {
                "text": "Which reasoning method starts with known facts?",
                "difficulty": "low",
                "options": ["Forward Chaining", "Backward Chaining", "Binary Search", "Depth Sorting"],
                "answer": "Forward Chaining",
                "explanation": "Forward chaining starts with available facts and applies rules to derive conclusions."
            },
            {
                "text": "Which reasoning method starts with a goal?",
                "difficulty": "low",
                "options": ["Backward Chaining", "Forward Chaining", "Bubble Sort", "Linear Search"],
                "answer": "Backward Chaining",
                "explanation": "Backward chaining starts from a goal and checks whether supporting facts exist."
            },
            {
                "text": "What is the main purpose of an inference engine?",
                "difficulty": "low",
                "options": ["Perform reasoning", "Store image files", "Manage computer hardware", "Format documents"],
                "answer": "Perform reasoning",
                "explanation": "The inference engine performs logical reasoning using available knowledge."
            },
            {
                "text": "What is pattern matching in an inference engine?",
                "difficulty": "medium",
                "options": ["Matching known facts with rule conditions", "Changing the screen layout", "Sorting files by name", "Compressing stored images"],
                "answer": "Matching known facts with rule conditions",
                "explanation": "Pattern matching identifies rules whose conditions match the available facts."
            },
            {
                "text": "What is conflict resolution in a rule-based inference engine?",
                "difficulty": "medium",
                "options": ["Selecting which applicable rule to execute", "Deleting all stored facts", "Changing the user password", "Stopping every inference"],
                "answer": "Selecting which applicable rule to execute",
                "explanation": "Conflict resolution chooses among multiple rules that can be applied."
            },
            {
                "text": "Which approach is commonly used by an inference engine to apply IF-THEN rules?",
                "difficulty": "medium",
                "options": ["Rule-based reasoning", "Image rendering", "File compression", "Packet encoding"],
                "answer": "Rule-based reasoning",
                "explanation": "Rule-based reasoning applies stored IF-THEN rules to known facts."
            },
            {
                "text": "What happens when no rule matches the current facts?",
                "difficulty": "medium",
                "options": ["No new conclusion is produced by those rules", "Every rule becomes true", "The knowledge base is deleted", "The system automatically restarts"],
                "answer": "No new conclusion is produced by those rules",
                "explanation": "If no rule condition matches, the engine cannot apply another rule at that stage."
            },
            {
                "text": "Which strategy selects the rule with the highest priority?",
                "difficulty": "medium",
                "options": ["Priority-based conflict resolution", "Random memory allocation", "Binary encoding", "Depth-first sorting"],
                "answer": "Priority-based conflict resolution",
                "explanation": "Priority-based conflict resolution selects the applicable rule with the highest assigned priority."
            },
            {
                "text": "Given the rule IF A THEN B and the fact A, what can forward chaining infer?",
                "difficulty": "high",
                "options": ["B", "NOT B", "NOT A", "No conclusion"],
                "answer": "B",
                "explanation": "The known fact A satisfies the rule condition, so B is inferred."
            },
            {
                "text": "An expert system has two applicable rules. What mechanism decides which rule should fire first?",
                "difficulty": "high",
                "options": ["Conflict Resolution", "Knowledge Acquisition", "Data Encryption", "Memory Formatting"],
                "answer": "Conflict Resolution",
                "explanation": "Conflict resolution selects an appropriate rule when multiple rules are applicable."
            },
            {
                "text": "Why is backward chaining considered goal-driven reasoning?",
                "difficulty": "high",
                "options": ["It begins with a goal and searches for supporting facts", "It begins with every possible fact", "It randomly selects conclusions", "It ignores the knowledge base"],
                "answer": "It begins with a goal and searches for supporting facts",
                "explanation": "Backward chaining works backward from a target conclusion to verify its conditions."
            },
            {
                "text": "A system has the rules IF A THEN B and IF B THEN C. If A is known, what conclusion can forward chaining derive?",
                "difficulty": "high",
                "options": ["C", "NOT C", "NOT A", "B is impossible"],
                "answer": "C",
                "explanation": "The engine first derives B from A and then derives C from B."
            },
            {
                "text": "What is the difference between an inference engine and a knowledge base?",
                "difficulty": "high",
                "options": ["The inference engine reasons with knowledge, while the knowledge base stores facts and rules", "Both only store images", "The knowledge base performs all user interface tasks", "The inference engine stores hardware components"],
                "answer": "The inference engine reasons with knowledge, while the knowledge base stores facts and rules",
                "explanation": "The knowledge base provides information, while the inference engine applies reasoning procedures to it."
            }
        
        ]
    },

"Computer Networks": {
                    "Network Types": [
            {
                "text": "What is a computer network?",
                "difficulty": "low",
                "options": ["A group of connected computers", "A programming language", "An operating system", "A storage device"],
                "answer": "A group of connected computers",
                "explanation": "A computer network connects devices to share data and resources."
            },
            {
                "text": "What does LAN stand for?",
                "difficulty": "low",
                "options": ["Local Area Network", "Large Access Network", "Long Area Node", "Linked Application Network"],
                "answer": "Local Area Network",
                "explanation": "LAN connects devices within a limited geographical area."
            },
            {
                "text": "Which network covers a small geographical area?",
                "difficulty": "low",
                "options": ["LAN", "WAN", "MAN", "GAN"],
                "answer": "LAN",
                "explanation": "LAN is commonly used in homes, offices, and schools."
            },
            {
                "text": "What does WAN stand for?",
                "difficulty": "low",
                "options": ["Wide Area Network", "Wireless Access Node", "World Application Network", "Web Area Number"],
                "answer": "Wide Area Network",
                "explanation": "WAN connects networks over large geographical distances."
            },
            {
                "text": "Which network connects devices within a city?",
                "difficulty": "low",
                "options": ["MAN", "LAN", "PAN", "SAN"],
                "answer": "MAN",
                "explanation": "A Metropolitan Area Network covers a city or large campus."
            },
            {
                "text": "Which network type is generally used to connect computers within a university campus?",
                "difficulty": "medium",
                "options": ["LAN", "WAN", "GAN", "PAN"],
                "answer": "LAN",
                "explanation": "A campus network commonly connects devices across a limited institutional area."
            },
            {
                "text": "What is the main purpose of a PAN?",
                "difficulty": "medium",
                "options": ["Connecting personal devices over a short range", "Connecting countries", "Connecting entire cities", "Managing websites"],
                "answer": "Connecting personal devices over a short range",
                "explanation": "A Personal Area Network connects nearby personal devices such as phones and laptops."
            },
            {
                "text": "Which technology is commonly used in a PAN?",
                "difficulty": "medium",
                "options": ["Bluetooth", "Satellite television", "Fiber backbone only", "Database replication"],
                "answer": "Bluetooth",
                "explanation": "Bluetooth commonly connects personal devices over short distances."
            },
            {
                "text": "Which network type can connect offices located in different countries?",
                "difficulty": "medium",
                "options": ["WAN", "PAN", "LAN", "CAN"],
                "answer": "WAN",
                "explanation": "WAN connects geographically distant networks and locations."
            },
            {
                "text": "What is a major characteristic of a MAN?",
                "difficulty": "medium",
                "options": ["It covers a metropolitan region", "It connects only two nearby devices", "It operates only inside one room", "It is limited to a single computer"],
                "answer": "It covers a metropolitan region",
                "explanation": "MAN is designed to connect networks across a city or metropolitan area."
            },
            {
                "text": "A company connects its branches in Chennai, Delhi, and Mumbai. Which network is most suitable?",
                "difficulty": "high",
                "options": ["WAN", "PAN", "LAN", "Bluetooth"],
                "answer": "WAN",
                "explanation": "A WAN connects geographically separated branch networks."
            },
            {
                "text": "A student connects a smartphone to wireless earbuds. Which network type is involved?",
                "difficulty": "high",
                "options": ["PAN", "MAN", "WAN", "LAN"],
                "answer": "PAN",
                "explanation": "A PAN connects personal devices within a short distance."
            },
            {
                "text": "An organization wants to connect several buildings across a city. Which network is appropriate?",
                "difficulty": "high",
                "options": ["MAN", "PAN", "LAN", "Point-to-point personal network"],
                "answer": "MAN",
                "explanation": "A MAN can interconnect multiple local networks across a metropolitan area."
            },
            {
                "text": "Which statement correctly compares LAN and WAN?",
                "difficulty": "high",
                "options": ["LAN covers a smaller area, while WAN covers a larger geographical area", "LAN always covers more area than WAN", "WAN connects only personal devices", "Both are limited to one room"],
                "answer": "LAN covers a smaller area, while WAN covers a larger geographical area",
                "explanation": "LAN is geographically limited, whereas WAN connects networks over long distances."
            },
            {
                "text": "A hospital connects computers within one building and links them to another hospital in a distant city. Which combination is suitable?",
                "difficulty": "high",
                "options": ["LAN within each hospital and WAN between hospitals", "PAN within each hospital and MAN between distant cities", "WAN within each room and PAN between hospitals", "Only Bluetooth for all connections"],
                "answer": "LAN within each hospital and WAN between hospitals",
                "explanation": "LAN connects devices inside each building, while WAN links geographically distant locations."
            }
        ],

        "Network Topologies": [
                        {
                "text": "What is network topology?",
                "difficulty": "low",
                "options": ["Arrangement of devices in a network", "Network security software", "A programming language", "A type of processor"],
                "answer": "Arrangement of devices in a network",
                "explanation": "Network topology describes how devices and connections are arranged."
            },
            {
                "text": "Which topology connects all devices to a central hub or switch?",
                "difficulty": "low",
                "options": ["Star", "Bus", "Ring", "Mesh"],
                "answer": "Star",
                "explanation": "In star topology, all devices connect to a central device."
            },
            {
                "text": "Which topology uses a single main communication cable?",
                "difficulty": "low",
                "options": ["Bus", "Star", "Mesh", "Tree"],
                "answer": "Bus",
                "explanation": "Bus topology connects devices through one shared backbone cable."
            },
            {
                "text": "Which topology connects devices in a closed circular path?",
                "difficulty": "low",
                "options": ["Ring", "Star", "Bus", "Tree"],
                "answer": "Ring",
                "explanation": "Ring topology connects each device to two neighboring devices in a circle."
            },
            {
                "text": "Which topology provides a dedicated connection between every pair of devices?",
                "difficulty": "low",
                "options": ["Full Mesh", "Bus", "Star", "Ring"],
                "answer": "Full Mesh",
                "explanation": "Full mesh topology connects every device directly to every other device."
            },
            {
                "text": "What is a major advantage of star topology?",
                "difficulty": "medium",
                "options": ["Failure of one device cable usually does not affect others", "It does not require a central device", "It uses only one shared cable", "It has no connection points"],
                "answer": "Failure of one device cable usually does not affect others",
                "explanation": "Each device has a separate connection to the central device."
            },
            {
                "text": "What is a major disadvantage of bus topology?",
                "difficulty": "medium",
                "options": ["Failure of the main cable can affect the entire network", "It requires a central switch", "Every device needs a direct link to all others", "It cannot connect computers"],
                "answer": "Failure of the main cable can affect the entire network",
                "explanation": "All devices depend on the shared backbone cable."
            },
            {
                "text": "Which topology is generally expensive because it requires many connections?",
                "difficulty": "medium",
                "options": ["Full Mesh", "Bus", "Star", "Ring"],
                "answer": "Full Mesh",
                "explanation": "Full mesh requires a separate link between every pair of devices."
            },
            {
                "text": "Which topology is commonly used in modern Ethernet LANs?",
                "difficulty": "medium",
                "options": ["Star", "Ring", "Bus", "Linear"],
                "answer": "Star",
                "explanation": "Modern Ethernet LANs commonly connect devices through a central switch."
            },
            {
                "text": "What is a characteristic of tree topology?",
                "difficulty": "medium",
                "options": ["It has a hierarchical structure", "It uses only a circular path", "Every device connects directly to every other device", "It has no branches"],
                "answer": "It has a hierarchical structure",
                "explanation": "Tree topology organizes network devices in parent-child levels."
            },
            {
                "text": "A network has 6 devices using full mesh topology. How many direct links are required?",
                "difficulty": "high",
                "options": ["15", "6", "12", "30"],
                "answer": "15",
                "explanation": "The number of links is n(n-1)/2 = 6(5)/2 = 15."
            },
            {
                "text": "In a star network, what happens if the central switch fails?",
                "difficulty": "high",
                "options": ["Communication between connected devices is disrupted", "Only one cable is affected", "The network automatically becomes a ring", "All devices continue communicating normally"],
                "answer": "Communication between connected devices is disrupted",
                "explanation": "The central switch is essential for communication in a star topology."
            },
            {
                "text": "Which topology offers multiple alternative paths between devices?",
                "difficulty": "high",
                "options": ["Mesh", "Bus", "Single Ring", "Linear"],
                "answer": "Mesh",
                "explanation": "Mesh topology provides multiple paths, improving fault tolerance."
            },
            {
                "text": "A company needs a topology that supports easy addition of new computers and simple fault isolation. Which is suitable?",
                "difficulty": "high",
                "options": ["Star", "Bus", "Ring", "Point-to-point only"],
                "answer": "Star",
                "explanation": "Star topology makes it relatively easy to add devices and identify individual link failures."
            },
            {
                "text": "Which statement correctly distinguishes physical and logical topology?",
                "difficulty": "high",
                "options": ["Physical topology describes actual connections, while logical topology describes how data flows", "Physical topology describes data flow, while logical topology describes cable placement", "Both describe only device names", "They always refer to wireless networks"],
                "answer": "Physical topology describes actual connections, while logical topology describes how data flows",
                "explanation": "Physical topology shows the physical layout, while logical topology describes communication paths."
            }
        ],
        "Network Devices": [
                        {
                "difficulty": "low",
                "text": "Which device connects multiple computers within a local area network?",
                "options": ["Switch", "Modem", "Repeater", "Gateway"],
                "answer": "Switch",
                "explanation": "A switch connects multiple devices within a LAN and forwards data to the intended device."
            },
            {
                "difficulty": "low",
                "text": "Which device connects different networks and forwards packets between them?",
                "options": ["Router", "Hub", "Repeater", "Bridge"],
                "answer": "Router",
                "explanation": "A router connects different networks and forwards packets using IP addresses."
            },
            {
                "difficulty": "low",
                "text": "Which device broadcasts incoming data to all connected ports?",
                "options": ["Hub", "Router", "Switch", "Firewall"],
                "answer": "Hub",
                "explanation": "A hub sends incoming data to all its connected ports."
            },
            {
                "difficulty": "low",
                "text": "Which device regenerates weak signals to extend network distance?",
                "options": ["Repeater", "Router", "Gateway", "Switch"],
                "answer": "Repeater",
                "explanation": "A repeater regenerates signals so they can travel longer distances."
            },
            {
                "difficulty": "low",
                "text": "Which device converts signals between a computer and an internet connection?",
                "options": ["Modem", "Hub", "Bridge", "Switch"],
                "answer": "Modem",
                "explanation": "A modem modulates and demodulates signals to enable communication over a transmission medium."
            },
            {
                "difficulty": "medium",
                "text": "What information does a network switch mainly use to forward Ethernet frames?",
                "options": ["MAC address", "IP address only", "Port number", "Domain name"],
                "answer": "MAC address",
                "explanation": "A switch learns MAC addresses and uses its MAC address table to forward frames."
            },
            {
                "difficulty": "medium",
                "text": "At which OSI layer does a traditional router primarily operate?",
                "options": ["Network layer", "Physical layer", "Data Link layer", "Application layer"],
                "answer": "Network layer",
                "explanation": "A traditional router operates at the Network layer and forwards packets using IP addresses."
            },
            {
                "difficulty": "medium",
                "text": "What is the main function of a bridge in a network?",
                "options": ["Connect and filter traffic between LAN segments", "Assign IP addresses automatically", "Convert domain names into IP addresses", "Encrypt all network traffic"],
                "answer": "Connect and filter traffic between LAN segments",
                "explanation": "A bridge connects LAN segments and filters frames based on MAC addresses."
            },
            {
                "difficulty": "medium",
                "text": "Which device can connect networks that use different protocols?",
                "options": ["Gateway", "Hub", "Repeater", "Access point"],
                "answer": "Gateway",
                "explanation": "A gateway can connect networks using different protocols by performing the necessary translation."
            },
            {
                "difficulty": "medium",
                "text": "What is the primary purpose of a wireless access point?",
                "options": ["Connect wireless devices to a wired network", "Assign MAC addresses to computers", "Replace the operating system", "Increase processor speed"],
                "answer": "Connect wireless devices to a wired network",
                "explanation": "A wireless access point allows Wi-Fi devices to communicate with a wired network."
            },
            {
                "difficulty": "high",
                "text": "A switch receives a frame whose destination MAC address is not in its MAC table. What does it normally do?",
                "options": ["Flood the frame to other ports in the same VLAN", "Discard the frame immediately", "Send it to the default gateway only", "Convert it into an IP packet"],
                "answer": "Flood the frame to other ports in the same VLAN",
                "explanation": "For an unknown unicast destination, a switch normally floods the frame through other ports in the same VLAN, excluding the incoming port."
            },
            {
                "difficulty": "high",
                "text": "Which statement best describes the difference between a hub and a switch?",
                "options": ["A hub repeats data to all ports, while a switch forwards frames based on MAC addresses", "A hub routes IP packets, while a switch assigns IP addresses", "Both always send data only to the destination port", "A switch operates only at the Physical layer"],
                "answer": "A hub repeats data to all ports, while a switch forwards frames based on MAC addresses",
                "explanation": "A hub broadcasts incoming signals, whereas a switch uses its MAC address table to select the appropriate output port."
            },
            {
                "difficulty": "high",
                "text": "A company wants to separate internal network traffic from unauthorized external traffic. Which device is most suitable?",
                "options": ["Firewall", "Repeater", "Hub", "Media converter"],
                "answer": "Firewall",
                "explanation": "A firewall applies security rules to monitor and control incoming and outgoing network traffic."
            },
            {
                "difficulty": "high",
                "text": "Why is a Layer 3 switch useful in a large enterprise network?",
                "options": ["It can perform switching and IP routing", "It only regenerates electrical signals", "It converts analog signals into digital signals", "It works only as a wireless access point"],
                "answer": "It can perform switching and IP routing",
                "explanation": "A Layer 3 switch combines high-speed LAN switching with routing capabilities between IP networks or VLANs."
            },
            {
                "difficulty": "high",
                "text": "Which device is most appropriate for connecting two network segments while reducing unnecessary traffic between them?",
                "options": ["Bridge", "Hub", "Repeater", "Modem"],
                "answer": "Bridge",
                "explanation": "A bridge learns MAC addresses and filters frames, reducing unnecessary traffic between connected LAN segments."
            }
        ],
        "Seven Layers of OSI Model": [
                        {
                "difficulty": "low",
                "text": "How many layers are present in the OSI model?",
                "options": ["Seven", "Five", "Four", "Eight"],
                "answer": "Seven",
                "explanation": "The OSI model divides network communication into seven layers."
            },
            {
                "difficulty": "low",
                "text": "Which is the lowest layer of the OSI model?",
                "options": ["Physical", "Data Link", "Network", "Transport"],
                "answer": "Physical",
                "explanation": "The Physical layer is responsible for transmitting raw bits over a physical medium."
            },
            {
                "difficulty": "low",
                "text": "Which is the topmost layer of the OSI model?",
                "options": ["Application", "Presentation", "Session", "Transport"],
                "answer": "Application",
                "explanation": "The Application layer provides network services directly to user applications."
            },
            {
                "difficulty": "low",
                "text": "Which OSI layer is responsible for routing?",
                "options": ["Network", "Physical", "Session", "Presentation"],
                "answer": "Network",
                "explanation": "The Network layer handles logical addressing and routing between networks."
            },
            {
                "difficulty": "low",
                "text": "Which layer is responsible for end-to-end data delivery?",
                "options": ["Transport", "Physical", "Data Link", "Presentation"],
                "answer": "Transport",
                "explanation": "The Transport layer provides end-to-end communication between applications."
            },
            {
                "difficulty": "medium",
                "text": "Which OSI layer is responsible for framing and MAC addressing?",
                "options": ["Data Link", "Network", "Transport", "Application"],
                "answer": "Data Link",
                "explanation": "The Data Link layer organizes bits into frames and uses MAC addresses for local delivery."
            },
            {
                "difficulty": "medium",
                "text": "Which OSI layer handles data encryption, compression, and translation?",
                "options": ["Presentation", "Session", "Network", "Physical"],
                "answer": "Presentation",
                "explanation": "The Presentation layer handles data representation, encryption, and compression."
            },
            {
                "difficulty": "medium",
                "text": "Which layer establishes, manages, and terminates communication sessions?",
                "options": ["Session", "Transport", "Data Link", "Physical"],
                "answer": "Session",
                "explanation": "The Session layer manages communication sessions between applications."
            },
            {
                "difficulty": "medium",
                "text": "Which protocol is commonly associated with the Transport layer?",
                "options": ["TCP", "IP", "Ethernet", "HTTP"],
                "answer": "TCP",
                "explanation": "TCP operates at the Transport layer and provides reliable, connection-oriented communication."
            },
            {
                "difficulty": "medium",
                "text": "Which OSI layer transmits electrical, optical, or radio signals?",
                "options": ["Physical", "Network", "Session", "Application"],
                "answer": "Physical",
                "explanation": "The Physical layer transmits raw bits using electrical, optical, or wireless signals."
            },
            {
                "difficulty": "high",
                "text": "A router examines destination IP addresses to forward packets. Which OSI layer performs this function?",
                "options": ["Network", "Data Link", "Transport", "Application"],
                "answer": "Network",
                "explanation": "The Network layer uses logical IP addresses to determine packet forwarding paths."
            },
            {
                "difficulty": "high",
                "text": "A network engineer investigates errors in Ethernet frame delivery using MAC addresses. Which layer should be examined?",
                "options": ["Data Link", "Presentation", "Session", "Transport"],
                "answer": "Data Link",
                "explanation": "Ethernet framing, MAC addressing, and local frame delivery are Data Link layer responsibilities."
            },
            {
                "difficulty": "high",
                "text": "An application requires reliable delivery, sequencing, and retransmission of lost data. Which OSI layer provides these services?",
                "options": ["Transport", "Network", "Physical", "Presentation"],
                "answer": "Transport",
                "explanation": "The Transport layer can provide reliability, sequencing, error recovery, and retransmission through protocols such as TCP."
            },
            {
                "difficulty": "high",
                "text": "Which sequence correctly represents the OSI layers from top to bottom?",
                "options": ["Application, Presentation, Session, Transport, Network, Data Link, Physical", "Physical, Network, Data Link, Transport, Session, Application, Presentation", "Application, Session, Network, Presentation, Transport, Physical, Data Link", "Transport, Application, Presentation, Network, Session, Data Link, Physical"],
                "answer": "Application, Presentation, Session, Transport, Network, Data Link, Physical",
                "explanation": "The OSI layers from top to bottom are Application, Presentation, Session, Transport, Network, Data Link, and Physical."
            },
            {
                "difficulty": "high",
                "text": "When data moves from an application toward the physical network, what happens at each OSI layer?",
                "options": ["Each layer adds its own control information through encapsulation", "Each layer removes all previous layer information", "Only the Physical layer processes the data", "The data skips the Transport and Network layers"],
                "answer": "Each layer adds its own control information through encapsulation",
                "explanation": "During encapsulation, each lower layer adds its own header or control information before passing data downward."
            }
        ],
        "Functions of Each Layer": [
                        {
                "difficulty": "low",
                "text": "What is the main function of the Physical layer?",
                "options": ["Transmit raw bits", "Route packets", "Manage sessions", "Encrypt application data"],
                "answer": "Transmit raw bits",
                "explanation": "The Physical layer transmits raw bits through a communication medium."
            },
            {
                "difficulty": "low",
                "text": "What is the main function of the Data Link layer?",
                "options": ["Framing and MAC addressing", "Domain name resolution", "Application services", "End-to-end encryption"],
                "answer": "Framing and MAC addressing",
                "explanation": "The Data Link layer organizes bits into frames and uses MAC addresses for local delivery."
            },
            {
                "difficulty": "low",
                "text": "Which layer is responsible for logical addressing?",
                "options": ["Network", "Physical", "Session", "Presentation"],
                "answer": "Network",
                "explanation": "The Network layer uses logical addresses such as IP addresses."
            },
            {
                "difficulty": "low",
                "text": "Which layer provides communication between processes on different devices?",
                "options": ["Transport", "Physical", "Data Link", "Presentation"],
                "answer": "Transport",
                "explanation": "The Transport layer supports process-to-process communication using port numbers."
            },
            {
                "difficulty": "low",
                "text": "Which layer provides services directly to end-user applications?",
                "options": ["Application", "Network", "Physical", "Data Link"],
                "answer": "Application",
                "explanation": "The Application layer provides network services used by applications."
            },
            {
                "difficulty": "medium",
                "text": "What is the purpose of the Presentation layer?",
                "options": ["Data translation, encryption, and compression", "Packet routing", "Signal transmission", "MAC address learning"],
                "answer": "Data translation, encryption, and compression",
                "explanation": "The Presentation layer ensures that data is represented in a suitable format and may handle encryption and compression."
            },
            {
                "difficulty": "medium",
                "text": "Which function is performed by the Session layer?",
                "options": ["Establishing and managing communication sessions", "Assigning IP addresses", "Forwarding Ethernet frames", "Transmitting electrical signals"],
                "answer": "Establishing and managing communication sessions",
                "explanation": "The Session layer establishes, maintains, and terminates communication sessions."
            },
            {
                "difficulty": "medium",
                "text": "Which addressing type is mainly used by the Network layer?",
                "options": ["Logical addressing", "Physical addressing", "Port addressing only", "Application naming"],
                "answer": "Logical addressing",
                "explanation": "The Network layer uses logical addresses, such as IPv4 and IPv6 addresses, to identify devices across networks."
            },
            {
                "difficulty": "medium",
                "text": "What is the purpose of flow control at the Transport layer?",
                "options": ["Prevent a sender from overwhelming a receiver", "Convert domain names into IP addresses", "Choose a physical cable", "Encrypt every network frame"],
                "answer": "Prevent a sender from overwhelming a receiver",
                "explanation": "Transport-layer flow control helps match the sending rate to the receiver's ability to process data."
            },
            {
                "difficulty": "medium",
                "text": "Which layer is responsible for detecting errors in frames during local network communication?",
                "options": ["Data Link", "Application", "Session", "Presentation"],
                "answer": "Data Link",
                "explanation": "The Data Link layer commonly uses frame checks such as CRC to detect transmission errors."
            },
            {
                "difficulty": "high",
                "text": "A receiver gets data in the wrong order and needs it rearranged into the original sequence. Which layer commonly handles this with TCP?",
                "options": ["Transport", "Physical", "Data Link", "Presentation"],
                "answer": "Transport",
                "explanation": "TCP uses sequence numbers at the Transport layer to reorder received segments."
            },
            {
                "difficulty": "high",
                "text": "A network device chooses the next hop using a destination IP address. Which layer's function is being performed?",
                "options": ["Network", "Transport", "Session", "Application"],
                "answer": "Network",
                "explanation": "Selecting a next hop based on a destination IP address is a Network layer routing function."
            },
            {
                "difficulty": "high",
                "text": "A communication system needs to convert data into a standard format before an application processes it. Which OSI layer is responsible?",
                "options": ["Presentation", "Data Link", "Physical", "Network"],
                "answer": "Presentation",
                "explanation": "The Presentation layer handles data-format translation so different systems can interpret information."
            },
            {
                "difficulty": "high",
                "text": "Which statement correctly distinguishes the Network layer from the Transport layer?",
                "options": ["Network delivers packets between networks, while Transport provides process-to-process delivery", "Network manages sessions, while Transport transmits raw bits", "Network handles encryption, while Transport handles MAC addressing", "Both layers perform only physical signal transmission"],
                "answer": "Network delivers packets between networks, while Transport provides process-to-process delivery",
                "explanation": "The Network layer handles host-to-host packet delivery across networks, while the Transport layer supports communication between application processes."
            },
            {
                "difficulty": "high",
                "text": "During data transmission, which process explains how each OSI layer adds its own control information?",
                "options": ["Encapsulation", "Decapsulation", "Routing", "Multiplexing"],
                "answer": "Encapsulation",
                "explanation": "Encapsulation occurs as data moves down the protocol stack and each layer adds relevant control information."
            }
        ],
        "Data Encapsulation": [
                        {
                "difficulty": "low",
                "text": "What is data encapsulation in networking?",
                "options": ["Adding protocol information to data at each layer", "Removing all network headers", "Compressing every file", "Converting IP addresses into MAC addresses"],
                "answer": "Adding protocol information to data at each layer",
                "explanation": "Encapsulation adds headers or other control information as data moves down the network layers."
            },
            {
                "difficulty": "low",
                "text": "At which side does encapsulation normally take place?",
                "options": ["Sending side", "Receiving side only", "Router only", "Destination application only"],
                "answer": "Sending side",
                "explanation": "The sender encapsulates data by adding protocol information before transmission."
            },
            {
                "difficulty": "low",
                "text": "What is the reverse process of encapsulation?",
                "options": ["Decapsulation", "Routing", "Switching", "Fragmentation"],
                "answer": "Decapsulation",
                "explanation": "Decapsulation removes protocol information as received data moves up the network layers."
            },
            {
                "difficulty": "low",
                "text": "What is the data unit at the Physical layer?",
                "options": ["Bits", "Frames", "Packets", "Segments"],
                "answer": "Bits",
                "explanation": "The Physical layer transmits information as a stream of bits."
            },
            {
                "difficulty": "low",
                "text": "What is the data unit at the Data Link layer?",
                "options": ["Frame", "Packet", "Segment", "Message"],
                "answer": "Frame",
                "explanation": "The Data Link layer organizes network data into frames."
            },
            {
                "difficulty": "medium",
                "text": "What is the data unit commonly used at the Network layer?",
                "options": ["Packet", "Frame", "Bit", "Segment"],
                "answer": "Packet",
                "explanation": "The Network layer handles packets containing logical addressing information."
            },
            {
                "difficulty": "medium",
                "text": "What is the data unit commonly associated with the TCP Transport layer?",
                "options": ["Segment", "Frame", "Bit", "Signal"],
                "answer": "Segment",
                "explanation": "TCP divides application data into segments for transmission."
            },
            {
                "difficulty": "medium",
                "text": "Which information is generally added by the Network layer during encapsulation?",
                "options": ["Source and destination IP addresses", "Source and destination MAC addresses", "Electrical signal levels", "Application window layout"],
                "answer": "Source and destination IP addresses",
                "explanation": "The Network layer adds an IP header containing source and destination IP addresses."
            },
            {
                "difficulty": "medium",
                "text": "Which information is generally added by the Data Link layer?",
                "options": ["Source and destination MAC addresses", "TCP sequence numbers", "Application passwords", "DNS records"],
                "answer": "Source and destination MAC addresses",
                "explanation": "The Data Link header contains MAC addressing information for delivery over the local link."
            },
            {
                "difficulty": "medium",
                "text": "What happens during decapsulation at the receiving computer?",
                "options": ["Headers are processed and removed as data moves up the layers", "New data is always generated", "All packets are sent to every device", "The destination IP address is deleted before routing"],
                "answer": "Headers are processed and removed as data moves up the layers",
                "explanation": "The receiver processes each layer's protocol information and passes the remaining data to the next higher layer."
            },
            {
                "difficulty": "high",
                "text": "Which sequence correctly shows the common data units from the Transport layer down to the Physical layer?",
                "options": ["Segment, Packet, Frame, Bits", "Packet, Segment, Bits, Frame", "Frame, Packet, Segment, Bits", "Bits, Frame, Packet, Segment"],
                "answer": "Segment, Packet, Frame, Bits",
                "explanation": "Data is commonly represented as a segment at Transport, packet at Network, frame at Data Link, and bits at Physical."
            },
            {
                "difficulty": "high",
                "text": "A host sends an IP packet through an Ethernet network. What happens to the packet at the Data Link layer?",
                "options": ["It is placed inside an Ethernet frame", "It is converted directly into an application message", "Its IP header is always removed", "It is converted into a TCP segment"],
                "answer": "It is placed inside an Ethernet frame",
                "explanation": "The Data Link layer encapsulates the IP packet inside a frame by adding a link-layer header and trailer."
            },
            {
                "difficulty": "high",
                "text": "When a router forwards an IP packet to another network, which information is normally replaced for the next link?",
                "options": ["The link-layer frame header and trailer", "The original application message", "The TCP application data", "The destination port number"],
                "answer": "The link-layer frame header and trailer",
                "explanation": "A router removes the incoming link-layer framing and creates new framing appropriate for the outgoing link. The IP packet is forwarded."
            },
            {
                "difficulty": "high",
                "text": "Why does each network layer add its own protocol header during encapsulation?",
                "options": ["To provide information needed by the corresponding protocol layer", "To make every packet the same size", "To remove the need for addressing", "To prevent all network delays"],
                "answer": "To provide information needed by the corresponding protocol layer",
                "explanation": "Each layer adds control information required for tasks such as addressing, sequencing, and local delivery."
            },
            {
                "difficulty": "high",
                "text": "Which statement correctly explains encapsulation and decapsulation?",
                "options": ["Encapsulation adds protocol information at the sender, while decapsulation processes and removes it at the receiver", "Both processes only occur inside routers", "Encapsulation removes headers, while decapsulation adds them", "Neither process involves protocol headers"],
                "answer": "Encapsulation adds protocol information at the sender, while decapsulation processes and removes it at the receiver",
                "explanation": "Encapsulation prepares data for transmission, while decapsulation reconstructs the original data at the receiving system."
            }
        ],       
        "TCP": [
                        {
                "difficulty": "low",
                "text": "What does TCP stand for?",
                "options": ["Transmission Control Protocol", "Transfer Communication Program", "Terminal Control Process", "Transport Connection Platform"],
                "answer": "Transmission Control Protocol",
                "explanation": "TCP stands for Transmission Control Protocol."
            },
            {
                "difficulty": "low",
                "text": "At which OSI layer does TCP operate?",
                "options": ["Transport", "Network", "Data Link", "Physical"],
                "answer": "Transport",
                "explanation": "TCP is a Transport layer protocol."
            },
            {
                "difficulty": "low",
                "text": "What type of communication does TCP provide?",
                "options": ["Connection-oriented", "Connectionless", "Broadcast-only", "One-way only"],
                "answer": "Connection-oriented",
                "explanation": "TCP establishes a connection before exchanging data."
            },
            {
                "difficulty": "low",
                "text": "Which feature is provided by TCP?",
                "options": ["Reliable data delivery", "Only physical addressing", "Wireless signal generation", "Domain name registration"],
                "answer": "Reliable data delivery",
                "explanation": "TCP uses acknowledgements and retransmissions to support reliable delivery."
            },
            {
                "difficulty": "low",
                "text": "Which mechanism is used by TCP to identify the order of transmitted data?",
                "options": ["Sequence numbers", "MAC addresses", "IP classes", "Domain names"],
                "answer": "Sequence numbers",
                "explanation": "TCP sequence numbers help arrange received data in the correct order."
            },
            {
                "difficulty": "medium",
                "text": "How many steps are involved in the TCP three-way handshake?",
                "options": ["Three", "Two", "Four", "Five"],
                "answer": "Three",
                "explanation": "The TCP connection is established using SYN, SYN-ACK, and ACK."
            },
            {
                "difficulty": "medium",
                "text": "Which flag is normally sent first when initiating a TCP connection?",
                "options": ["SYN", "FIN", "RST", "PSH"],
                "answer": "SYN",
                "explanation": "The client sends a SYN segment to request a TCP connection."
            },
            {
                "difficulty": "medium",
                "text": "What is the purpose of an acknowledgement in TCP?",
                "options": ["Confirm successful receipt of data", "Assign a MAC address", "Select a network cable", "Translate a domain name"],
                "answer": "Confirm successful receipt of data",
                "explanation": "TCP acknowledgements inform the sender that data has been received."
            },
            {
                "difficulty": "medium",
                "text": "Which TCP mechanism controls the amount of unacknowledged data sent by a sender?",
                "options": ["Sliding window", "DNS lookup", "ARP table", "Routing table"],
                "answer": "Sliding window",
                "explanation": "TCP's sliding-window mechanism supports flow control by limiting outstanding data."
            },
            {
                "difficulty": "medium",
                "text": "Which application commonly uses TCP for reliable communication?",
                "options": ["HTTPS", "A connectionless DNS query only", "ARP", "ICMP ping"],
                "answer": "HTTPS",
                "explanation": "Traditional HTTPS uses HTTP over TLS over TCP for reliable transport."
            },
            {
                "difficulty": "high",
                "text": "What is the correct order of messages in the TCP three-way handshake?",
                "options": ["SYN, SYN-ACK, ACK", "ACK, SYN, FIN", "SYN, FIN, ACK", "FIN, SYN-ACK, RST"],
                "answer": "SYN, SYN-ACK, ACK",
                "explanation": "The client sends SYN, the server responds with SYN-ACK, and the client completes the handshake with ACK."
            },
            {
                "difficulty": "high",
                "text": "What does TCP do when a transmitted segment is not acknowledged within the required time?",
                "options": ["Retransmits the segment", "Changes the MAC address", "Deletes the destination IP address", "Immediately closes every network connection"],
                "answer": "Retransmits the segment",
                "explanation": "TCP uses retransmission timers and acknowledgement information to recover from lost segments."
            },
            {
                "difficulty": "high",
                "text": "Which TCP feature helps prevent a fast sender from overwhelming a slow receiver?",
                "options": ["Flow control", "Name resolution", "Frame switching", "IP fragmentation"],
                "answer": "Flow control",
                "explanation": "TCP flow control uses the receiver's advertised window to regulate how much data the sender can transmit."
            },
            {
                "difficulty": "high",
                "text": "Which statement best describes the difference between TCP flow control and congestion control?",
                "options": ["Flow control protects the receiver, while congestion control responds to network capacity", "Flow control selects routes, while congestion control assigns IP addresses", "Both perform only error detection", "Congestion control is used only by Ethernet switches"],
                "answer": "Flow control protects the receiver, while congestion control responds to network capacity",
                "explanation": "Flow control prevents receiver overload, whereas congestion control helps avoid overloading the network."
            },
            {
                "difficulty": "high",
                "text": "Which flags are commonly used to initiate and gracefully terminate a TCP connection?",
                "options": ["SYN and FIN", "ACK and PSH only", "RST and URG only", "ECE and CWR only"],
                "answer": "SYN and FIN",
                "explanation": "SYN is used during connection establishment, while FIN is used to begin an orderly connection shutdown."
            }
        ],
        "UDP": [
                        {
                "difficulty": "low",
                "text": "What does UDP stand for?",
                "options": ["User Datagram Protocol", "Universal Data Process", "Unified Delivery Protocol", "User Data Program"],
                "answer": "User Datagram Protocol",
                "explanation": "UDP stands for User Datagram Protocol."
            },
            {
                "difficulty": "low",
                "text": "At which OSI layer does UDP operate?",
                "options": ["Transport", "Network", "Data Link", "Physical"],
                "answer": "Transport",
                "explanation": "UDP is a Transport layer protocol."
            },
            {
                "difficulty": "low",
                "text": "What type of communication does UDP provide?",
                "options": ["Connectionless", "Connection-oriented", "Circuit-switched", "Session-based"],
                "answer": "Connectionless",
                "explanation": "UDP sends datagrams without establishing a connection first."
            },
            {
                "difficulty": "low",
                "text": "Does UDP guarantee delivery of data?",
                "options": ["No", "Yes, always", "Only for large files", "Only on local networks"],
                "answer": "No",
                "explanation": "UDP does not guarantee delivery, ordering, or retransmission of lost datagrams."
            },
            {
                "difficulty": "low",
                "text": "Which protocol generally has a smaller header?",
                "options": ["UDP", "TCP", "Both have the same header size", "Neither uses a header"],
                "answer": "UDP",
                "explanation": "UDP has a fixed 8-byte header, which is smaller than TCP's minimum 20-byte header."
            },
            {
                "difficulty": "medium",
                "text": "What is the size of the UDP header?",
                "options": ["8 bytes", "20 bytes", "32 bytes", "64 bytes"],
                "answer": "8 bytes",
                "explanation": "The UDP header contains four fields, each 2 bytes long, giving a total of 8 bytes."
            },
            {
                "difficulty": "medium",
                "text": "Which application commonly uses UDP for real-time communication?",
                "options": ["Live video streaming", "Traditional FTP file transfer", "Secure file copying using SCP", "Traditional HTTPS over TCP"],
                "answer": "Live video streaming",
                "explanation": "Real-time media applications often use UDP because low delay can be more important than retransmitting every lost packet."
            },
            {
                "difficulty": "medium",
                "text": "Which field identifies the sending application in a UDP header?",
                "options": ["Source port", "Destination IP", "MAC address", "Sequence number"],
                "answer": "Source port",
                "explanation": "The source port identifies the sending application or process."
            },
            {
                "difficulty": "medium",
                "text": "Which service commonly uses UDP port 53 for DNS queries?",
                "options": ["DNS", "HTTP", "FTP", "SMTP"],
                "answer": "DNS",
                "explanation": "Traditional DNS queries commonly use UDP port 53, although DNS can also use TCP."
            },
            {
                "difficulty": "medium",
                "text": "Why is UDP suitable for many online games?",
                "options": ["It offers low overhead and avoids waiting for retransmissions", "It guarantees every packet arrives", "It automatically encrypts all game data", "It establishes a connection for every packet"],
                "answer": "It offers low overhead and avoids waiting for retransmissions",
                "explanation": "UDP's low overhead and lack of built-in retransmission can help time-sensitive games reduce delay."
            },
            {
                "difficulty": "high",
                "text": "A real-time voice call experiences occasional packet loss. Why might UDP still be preferred?",
                "options": ["Timely delivery is often more important than retransmitting delayed packets", "UDP guarantees that no packet is lost", "UDP automatically restores every missing voice packet", "UDP always uses less bandwidth than every other protocol"],
                "answer": "Timely delivery is often more important than retransmitting delayed packets",
                "explanation": "Retransmitting old voice data may increase delay, so real-time applications often prefer timely delivery."
            },
            {
                "difficulty": "high",
                "text": "Which statement correctly compares TCP and UDP?",
                "options": ["TCP provides reliable ordered delivery, while UDP provides connectionless datagram delivery without those guarantees", "UDP guarantees delivery, while TCP does not", "Both always establish connections before sending data", "TCP has an 8-byte header and UDP has a minimum 20-byte header"],
                "answer": "TCP provides reliable ordered delivery, while UDP provides connectionless datagram delivery without those guarantees",
                "explanation": "TCP provides reliability and ordering, while UDP has lower overhead but does not guarantee delivery or ordering."
            },
            {
                "difficulty": "high",
                "text": "Which UDP header field helps verify data integrity?",
                "options": ["Checksum", "Sequence number", "Acknowledgement number", "Window size"],
                "answer": "Checksum",
                "explanation": "The UDP checksum is used for error detection in the UDP datagram."
            },
            {
                "difficulty": "high",
                "text": "A developer needs a lightweight request-response service and can handle missing responses at the application level. Which transport protocol is suitable?",
                "options": ["UDP", "TCP only", "ARP", "Ethernet"],
                "answer": "UDP",
                "explanation": "UDP is suitable when low overhead is useful and the application can implement any required reliability."
            },
            {
                "difficulty": "high",
                "text": "What happens if UDP datagrams arrive at the receiver in a different order from the order sent?",
                "options": ["UDP does not automatically reorder them", "UDP always retransmits them in order", "UDP closes the network connection", "UDP changes their destination IP addresses"],
                "answer": "UDP does not automatically reorder them",
                "explanation": "UDP does not provide built-in sequencing or reordering; applications must handle ordering if needed."
            }
        ],
        "IP Addressing": [
                        {
                "difficulty": "low",
                "text": "What does IP stand for?",
                "options": ["Internet Protocol", "Internal Process", "Internet Program", "Integrated Protocol"],
                "answer": "Internet Protocol",
                "explanation": "IP stands for Internet Protocol."
            },
            {
                "difficulty": "low",
                "text": "What is the main purpose of an IP address?",
                "options": ["Identify a device on an IP network", "Identify a keyboard", "Store website files", "Increase processor speed"],
                "answer": "Identify a device on an IP network",
                "explanation": "An IP address identifies a network interface for communication across IP networks."
            },
            {
                "difficulty": "low",
                "text": "How many bits are in an IPv4 address?",
                "options": ["32 bits", "64 bits", "128 bits", "16 bits"],
                "answer": "32 bits",
                "explanation": "IPv4 addresses contain 32 bits."
            },
            {
                "difficulty": "low",
                "text": "How many bits are in an IPv6 address?",
                "options": ["128 bits", "32 bits", "64 bits", "256 bits"],
                "answer": "128 bits",
                "explanation": "IPv6 addresses contain 128 bits."
            },
            {
                "difficulty": "low",
                "text": "Which notation is commonly used to write an IPv4 address?",
                "options": ["Dotted decimal notation", "Roman numerals", "Binary fractions", "Hexadecimal only"],
                "answer": "Dotted decimal notation",
                "explanation": "IPv4 addresses are commonly written as four decimal octets separated by dots."
            },
            {
                "difficulty": "medium",
                "text": "What is the valid decimal range of an IPv4 octet?",
                "options": ["0 to 255", "1 to 128", "0 to 512", "1 to 100"],
                "answer": "0 to 255",
                "explanation": "Each IPv4 octet contains 8 bits and can represent values from 0 through 255."
            },
            {
                "difficulty": "medium",
                "text": "Which of the following is a private IPv4 address?",
                "options": ["192.168.1.10", "8.8.8.8", "1.1.1.1", "203.0.113.10"],
                "answer": "192.168.1.10",
                "explanation": "192.168.0.0/16 is one of the private IPv4 address ranges."
            },
            {
                "difficulty": "medium",
                "text": "What does a subnet mask identify?",
                "options": ["Network and host portions of an IPv4 address", "The physical cable length", "The application password", "The device manufacturer"],
                "answer": "Network and host portions of an IPv4 address",
                "explanation": "A subnet mask indicates which bits represent the network prefix and which identify hosts."
            },
            {
                "difficulty": "medium",
                "text": "Which IPv4 address is commonly used as the loopback address?",
                "options": ["127.0.0.1", "192.168.1.1", "255.255.255.255", "8.8.8.8"],
                "answer": "127.0.0.1",
                "explanation": "127.0.0.1 is the commonly used IPv4 loopback address for testing the local host."
            },
            {
                "difficulty": "medium",
                "text": "Which protocol can automatically assign IP configuration to network devices?",
                "options": ["DHCP", "FTP", "SMTP", "HTTP"],
                "answer": "DHCP",
                "explanation": "Dynamic Host Configuration Protocol automatically provides IP configuration to clients."
            },
            {
                "difficulty": "high",
                "text": "How many usable host addresses are normally available in an IPv4 /24 subnet?",
                "options": ["254", "256", "255", "128"],
                "answer": "254",
                "explanation": "A /24 subnet has 256 total addresses. In a conventional subnet, the network and broadcast addresses are reserved, leaving 254 usable host addresses."
            },
            {
                "difficulty": "high",
                "text": "What is the network prefix length represented by the subnet mask 255.255.255.0?",
                "options": ["/24", "/16", "/8", "/32"],
                "answer": "/24",
                "explanation": "The first 24 bits of 255.255.255.0 are set to 1, so its prefix length is /24."
            },
            {
                "difficulty": "high",
                "text": "Which IPv6 address type is used for communication with the local node itself?",
                "options": ["Loopback address ::1", "Multicast address ff02::1", "Link-local address fe80::1", "Global unicast address"],
                "answer": "Loopback address ::1",
                "explanation": "The IPv6 loopback address ::1 refers to the local device itself."
            },
            {
                "difficulty": "high",
                "text": "A device has IP address 192.168.10.25/24. Which network address does it belong to?",
                "options": ["192.168.10.0", "192.168.10.25", "192.168.0.0", "192.168.10.255"],
                "answer": "192.168.10.0",
                "explanation": "With a /24 prefix, the first three octets identify the network, giving network address 192.168.10.0."
            },
            {
                "difficulty": "high",
                "text": "Why was IPv6 introduced?",
                "options": ["To provide a much larger address space than IPv4", "To replace MAC addresses", "To eliminate the need for routers", "To increase the number of TCP ports"],
                "answer": "To provide a much larger address space than IPv4",
                "explanation": "IPv6 uses 128-bit addresses and provides a vastly larger address space than IPv4."
            }
        ],
        "Routing Basics": [
                        {
                "difficulty": "low",
                "text": "What is routing in computer networks?",
                "options": ["Selecting a path for packets between networks", "Creating user passwords", "Compressing files", "Connecting a keyboard"],
                "answer": "Selecting a path for packets between networks",
                "explanation": "Routing determines how packets travel from a source network toward a destination network."
            },
            {
                "difficulty": "low",
                "text": "Which network device performs routing?",
                "options": ["Router", "Hub", "Repeater", "Printer"],
                "answer": "Router",
                "explanation": "A router forwards packets between different IP networks."
            },
            {
                "difficulty": "low",
                "text": "Which address does a router mainly examine when forwarding an IP packet?",
                "options": ["Destination IP address", "Source MAC address only", "File name", "Email address"],
                "answer": "Destination IP address",
                "explanation": "A router checks the destination IP address to select a suitable route."
            },
            {
                "difficulty": "low",
                "text": "What is a routing table?",
                "options": ["A collection of routes used to forward packets", "A list of computer passwords", "A table of application files", "A list of keyboard shortcuts"],
                "answer": "A collection of routes used to forward packets",
                "explanation": "A routing table stores network destinations and information used to reach them."
            },
            {
                "difficulty": "low",
                "text": "What is the default gateway?",
                "options": ["The router used to reach destinations outside the local network", "The fastest computer in a LAN", "A device used only for printing", "The network's DNS name"],
                "answer": "The router used to reach destinations outside the local network",
                "explanation": "A default gateway forwards traffic when no more specific local route is available."
            },
            {
                "difficulty": "medium",
                "text": "What does a router do when multiple routes match a destination IP address?",
                "options": ["Uses the longest matching prefix", "Always selects the first route alphabetically", "Broadcasts the packet to every network", "Discards all matching routes"],
                "answer": "Uses the longest matching prefix",
                "explanation": "Routers generally use longest-prefix matching to select the most specific matching route."
            },
            {
                "difficulty": "medium",
                "text": "What is a static route?",
                "options": ["A route manually configured by an administrator", "A route learned automatically through a routing protocol", "A route used only by wireless devices", "A route that never contains an IP address"],
                "answer": "A route manually configured by an administrator",
                "explanation": "Static routes are manually entered and do not automatically adapt to topology changes."
            },
            {
                "difficulty": "medium",
                "text": "What is dynamic routing?",
                "options": ["Routers learn and update routes using routing protocols", "Routes are permanently typed into every device", "Packets travel without IP addresses", "Only switches exchange routing information"],
                "answer": "Routers learn and update routes using routing protocols",
                "explanation": "Dynamic routing protocols allow routers to exchange information and update their routing tables."
            },
            {
                "difficulty": "medium",
                "text": "What is a next hop in routing?",
                "options": ["The next router or device to which a packet should be forwarded", "The final application receiving a file", "The original sender's password", "The physical size of a packet"],
                "answer": "The next router or device to which a packet should be forwarded",
                "explanation": "The next hop identifies the next forwarding device along a route."
            },
            {
                "difficulty": "medium",
                "text": "What does a default route represent?",
                "options": ["A route used when no more specific route matches", "A route used only for local broadcasts", "A route that blocks every packet", "A route that connects two application processes"],
                "answer": "A route used when no more specific route matches",
                "explanation": "A default route provides a fallback path for destinations not covered by more specific entries."
            },
            {
                "difficulty": "high",
                "text": "A router has routes for 10.0.0.0/8 and 10.1.0.0/16. A packet is destined for 10.1.2.3. Which route is selected?",
                "options": ["10.1.0.0/16", "10.0.0.0/8", "Both routes equally", "Neither route"],
                "answer": "10.1.0.0/16",
                "explanation": "The /16 route is more specific than the /8 route, so longest-prefix matching selects it."
            },
            {
                "difficulty": "high",
                "text": "What can happen when a routing loop occurs?",
                "options": ["Packets may circulate between routers until their TTL expires", "Packets are always delivered faster", "All IP addresses become private", "The destination automatically changes"],
                "answer": "Packets may circulate between routers until their TTL expires",
                "explanation": "A routing loop can repeatedly forward packets between routers. The IP TTL field limits how long packets can circulate."
            },
            {
                "difficulty": "high",
                "text": "What is the purpose of the TTL field in an IPv4 packet?",
                "options": ["Limit the packet's lifetime by reducing the value at each router", "Store the destination MAC address permanently", "Identify the application password", "Specify the file size"],
                "answer": "Limit the packet's lifetime by reducing the value at each router",
                "explanation": "Each router decreases the TTL value. When it reaches zero, the packet is discarded."
            },
            {
                "difficulty": "high",
                "text": "A router receives a packet but has no matching route and no default route. What normally happens?",
                "options": ["The router discards the packet and may send an ICMP destination unreachable message", "The router sends it to every connected network", "The router changes the destination IP address", "The router converts it into a TCP connection"],
                "answer": "The router discards the packet and may send an ICMP destination unreachable message",
                "explanation": "Without a matching route or default route, the router cannot forward the packet and may report the failure using ICMP."
            },
            {
                "difficulty": "high",
                "text": "Why is routing necessary for communication between different IP networks?",
                "options": ["It forwards packets through suitable paths between networks", "It assigns a unique MAC address to every application", "It replaces the Transport layer", "It converts all packets into wireless signals"],
                "answer": "It forwards packets through suitable paths between networks",
                "explanation": "Routing enables communication across multiple networks by selecting appropriate forwarding paths."
            }
        ],
        "Routing Algorithms": [
                        {
                "difficulty": "low",
                "text": "What is a routing algorithm?",
                "options": ["A method used to determine paths for network packets", "A method for compressing files", "A method for encrypting passwords", "A method for designing web pages"],
                "answer": "A method used to determine paths for network packets",
                "explanation": "Routing algorithms help routers select suitable paths for forwarding packets."
            },
            {
                "difficulty": "low",
                "text": "Which routing algorithm uses distance and next-hop information?",
                "options": ["Distance Vector", "Bubble Sort", "Binary Search", "Round Robin"],
                "answer": "Distance Vector",
                "explanation": "Distance Vector routing uses destination distances and next-hop information."
            },
            {
                "difficulty": "low",
                "text": "Which algorithm is commonly associated with Link State routing?",
                "options": ["Dijkstra's algorithm", "Linear Search", "Merge Sort", "Kruskal's algorithm"],
                "answer": "Dijkstra's algorithm",
                "explanation": "Link State routing protocols commonly use Dijkstra's shortest-path algorithm."
            },
            {
                "difficulty": "low",
                "text": "What is the main goal of a routing algorithm?",
                "options": ["Find a suitable path to a destination", "Increase monitor brightness", "Create database tables", "Format storage devices"],
                "answer": "Find a suitable path to a destination",
                "explanation": "Routing algorithms determine paths through networks so packets can reach their destinations."
            },
            {
                "difficulty": "low",
                "text": "Which protocol is an example of a Distance Vector routing protocol?",
                "options": ["RIP", "HTTP", "FTP", "SMTP"],
                "answer": "RIP",
                "explanation": "Routing Information Protocol is a Distance Vector routing protocol."
            },
            {
                "difficulty": "medium",
                "text": "What metric does RIP primarily use to select a route?",
                "options": ["Hop count", "Cable length in meters", "Packet size", "MAC address value"],
                "answer": "Hop count",
                "explanation": "RIP uses hop count as its routing metric and supports a maximum usable distance of 15 hops."
            },
            {
                "difficulty": "medium",
                "text": "What information do Link State routers share with other routers in their routing area?",
                "options": ["Information about their directly connected links", "User passwords", "Application source code", "Only destination MAC addresses"],
                "answer": "Information about their directly connected links",
                "explanation": "Link State routers distribute link-state information to build a view of the network topology."
            },
            {
                "difficulty": "medium",
                "text": "Which routing protocol is commonly used as a Link State protocol within an autonomous system?",
                "options": ["OSPF", "RIP", "HTTP", "DHCP"],
                "answer": "OSPF",
                "explanation": "Open Shortest Path First is a Link State interior gateway routing protocol."
            },
            {
                "difficulty": "medium",
                "text": "What is the Bellman-Ford algorithm used for in networking?",
                "options": ["Calculating routes in Distance Vector routing", "Encrypting network packets", "Assigning MAC addresses", "Compressing data frames"],
                "answer": "Calculating routes in Distance Vector routing",
                "explanation": "Distance Vector routing is based on the Bellman-Ford approach to calculating paths."
            },
            {
                "difficulty": "medium",
                "text": "What is routing convergence?",
                "options": ["The process by which routers reach a consistent view of network routes", "The process of converting IPv4 into a MAC address", "The process of encrypting all network traffic", "The process of connecting a keyboard"],
                "answer": "The process by which routers reach a consistent view of network routes",
                "explanation": "Convergence occurs when routers have updated their routing information after a network change."
            },
            {
                "difficulty": "high",
                "text": "Why can a Distance Vector routing protocol suffer from the count-to-infinity problem?",
                "options": ["Routers may repeatedly increase route metrics because of incorrect information about an unreachable destination", "Routers always calculate routes using GPS", "Packets are encrypted multiple times", "Switches remove all IP addresses"],
                "answer": "Routers may repeatedly increase route metrics because of incorrect information about an unreachable destination",
                "explanation": "In some Distance Vector protocols, routers can slowly increase a route metric while incorrectly believing a destination remains reachable."
            },
            {
                "difficulty": "high",
                "text": "Which technique can help reduce routing loops in Distance Vector protocols?",
                "options": ["Split horizon", "Data compression", "Port forwarding", "Packet fragmentation"],
                "answer": "Split horizon",
                "explanation": "Split horizon prevents a router from advertising a route back through the interface from which it was learned."
            },
            {
                "difficulty": "high",
                "text": "A network topology changes and routers must recalculate their shortest paths. Which algorithm does OSPF commonly use?",
                "options": ["Dijkstra's shortest-path algorithm", "Binary Search", "Selection Sort", "Floyd's cycle detection"],
                "answer": "Dijkstra's shortest-path algorithm",
                "explanation": "OSPF uses Dijkstra's Shortest Path First algorithm to calculate routes from link-state information."
            },
            {
                "difficulty": "high",
                "text": "What is the main difference between Distance Vector and Link State routing?",
                "options": ["Distance Vector shares route-distance information, while Link State distributes link information to build a topology map", "Distance Vector uses MAC addresses only, while Link State uses passwords", "Both use only static routes", "Link State does not calculate paths"],
                "answer": "Distance Vector shares route-distance information, while Link State distributes link information to build a topology map",
                "explanation": "Distance Vector routers exchange route information with neighbors, while Link State routers build a topology database and calculate shortest paths."
            },
            {
                "difficulty": "high",
                "text": "Why is a routing metric important when multiple paths exist to a destination?",
                "options": ["It helps compare paths and select a preferred route", "It determines the computer's screen resolution", "It assigns usernames to routers", "It removes the need for IP addresses"],
                "answer": "It helps compare paths and select a preferred route",
                "explanation": "Routing metrics such as hop count, cost, or bandwidth help routing protocols choose among available paths."
            }
        ],
        "Switching Techniques": [
                        {
                "difficulty": "low",
                "text": "What is switching in computer networks?",
                "options": ["The process of forwarding data through network devices", "The process of creating passwords", "The process of deleting files", "The process of formatting a computer"],
                "answer": "The process of forwarding data through network devices",
                "explanation": "Switching transfers data from an incoming connection to an appropriate outgoing connection."
            },
            {
                "difficulty": "low",
                "text": "Which switching technique establishes a dedicated communication path?",
                "options": ["Circuit switching", "Packet switching", "Message switching", "Broadcast switching"],
                "answer": "Circuit switching",
                "explanation": "Circuit switching establishes a dedicated path between communicating endpoints."
            },
            {
                "difficulty": "low",
                "text": "Which switching technique divides data into smaller units called packets?",
                "options": ["Packet switching", "Circuit switching", "Message switching", "Manual switching"],
                "answer": "Packet switching",
                "explanation": "Packet switching divides data into packets that are forwarded through a network."
            },
            {
                "difficulty": "low",
                "text": "Which switching technique stores an entire message before forwarding it?",
                "options": ["Message switching", "Circuit switching", "Packet switching", "Frequency switching"],
                "answer": "Message switching",
                "explanation": "Message switching uses a store-and-forward approach for complete messages."
            },
            {
                "difficulty": "low",
                "text": "Which switching technique is commonly used on the Internet?",
                "options": ["Packet switching", "Circuit switching", "Message switching", "Manual switching"],
                "answer": "Packet switching",
                "explanation": "The Internet uses packet switching to transfer data across interconnected networks."
            },
            {
                "difficulty": "medium",
                "text": "What is a major characteristic of circuit switching?",
                "options": ["A dedicated path is reserved during communication", "Every packet must take a different route", "No connection is established", "Messages are always stored completely at every router"],
                "answer": "A dedicated path is reserved during communication",
                "explanation": "Circuit switching reserves network resources along an established path for the communication session."
            },
            {
                "difficulty": "medium",
                "text": "What is the main advantage of packet switching?",
                "options": ["Efficient sharing of network resources", "A permanently dedicated path for every user", "No packet headers are required", "All packets must follow the same physical cable"],
                "answer": "Efficient sharing of network resources",
                "explanation": "Packet switching allows multiple users to share network links efficiently."
            },
            {
                "difficulty": "medium",
                "text": "What does store-and-forward mean in message switching?",
                "options": ["A complete message is stored before being forwarded", "Only the first bit is stored permanently", "Messages are never stored", "A dedicated circuit is reserved"],
                "answer": "A complete message is stored before being forwarded",
                "explanation": "In message switching, an intermediate node receives and stores the complete message before forwarding it."
            },
            {
                "difficulty": "medium",
                "text": "In datagram packet switching, how can packets belonging to the same message travel?",
                "options": ["Through different routes", "Only through one dedicated circuit", "Without destination addresses", "Only after the complete message is stored"],
                "answer": "Through different routes",
                "explanation": "In datagram networks, each packet is routed independently and may follow a different path."
            },
            {
                "difficulty": "medium",
                "text": "Which switching technique is most suitable when a continuous dedicated connection is required?",
                "options": ["Circuit switching", "Message switching", "Datagram switching", "Store-and-forward switching"],
                "answer": "Circuit switching",
                "explanation": "Circuit switching reserves a path and resources for the duration of the communication."
            },
            {
                "difficulty": "high",
                "text": "What is the main difference between datagram and virtual circuit packet switching?",
                "options": ["Datagrams are routed independently, while virtual circuits establish a logical path before data transfer", "Datagrams require a dedicated physical circuit, while virtual circuits do not", "Both always forward complete messages", "Virtual circuits do not use packet switching"],
                "answer": "Datagrams are routed independently, while virtual circuits establish a logical path before data transfer",
                "explanation": "Datagram packets are independently routed, whereas virtual circuit networks establish a logical route that packets follow."
            },
            {
                "difficulty": "high",
                "text": "Why can circuit switching be inefficient for bursty data traffic?",
                "options": ["Reserved resources may remain unused during idle periods", "It cannot establish connections", "It does not support continuous communication", "It requires every packet to use a different route"],
                "answer": "Reserved resources may remain unused during idle periods",
                "explanation": "A dedicated circuit reserves capacity even when no data is being transmitted."
            },
            {
                "difficulty": "high",
                "text": "A packet-switched network experiences congestion. What is a possible result?",
                "options": ["Packets may experience increased delay and loss", "All packets receive guaranteed zero delay", "A dedicated circuit is automatically reserved for every packet", "IP addresses are permanently changed"],
                "answer": "Packets may experience increased delay and loss",
                "explanation": "When network resources are overloaded, queues can grow, causing delays and packet drops."
            },
            {
                "difficulty": "high",
                "text": "Which statement correctly compares message switching and packet switching?",
                "options": ["Message switching forwards complete messages, while packet switching forwards smaller packets", "Message switching uses only dedicated circuits, while packet switching does not use addresses", "Both always reserve a dedicated physical path", "Packet switching stores only complete messages before forwarding"],
                "answer": "Message switching forwards complete messages, while packet switching forwards smaller packets",
                "explanation": "Message switching handles a complete message as one unit, while packet switching divides data into smaller packets."
            },
            {
                "difficulty": "high",
                "text": "A communication network needs to share available bandwidth among many users without reserving a dedicated path for each user. Which technique is suitable?",
                "options": ["Packet switching", "Circuit switching", "Dedicated line switching", "Manual switching"],
                "answer": "Packet switching",
                "explanation": "Packet switching enables statistical sharing of network capacity among multiple users."
            }
        ]
    },
    "Data Structures": {
        "Array Operations": [ 
                        {
                "difficulty": "low",
                "text": "What is an array?",
                "options": ["A collection of elements stored in indexed positions", "A collection of unrelated files", "A network communication device", "A database management system"],
                "answer": "A collection of elements stored in indexed positions",
                "explanation": "An array stores elements in indexed positions, usually in contiguous memory locations."
            },
            {
                "difficulty": "low",
                "text": "What is the index of the first element in a typical zero-based array?",
                "options": ["0", "1", "-1", "2"],
                "answer": "0",
                "explanation": "In zero-based indexing, the first array element is accessed using index 0."
            },
            {
                "difficulty": "low",
                "text": "Which operation is used to visit each element of an array?",
                "options": ["Traversal", "Compilation", "Inheritance", "Encryption"],
                "answer": "Traversal",
                "explanation": "Array traversal means accessing each element one by one."
            },
            {
                "difficulty": "low",
                "text": "Which operation adds a new element to an array?",
                "options": ["Insertion", "Deletion", "Searching", "Sorting"],
                "answer": "Insertion",
                "explanation": "Insertion adds a new element at a specified position in an array."
            },
            {
                "difficulty": "low",
                "text": "Which operation removes an element from an array?",
                "options": ["Deletion", "Traversal", "Searching", "Merging"],
                "answer": "Deletion",
                "explanation": "Deletion removes an element from an array, often requiring remaining elements to shift."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of accessing an array element using its index?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "Direct index-based array access takes constant time."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of searching for an element in an unsorted array using linear search?",
                "options": ["O(n)", "O(1)", "O(log n)", "O(n log n)"],
                "answer": "O(n)",
                "explanation": "Linear search may examine every element in the array."
            },
            {
                "difficulty": "medium",
                "text": "What usually happens when an element is inserted at the beginning of an array?",
                "options": ["Existing elements may need to shift right", "All existing elements are automatically sorted", "The array becomes a linked list", "No elements need to move"],
                "answer": "Existing elements may need to shift right",
                "explanation": "Elements must generally be shifted to make space at the beginning."
            },
            {
                "difficulty": "medium",
                "text": "What is the main advantage of arrays?",
                "options": ["Fast direct access using an index", "Unlimited automatic size in every language", "No memory is required", "Insertion is always constant time"],
                "answer": "Fast direct access using an index",
                "explanation": "Arrays support efficient random access because elements can be located using their indices."
            },
            {
                "difficulty": "medium",
                "text": "If an array contains 10 elements and uses zero-based indexing, what is the last valid index?",
                "options": ["9", "10", "11", "0"],
                "answer": "9",
                "explanation": "For an array of 10 elements, indices range from 0 through 9."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of deleting an element from the beginning of a standard array containing n elements?",
                "options": ["O(n)", "O(1)", "O(log n)", "O(n log n)"],
                "answer": "O(n)",
                "explanation": "After deleting the first element, the remaining elements generally shift left, requiring linear time."
            },
            {
                "difficulty": "high",
                "text": "An array has a capacity of 5 and currently contains 5 elements. What happens when a new element is inserted into a fixed-size array?",
                "options": ["There is no available space for insertion", "The array automatically doubles in every language", "The first element is always deleted", "The array becomes sorted"],
                "answer": "There is no available space for insertion",
                "explanation": "A fixed-size array cannot hold another element unless additional storage is provided."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of inserting an element at the end of a dynamic array when spare capacity is available?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "When spare capacity is available, adding an element at the end takes constant time."
            },
            {
                "difficulty": "high",
                "text": "Why can dynamic array insertion at the end have O(n) time complexity in the worst case?",
                "options": ["Resizing may require allocating new storage and copying existing elements", "Every insertion requires sorting the array", "Array indices must be converted into strings", "The array must be converted into a linked list"],
                "answer": "Resizing may require allocating new storage and copying existing elements",
                "explanation": "When capacity is exhausted, resizing can require copying all existing elements into a larger storage area."
            },
            {
                "difficulty": "high",
                "text": "Which statement correctly describes the memory arrangement of a traditional array?",
                "options": ["Elements are stored in contiguous memory locations", "Every element must be stored in a separate file", "Elements are always stored in random memory locations", "Each element requires a separate database"],
                "answer": "Elements are stored in contiguous memory locations",
                "explanation": "Traditional arrays use contiguous memory, which enables efficient index-based address calculation."
            }
        ],
                "Searching": [
            {
                "difficulty": "low",
                "text": "What is the main purpose of searching in data structures?",
                "options": ["To find a particular element", "To delete all elements", "To sort every element", "To create a new array"],
                "answer": "To find a particular element",
                "explanation": "Searching is used to locate a specific element in a collection of data."
            },
            {
                "difficulty": "low",
                "text": "Which searching method checks elements one by one?",
                "options": ["Linear Search", "Binary Search", "Merge Sort", "Quick Sort"],
                "answer": "Linear Search",
                "explanation": "Linear search examines each element sequentially until the target is found."
            },
            {
                "difficulty": "low",
                "text": "Which searching algorithm requires sorted data?",
                "options": ["Binary Search", "Linear Search", "Sequential Search", "None of these"],
                "answer": "Binary Search",
                "explanation": "Binary search works by repeatedly dividing a sorted search range into halves."
            },
            {
                "difficulty": "low",
                "text": "What happens when a searching algorithm finds the target element?",
                "options": ["It reports the element's position", "It deletes the element", "It sorts the array", "It clears the array"],
                "answer": "It reports the element's position",
                "explanation": "A search operation typically returns the position or index of the target element."
            },
            {
                "difficulty": "low",
                "text": "Which searching algorithm is suitable for an unsorted array?",
                "options": ["Linear Search", "Binary Search", "Tree Sort", "Heap Sort"],
                "answer": "Linear Search",
                "explanation": "Linear search can find an element without requiring the array to be sorted."
            },
            {
                "difficulty": "medium",
                "text": "What is the worst-case time complexity of linear search?",
                "options": ["O(n)", "O(1)", "O(log n)", "O(n log n)"],
                "answer": "O(n)",
                "explanation": "In the worst case, linear search checks every element."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of binary search?",
                "options": ["O(log n)", "O(n)", "O(n squared)", "O(1)"],
                "answer": "O(log n)",
                "explanation": "Binary search halves the search range in each step."
            },
            {
                "difficulty": "medium",
                "text": "Which element is checked first in binary search?",
                "options": ["Middle element", "First element", "Last element", "Random element"],
                "answer": "Middle element",
                "explanation": "Binary search begins by comparing the target with the middle element."
            },
            {
                "difficulty": "medium",
                "text": "If the target is smaller than the middle element in ascending binary search, which half is searched?",
                "options": ["Left half", "Right half", "Entire array", "No half"],
                "answer": "Left half",
                "explanation": "The right half can be discarded because the array is sorted in ascending order."
            },
            {
                "difficulty": "medium",
                "text": "How many elements does linear search examine in the worst case for an array of 20 elements?",
                "options": ["20", "10", "5", "1"],
                "answer": "20",
                "explanation": "Linear search may need to examine all 20 elements."
            },
            {
                "difficulty": "high",
                "text": "What is the maximum number of comparisons required by binary search for 16 sorted elements?",
                "options": ["5", "16", "8", "4"],
                "answer": "5",
                "explanation": "Binary search requires at most 5 comparisons for 16 sorted elements in the worst case.",
            },
            {
                "difficulty": "high",
                "text": "Why is binary search generally faster than linear search on large sorted arrays?",
                "options": ["It eliminates half of the remaining search range in each step", "It checks every element twice", "It sorts the array during searching", "It uses no comparisons"],
                "answer": "It eliminates half of the remaining search range in each step",
                "explanation": "Binary search reduces the remaining search space by half after every comparison."
            },
            {
                "difficulty": "high",
                "text": "What is the best-case time complexity of linear search?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "The best case occurs when the target is the first element."
            },
            {
                "difficulty": "high",
                "text": "What is a major limitation of binary search on a linked list?",
                "options": ["Direct access to the middle element is not efficient", "Linked lists cannot store sorted data", "Binary search requires floating-point values", "Linked lists cannot compare elements"],
                "answer": "Direct access to the middle element is not efficient",
                "explanation": "Linked lists do not support constant-time random access, making binary search inefficient."
            },
            {
                "difficulty": "high",
                "text": "Which searching algorithm is preferable when data is unsorted and only one search is required?",
                "options": ["Linear Search", "Binary Search without sorting", "Merge Sort", "Heap Sort"],
                "answer": "Linear Search",
                "explanation": "Linear search avoids the extra cost of sorting the data before searching."
            }
        ],
                "Sorting": [
            {
                "difficulty": "low",
                "text": "What is sorting in data structures?",
                "options": ["Arranging elements in a particular order", "Deleting all elements", "Finding an element", "Creating a new array"],
                "answer": "Arranging elements in a particular order",
                "explanation": "Sorting arranges data in ascending or descending order."
            },
            {
                "difficulty": "low",
                "text": "Which sorting order arranges numbers from smallest to largest?",
                "options": ["Ascending order", "Descending order", "Random order", "Circular order"],
                "answer": "Ascending order",
                "explanation": "Ascending order places smaller values before larger values."
            },
            {
                "difficulty": "low",
                "text": "Which sorting order arranges numbers from largest to smallest?",
                "options": ["Descending order", "Ascending order", "Alphabetical order", "Random order"],
                "answer": "Descending order",
                "explanation": "Descending order places larger values before smaller values."
            },
            {
                "difficulty": "low",
                "text": "Which algorithm repeatedly compares adjacent elements and swaps them if needed?",
                "options": ["Bubble Sort", "Binary Search", "Linear Search", "Tree Traversal"],
                "answer": "Bubble Sort",
                "explanation": "Bubble sort compares neighboring elements and swaps them when they are in the wrong order."
            },
            {
                "difficulty": "low",
                "text": "Which sorting algorithm selects the smallest element from the unsorted portion?",
                "options": ["Selection Sort", "Bubble Sort", "Insertion Sort", "Merge Sort"],
                "answer": "Selection Sort",
                "explanation": "Selection sort repeatedly selects the minimum element and places it in its correct position."
            },
            {
                "difficulty": "medium",
                "text": "What is the average time complexity of Bubble Sort?",
                "options": ["O(n squared)", "O(log n)", "O(1)", "O(n log n)"],
                "answer": "O(n squared)",
                "explanation": "Bubble sort uses nested comparisons, giving quadratic average time complexity."
            },
            {
                "difficulty": "medium",
                "text": "Which sorting algorithm is generally efficient for large datasets?",
                "options": ["Merge Sort", "Linear Search", "Bubble Sort", "Sequential Search"],
                "answer": "Merge Sort",
                "explanation": "Merge sort divides data into smaller parts and combines sorted parts efficiently."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of Merge Sort in the average case?",
                "options": ["O(n log n)", "O(n squared)", "O(log n)", "O(1)"],
                "answer": "O(n log n)",
                "explanation": "Merge sort divides the input into halves and merges them in linear time at each level."
            },
            {
                "difficulty": "medium",
                "text": "Which sorting algorithm builds a sorted portion by inserting each element into its correct position?",
                "options": ["Insertion Sort", "Selection Sort", "Heap Sort", "Quick Sort"],
                "answer": "Insertion Sort",
                "explanation": "Insertion sort grows a sorted portion by inserting each new element into its correct location."
            },
            {
                "difficulty": "medium",
                "text": "Which sorting algorithm uses a pivot to partition elements?",
                "options": ["Quick Sort", "Bubble Sort", "Insertion Sort", "Selection Sort"],
                "answer": "Quick Sort",
                "explanation": "Quick sort partitions elements around a selected pivot."
            },
            {
                "difficulty": "high",
                "text": "What is the worst-case time complexity of Quick Sort?",
                "options": ["O(n squared)", "O(n log n)", "O(log n)", "O(1)"],
                "answer": "O(n squared)",
                "explanation": "Quick sort can become quadratic when partitions are highly unbalanced."
            },
            {
                "difficulty": "high",
                "text": "Which sorting algorithm guarantees O(n log n) time complexity in the worst case?",
                "options": ["Merge Sort", "Bubble Sort", "Insertion Sort", "Selection Sort"],
                "answer": "Merge Sort",
                "explanation": "Merge sort maintains O(n log n) time complexity even in the worst case."
            },
            {
                "difficulty": "high",
                "text": "Which sorting algorithm is stable in its standard implementation?",
                "options": ["Merge Sort", "Heap Sort", "Selection Sort", "Quick Sort"],
                "answer": "Merge Sort",
                "explanation": "A stable merge sort preserves the relative order of equal elements."
            },
            {
                "difficulty": "high",
                "text": "What is an in-place sorting algorithm?",
                "options": ["An algorithm that uses very little extra memory", "An algorithm that requires a second computer", "An algorithm that only sorts strings", "An algorithm that cannot compare values"],
                "answer": "An algorithm that uses very little extra memory",
                "explanation": "In-place sorting performs rearrangement using constant or very small additional memory."
            },
            {
                "difficulty": "high",
                "text": "Why is insertion sort effective for small or nearly sorted datasets?",
                "options": ["It performs few shifts when elements are already nearly ordered", "It always divides the array into halves", "It requires a pivot for every element", "It uses a separate database"],
                "answer": "It performs few shifts when elements are already nearly ordered",
                "explanation": "Insertion sort is efficient when only a small number of elements are out of order."
            }
        ],
                "Singly Linked Lists": [
            {
                "difficulty": "low",
                "text": "What is a singly linked list?",
                "options": ["A collection of nodes where each node points to the next node", "A collection of elements stored in separate files", "A fixed-size array", "A tree with two children"],
                "answer": "A collection of nodes where each node points to the next node",
                "explanation": "A singly linked list consists of nodes, and each node stores data and a link to the next node."
            },
            {
                "difficulty": "low",
                "text": "What are the two main parts of a singly linked list node?",
                "options": ["Data and next pointer", "Key and file", "Front and rear", "Root and child"],
                "answer": "Data and next pointer",
                "explanation": "Each node contains data and a pointer to the next node."
            },
            {
                "difficulty": "low",
                "text": "What does the next pointer of the last node contain?",
                "options": ["NULL", "The first node always", "A random address", "The previous node"],
                "answer": "NULL",
                "explanation": "The last node points to NULL because there is no next node."
            },
            {
                "difficulty": "low",
                "text": "What is the first node of a linked list called?",
                "options": ["Head", "Tail", "Root", "Leaf"],
                "answer": "Head",
                "explanation": "The head pointer identifies the first node in a linked list."
            },
            {
                "difficulty": "low",
                "text": "Can a singly linked list grow dynamically?",
                "options": ["Yes, by adding nodes", "No, its size is always fixed", "Only during sorting", "Only when stored in an array"],
                "answer": "Yes, by adding nodes",
                "explanation": "Nodes can be allocated dynamically as required."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of accessing an element by position in a singly linked list?",
                "options": ["O(n)", "O(1)", "O(log n)", "O(n squared)"],
                "answer": "O(n)",
                "explanation": "The list must be traversed from the head to reach a particular position."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of inserting a node at the beginning of a singly linked list?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "Insertion at the beginning only requires updating the new node's next pointer and the head."
            },
            {
                "difficulty": "medium",
                "text": "How is a node inserted after a given node in a singly linked list?",
                "options": ["Set the new node's next to the given node's next, then update the given node's next", "Delete the head node", "Sort the entire list", "Set every pointer to NULL"],
                "answer": "Set the new node's next to the given node's next, then update the given node's next",
                "explanation": "These pointer updates place the new node immediately after the given node."
            },
            {
                "difficulty": "medium",
                "text": "Which direction can a singly linked list be traversed directly?",
                "options": ["Forward direction", "Backward direction", "Both directions directly", "No direction"],
                "answer": "Forward direction",
                "explanation": "Each node stores only a pointer to its next node."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of searching for a value in an unsorted singly linked list?",
                "options": ["O(n)", "O(1)", "O(log n)", "O(n log n)"],
                "answer": "O(n)",
                "explanation": "In the worst case, every node must be checked."
            },
            {
                "difficulty": "high",
                "text": "What must be updated when inserting a node at the beginning of a non-empty singly linked list?",
                "options": ["The new node's next pointer and the head pointer", "Only the tail pointer", "Every node's data", "The last node's next pointer only"],
                "answer": "The new node's next pointer and the head pointer",
                "explanation": "The new node must point to the old head, and the head must then point to the new node."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of deleting the first node when the head pointer is available?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "Deletion only requires moving the head pointer to the second node."
            },
            {
                "difficulty": "high",
                "text": "Why does deleting the last node of a singly linked list usually require O(n) time?",
                "options": ["The node before the last must be located by traversal", "Every node must be sorted", "The head must be deleted first", "The list must be converted into a tree"],
                "answer": "The node before the last must be located by traversal",
                "explanation": "A singly linked list has no backward pointer, so traversal is needed to find the previous node."
            },
            {
                "difficulty": "high",
                "text": "What is a major advantage of a linked list over a traditional fixed-size array?",
                "options": ["It can grow or shrink dynamically", "It provides constant-time access to every position", "It always uses less memory", "It stores elements contiguously"],
                "answer": "It can grow or shrink dynamically",
                "explanation": "Linked lists can allocate or release nodes as needed without requiring a fixed capacity."
            },
            {
                "difficulty": "high",
                "text": "What happens if the head pointer of a singly linked list is set to NULL?",
                "options": ["The list becomes empty", "The list is automatically sorted", "The last node becomes the head", "The list becomes circular"],
                "answer": "The list becomes empty",
                "explanation": "A NULL head pointer indicates that the list contains no reachable nodes."
            }
        ],
                "Doubly Linked Lists": [
            {
                "difficulty": "low",
                "text": "What is a doubly linked list?",
                "options": ["A list where each node points to both the previous and next nodes", "A list with only one pointer", "A fixed-size array", "A tree with two roots"],
                "answer": "A list where each node points to both the previous and next nodes",
                "explanation": "Each doubly linked list node contains data, a previous pointer, and a next pointer."
            },
            {
                "difficulty": "low",
                "text": "Which pointers are present in a doubly linked list node?",
                "options": ["Previous and next", "Front and rear only", "Left and right child only", "Head and tail only"],
                "answer": "Previous and next",
                "explanation": "A doubly linked list node stores links to both neighboring nodes."
            },
            {
                "difficulty": "low",
                "text": "What does the previous pointer of the first node usually contain?",
                "options": ["NULL", "The last node", "The second node", "A random value"],
                "answer": "NULL",
                "explanation": "The first node has no previous node, so its previous pointer is NULL."
            },
            {
                "difficulty": "low",
                "text": "What does the next pointer of the last node usually contain?",
                "options": ["NULL", "The first node", "The previous node", "The head pointer"],
                "answer": "NULL",
                "explanation": "The last node has no next node, so its next pointer is NULL."
            },
            {
                "difficulty": "low",
                "text": "In which directions can a doubly linked list be traversed?",
                "options": ["Forward and backward", "Forward only", "Backward only", "Neither direction"],
                "answer": "Forward and backward",
                "explanation": "Previous and next pointers allow traversal in both directions."
            },
            {
                "difficulty": "medium",
                "text": "Which data structure uses more memory per node than a singly linked list?",
                "options": ["Doubly linked list", "Singly linked list", "Simple array", "Stack"],
                "answer": "Doubly linked list",
                "explanation": "A doubly linked list stores an additional previous pointer in every node."
            },
            {
                "difficulty": "medium",
                "text": "What is an important advantage of a doubly linked list?",
                "options": ["It supports traversal in both directions", "It provides direct array indexing", "It requires no pointers", "It always uses less memory"],
                "answer": "It supports traversal in both directions",
                "explanation": "The previous pointer makes backward traversal possible."
            },
            {
                "difficulty": "medium",
                "text": "What must be updated when inserting a node between two existing nodes?",
                "options": ["The previous and next links of the affected nodes", "Only the head pointer", "Only the data values", "No pointers"],
                "answer": "The previous and next links of the affected nodes",
                "explanation": "The new node and its neighboring nodes must have their links updated correctly."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of inserting a node before a known node in a doubly linked list?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "When the target node is already known, insertion requires only a fixed number of pointer updates."
            },
            {
                "difficulty": "medium",
                "text": "Which pointer helps move from a node to its predecessor?",
                "options": ["Previous pointer", "Next pointer", "Head pointer", "Tail pointer"],
                "answer": "Previous pointer",
                "explanation": "The previous pointer stores the address of the preceding node."
            },
            {
                "difficulty": "high",
                "text": "Why is deleting a known node easier in a doubly linked list than in a singly linked list?",
                "options": ["The previous pointer directly identifies the preceding node", "It does not require pointer updates", "It automatically sorts the list", "It stores every node in an array"],
                "answer": "The previous pointer directly identifies the preceding node",
                "explanation": "A doubly linked list can access the previous node directly without searching from the head."
            },
            {
                "difficulty": "high",
                "text": "What should the previous pointer of the new first node contain after deleting the original first node?",
                "options": ["NULL", "The deleted node", "The last node", "The second node"],
                "answer": "NULL",
                "explanation": "The new first node has no predecessor, so its previous pointer must be NULL."
            },
            {
                "difficulty": "high",
                "text": "Which is a disadvantage of a doubly linked list?",
                "options": ["It requires extra memory for previous pointers", "It cannot be traversed backward", "It cannot insert nodes", "It has a fixed capacity"],
                "answer": "It requires extra memory for previous pointers",
                "explanation": "The additional pointer in every node increases memory usage."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of traversing all nodes in a doubly linked list containing n nodes?",
                "options": ["O(n)", "O(1)", "O(log n)", "O(n squared)"],
                "answer": "O(n)",
                "explanation": "Each of the n nodes must be visited once during a complete traversal."
            },
            {
                "difficulty": "high",
                "text": "Which application can benefit from a doubly linked list?",
                "options": ["Browser back and forward navigation", "Direct access to a random array index", "Binary search in an unsorted array", "Fixed-size matrix multiplication only"],
                "answer": "Browser back and forward navigation",
                "explanation": "Previous and next links can represent backward and forward navigation between pages."
            }
        ],        "Circular Linked Lists": [
            {
                "difficulty": "low",
                "text": "What is a circular linked list?",
                "options": ["A linked list where the last node points back to the first node", "A linked list where every pointer is NULL", "A fixed-size array", "A tree with circular branches"],
                "answer": "A linked list where the last node points back to the first node",
                "explanation": "In a circular linked list, the last node connects back to the first node."
            },
            {
                "difficulty": "low",
                "text": "What does the next pointer of the last node contain in a circular singly linked list?",
                "options": ["The head node", "NULL", "The previous node", "A random address"],
                "answer": "The head node",
                "explanation": "The last node points to the head, forming a circle."
            },
            {
                "difficulty": "low",
                "text": "Does a circular linked list have a NULL link at the end?",
                "options": ["No, the last node links back to the first node", "Yes, always", "Only when it is sorted", "Only when it has two nodes"],
                "answer": "No, the last node links back to the first node",
                "explanation": "The circular connection replaces the usual NULL link at the end."
            },
            {
                "difficulty": "low",
                "text": "Which pointer is commonly used to identify the starting node of a circular linked list?",
                "options": ["Head pointer", "Previous pointer only", "Root pointer", "Random pointer"],
                "answer": "Head pointer",
                "explanation": "The head pointer identifies the starting node of the circular list."
            },
            {
                "difficulty": "low",
                "text": "Which application can use a circular linked list?",
                "options": ["Round-robin scheduling", "Binary search in a sorted array", "File compression only", "Matrix multiplication only"],
                "answer": "Round-robin scheduling",
                "explanation": "Circular links allow processes to be visited repeatedly in a cycle."
            },
            {
                "difficulty": "medium",
                "text": "How can traversal of a circular linked list be stopped?",
                "options": ["When the current pointer reaches the head again", "Only when a NULL pointer appears", "After deleting every node", "When the data becomes zero"],
                "answer": "When the current pointer reaches the head again",
                "explanation": "A traversal detects completion when it returns to the starting node."
            },
            {
                "difficulty": "medium",
                "text": "What is a key advantage of a circular linked list?",
                "options": ["Traversal can continue from the last node to the first", "It provides constant-time access to every position", "It needs no memory", "It automatically sorts its nodes"],
                "answer": "Traversal can continue from the last node to the first",
                "explanation": "The circular connection supports repeated traversal without restarting from a separate structure."
            },
            {
                "difficulty": "medium",
                "text": "In a circular singly linked list with one node, where does its next pointer point?",
                "options": ["To itself", "To NULL", "To a deleted node", "To a separate array"],
                "answer": "To itself",
                "explanation": "The only node is also the first and last node, so it points to itself."
            },
            {
                "difficulty": "medium",
                "text": "Which problem can occur if circular list traversal uses only a NULL condition to stop?",
                "options": ["The traversal may never stop", "The list is automatically deleted", "The list becomes an array", "The head pointer becomes a number"],
                "answer": "The traversal may never stop",
                "explanation": "A circular list normally has no NULL at the end, so a different stopping condition is required."
            },
            {
                "difficulty": "medium",
                "text": "Which type of linked list can be made circular?",
                "options": ["Both singly and doubly linked lists", "Only arrays", "Only binary trees", "Neither singly nor doubly linked lists"],
                "answer": "Both singly and doubly linked lists",
                "explanation": "Circular connections can be used with either singly or doubly linked list structures."
            },
            {
                "difficulty": "high",
                "text": "If a circular singly linked list has a tail pointer, how can the head node be accessed?",
                "options": ["Through tail.next", "Through tail.previous", "Through a NULL pointer", "By sorting the list"],
                "answer": "Through tail.next",
                "explanation": "In a circular singly linked list, the tail's next pointer refers to the head."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of inserting a node at the end when a tail pointer is maintained?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "The tail pointer provides direct access to the last node, allowing constant-time insertion."
            },
            {
                "difficulty": "high",
                "text": "Why must circular linked list traversal carefully check for the starting node?",
                "options": ["To avoid visiting nodes forever", "To sort the list", "To remove every node", "To create a new head automatically"],
                "answer": "To avoid visiting nodes forever",
                "explanation": "The traversal must stop when it returns to the starting node to prevent an infinite loop."
            },
            {
                "difficulty": "high",
                "text": "What is the main difference between a circular singly linked list and a normal singly linked list?",
                "options": ["The circular list connects its last node back to the head", "The circular list has no data fields", "The normal list supports backward traversal", "The normal list always contains one node"],
                "answer": "The circular list connects its last node back to the head",
                "explanation": "A normal singly linked list ends with NULL, while a circular list links back to its first node."
            },
            {
                "difficulty": "high",
                "text": "Which situation is best suited to a circular linked list?",
                "options": ["Repeatedly cycling through a group of players", "Accessing an element by array index", "Storing a single fixed number", "Performing binary search on unsorted data"],
                "answer": "Repeatedly cycling through a group of players",
                "explanation": "Circular lists are useful when items must be processed repeatedly in a cycle."
            }
        ],        "Stack Operations": [
            {
                "difficulty": "low",
                "text": "What is a stack?",
                "options": ["A linear data structure that follows LIFO", "A linear data structure that follows FIFO", "A type of tree", "A sorting algorithm"],
                "answer": "A linear data structure that follows LIFO",
                "explanation": "A stack follows Last In, First Out, meaning the last inserted element is removed first."
            },
            {
                "difficulty": "low",
                "text": "What does LIFO stand for?",
                "options": ["Last In, First Out", "Last In, Final Order", "List In, First Out", "First In, First Out"],
                "answer": "Last In, First Out",
                "explanation": "LIFO means the most recently inserted element is removed first."
            },
            {
                "difficulty": "low",
                "text": "Which operation inserts an element into a stack?",
                "options": ["Push", "Pop", "Peek", "Search"],
                "answer": "Push",
                "explanation": "Push adds a new element to the top of the stack."
            },
            {
                "difficulty": "low",
                "text": "Which operation removes the top element from a stack?",
                "options": ["Pop", "Push", "Peek", "Traverse"],
                "answer": "Pop",
                "explanation": "Pop removes the element currently at the top of the stack."
            },
            {
                "difficulty": "low",
                "text": "Which operation displays the top element without removing it?",
                "options": ["Peek", "Pop", "Push", "Delete"],
                "answer": "Peek",
                "explanation": "Peek returns the top element without changing the stack."
            },
            {
                "difficulty": "medium",
                "text": "What is stack overflow?",
                "options": ["Trying to push an element into a full stack", "Removing an element from an empty stack", "Viewing the top element", "Sorting all stack elements"],
                "answer": "Trying to push an element into a full stack",
                "explanation": "Stack overflow occurs when a push operation is attempted beyond the stack's capacity."
            },
            {
                "difficulty": "medium",
                "text": "What is stack underflow?",
                "options": ["Trying to pop from an empty stack", "Pushing into a full stack", "Adding an element to the top", "Viewing the top element"],
                "answer": "Trying to pop from an empty stack",
                "explanation": "Stack underflow occurs when a removal operation is attempted on an empty stack."
            },
            {
                "difficulty": "medium",
                "text": "Which end is used for both insertion and deletion in a stack?",
                "options": ["Top", "Bottom", "Front and rear", "Middle"],
                "answer": "Top",
                "explanation": "Both push and pop operations take place at the top of a stack."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of a basic push operation in a stack?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "A push operation adds an element at the top using a constant number of steps."
            },
            {
                "difficulty": "medium",
                "text": "Which application commonly uses a stack?",
                "options": ["Function call management", "Round-robin scheduling", "Network routing only", "Binary search only"],
                "answer": "Function call management",
                "explanation": "Function calls and returns are managed using a call stack."
            },
            {
                "difficulty": "high",
                "text": "What is the output order when A, B, and C are pushed onto an empty stack and then all three are popped?",
                "options": ["C, B, A", "A, B, C", "B, A, C", "A, C, B"],
                "answer": "C, B, A",
                "explanation": "Stack operations follow LIFO, so C is removed first, followed by B and A."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of a pop operation in a stack implemented using an array?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "Removing the top element only requires updating the top index."
            },
            {
                "difficulty": "high",
                "text": "Which data structure is commonly used to check balanced parentheses in an expression?",
                "options": ["Stack", "Queue", "Graph", "Heap"],
                "answer": "Stack",
                "explanation": "A stack stores opening brackets so matching closing brackets can be checked in reverse order."
            },
            {
                "difficulty": "high",
                "text": "Which stack application is useful for reversing a sequence?",
                "options": ["The LIFO order reverses the insertion sequence", "The FIFO order sorts the sequence", "The stack removes random elements", "The stack stores only the first element"],
                "answer": "The LIFO order reverses the insertion sequence",
                "explanation": "Elements are removed in the reverse order in which they were inserted."
            },
            {
                "difficulty": "high",
                "text": "In an array-based stack, what does the top index usually indicate?",
                "options": ["The position of the current top element", "The total number of arrays", "The first empty queue position", "The address of the bottom element only"],
                "answer": "The position of the current top element",
                "explanation": "The top index tracks the location of the most recently inserted stack element."
            }
        ],        "Queue Operations": [
            {
                "difficulty": "low",
                "text": "What is a queue?",
                "options": ["A linear data structure that follows FIFO", "A linear data structure that follows LIFO", "A type of tree", "A sorting algorithm"],
                "answer": "A linear data structure that follows FIFO",
                "explanation": "A queue follows First In, First Out, so the earliest inserted element is removed first."
            },
            {
                "difficulty": "low",
                "text": "What does FIFO stand for?",
                "options": ["First In, First Out", "Last In, First Out", "First In, Final Order", "Fast Input, Fast Output"],
                "answer": "First In, First Out",
                "explanation": "FIFO means the first inserted element is the first one removed."
            },
            {
                "difficulty": "low",
                "text": "Which operation inserts an element into a queue?",
                "options": ["Enqueue", "Dequeue", "Peek", "Pop"],
                "answer": "Enqueue",
                "explanation": "Enqueue adds a new element at the rear of a queue."
            },
            {
                "difficulty": "low",
                "text": "Which operation removes an element from a queue?",
                "options": ["Dequeue", "Enqueue", "Push", "Peek"],
                "answer": "Dequeue",
                "explanation": "Dequeue removes the element from the front of a queue."
            },
            {
                "difficulty": "low",
                "text": "From which end is an element normally removed in a queue?",
                "options": ["Front", "Rear", "Middle", "Both ends"],
                "answer": "Front",
                "explanation": "A queue removes its oldest element from the front."
            },
            {
                "difficulty": "medium",
                "text": "At which end is a new element inserted in a standard queue?",
                "options": ["Rear", "Front", "Middle", "Top"],
                "answer": "Rear",
                "explanation": "New elements are added at the rear while removal happens at the front."
            },
            {
                "difficulty": "medium",
                "text": "What is queue underflow?",
                "options": ["Trying to remove an element from an empty queue", "Adding an element to a full queue", "Viewing the front element", "Sorting the queue"],
                "answer": "Trying to remove an element from an empty queue",
                "explanation": "Queue underflow occurs when dequeue is attempted on an empty queue."
            },
            {
                "difficulty": "medium",
                "text": "What is queue overflow in a fixed-size array implementation?",
                "options": ["Trying to insert an element when the queue is full", "Removing an element from an empty queue", "Viewing the front element", "Moving an element to the front"],
                "answer": "Trying to insert an element when the queue is full",
                "explanation": "Queue overflow occurs when an insertion is attempted after the available capacity is exhausted."
            },
            {
                "difficulty": "medium",
                "text": "Which real-world situation follows the queue principle?",
                "options": ["People waiting in a line", "A pile of plates", "Undo operations in an editor", "Function call management"],
                "answer": "People waiting in a line",
                "explanation": "People who arrive first are normally served first, following FIFO order."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of enqueue in a queue when a rear pointer is maintained?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "A rear pointer allows an element to be inserted directly at the end."
            },
            {
                "difficulty": "high",
                "text": "If A, B, and C are enqueued in that order, what is the order in which they are dequeued?",
                "options": ["A, B, C", "C, B, A", "B, C, A", "A, C, B"],
                "answer": "A, B, C",
                "explanation": "FIFO ensures that A, which entered first, is removed first."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of dequeue in a queue implemented with a linked list and a front pointer?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "The front node can be removed by moving the front pointer to the next node."
            },
            {
                "difficulty": "high",
                "text": "Which queue is commonly used to manage processes waiting for CPU time?",
                "options": ["Ready queue", "Call stack", "Binary search tree", "Hash table"],
                "answer": "Ready queue",
                "explanation": "The operating system maintains a ready queue for processes waiting to be scheduled on the CPU."
            },
            {
                "difficulty": "high",
                "text": "What is the main limitation of a simple linear array queue after repeated dequeues?",
                "options": ["Unused spaces at the beginning may not be reused efficiently", "It always reverses the elements", "It cannot insert any elements", "It automatically becomes a stack"],
                "answer": "Unused spaces at the beginning may not be reused efficiently",
                "explanation": "A linear array queue can waste earlier positions unless elements are shifted or a circular queue is used."
            },
            {
                "difficulty": "high",
                "text": "Which data structure is commonly used in Breadth-First Search?",
                "options": ["Queue", "Stack", "Heap only", "Array sorting"],
                "answer": "Queue",
                "explanation": "Breadth-First Search uses a queue to visit neighboring nodes level by level."
            }
        ],
                "Circular Queues": [
            {
                "difficulty": "low",
                "text": "What is a circular queue?",
                "options": ["A queue where the last position connects back to the first", "A queue that follows LIFO", "A queue without a front pointer", "A queue that stores only one element"],
                "answer": "A queue where the last position connects back to the first",
                "explanation": "A circular queue connects the last array position to the first, forming a circle."
            },
            {
                "difficulty": "low",
                "text": "Which principle does a circular queue follow?",
                "options": ["FIFO", "LIFO", "Random order", "Descending order"],
                "answer": "FIFO",
                "explanation": "A circular queue follows First In, First Out like a standard queue."
            },
            {
                "difficulty": "low",
                "text": "Which pointers are commonly used in a circular queue?",
                "options": ["Front and rear", "Root and leaf", "Top and bottom", "Left and right"],
                "answer": "Front and rear",
                "explanation": "Front identifies the removal position, while rear identifies the insertion position."
            },
            {
                "difficulty": "low",
                "text": "What is the main advantage of a circular queue over a simple linear array queue?",
                "options": ["It reuses empty positions efficiently", "It follows LIFO", "It never becomes full", "It does not require pointers"],
                "answer": "It reuses empty positions efficiently",
                "explanation": "A circular queue can reuse positions freed by dequeue operations."
            },
            {
                "difficulty": "low",
                "text": "Which operation adds an element to a circular queue?",
                "options": ["Enqueue", "Dequeue", "Pop", "Peek"],
                "answer": "Enqueue",
                "explanation": "Enqueue inserts an element at the rear of the circular queue."
            },
            {
                "difficulty": "medium",
                "text": "How is the next rear position commonly calculated in an array-based circular queue?",
                "options": ["(rear + 1) % capacity", "rear + capacity", "rear - 1", "rear * capacity"],
                "answer": "(rear + 1) % capacity",
                "explanation": "The modulo operator wraps the rear index to zero when it reaches the array capacity."
            },
            {
                "difficulty": "medium",
                "text": "In a circular queue with capacity 5, what is the next position after index 4?",
                "options": ["0", "1", "4", "5"],
                "answer": "0",
                "explanation": "Circular indexing wraps around, so the position after the last index is zero."
            },
            {
                "difficulty": "medium",
                "text": "What is the usual full condition for a circular queue using front and rear indices with one empty slot?",
                "options": ["(rear + 1) % capacity == front", "rear == -1", "front == rear + 1 without modulo", "front == -1"],
                "answer": "(rear + 1) % capacity == front",
                "explanation": "The queue is full when the next rear position would reach the front."
            },
            {
                "difficulty": "medium",
                "text": "What is the time complexity of enqueue in a circular queue implemented using an array?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "Insertion requires updating the rear index and storing the element."
            },
            {
                "difficulty": "medium",
                "text": "What happens when the rear index reaches the last array position and another insertion is allowed?",
                "options": ["The rear index wraps to the beginning", "The queue changes into a stack", "The array is automatically sorted", "The front pointer is deleted"],
                "answer": "The rear index wraps to the beginning",
                "explanation": "Circular indexing allows the rear pointer to return to the first available position."
            },
            {
                "difficulty": "high",
                "text": "A circular queue has capacity 6 and rear is at index 5. What is the next rear index after one successful enqueue?",
                "options": ["0", "1", "5", "6"],
                "answer": "0",
                "explanation": "The next index is (5 + 1) % 6, which equals zero."
            },
            {
                "difficulty": "high",
                "text": "Why is modulo used when updating indices in a circular queue?",
                "options": ["To make the index wrap around within the array capacity", "To sort the queue elements", "To increase the array size", "To remove the front element"],
                "answer": "To make the index wrap around within the array capacity",
                "explanation": "Modulo keeps the index within valid array positions by wrapping it to zero."
            },
            {
                "difficulty": "high",
                "text": "What is a common application of a circular queue?",
                "options": ["Round-robin CPU scheduling", "Recursive function calls", "Binary tree searching", "Expression parsing using LIFO"],
                "answer": "Round-robin CPU scheduling",
                "explanation": "A circular queue supports repeated rotation through processes in round-robin scheduling."
            },
            {
                "difficulty": "high",
                "text": "In an array-based circular queue that tracks the number of stored elements, when is the queue full?",
                "options": ["When count equals capacity", "When count equals zero", "When front equals -1 only", "When rear equals zero only"],
                "answer": "When count equals capacity",
                "explanation": "The queue is full when the number of stored elements reaches its total capacity."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of dequeue in an array-based circular queue?",
                "options": ["O(1)", "O(n)", "O(log n)", "O(n squared)"],
                "answer": "O(1)",
                "explanation": "Dequeue removes the front element and advances the front index using circular indexing."
            }
        ],
                "Binary Trees": [
            {
                "difficulty": "low",
                "text": "What is a binary tree?",
                "options": ["A tree in which each node has at most two children", "A tree in which each node has exactly three children", "A linear list of elements", "A graph without nodes"],
                "answer": "A tree in which each node has at most two children",
                "explanation": "A binary tree allows each node to have at most a left child and a right child."
            },
            {
                "difficulty": "low",
                "text": "What is the topmost node of a binary tree called?",
                "options": ["Root", "Leaf", "Parent", "Sibling"],
                "answer": "Root",
                "explanation": "The root is the starting node of a tree."
            },
            {
                "difficulty": "low",
                "text": "What is a node with no children called?",
                "options": ["Leaf node", "Root node", "Parent node", "Internal node"],
                "answer": "Leaf node",
                "explanation": "A leaf node has no child nodes."
            },
            {
                "difficulty": "low",
                "text": "What are the two possible children of a binary tree node called?",
                "options": ["Left and right children", "Front and rear children", "Top and bottom children", "First and last children"],
                "answer": "Left and right children",
                "explanation": "A binary tree node can have a left child and a right child."
            },
            {
                "difficulty": "low",
                "text": "What is the maximum number of children a binary tree node can have?",
                "options": ["2", "1", "3", "4"],
                "answer": "2",
                "explanation": "A binary tree node can have no more than two children."
            },
            {
                "difficulty": "medium",
                "text": "What is the maximum number of nodes at level 2 in a binary tree when the root is at level 0?",
                "options": ["4", "2", "8", "1"],
                "answer": "4",
                "explanation": "The maximum number of nodes at level L is 2 raised to the power L."
            },
            {
                "difficulty": "medium",
                "text": "What is the maximum number of nodes in a binary tree of height 2 when height counts edges?",
                "options": ["7", "4", "8", "3"],
                "answer": "7",
                "explanation": "A full binary tree with height 2 can contain 1 + 2 + 4 = 7 nodes."
            },
            {
                "difficulty": "medium",
                "text": "Which traversal visits the root node before its left and right subtrees?",
                "options": ["Preorder", "Inorder", "Postorder", "Level order"],
                "answer": "Preorder",
                "explanation": "Preorder traversal follows Root, Left, Right."
            },
            {
                "difficulty": "medium",
                "text": "Which traversal visits the left subtree, root, and then right subtree?",
                "options": ["Inorder", "Preorder", "Postorder", "Level order"],
                "answer": "Inorder",
                "explanation": "Inorder traversal follows Left, Root, Right."
            },
            {
                "difficulty": "medium",
                "text": "Which data structure is commonly used for level-order traversal of a binary tree?",
                "options": ["Queue", "Stack only", "Hash table", "Linked list sorting"],
                "answer": "Queue",
                "explanation": "A queue processes nodes level by level in breadth-first order."
            },
            {
                "difficulty": "high",
                "text": "In a binary tree, what is the maximum number of nodes at level 4 when the root is at level 0?",
                "options": ["16", "8", "32", "4"],
                "answer": "16",
                "explanation": "The maximum number of nodes at level 4 is 2^4, which equals 16."
            },
            {
                "difficulty": "high",
                "text": "How many edges are present in a tree containing 12 nodes?",
                "options": ["11", "12", "10", "24"],
                "answer": "11",
                "explanation": "A tree with n nodes always contains n - 1 edges."
            },
            {
                "difficulty": "high",
                "text": "Which traversal is useful for deleting all nodes of a binary tree?",
                "options": ["Postorder", "Preorder", "Inorder", "Level order only"],
                "answer": "Postorder",
                "explanation": "Postorder processes children before the parent, allowing subtrees to be deleted safely."
            },
            {
                "difficulty": "high",
                "text": "What is the maximum number of nodes in a binary tree with height h when height counts edges?",
                "options": ["2^(h+1) - 1", "2^h", "h + 1", "h squared"],
                "answer": "2^(h+1) - 1",
                "explanation": "A full binary tree has at most 1 + 2 + 4 and so on through level h nodes."
            },
            {
                "difficulty": "high",
                "text": "Which statement describes a full binary tree?",
                "options": ["Every node has either zero or two children", "Every node has exactly one child", "Every level must contain one node", "All nodes must be leaf nodes"],
                "answer": "Every node has either zero or two children",
                "explanation": "In a full binary tree, each node has either no children or exactly two children."
            }
        ],
                "Binary Search Trees": [
            {
                "difficulty": "low",
                "text": "What is a Binary Search Tree (BST)?",
                "options": ["A binary tree where left values are smaller and right values are larger than the node", "A tree where every node has three children", "A linear data structure", "A tree with random values only"],
                "answer": "A binary tree where left values are smaller and right values are larger than the node",
                "explanation": "A BST follows an ordering rule that places smaller values on the left and larger values on the right."
            },
            {
                "difficulty": "low",
                "text": "Where are values smaller than a BST node generally stored?",
                "options": ["Left subtree", "Right subtree", "Root only", "Outside the tree"],
                "answer": "Left subtree",
                "explanation": "Smaller values are stored in the left subtree of a BST node."
            },
            {
                "difficulty": "low",
                "text": "Where are values larger than a BST node generally stored?",
                "options": ["Right subtree", "Left subtree", "Root only", "Outside the tree"],
                "answer": "Right subtree",
                "explanation": "Larger values are stored in the right subtree of a BST node."
            },
            {
                "difficulty": "low",
                "text": "Which traversal of a BST produces values in sorted order?",
                "options": ["Inorder", "Preorder", "Postorder", "Random traversal"],
                "answer": "Inorder",
                "explanation": "Inorder traversal visits the left subtree, root, and right subtree, producing sorted values in a BST."
            },
            {
                "difficulty": "low",
                "text": "What is the root node of a BST?",
                "options": ["The topmost node", "The smallest leaf only", "The last inserted node always", "The node with no parent and no children"],
                "answer": "The topmost node",
                "explanation": "The root is the topmost node from which the BST begins."
            },
            {
                "difficulty": "medium",
                "text": "What is the average search time complexity in a reasonably balanced BST?",
                "options": ["O(log n)", "O(n squared)", "O(1) always", "O(n log n)"],
                "answer": "O(log n)",
                "explanation": "A balanced BST reduces the search area at each level, giving logarithmic average search time."
            },
            {
                "difficulty": "medium",
                "text": "What is the worst-case search time complexity of an unbalanced BST?",
                "options": ["O(n)", "O(log n)", "O(1)", "O(n squared)"],
                "answer": "O(n)",
                "explanation": "An unbalanced BST can become similar to a linked list, requiring a linear search."
            },
            {
                "difficulty": "medium",
                "text": "Which value is the smallest in a non-empty BST?",
                "options": ["The leftmost node", "The rightmost node", "The root always", "The deepest right node"],
                "answer": "The leftmost node",
                "explanation": "Following left child links leads to the smallest value in a BST."
            },
            {
                "difficulty": "medium",
                "text": "Which value is the largest in a non-empty BST?",
                "options": ["The rightmost node", "The leftmost node", "The root always", "The first inserted node"],
                "answer": "The rightmost node",
                "explanation": "Following right child links leads to the largest value in a BST."
            },
            {
                "difficulty": "medium",
                "text": "When searching a BST, what happens if the target is smaller than the current node?",
                "options": ["Search continues in the left subtree", "Search continues in the right subtree", "The current node is deleted", "The tree is sorted again"],
                "answer": "Search continues in the left subtree",
                "explanation": "The BST ordering property places smaller values in the left subtree."
            },
            {
                "difficulty": "high",
                "text": "What is the inorder traversal of a BST containing 40 as root, 20 as its left child, and 60 as its right child?",
                "options": ["20, 40, 60", "40, 20, 60", "60, 40, 20", "20, 60, 40"],
                "answer": "20, 40, 60",
                "explanation": "Inorder traversal visits the left child, root, and right child."
            },
            {
                "difficulty": "high",
                "text": "Which node replaces a BST node with two children in a common deletion method?",
                "options": ["Its inorder successor or inorder predecessor", "Any random node", "The root in every case", "The first leaf found"],
                "answer": "Its inorder successor or inorder predecessor",
                "explanation": "The inorder successor or predecessor preserves the BST ordering property after deletion."
            },
            {
                "difficulty": "high",
                "text": "What happens when values are inserted into a BST in strictly increasing order without balancing?",
                "options": ["The tree can become skewed to the right", "The tree always becomes perfectly balanced", "All values become root nodes", "The tree becomes a circular list"],
                "answer": "The tree can become skewed to the right",
                "explanation": "Each new larger value becomes the right child of the previous node, creating a skewed tree."
            },
            {
                "difficulty": "high",
                "text": "Which operation can take O(n) time in a highly skewed BST?",
                "options": ["Searching for a value", "Reading the root pointer", "Checking whether the tree is empty", "Accessing a stored root reference"],
                "answer": "Searching for a value",
                "explanation": "A highly skewed BST may require visiting many nodes during a search."
            },
            {
                "difficulty": "high",
                "text": "What is the main purpose of balancing a BST?",
                "options": ["To keep its height small and operations efficient", "To store only even numbers", "To remove all leaf nodes", "To make every node have three children"],
                "answer": "To keep its height small and operations efficient",
                "explanation": "Balancing prevents the tree from becoming highly skewed and helps maintain logarithmic operation times."
            }
        ],
                "Tree Traversals": [
            {
                "difficulty": "low",
                "text": "What is tree traversal?",
                "options": ["Visiting every node of a tree in a specific order", "Deleting every node", "Sorting an array", "Creating a linked list"],
                "answer": "Visiting every node of a tree in a specific order",
                "explanation": "Tree traversal is the process of visiting all nodes in a defined sequence."
            },
            {
                "difficulty": "low",
                "text": "Which traversal visits the root node first?",
                "options": ["Preorder", "Inorder", "Postorder", "Level order"],
                "answer": "Preorder",
                "explanation": "Preorder traversal visits the root before its left and right subtrees."
            },
            {
                "difficulty": "low",
                "text": "Which traversal visits the root node between the left and right subtrees?",
                "options": ["Inorder", "Preorder", "Postorder", "Level order"],
                "answer": "Inorder",
                "explanation": "Inorder traversal follows Left, Root, Right."
            },
            {
                "difficulty": "low",
                "text": "Which traversal visits the root node last?",
                "options": ["Postorder", "Preorder", "Inorder", "Level order"],
                "answer": "Postorder",
                "explanation": "Postorder traversal follows Left, Right, Root."
            },
            {
                "difficulty": "low",
                "text": "Which traversal visits nodes level by level?",
                "options": ["Level order", "Preorder", "Inorder", "Postorder"],
                "answer": "Level order",
                "explanation": "Level-order traversal visits all nodes at one level before moving to the next."
            },
            {
                "difficulty": "medium",
                "text": "Which data structure is commonly used for level-order traversal?",
                "options": ["Queue", "Stack", "Heap", "Hash table"],
                "answer": "Queue",
                "explanation": "A queue processes nodes in the order they are discovered, enabling level-order traversal."
            },
            {
                "difficulty": "medium",
                "text": "Which data structure is commonly used to implement iterative depth-first tree traversal?",
                "options": ["Stack", "Queue", "Circular queue only", "Hash table only"],
                "answer": "Stack",
                "explanation": "A stack stores nodes whose subtrees still need to be visited."
            },
            {
                "difficulty": "medium",
                "text": "What is the preorder traversal sequence for a tree with root A, left child B, and right child C?",
                "options": ["A, B, C", "B, A, C", "B, C, A", "C, A, B"],
                "answer": "A, B, C",
                "explanation": "Preorder visits the root first, followed by the left and right children."
            },
            {
                "difficulty": "medium",
                "text": "What is the inorder traversal sequence for a tree with root A, left child B, and right child C?",
                "options": ["B, A, C", "A, B, C", "C, A, B", "B, C, A"],
                "answer": "B, A, C",
                "explanation": "Inorder visits the left child, root, and right child."
            },
            {
                "difficulty": "medium",
                "text": "What is the postorder traversal sequence for a tree with root A, left child B, and right child C?",
                "options": ["B, C, A", "A, B, C", "B, A, C", "C, A, B"],
                "answer": "B, C, A",
                "explanation": "Postorder visits both children before visiting the root."
            },
            {
                "difficulty": "high",
                "text": "Which traversal is most suitable for copying a tree structure?",
                "options": ["Preorder", "Postorder", "Level order only", "Random order"],
                "answer": "Preorder",
                "explanation": "Preorder visits each parent before its children, allowing a copy to create nodes before their subtrees."
            },
            {
                "difficulty": "high",
                "text": "Which traversal is commonly used to delete a tree safely?",
                "options": ["Postorder", "Preorder", "Inorder", "Level order only"],
                "answer": "Postorder",
                "explanation": "Postorder visits children before their parent, so child nodes can be deleted before the parent."
            },
            {
                "difficulty": "high",
                "text": "What is the time complexity of visiting every node in a tree with n nodes?",
                "options": ["O(n)", "O(1)", "O(log n)", "O(n squared)"],
                "answer": "O(n)",
                "explanation": "Every node is visited exactly once during a complete traversal."
            },
            {
                "difficulty": "high",
                "text": "What is the preorder traversal of a tree where A is the root, B and C are its children, and D is the left child of B?",
                "options": ["A, B, D, C", "D, B, C, A", "D, B, A, C", "B, D, A, C"],
                "answer": "A, B, D, C",
                "explanation": "Preorder visits A, then the left subtree B and D, and finally the right subtree C."
            },
            {
                "difficulty": "high",
                "text": "Which traversal of a binary search tree produces values in ascending order?",
                "options": ["Inorder", "Preorder", "Postorder", "Level order"],
                "answer": "Inorder",
                "explanation": "Inorder traversal visits the left subtree, root, and right subtree, producing ascending values in a BST."
            }
        ]
    },
    
    "Database Management Systems": {
        "Database Concepts": [
            {"difficulty": "low", "text": "What is a database?", "options": ["An organized collection of related data", "A programming language", "An operating system", "A computer network"], "answer": "An organized collection of related data", "explanation": "A database stores related information in an organized manner."},
            {"difficulty": "low", "text": "What does DBMS stand for?", "options": ["Database Management System", "Data Backup Management Software", "Digital Base Memory System", "Database Machine Service"], "answer": "Database Management System", "explanation": "A DBMS is software used to create, manage, and access databases."},
            {"difficulty": "low", "text": "Which of these is a DBMS?", "options": ["MySQL", "HTML", "CSS", "Windows Explorer"], "answer": "MySQL", "explanation": "MySQL is software used to manage relational databases."},
            {"difficulty": "low", "text": "What is the main purpose of a database?", "options": ["To store and organize data", "To design hardware", "To create animations", "To increase screen brightness"], "answer": "To store and organize data", "explanation": "Databases help store, organize, retrieve, and manage information."},
            {"difficulty": "low", "text": "What is a field in a database table?", "options": ["A column representing an attribute", "A complete database", "A collection of tables", "A network connection"], "answer": "A column representing an attribute", "explanation": "A field represents one attribute or data item in a table."},
            {"difficulty": "medium", "text": "What is a record in a relational database?", "options": ["A complete row of related fields", "A database program", "A single column name", "A network connection"], "answer": "A complete row of related fields", "explanation": "A record contains related field values in one row."},
            {"difficulty": "medium", "text": "What is data redundancy?", "options": ["Unnecessary duplication of data", "Complete removal of data", "Data encryption", "Data sorting"], "answer": "Unnecessary duplication of data", "explanation": "Redundancy occurs when the same information is stored unnecessarily in multiple places."},
            {"difficulty": "medium", "text": "Which feature helps prevent unauthorized database access?", "options": ["Access control", "Data sorting", "File compression", "Data formatting"], "answer": "Access control", "explanation": "Access control restricts database operations to authorized users."},
            {"difficulty": "medium", "text": "What is data integrity?", "options": ["Accuracy and consistency of data", "Duplication of every record", "Deleting unused tables", "Increasing database size"], "answer": "Accuracy and consistency of data", "explanation": "Data integrity ensures stored information remains accurate and consistent."},
            {"difficulty": "medium", "text": "Which component organizes relational data into rows and columns?", "options": ["Table", "Compiler", "Operating system", "Router"], "answer": "Table", "explanation": "A relational database table stores related data using rows and columns."},
            {"difficulty": "high", "text": "Why is a DBMS preferred over a traditional file system?", "options": ["It provides controlled sharing, security, and reduced redundancy", "It removes all storage devices", "It stores only multimedia files", "It prevents data retrieval"], "answer": "It provides controlled sharing, security, and reduced redundancy", "explanation": "A DBMS provides centralized management, access control, and consistency."},
            {"difficulty": "high", "text": "A college stores student addresses in multiple files, causing inconsistencies. Which DBMS benefit helps?", "options": ["Reduced redundancy and improved consistency", "Increased duplication", "Slower retrieval", "Removal of security"], "answer": "Reduced redundancy and improved consistency", "explanation": "Centralized database management reduces duplicate data and improves consistency."},
            {"difficulty": "high", "text": "Which concept defines the logical structure of a database?", "options": ["Database schema", "Database backup", "Data encryption", "Query execution"], "answer": "Database schema", "explanation": "A schema defines tables, attributes, relationships, and constraints."},
            {"difficulty": "high", "text": "What is metadata?", "options": ["Data that describes other data", "Duplicate customer records", "Deleted entries", "A database password"], "answer": "Data that describes other data", "explanation": "Metadata describes information such as table names, column types, and constraints."},
            {"difficulty": "high", "text": "Which DBMS facility helps restore information after a system failure?", "options": ["Backup and recovery", "Data sorting", "Table formatting", "Record printing"], "answer": "Backup and recovery", "explanation": "Backup and recovery facilities restore database information after failures."}
        ],

        "DBMS Architecture": [
            {"difficulty": "low", "text": "What is DBMS architecture?", "options": ["The structure of a database management system", "A programming language", "A network topology", "A sorting technique"], "answer": "The structure of a database management system", "explanation": "DBMS architecture describes how database components are organized."},
            {"difficulty": "low", "text": "How many levels are in the three-schema architecture?", "options": ["Three", "Two", "Four", "Five"], "answer": "Three", "explanation": "The levels are external, conceptual, and internal."},
            {"difficulty": "low", "text": "Which level describes individual user views?", "options": ["External level", "Internal level", "Physical level", "Hardware level"], "answer": "External level", "explanation": "The external level provides customized views for different users."},
            {"difficulty": "low", "text": "Which level describes the complete logical database structure?", "options": ["Conceptual level", "External level", "Internal level", "Hardware level"], "answer": "Conceptual level", "explanation": "The conceptual level describes the overall logical structure."},
            {"difficulty": "low", "text": "Which level describes physical data storage?", "options": ["Internal level", "External level", "Conceptual level", "User level"], "answer": "Internal level", "explanation": "The internal level explains how data is physically stored."},
            {"difficulty": "medium", "text": "What is the purpose of an external schema?", "options": ["To provide different views for users", "To control disk rotation", "To define storage blocks", "To manage networks"], "answer": "To provide different views for users", "explanation": "External schemas show users the information relevant to them."},
            {"difficulty": "medium", "text": "What does the conceptual schema represent?", "options": ["The overall logical design", "Physical disk sectors", "A user's screen layout", "A backup file"], "answer": "The overall logical design", "explanation": "It describes entities, relationships, and constraints."},
            {"difficulty": "medium", "text": "Which mapping connects external and conceptual levels?", "options": ["External-conceptual mapping", "Physical-network mapping", "Internal-hardware mapping", "User-storage mapping"], "answer": "External-conceptual mapping", "explanation": "It connects user views with the logical database structure."},
            {"difficulty": "medium", "text": "Which mapping connects conceptual and internal levels?", "options": ["Conceptual-internal mapping", "External-user mapping", "Network-application mapping", "Table-record mapping"], "answer": "Conceptual-internal mapping", "explanation": "It connects the logical structure with physical storage."},
            {"difficulty": "medium", "text": "In which architecture does a client communicate directly with a database server?", "options": ["Two-tier architecture", "File-only architecture", "Single-user architecture", "Three-schema architecture"], "answer": "Two-tier architecture", "explanation": "Two-tier architecture allows a client application to communicate directly with the database server."},
            {"difficulty": "high", "text": "What is the main advantage of three-tier application architecture?", "options": ["It separates presentation, application logic, and database services", "It stores all data in the interface", "It removes the database server", "It combines all functions into one screen"], "answer": "It separates presentation, application logic, and database services", "explanation": "Separating these layers improves organization and maintainability."},
            {"difficulty": "high", "text": "What is logical data independence?", "options": ["Changing the conceptual schema without changing external views", "Changing storage devices without changing file formats", "Deleting all external schemas", "Removing the DBMS"], "answer": "Changing the conceptual schema without changing external views", "explanation": "Logical data independence protects external views from conceptual schema changes."},
            {"difficulty": "high", "text": "What is physical data independence?", "options": ["Changing internal storage without changing the conceptual schema", "Changing user views without changing passwords", "Changing application colors", "Removing database tables"], "answer": "Changing internal storage without changing the conceptual schema", "explanation": "Physical data independence allows storage changes without affecting the logical structure."},
            {"difficulty": "high", "text": "A company changes its storage method while keeping applications working. Which feature supports this?", "options": ["Physical data independence", "Data duplication", "External redundancy", "Manual data entry"], "answer": "Physical data independence", "explanation": "Storage changes can be made without changing the conceptual schema."},
            {"difficulty": "high", "text": "Which layer handles business rules in a three-tier application?", "options": ["Application layer", "Presentation layer", "Database storage layer", "Physical disk layer"], "answer": "Application layer", "explanation": "The application layer processes business logic between presentation and database layers."}
        ],

        "Database Models": [
            {"difficulty": "low", "text": "What is a database model?", "options": ["A way to organize and represent data", "A programming language", "A computer processor", "A network cable"], "answer": "A way to organize and represent data", "explanation": "A database model defines how data is structured and related."},
            {"difficulty": "low", "text": "Which model stores data in tables?", "options": ["Relational model", "Hierarchical model", "Network model", "Object-only model"], "answer": "Relational model", "explanation": "The relational model organizes data into tables."},
            {"difficulty": "low", "text": "Which model organizes data in a tree-like structure?", "options": ["Hierarchical model", "Relational model", "Network model", "Flat-file model"], "answer": "Hierarchical model", "explanation": "The hierarchical model represents parent-child relationships."},
            {"difficulty": "low", "text": "Which model represents data as records connected by links?", "options": ["Network model", "Relational model", "Flat-file model", "Document model"], "answer": "Network model", "explanation": "The network model connects records through links."},
            {"difficulty": "low", "text": "In the relational model, data is stored in what?", "options": ["Tables", "Trees only", "Graphs only", "Audio files"], "answer": "Tables", "explanation": "Relational databases store data in rows and columns."},
            {"difficulty": "medium", "text": "What is a tuple in the relational model?", "options": ["A row in a table", "A database server", "A column heading", "A query language"], "answer": "A row in a table", "explanation": "A tuple represents one record in a relation."},
            {"difficulty": "medium", "text": "What is an attribute in a relation?", "options": ["A column", "A complete database", "A database user", "A transaction"], "answer": "A column", "explanation": "An attribute represents a property of an entity."},
            {"difficulty": "medium", "text": "What does a primary key identify?", "options": ["Each row uniquely", "Every database server", "A group of tables", "A query result only"], "answer": "Each row uniquely", "explanation": "A primary key uniquely identifies each record in a table."},
            {"difficulty": "medium", "text": "Which model is suitable for representing complex many-to-many record links?", "options": ["Network model", "Hierarchical model only", "Flat-file model", "Sequential file model"], "answer": "Network model", "explanation": "The network model supports records connected through multiple relationships."},
            {"difficulty": "medium", "text": "What is a foreign key?", "options": ["An attribute referencing a key in another or the same table", "A key used only for encryption", "A duplicate table", "A database password"], "answer": "An attribute referencing a key in another or the same table", "explanation": "A foreign key establishes and helps enforce relationships between tables."},
            {"difficulty": "high", "text": "A company needs flexible relationships between records, including many-to-many links. Which model supports this naturally?", "options": ["Network model", "Hierarchical model", "Flat-file model", "Sequential model"], "answer": "Network model", "explanation": "The network model supports multiple links between records."},
            {"difficulty": "high", "text": "Why can the hierarchical model be restrictive for many-to-many relationships?", "options": ["It primarily organizes records using parent-child paths", "It does not store any data", "It uses only SQL joins", "It requires every row to be duplicated"], "answer": "It primarily organizes records using parent-child paths", "explanation": "Its tree structure naturally represents one-to-many relationships rather than arbitrary many-to-many links."},
            {"difficulty": "high", "text": "Which relational concept represents a set of rows with the same attributes?", "options": ["Relation", "Transaction", "Trigger", "Index file"], "answer": "Relation", "explanation": "A relation is the mathematical foundation of a relational table."},
            {"difficulty": "high", "text": "A student table uses StudentID to uniquely identify each student. What is StudentID?", "options": ["Primary key", "Foreign key only", "View", "Trigger"], "answer": "Primary key", "explanation": "StudentID uniquely identifies each student record."},
            {"difficulty": "high", "text": "Which model is commonly used by modern relational DBMS products?", "options": ["Relational model", "Hierarchical model only", "Network model only", "File allocation model"], "answer": "Relational model", "explanation": "Modern relational DBMS products organize data using relations or tables."}
        ],

        "SQL Commands": [
            {"difficulty": "low", "text": "What does SQL stand for?", "options": ["Structured Query Language", "Simple Question Language", "System Quality Logic", "Sequential Query Link"], "answer": "Structured Query Language", "explanation": "SQL is the standard language used to manage and query relational databases."},
            {"difficulty": "low", "text": "Which SQL command retrieves data?", "options": ["SELECT", "DELETE", "DROP", "UPDATE"], "answer": "SELECT", "explanation": "SELECT retrieves records from one or more tables."},
            {"difficulty": "low", "text": "Which command adds a new row?", "options": ["INSERT", "UPDATE", "DROP", "ALTER"], "answer": "INSERT", "explanation": "INSERT adds new records to a table."},
            {"difficulty": "low", "text": "Which command modifies existing records?", "options": ["UPDATE", "SELECT", "CREATE", "GRANT"], "answer": "UPDATE", "explanation": "UPDATE changes values in existing rows."},
            {"difficulty": "low", "text": "Which command removes rows from a table?", "options": ["DELETE", "CREATE", "SELECT", "ALTER"], "answer": "DELETE", "explanation": "DELETE removes selected rows from a table."},
            {"difficulty": "medium", "text": "Which SQL command creates a new table?", "options": ["CREATE TABLE", "INSERT TABLE", "SELECT TABLE", "UPDATE TABLE"], "answer": "CREATE TABLE", "explanation": "CREATE TABLE defines a new table and its columns."},
            {"difficulty": "medium", "text": "Which clause filters rows based on a condition?", "options": ["WHERE", "ORDER BY", "GROUP BY", "DISTINCT"], "answer": "WHERE", "explanation": "WHERE selects rows that satisfy a specified condition."},
            {"difficulty": "medium", "text": "Which clause sorts query results?", "options": ["ORDER BY", "WHERE", "HAVING", "INSERT"], "answer": "ORDER BY", "explanation": "ORDER BY arranges results in ascending or descending order."},
            {"difficulty": "medium", "text": "Which command changes a table structure?", "options": ["ALTER TABLE", "SELECT", "INSERT", "COMMIT"], "answer": "ALTER TABLE", "explanation": "ALTER TABLE adds, modifies, or removes table definitions."},
            {"difficulty": "medium", "text": "Which command removes a table definition and its data?", "options": ["DROP TABLE", "DELETE", "UPDATE", "SELECT"], "answer": "DROP TABLE", "explanation": "DROP TABLE removes the table itself from the database."},
            {"difficulty": "high", "text": "Which SQL statement retrieves employees whose salary is greater than 50000?", "options": ["SELECT * FROM Employee WHERE salary > 50000;", "DELETE FROM Employee WHERE salary > 50000;", "UPDATE Employee SET salary > 50000;", "DROP Employee WHERE salary > 50000;"], "answer": "SELECT * FROM Employee WHERE salary > 50000;", "explanation": "SELECT retrieves rows and WHERE filters them by salary."},
            {"difficulty": "high", "text": "Which command removes all rows while retaining a table definition?", "options": ["TRUNCATE TABLE", "DROP TABLE", "ALTER TABLE", "CREATE TABLE"], "answer": "TRUNCATE TABLE", "explanation": "TRUNCATE removes all rows while keeping the table structure."},
            {"difficulty": "high", "text": "Which SQL command is used to give privileges to a user?", "options": ["GRANT", "REVOKE", "ROLLBACK", "TRUNCATE"], "answer": "GRANT", "explanation": "GRANT assigns database privileges to users or roles."},
            {"difficulty": "high", "text": "Which command removes previously granted privileges?", "options": ["REVOKE", "GRANT", "COMMIT", "INSERT"], "answer": "REVOKE", "explanation": "REVOKE withdraws privileges from users or roles."},
            {"difficulty": "high", "text": "Which SQL command permanently saves a transaction's changes?", "options": ["COMMIT", "ROLLBACK", "DELETE", "SELECT"], "answer": "COMMIT", "explanation": "COMMIT makes the current transaction's changes permanent."}
        ],

        "Joins": [
            {"difficulty": "low", "text": "What is a join in SQL?", "options": ["Combining rows from tables using related columns", "Deleting a database", "Creating a password", "Sorting one column"], "answer": "Combining rows from tables using related columns", "explanation": "A join retrieves related information from multiple tables."},
            {"difficulty": "low", "text": "Which join returns matching rows from both tables?", "options": ["INNER JOIN", "LEFT JOIN", "CROSS JOIN", "FULL JOIN"], "answer": "INNER JOIN", "explanation": "INNER JOIN returns rows that satisfy the join condition in both tables."},
            {"difficulty": "low", "text": "Which join preserves all rows from the left table?", "options": ["LEFT JOIN", "INNER JOIN", "CROSS JOIN", "RIGHT JOIN"], "answer": "LEFT JOIN", "explanation": "LEFT JOIN returns every left-table row and matching right-table data."},
            {"difficulty": "low", "text": "Which join returns every possible pair of rows?", "options": ["CROSS JOIN", "INNER JOIN", "LEFT JOIN", "SELF JOIN"], "answer": "CROSS JOIN", "explanation": "CROSS JOIN produces the Cartesian product of two tables."},
            {"difficulty": "low", "text": "Which join compares a table with itself?", "options": ["SELF JOIN", "CROSS JOIN", "RIGHT JOIN", "FULL JOIN"], "answer": "SELF JOIN", "explanation": "A self join uses the same table more than once with aliases."},
            {"difficulty": "medium", "text": "Which join preserves all rows from the right table?", "options": ["RIGHT JOIN", "LEFT JOIN", "INNER JOIN", "CROSS JOIN"], "answer": "RIGHT JOIN", "explanation": "RIGHT JOIN includes every row from the right table."},
            {"difficulty": "medium", "text": "What happens to unmatched left-table rows in a LEFT JOIN?", "options": ["They appear with NULL values for right-table columns", "They are always deleted", "They are ignored", "They cause an error"], "answer": "They appear with NULL values for right-table columns", "explanation": "Unmatched right-side columns are filled with NULL values."},
            {"difficulty": "medium", "text": "What is the result of joining tables without a join condition using CROSS JOIN?", "options": ["Cartesian product", "Only matching rows", "Only unmatched rows", "An empty table always"], "answer": "Cartesian product", "explanation": "Every row in one table is paired with every row in the other."},
            {"difficulty": "medium", "text": "Which join can return matched and unmatched rows from both tables?", "options": ["FULL OUTER JOIN", "INNER JOIN", "CROSS JOIN", "SELF JOIN"], "answer": "FULL OUTER JOIN", "explanation": "FULL OUTER JOIN includes matches and nonmatches from both sides."},
            {"difficulty": "medium", "text": "Why are table aliases useful in a self join?", "options": ["They distinguish the two references to the same table", "They delete duplicate rows", "They create a new database", "They remove join conditions"], "answer": "They distinguish the two references to the same table", "explanation": "Aliases identify each role played by the same table in the query."},
            {"difficulty": "high", "text": "A query must list every customer, including customers with no orders. Which join is appropriate?", "options": ["LEFT JOIN from Customer to Orders", "INNER JOIN from Customer to Orders", "CROSS JOIN", "RIGHT JOIN from Customer to Orders"], "answer": "LEFT JOIN from Customer to Orders", "explanation": "A left join preserves every customer even when no matching order exists."},
            {"difficulty": "high", "text": "Table A has 4 rows and table B has 3 rows. How many rows can their CROSS JOIN produce?", "options": ["12", "7", "4", "3"], "answer": "12", "explanation": "The Cartesian product contains 4 multiplied by 3, which equals 12 rows."},
            {"difficulty": "high", "text": "Which join is most suitable when only records with matching department IDs are required?", "options": ["INNER JOIN", "FULL OUTER JOIN", "CROSS JOIN", "LEFT JOIN without a condition"], "answer": "INNER JOIN", "explanation": "INNER JOIN returns only rows satisfying the matching department ID condition."},
            {"difficulty": "high", "text": "An employee table contains EmployeeID and ManagerID. How can manager names be retrieved from the same table?", "options": ["SELF JOIN", "CROSS JOIN only", "UNION only", "TRUNCATE"], "answer": "SELF JOIN", "explanation": "A self join matches each employee's ManagerID with another row's EmployeeID."},
            {"difficulty": "high", "text": "Which join should be selected to retain all rows from both tables, even without matches?", "options": ["FULL OUTER JOIN", "INNER JOIN", "CROSS JOIN", "SELF JOIN"], "answer": "FULL OUTER JOIN", "explanation": "FULL OUTER JOIN preserves matched and unmatched rows from both tables."}
        ],

        "Aggregate Functions": [
            {"difficulty": "low", "text": "What is an aggregate function in SQL?", "options": ["A function that calculates a result from multiple rows", "A command that creates a database", "A function that changes passwords", "A command that deletes tables"], "answer": "A function that calculates a result from multiple rows", "explanation": "Aggregate functions calculate a single result from a set of values."},
            {"difficulty": "low", "text": "Which function calculates the total of numeric values?", "options": ["SUM()", "AVG()", "MIN()", "COUNT()"], "answer": "SUM()", "explanation": "SUM() adds numeric values in a selected group."},
            {"difficulty": "low", "text": "Which function calculates an average?", "options": ["AVG()", "SUM()", "MAX()", "COUNT()"], "answer": "AVG()", "explanation": "AVG() calculates the arithmetic mean of numeric values."},
            {"difficulty": "low", "text": "Which function counts rows?", "options": ["COUNT()", "SUM()", "MIN()", "AVG()"], "answer": "COUNT()", "explanation": "COUNT() returns the number of rows or non-NULL values, depending on its argument."},
            {"difficulty": "low", "text": "Which function returns the smallest value?", "options": ["MIN()", "MAX()", "SUM()", "AVG()"], "answer": "MIN()", "explanation": "MIN() returns the minimum value in a set."},
            {"difficulty": "medium", "text": "Which function returns the largest value?", "options": ["MAX()", "MIN()", "COUNT()", "AVG()"], "answer": "MAX()", "explanation": "MAX() returns the highest value in a set."},
            {"difficulty": "medium", "text": "Which clause groups rows for aggregate calculations?", "options": ["GROUP BY", "ORDER BY", "WHERE", "DISTINCT"], "answer": "GROUP BY", "explanation": "GROUP BY forms groups of rows with matching values."},
            {"difficulty": "medium", "text": "Which clause filters groups after aggregation?", "options": ["HAVING", "WHERE", "FROM", "INSERT"], "answer": "HAVING", "explanation": "HAVING applies conditions to grouped or aggregated results."},
            {"difficulty": "medium", "text": "What does COUNT(*) count?", "options": ["All rows", "Only NULL values", "Only numeric columns", "Only duplicate rows"], "answer": "All rows", "explanation": "COUNT(*) counts rows regardless of NULL values in individual columns."},
            {"difficulty": "medium", "text": "How does AVG() generally handle NULL values?", "options": ["It ignores NULL values", "It treats NULL as zero", "It always returns NULL", "It deletes NULL rows"], "answer": "It ignores NULL values", "explanation": "AVG() calculates the average using non-NULL values."},
            {"difficulty": "high", "text": "Which query finds the average salary in each department?", "options": ["SELECT department, AVG(salary) FROM Employee GROUP BY department;", "SELECT AVG(department) FROM Employee;", "DELETE FROM Employee GROUP BY department;", "SELECT department FROM Employee ORDER BY AVG;"], "answer": "SELECT department, AVG(salary) FROM Employee GROUP BY department;", "explanation": "GROUP BY creates department groups and AVG calculates each group's average salary."},
            {"difficulty": "high", "text": "Which clause finds departments whose average salary exceeds 50000?", "options": ["HAVING AVG(salary) > 50000", "WHERE AVG(salary) > 50000", "ORDER BY AVG(salary) > 50000", "GROUP BY AVG(salary) > 50000"], "answer": "HAVING AVG(salary) > 50000", "explanation": "HAVING filters groups based on aggregate results."},
            {"difficulty": "high", "text": "A column contains values 10, 20, NULL, and 30. What does AVG(column) return?", "options": ["20", "15", "60", "NULL"], "answer": "20", "explanation": "AVG ignores NULL and calculates (10 + 20 + 30) divided by 3."},
            {"difficulty": "high", "text": "What is the difference between COUNT(*) and COUNT(column)?", "options": ["COUNT(*) counts all rows, while COUNT(column) counts non-NULL values", "Both count only NULL values", "COUNT(column) counts all rows including NULL", "COUNT(*) counts only unique values"], "answer": "COUNT(*) counts all rows, while COUNT(column) counts non-NULL values", "explanation": "COUNT(column) excludes NULL values, whereas COUNT(*) counts every row."},
            {"difficulty": "high", "text": "Which query returns the highest product price?", "options": ["SELECT MAX(price) FROM Product;", "SELECT MIN(price) FROM Product;", "SELECT SUM(price) FROM Product;", "SELECT COUNT(price) FROM Product;"], "answer": "SELECT MAX(price) FROM Product;", "explanation": "MAX() returns the greatest value in the price column."}
        ],

        "Functional Dependencies": [
            {"difficulty": "low", "text": "What is a functional dependency?", "options": ["A relationship where one attribute determines another", "A method of sorting rows", "A database backup", "A network connection"], "answer": "A relationship where one attribute determines another", "explanation": "A functional dependency states that one attribute or set of attributes determines another."},
            {"difficulty": "low", "text": "What symbol represents functional dependency?", "options": ["→", "=", "+", "#"], "answer": "→", "explanation": "The arrow indicates that the left side functionally determines the right side."},
            {"difficulty": "low", "text": "In X → Y, what is X called?", "options": ["Determinant", "Dependent only", "Tuple", "Relation"], "answer": "Determinant", "explanation": "X is the determinant because it determines Y."},
            {"difficulty": "low", "text": "In X → Y, what is Y called?", "options": ["Dependent attribute", "Primary table", "Database key only", "Schema name"], "answer": "Dependent attribute", "explanation": "Y is functionally dependent on X."},
            {"difficulty": "low", "text": "Which dependency means a non-key attribute depends on part of a composite key?", "options": ["Partial dependency", "Transitive dependency", "Multivalued dependency", "Trivial join"], "answer": "Partial dependency", "explanation": "Partial dependency occurs when a non-key attribute depends on only part of a composite candidate key."},
            {"difficulty": "medium", "text": "What is a full functional dependency?", "options": ["An attribute depends on the entire determinant", "An attribute depends on only part of a key", "An attribute depends on no other attribute", "Every column is a primary key"], "answer": "An attribute depends on the entire determinant", "explanation": "Full dependency requires the complete determinant, not a proper subset."},
            {"difficulty": "medium", "text": "What is a transitive dependency?", "options": ["A non-key attribute depends on another non-key attribute through a key", "A key depends on itself only", "A table contains no dependencies", "Every attribute is independent"], "answer": "A non-key attribute depends on another non-key attribute through a key", "explanation": "A transitive dependency occurs when a key determines one attribute that determines another."},
            {"difficulty": "medium", "text": "What is a candidate key?", "options": ["A minimal set of attributes that uniquely identifies rows", "Any non-unique column", "A column containing only NULL", "A duplicate record"], "answer": "A minimal set of attributes that uniquely identifies rows", "explanation": "A candidate key uniquely identifies tuples and has no unnecessary attribute."},
            {"difficulty": "medium", "text": "What is attribute closure used for?", "options": ["Finding all attributes determined by a set of attributes", "Deleting duplicate rows", "Sorting a table", "Backing up a database"], "answer": "Finding all attributes determined by a set of attributes", "explanation": "Attribute closure helps determine keys and test functional dependencies."},
            {"difficulty": "medium", "text": "When is a functional dependency X → Y trivial?", "options": ["When Y is a subset of X", "When X and Y are unrelated", "When X is always NULL", "When Y is a primary table"], "answer": "When Y is a subset of X", "explanation": "A dependency is trivial if its right-hand attributes are already contained in the left-hand side."},
            {"difficulty": "high", "text": "Given A → B and B → C, which dependency follows by transitivity?", "options": ["A → C", "C → A", "B → A", "C → B"], "answer": "A → C", "explanation": "The transitivity rule states that A determines C when A determines B and B determines C."},
            {"difficulty": "high", "text": "A table has key (StudentID, CourseID) and Grade depends on both attributes together. What type of dependency is this?", "options": ["Full functional dependency", "Partial dependency", "Transitive dependency", "Multivalued dependency"], "answer": "Full functional dependency", "explanation": "Grade requires the complete composite key to be determined."},
            {"difficulty": "high", "text": "A table has (StudentID, CourseID) as a key, but StudentName depends only on StudentID. What problem exists?", "options": ["Partial dependency", "Full dependency", "No dependency", "Join dependency"], "answer": "Partial dependency", "explanation": "StudentName depends on only part of the composite key."},
            {"difficulty": "high", "text": "If A → B and B → C, which attribute is transitively dependent on A through B?", "options": ["C", "A", "B only", "None"], "answer": "C", "explanation": "A determines B, and B determines C, so C is transitively determined by A."},
            {"difficulty": "high", "text": "Which property must a candidate key satisfy?", "options": ["Uniqueness and minimality", "Duplicate values and NULLs", "Only alphabetical order", "A fixed numeric format"], "answer": "Uniqueness and minimality", "explanation": "A candidate key uniquely identifies rows and contains no unnecessary attributes."}
        ],

        "First and Second Normal Forms": [
            {"difficulty": "low", "text": "What is normalization?", "options": ["Organizing tables to reduce redundancy and anomalies", "Increasing duplicate data", "Encrypting every row", "Sorting records alphabetically"], "answer": "Organizing tables to reduce redundancy and anomalies", "explanation": "Normalization structures database tables to reduce duplication and improve consistency."},
            {"difficulty": "low", "text": "What does 1NF stand for?", "options": ["First Normal Form", "First Network Function", "File Normal Format", "Final Number Form"], "answer": "First Normal Form", "explanation": "1NF is the first stage of relational database normalization."},
            {"difficulty": "low", "text": "Which condition is required for 1NF?", "options": ["Each cell contains a single atomic value", "Every table has a composite key", "All columns must be numeric", "Every table has exactly two rows"], "answer": "Each cell contains a single atomic value", "explanation": "1NF requires atomic values and no repeating groups."},
            {"difficulty": "low", "text": "What does 2NF stand for?", "options": ["Second Normal Form", "Second Network Function", "Simple Normal File", "Sequential Number Format"], "answer": "Second Normal Form", "explanation": "2NF is the second stage of normalization."},
            {"difficulty": "low", "text": "Which normal form removes partial dependencies?", "options": ["2NF", "1NF", "Unnormalized form", "None"], "answer": "2NF", "explanation": "2NF requires 1NF and eliminates partial dependencies of non-prime attributes on candidate keys."},
            {"difficulty": "medium", "text": "What is an atomic value?", "options": ["A value treated as indivisible in its column", "A list of values in one cell", "A duplicate table", "A database password"], "answer": "A value treated as indivisible in its column", "explanation": "An atomic value is stored as one value rather than a repeating collection."},
            {"difficulty": "medium", "text": "Can a table with a single-attribute candidate key have a partial dependency on that key?", "options": ["No, not on a proper subset of that key", "Yes, always", "Only when it has NULL values", "Only when it has two rows"], "answer": "No, not on a proper subset of that key", "explanation": "A single-attribute key has no nonempty proper subset that could determine a partial dependency."},
            {"difficulty": "medium", "text": "Which problem can repeating groups cause?", "options": ["Violation of 1NF", "Automatic 3NF", "Physical data independence", "Improved atomicity"], "answer": "Violation of 1NF", "explanation": "Repeating groups violate the requirement for atomic values in 1NF."},
            {"difficulty": "medium", "text": "What must a relation satisfy to be in 2NF?", "options": ["It must be in 1NF and have no partial dependencies", "It must contain no foreign keys", "It must have only one column", "It must contain duplicate rows"], "answer": "It must be in 1NF and have no partial dependencies", "explanation": "2NF builds on 1NF and removes partial dependencies."},
            {"difficulty": "medium", "text": "Which key structure makes partial dependency possible?", "options": ["A composite candidate key", "A single non-key column", "A table name", "A database password"], "answer": "A composite candidate key", "explanation": "Partial dependency concerns dependence on a proper subset of a composite candidate key."},
            {"difficulty": "high", "text": "A table stores StudentID, CourseID, StudentName, and Grade. The key is (StudentID, CourseID), and StudentName depends only on StudentID. Which form is violated?", "options": ["2NF", "1NF only", "3NF only", "BCNF only"], "answer": "2NF", "explanation": "StudentName depends on only part of the composite key, creating a partial dependency."},
            {"difficulty": "high", "text": "A table stores phone numbers as '9876, 5432' in one cell. Which normal form is violated?", "options": ["1NF", "2NF", "3NF", "BCNF"], "answer": "1NF", "explanation": "Multiple values in one cell violate the atomic-value requirement of 1NF."},
            {"difficulty": "high", "text": "A relation is in 1NF and has a single-attribute candidate key. Assuming no other key issues, can it have a partial dependency on that key?", "options": ["No", "Yes, for every non-key attribute", "Only if it has a foreign key", "Only if it has NULL values"], "answer": "No", "explanation": "A single-attribute key has no proper subset on which a partial dependency could be based."},
            {"difficulty": "high", "text": "Which decomposition can remove a partial dependency of StudentName on StudentID from an enrollment table?", "options": ["Create a Student table keyed by StudentID and keep enrollment data separately", "Duplicate StudentName in every unrelated table", "Merge all columns into one field", "Remove the candidate key"], "answer": "Create a Student table keyed by StudentID and keep enrollment data separately", "explanation": "Separating student details from enrollment data removes the partial dependency."},
            {"difficulty": "high", "text": "What is a major goal of converting a table from 1NF to 2NF?", "options": ["Removing partial dependencies", "Removing all foreign keys", "Making every column numeric", "Removing all candidate keys"], "answer": "Removing partial dependencies", "explanation": "2NF removes partial dependencies while retaining 1NF requirements."}
        ],

        "Third Normal Form": [
            {"difficulty": "low", "text": "What does 3NF stand for?", "options": ["Third Normal Form", "Third Network Function", "Three Number Format", "Third New File"], "answer": "Third Normal Form", "explanation": "3NF is the third stage of relational database normalization."},
            {"difficulty": "low", "text": "Which dependency does 3NF aim to remove?", "options": ["Transitive dependency of non-key attributes", "All primary keys", "All foreign keys", "Every functional dependency"], "answer": "Transitive dependency of non-key attributes", "explanation": "3NF reduces transitive dependencies of non-prime attributes on candidate keys."},
            {"difficulty": "low", "text": "What must a relation satisfy before reaching 3NF?", "options": ["2NF", "No normal form", "Only 1NF in all cases", "BCNF"], "answer": "2NF", "explanation": "The usual progression to 3NF requires a relation to be in 2NF first."},
            {"difficulty": "low", "text": "What is a transitive dependency?", "options": ["A key determines an attribute that determines another attribute", "An attribute depends only on itself", "A table has no keys", "A row contains atomic values"], "answer": "A key determines an attribute that determines another attribute", "explanation": "A transitive dependency passes through an intermediate attribute."},
            {"difficulty": "low", "text": "Which normal form is stricter than 2NF?", "options": ["3NF", "1NF", "Unnormalized form", "None"], "answer": "3NF", "explanation": "3NF adds conditions to those already required by 2NF."},
            {"difficulty": "medium", "text": "Which statement is a common formal condition for 3NF?", "options": ["For every nontrivial X → A, X is a superkey or A is prime", "Every table must have exactly one column", "All attributes must be numeric", "No table can contain foreign keys"], "answer": "For every nontrivial X → A, X is a superkey or A is prime", "explanation": "This formal condition defines 3NF using superkeys and prime attributes."},
            {"difficulty": "medium", "text": "What is a prime attribute?", "options": ["An attribute that belongs to at least one candidate key", "An attribute that is always numeric", "An attribute containing NULL", "An attribute used only for sorting"], "answer": "An attribute that belongs to at least one candidate key", "explanation": "Prime attributes participate in at least one candidate key."},
            {"difficulty": "medium", "text": "Which type of anomaly can normalization help reduce?", "options": ["Update anomaly", "Display brightness anomaly", "Network cable anomaly", "Processor temperature anomaly"], "answer": "Update anomaly", "explanation": "Normalization reduces inconsistent updates caused by redundant data."},
            {"difficulty": "medium", "text": "A relation has StudentID → DepartmentID and DepartmentID → DepartmentName. What dependency exists?", "options": ["Transitive dependency from StudentID to DepartmentName", "Partial dependency only", "No dependency", "Multivalued dependency"], "answer": "Transitive dependency from StudentID to DepartmentName", "explanation": "StudentID determines DepartmentID, which determines DepartmentName."},
            {"difficulty": "medium", "text": "Which design can remove a transitive dependency involving DepartmentName?", "options": ["Store department details in a separate Department table", "Repeat DepartmentName in every unrelated table", "Remove all primary keys", "Combine every value into one column"], "answer": "Store department details in a separate Department table", "explanation": "A separate Department table stores department information according to its determinant."},
            {"difficulty": "high", "text": "A relation has StudentID as its key, DepartmentID determined by StudentID, and DepartmentName determined by DepartmentID. Which form is likely violated?", "options": ["3NF", "1NF", "2NF only", "No normal form"], "answer": "3NF", "explanation": "DepartmentName depends transitively on StudentID through DepartmentID."},
            {"difficulty": "high", "text": "Which decomposition addresses StudentID → DepartmentID → DepartmentName?", "options": ["Separate Student and Department relations", "Remove StudentID", "Store all attributes in one text field", "Duplicate DepartmentID values randomly"], "answer": "Separate Student and Department relations", "explanation": "Separating department details removes the transitive dependency from the student relation."},
            {"difficulty": "high", "text": "Can a relation in 3NF contain a functional dependency whose determinant is not a superkey?", "options": ["Yes, if the dependent attribute is prime", "No, never", "Only if there is no candidate key", "Only if all values are NULL"], "answer": "Yes, if the dependent attribute is prime", "explanation": "The 3NF condition allows a prime attribute on the right side when the determinant is not a superkey."},
            {"difficulty": "high", "text": "Which statement best describes the difference between 2NF and 3NF?", "options": ["2NF removes partial dependencies, while 3NF also addresses transitive dependencies", "2NF removes transitive dependencies, while 3NF removes tables", "Both forms have no conditions", "3NF allows repeating groups"], "answer": "2NF removes partial dependencies, while 3NF also addresses transitive dependencies", "explanation": "2NF addresses partial dependencies; 3NF further addresses transitive dependencies."},
            {"difficulty": "high", "text": "What is a key benefit of converting a relation to 3NF?", "options": ["Reduced redundancy and fewer modification anomalies", "Guaranteed faster performance for every query", "Removal of all relationships", "Elimination of every foreign key"], "answer": "Reduced redundancy and fewer modification anomalies", "explanation": "3NF improves data organization and helps reduce update, insertion, and deletion anomalies."}
        ],

        "ACID Properties": [
            {"difficulty": "low", "text": "What does ACID stand for?", "options": ["Atomicity, Consistency, Isolation, Durability", "Accuracy, Control, Indexing, Data", "Access, Coding, Integration, Design", "Atomicity, Capacity, Internet, Dependency"], "answer": "Atomicity, Consistency, Isolation, Durability", "explanation": "ACID describes four important properties of reliable database transactions."},
            {"difficulty": "low", "text": "Which ACID property means all operations happen or none happen?", "options": ["Atomicity", "Consistency", "Isolation", "Durability"], "answer": "Atomicity", "explanation": "Atomicity treats a transaction as one indivisible unit."},
            {"difficulty": "low", "text": "Which property ensures database rules remain valid after a transaction?", "options": ["Consistency", "Atomicity", "Isolation", "Durability"], "answer": "Consistency", "explanation": "Consistency ensures a transaction preserves database constraints."},
            {"difficulty": "low", "text": "Which property protects concurrent transactions from interfering incorrectly?", "options": ["Isolation", "Durability", "Atomicity", "Consistency"], "answer": "Isolation", "explanation": "Isolation controls how concurrent transactions interact."},
            {"difficulty": "low", "text": "Which property ensures committed changes survive a failure?", "options": ["Durability", "Atomicity", "Isolation", "Consistency"], "answer": "Durability", "explanation": "Durability ensures committed changes persist."},
            {"difficulty": "medium", "text": "A bank transfer debits one account but fails before crediting another. Which property prevents a partial transfer?", "options": ["Atomicity", "Isolation", "Durability", "Consistency only"], "answer": "Atomicity", "explanation": "Atomicity ensures both transfer operations succeed together or are rolled back."},
            {"difficulty": "medium", "text": "A transaction must not violate a CHECK constraint. Which property ensures this?", "options": ["Consistency", "Durability", "Isolation", "Atomicity"], "answer": "Consistency", "explanation": "Consistency requires transactions to preserve database constraints."},
            {"difficulty": "medium", "text": "Two transactions should behave as though they were executed separately. Which property is relevant?", "options": ["Isolation", "Atomicity", "Durability", "Consistency"], "answer": "Isolation", "explanation": "Isolation aims to prevent concurrent transactions from producing invalid interference."},
            {"difficulty": "medium", "text": "A committed transaction remains saved after a power failure. Which property is demonstrated?", "options": ["Durability", "Isolation", "Atomicity", "Consistency"], "answer": "Durability", "explanation": "Durability preserves committed changes despite system failures."},
            {"difficulty": "medium", "text": "Which command commonly ends a transaction successfully and makes its changes permanent?", "options": ["COMMIT", "ROLLBACK", "SELECT", "DROP"], "answer": "COMMIT", "explanation": "COMMIT confirms the transaction and makes its changes permanent."},
            {"difficulty": "high", "text": "A transaction updates two related tables. The system crashes after the first update but before the second. Which ACID property requires undoing the incomplete transaction?", "options": ["Atomicity", "Isolation", "Durability", "Consistency"], "answer": "Atomicity", "explanation": "Atomicity prevents an incomplete transaction from leaving partial changes."},
            {"difficulty": "high", "text": "A committed payment must remain recorded after a server restart. Which mechanism supports the relevant ACID property?", "options": ["Persistent transaction logging and recovery", "Removing all indexes", "Disabling constraints", "Using temporary variables only"], "answer": "Persistent transaction logging and recovery", "explanation": "Durable logs and recovery mechanisms help preserve committed changes."},
            {"difficulty": "high", "text": "Two transactions read and modify shared data. Which ACID property is concerned with preventing incorrect interference?", "options": ["Isolation", "Durability", "Atomicity", "Consistency"], "answer": "Isolation", "explanation": "Isolation controls concurrent execution so transactions do not interfere in invalid ways."},
            {"difficulty": "high", "text": "A transaction changes an account balance but violates a rule that the balance cannot be negative. Which ACID property is affected?", "options": ["Consistency", "Durability", "Isolation", "Atomicity"], "answer": "Consistency", "explanation": "Consistency requires database constraints to remain satisfied."},
            {"difficulty": "high", "text": "Which ACID property is most directly supported by writing committed changes to stable storage?", "options": ["Durability", "Isolation", "Atomicity", "Consistency"], "answer": "Durability", "explanation": "Stable storage and recovery records help preserve committed transactions."}
        ],

        "Transaction States": [
            {"difficulty": "low", "text": "What is a database transaction?", "options": ["A logical unit of database work", "A database table name", "A network cable", "A programming language"], "answer": "A logical unit of database work", "explanation": "A transaction is a sequence of operations treated as one unit."},
            {"difficulty": "low", "text": "Which state indicates that a transaction is currently executing?", "options": ["Active", "Failed", "Aborted", "Committed"], "answer": "Active", "explanation": "An active transaction is performing its operations."},
            {"difficulty": "low", "text": "Which state indicates that all transaction operations have finished but commit is not yet confirmed?", "options": ["Partially committed", "Failed", "Aborted", "Terminated"], "answer": "Partially committed", "explanation": "A partially committed transaction has executed its final statement but is not yet fully committed."},
            {"difficulty": "low", "text": "Which state indicates that a transaction cannot continue normally?", "options": ["Failed", "Active", "Committed", "Partially committed"], "answer": "Failed", "explanation": "A failed transaction cannot proceed because an error or failure occurred."},
            {"difficulty": "low", "text": "Which state indicates successful completion?", "options": ["Committed", "Failed", "Aborted", "Active"], "answer": "Committed", "explanation": "A committed transaction has completed successfully."},
            {"difficulty": "medium", "text": "What happens in the aborted state?", "options": ["The transaction's effects are rolled back", "All changes are permanently saved", "The transaction begins executing", "The database is deleted"], "answer": "The transaction's effects are rolled back", "explanation": "Aborting reverses the transaction's incomplete effects."},
            {"difficulty": "medium", "text": "What is the terminated state?", "options": ["The transaction has left the system", "The transaction is waiting for input", "The transaction is being created", "The transaction is always active"], "answer": "The transaction has left the system", "explanation": "A transaction reaches termination after completing its processing."},
            {"difficulty": "medium", "text": "Which command is commonly used to undo uncommitted transaction changes?", "options": ["ROLLBACK", "COMMIT", "GRANT", "SELECT"], "answer": "ROLLBACK", "explanation": "ROLLBACK reverses uncommitted changes in a transaction."},
            {"difficulty": "medium", "text": "What can cause a transaction to enter the failed state?", "options": ["A system error or constraint violation", "Successful COMMIT", "A normal SELECT result", "A completed backup"], "answer": "A system error or constraint violation", "explanation": "Errors and constraint violations can prevent a transaction from continuing."},
            {"difficulty": "medium", "text": "After a successful commit, what normally happens to a transaction?", "options": ["It moves toward termination", "It returns to active forever", "It becomes failed", "It is automatically restarted"], "answer": "It moves toward termination", "explanation": "After committing, the transaction completes and leaves the system."},
            {"difficulty": "high", "text": "A transaction completes its final statement, but the commit record has not yet been safely written. Which state best describes it?", "options": ["Partially committed", "Committed", "Aborted", "Terminated"], "answer": "Partially committed", "explanation": "The transaction has finished its statements but has not yet reached a fully committed state."},
            {"difficulty": "high", "text": "A transaction encounters an error and its changes are undone. Which state follows the failed state?", "options": ["Aborted", "Committed", "Active", "Partially committed"], "answer": "Aborted", "explanation": "A failed transaction is rolled back and enters the aborted state."},
            {"difficulty": "high", "text": "Which sequence represents a successful transaction lifecycle?", "options": ["Active → Partially committed → Committed → Terminated", "Committed → Active → Failed → Terminated", "Aborted → Committed → Active → Failed", "Terminated → Active → Partially committed → Failed"], "answer": "Active → Partially committed → Committed → Terminated", "explanation": "A successful transaction executes, reaches partial commit, commits, and then terminates."},
            {"difficulty": "high", "text": "After a transaction is aborted, what may the system do?", "options": ["Restart it or stop it", "Always mark it committed", "Ignore all recovery", "Delete the entire database"], "answer": "Restart it or stop it", "explanation": "Depending on the failure and recovery policy, an aborted transaction may be restarted or terminated."},
            {"difficulty": "high", "text": "Why is the partially committed state important?", "options": ["The transaction's statements are complete, but commit may still fail", "It means all changes have been rolled back", "It means execution has not started", "It means the database has been deleted"], "answer": "The transaction's statements are complete, but commit may still fail", "explanation": "The transaction is not fully committed until the commit operation is safely completed."}
        ],

        "Concurrency Control": [
            {"difficulty": "low", "text": "What is concurrency control?", "options": ["Managing simultaneous database transactions", "Creating database passwords", "Deleting all records", "Sorting files"], "answer": "Managing simultaneous database transactions", "explanation": "Concurrency control coordinates transactions that execute at the same time."},
            {"difficulty": "low", "text": "What is a database lock?", "options": ["A mechanism that controls access to data", "A database backup", "A table name", "A query result"], "answer": "A mechanism that controls access to data", "explanation": "Locks regulate access to shared data during transactions."},
            {"difficulty": "low", "text": "Which lock allows multiple transactions to read the same item?", "options": ["Shared lock", "Exclusive lock", "Write-only lock", "Delete lock"], "answer": "Shared lock", "explanation": "Shared locks allow concurrent reads when no conflicting exclusive lock exists."},
            {"difficulty": "low", "text": "Which lock is used when a transaction needs to modify data?", "options": ["Exclusive lock", "Shared lock", "Read-only lock", "Display lock"], "answer": "Exclusive lock", "explanation": "An exclusive lock prevents conflicting access while data is modified."},
            {"difficulty": "low", "text": "What is a deadlock?", "options": ["Transactions waiting indefinitely for each other's resources", "A successful database backup", "A completed query", "A table with no records"], "answer": "Transactions waiting indefinitely for each other's resources", "explanation": "Deadlock occurs when transactions form a cycle of resource waiting."},
            {"difficulty": "medium", "text": "What is serializability?", "options": ["Concurrent execution equivalent to some serial order", "Executing all queries alphabetically", "Deleting transactions one by one", "Storing data in serial files"], "answer": "Concurrent execution equivalent to some serial order", "explanation": "Serializability ensures concurrent schedules produce results equivalent to a serial schedule."},
            {"difficulty": "medium", "text": "What is a lost update problem?", "options": ["One transaction overwrites another transaction's update", "A database backup is copied", "A user forgets a password", "A table is renamed"], "answer": "One transaction overwrites another transaction's update", "explanation": "A lost update occurs when a later write unintentionally replaces an earlier update."},
            {"difficulty": "medium", "text": "What is a dirty read?", "options": ["Reading data written by an uncommitted transaction", "Reading a committed value twice", "Reading an indexed column", "Reading an empty table"], "answer": "Reading data written by an uncommitted transaction", "explanation": "A dirty read occurs when a transaction reads changes that may later be rolled back."},
            {"difficulty": "medium", "text": "What does two-phase locking require?", "options": ["A growing phase for acquiring locks and a shrinking phase for releasing them", "Two database servers", "Two primary keys", "Two SELECT statements only"], "answer": "A growing phase for acquiring locks and a shrinking phase for releasing them", "explanation": "Two-phase locking separates lock acquisition from lock release."},
            {"difficulty": "medium", "text": "Which technique uses timestamps to order conflicting transactions?", "options": ["Timestamp ordering", "File compression", "Data normalization", "Table partitioning"], "answer": "Timestamp ordering", "explanation": "Timestamp ordering uses transaction timestamps to determine a valid order of conflicting operations."},
            {"difficulty": "high", "text": "Transaction T1 holds lock A and waits for B. T2 holds B and waits for A. What problem occurs?", "options": ["Deadlock", "Dirty read", "Data normalization", "Successful commit"], "answer": "Deadlock", "explanation": "Each transaction waits for a resource held by the other, creating a cycle."},
            {"difficulty": "high", "text": "Which method is commonly used to detect deadlocks?", "options": ["Wait-for graph cycle detection", "Sorting table columns", "Counting database rows", "Renaming transactions"], "answer": "Wait-for graph cycle detection", "explanation": "A cycle in a wait-for graph indicates a deadlock."},
            {"difficulty": "high", "text": "Why is strict two-phase locking useful?", "options": ["It holds exclusive locks until commit or abort and helps prevent cascading rollbacks", "It removes every database lock", "It allows all writes simultaneously", "It disables transaction recovery"], "answer": "It holds exclusive locks until commit or abort and helps prevent cascading rollbacks", "explanation": "Strict two-phase locking retains write locks until transaction completion."},
            {"difficulty": "high", "text": "A transaction reads an uncommitted balance change that is later rolled back. Which anomaly occurred?", "options": ["Dirty read", "Lost update", "Phantom read", "Deadlock"], "answer": "Dirty read", "explanation": "The transaction read a value that was not committed and was later undone."},
            {"difficulty": "high", "text": "Which property does a conflict-serializable schedule guarantee?", "options": ["It is conflict-equivalent to a serial schedule", "Every transaction runs alone", "No transaction uses locks", "All transactions must be aborted"], "answer": "It is conflict-equivalent to a serial schedule", "explanation": "Conflict serializability guarantees equivalence to a serial order based on conflicting operations."}
        ]
    },
    
    "Java Programming": {
        "Features of Java": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "Who developed Java?", ["James Gosling", "Dennis Ritchie", "Bjarne Stroustrup", "Guido van Rossum"], "James Gosling", "James Gosling led the development of Java at Sun Microsystems."),
                ("low", "Which feature allows Java programs to run on different platforms?", ["Platform independence", "Manual memory management", "Hardware dependence", "Pointer arithmetic"], "Platform independence", "Java bytecode runs on any platform with a compatible JVM."),
                ("low", "Which language is Java primarily based on in its syntax?", ["C and C++", "Python", "Assembly", "HTML"], "C and C++", "Java syntax was influenced by C and C++."),
                ("low", "Which of these is a Java feature?", ["Object-oriented programming", "Direct hardware-only execution", "No security support", "No exception handling"], "Object-oriented programming", "Java supports object-oriented programming concepts."),
                ("low", "What is the usual extension of a Java source file?", [".java", ".class", ".py", ".exe"], ".java", "Java source code is stored in files ending with .java."),
                ("medium", "What does Java bytecode provide?", ["Platform-independent instructions", "Direct CPU machine code for one processor", "Database records", "HTML formatting"], "Platform-independent instructions", "Bytecode is executed by the JVM on different platforms."),
                ("medium", "Which Java feature helps prevent many memory-related errors?", ["Automatic garbage collection", "Manual pointer arithmetic", "Global variables", "Multiple inheritance of classes"], "Automatic garbage collection", "Garbage collection automatically reclaims unreachable objects."),
                ("medium", "What does Java's robustness mainly refer to?", ["Reliable error and memory handling", "Only fast graphics", "No runtime checks", "Hardware-specific programming"], "Reliable error and memory handling", "Exception handling and memory management improve reliability."),
                ("medium", "Which feature supports Java application security?", ["Bytecode verification", "Unrestricted pointer access", "Manual memory addresses", "Disabling access control"], "Bytecode verification", "The JVM verifies bytecode before execution."),
                ("medium", "Which concept allows Java to support multiple tasks concurrently?", ["Multithreading", "Markup processing", "File compression", "Single instruction execution only"], "Multithreading", "Java supports concurrent execution using threads."),
                ("high", "Why is Java considered architecture-neutral?", ["Bytecode is not tied to a specific processor architecture", "Source code contains CPU instructions", "It runs only on Intel processors", "It requires recompilation for every operating system"], "Bytecode is not tied to a specific processor architecture", "The JVM translates or interprets bytecode for the host architecture."),
                ("high", "Which combination best explains Java portability?", ["Bytecode and JVM", "Pointers and headers", "Compiler and HTML", "Assembly and BIOS"], "Bytecode and JVM", "The JVM allows the same bytecode to run across compatible platforms."),
                ("high", "What is a key difference between Java and C++ regarding class inheritance?", ["Java classes do not support multiple inheritance of classes", "Java does not support inheritance", "C++ does not support inheritance", "Java supports only multiple class inheritance"], "Java classes do not support multiple inheritance of classes", "Java uses interfaces to support multiple-type inheritance."),
                ("high", "How does Java achieve dynamic method dispatch?", ["Runtime selection of an overridden method", "Compile-time replacement of all methods", "Manual memory allocation", "Using only static methods"], "Runtime selection of an overridden method", "The JVM selects the overridden instance method based on the actual object."),
                ("high", "Which statement about Java compilation is correct?", ["The compiler converts source code into bytecode", "The compiler directly creates HTML", "The compiler stores source code in the JVM", "The compiler converts Java into Python"], "The compiler converts source code into bytecode", "The Java compiler produces class files containing bytecode.")
            ]
        ],
        "Java Program Structure": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "Which method is the usual entry point of a Java application?", ["main()", "start()", "run()", "init()"], "main()", "The JVM starts a standard Java application by calling main()."),
                ("low", "Which keyword is used to declare a class?", ["class", "define", "struct", "object"], "class", "The class keyword declares a Java class."),
                ("low", "Which symbol ends most Java statements?", [";", ":", ".", ","], ";", "A semicolon terminates most Java statements."),
                ("low", "Which keyword is used to import a package or class?", ["import", "include", "using", "require"], "import", "The import statement makes types available by their simple names."),
                ("low", "Which method signature is commonly used as the Java entry point?", ["public static void main(String[] args)", "public void start()", "static int main()", "private main(String args)"], "public static void main(String[] args)", "This is the conventional Java application entry-point signature."),
                ("medium", "What is the purpose of the package statement?", ["To organize related classes", "To create an object", "To start a loop", "To allocate an array"], "To organize related classes", "Packages group related Java types and help organize namespaces."),
                ("medium", "Where should the package declaration appear in a Java source file?", ["Before import and type declarations", "After every method", "Inside the main method", "After the class closing brace"], "Before import and type declarations", "The package declaration, when present, appears at the beginning of the compilation unit."),
                ("medium", "What does the static keyword mean for the main method?", ["It can be called without creating an object", "It can be called only by constructors", "It returns an object", "It prevents program execution"], "It can be called without creating an object", "A static method belongs to the class rather than an instance."),
                ("medium", "What is String[] args used for in main()?", ["To receive command-line arguments", "To store class methods", "To declare a constructor", "To import packages"], "To receive command-line arguments", "The array contains arguments supplied when the program is launched."),
                ("medium", "Which statement displays text on the console?", ["System.out.println()", "Console.read()", "print.system()", "Display.text()"], "System.out.println()", "println writes text followed by a line break."),
                ("high", "Why must a public top-level class usually match its source filename?", ["Java compiler enforces the filename rule for public top-level types", "The JVM uses the filename as a variable", "All classes must have identical names", "The operating system requires it"], "Java compiler enforces the filename rule for public top-level types", "A public top-level type is normally stored in a correspondingly named source file."),
                ("high", "What happens if a Java source file has no package declaration?", ["Its classes belong to the unnamed package", "Compilation is always impossible", "It belongs to java.lang", "It automatically creates a package"], "Its classes belong to the unnamed package", "Without a package declaration, the type is in the unnamed package."),
                ("high", "Which is the correct order of common top-level elements in a Java source file?", ["Package, imports, type declarations", "Imports, methods, package", "Methods, package, imports", "Class body, package, imports"], "Package, imports, type declarations", "A package declaration precedes imports, followed by type declarations."),
                ("high", "Why is the main method declared public in a conventional Java application?", ["The launcher must be able to access it", "It makes the method return a value", "It makes the method private", "It prevents the JVM from calling it"], "The launcher must be able to access it", "The public access modifier makes the entry point accessible to the launcher."),
                ("high", "What is the role of the Java compiler?", ["To check source code and generate bytecode", "To execute SQL queries", "To design graphical interfaces automatically", "To manage network routers"], "To check source code and generate bytecode", "The Java compiler checks source code and generates class files.")
            ]
        ],
        "JVM and JDK": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What does JVM stand for?", ["Java Virtual Machine", "Java Variable Method", "Joint Virtual Module", "Java Verified Memory"], "Java Virtual Machine", "JVM stands for Java Virtual Machine."),
                ("low", "What does JDK stand for?", ["Java Development Kit", "Java Design Kernel", "Joint Data Kit", "Java Debug Key"], "Java Development Kit", "JDK is the Java Development Kit."),
                ("low", "Which component executes Java bytecode?", ["JVM", "JDK documentation", "Text editor", "Database"], "JVM", "The JVM loads and executes Java bytecode."),
                ("low", "Which tool compiles Java source code?", ["javac", "java", "javadoc", "jar"], "javac", "The javac tool compiles Java source files."),
                ("low", "Which command commonly launches a Java application?", ["java", "javac", "mkdir", "notepad"], "java", "The java launcher starts a Java application."),
                ("medium", "Which is included in a JDK?", ["Development tools and runtime components", "Only a text editor", "Only a database", "Only an operating system"], "Development tools and runtime components", "The JDK includes tools for developing Java applications and runtime components."),
                ("medium", "What is the role of the class loader?", ["To load class files into the JVM", "To compile source code", "To edit Java files", "To create database tables"], "To load class files into the JVM", "The class loader loads classes when they are needed."),
                ("medium", "What does the bytecode verifier check?", ["Whether bytecode satisfies JVM safety constraints", "Whether a monitor is connected", "Whether source code has comments", "Whether a file is compressed"], "Whether bytecode satisfies JVM safety constraints", "Verification checks bytecode structure and safety before execution."),
                ("medium", "What is JRE commonly described as?", ["Runtime environment for Java applications", "Java source editor", "Java database engine", "A programming language"], "Runtime environment for Java applications", "The JRE provides the runtime components needed to run Java applications."),
                ("medium", "What is the purpose of the garbage collector in the JVM?", ["Reclaim memory used by unreachable objects", "Compile source files", "Create packages", "Manage keyboard input"], "Reclaim memory used by unreachable objects", "Garbage collection frees heap memory occupied by unreachable objects."),
                ("high", "Which statement correctly distinguishes JDK from JVM?", ["JDK provides development tools, while JVM executes bytecode", "JVM compiles source code, while JDK only edits files", "They are exactly the same component", "JDK is an operating system"], "JDK provides development tools, while JVM executes bytecode", "The JDK is a development kit and the JVM is the bytecode execution environment."),
                ("high", "What is the purpose of the JIT compiler in many JVM implementations?", ["To compile frequently executed bytecode into native machine code", "To convert Java into HTML", "To create source comments", "To remove all class files"], "To compile frequently executed bytecode into native machine code", "Just-in-time compilation can improve performance by compiling hot code."),
                ("high", "Which JVM memory area stores objects and arrays?", ["Heap", "Java stack only", "Program counter register", "Method parameter list"], "Heap", "Objects and arrays are allocated in the JVM heap."),
                ("high", "What does the JVM stack primarily store for each thread?", ["Method frames and local variables", "All Java source files", "Database tables", "Network packets"], "Method frames and local variables", "Each thread has a stack containing method invocation frames."),
                ("high", "Why can the same Java bytecode run on different operating systems?", ["Each platform provides a compatible JVM implementation", "Bytecode is already native to every CPU", "Java ignores the operating system", "The JDK removes platform differences from hardware"], "Each platform provides a compatible JVM implementation", "A platform-specific JVM executes the portable bytecode.")
            ]
        ],
        "Classes": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is a class in Java?", ["A blueprint for creating objects", "A running program only", "A type of loop", "A package manager"], "A blueprint for creating objects", "A class defines the state and behavior of its objects."),
                ("low", "Which keyword declares a class?", ["class", "new", "this", "void"], "class", "The class keyword introduces a class declaration."),
                ("low", "Which members commonly describe the state of an object?", ["Fields", "Loops", "Packages", "Comments"], "Fields", "Fields store the data associated with an object."),
                ("low", "Which members commonly define object behavior?", ["Methods", "Imports", "Packages", "Annotations only"], "Methods", "Methods define operations that objects can perform."),
                ("low", "Which access modifier allows access from anywhere, subject to module and package accessibility?", ["public", "private", "protected", "default"], "public", "Public members are broadly accessible wherever the declaring type is accessible."),
                ("medium", "What is an instance variable?", ["A field belonging to each object instance", "A variable shared by every class instance", "A method parameter only", "A local loop counter only"], "A field belonging to each object instance", "Each object has its own instance fields."),
                ("medium", "Which keyword declares a class-level variable shared by instances?", ["static", "final", "this", "super"], "static", "Static fields belong to the class rather than individual objects."),
                ("medium", "What is encapsulation in a Java class?", ["Bundling data and methods with controlled access", "Writing all fields as public", "Removing all methods", "Creating only static variables"], "Bundling data and methods with controlled access", "Encapsulation protects internal state through controlled access."),
                ("medium", "Which access modifier restricts a member to its declaring class?", ["private", "public", "protected", "default"], "private", "Private members are accessible within their declaring top-level class or nest."),
                ("medium", "What does the this keyword refer to in an instance method?", ["The current object", "The parent package", "The JVM", "The current source file"], "The current object", "this refers to the current object instance."),
                ("high", "What is the purpose of an abstract class?", ["To provide a base type that cannot be instantiated directly", "To prevent all inheritance", "To create only static methods", "To replace every interface"], "To provide a base type that cannot be instantiated directly", "An abstract class can define shared state and behavior for subclasses."),
                ("high", "Which statement about a final class is correct?", ["It cannot be subclassed", "It cannot contain methods", "It must be abstract", "It cannot have fields"], "It cannot be subclassed", "The final modifier prevents a class from being extended."),
                ("high", "What is method overloading within a class?", ["Methods with the same name but different parameter lists", "Methods with different class names only", "Replacing a field with a constructor", "Declaring two identical method signatures"], "Methods with the same name but different parameter lists", "Overloaded methods differ in their parameter lists."),
                ("high", "What is a nested class?", ["A class declared within another class or interface", "A class stored only in a database", "A class without methods", "A class that cannot be compiled"], "A class declared within another class or interface", "Nested classes are declared within another class or interface."),
                ("high", "Which statement about static methods is correct?", ["They cannot directly use instance members without an object reference", "They always belong to an object", "They must be constructors", "They can use this directly"], "They cannot directly use instance members without an object reference", "A static context has no implicit current object.")
            ]
        ],
        "Objects": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is an object in Java?", ["An instance of a class", "A package", "A compiler", "A loop statement"], "An instance of a class", "An object is a runtime instance of a class."),
                ("low", "Which keyword is commonly used to create an object?", ["new", "class", "static", "return"], "new", "The new operator creates an object."),
                ("low", "Which operator accesses an object's member?", [".", "::", "#", "@"], ".", "The dot operator accesses fields and methods through a reference."),
                ("low", "What does an object contain conceptually?", ["State and behavior", "Only source code", "Only comments", "Only package names"], "State and behavior", "Fields represent state and methods represent behavior."),
                ("low", "What is a reference variable used for?", ["To refer to an object", "To compile a class", "To declare a package", "To stop garbage collection"], "To refer to an object", "A reference variable can refer to an object."),
                ("medium", "What is the result of assigning one object reference to another?", ["Both variables can refer to the same object", "The object is always copied", "The object is deleted", "A new class is created"], "Both variables can refer to the same object", "Reference assignment copies the reference value, not the object."),
                ("medium", "What does null mean for an object reference?", ["It refers to no object", "It refers to the first object", "It creates an empty class", "It means the object is final"], "It refers to no object", "A null reference does not refer to an object."),
                ("medium", "When can an object become eligible for garbage collection?", ["When it is no longer reachable", "Immediately after every method call", "Whenever a field is changed", "Only when the program compiles"], "When it is no longer reachable", "Unreachable objects may be reclaimed by the garbage collector."),
                ("medium", "What is an instance method called through?", ["An object reference", "A package declaration", "A compiler flag", "A source filename"], "An object reference", "Instance methods are invoked on an object."),
                ("medium", "What does the expression obj.field generally access?", ["A field of the object referred to by obj", "A package named field", "A constructor parameter only", "The JVM heap directly"], "A field of the object referred to by obj", "The dot operator accesses the named member through the reference."),
                ("high", "What happens when two references point to the same mutable object?", ["Changes through one reference can be observed through the other", "Each reference has a separate copy", "The object becomes immutable", "Both references become null"], "Changes through one reference can be observed through the other", "Both references identify the same object in memory."),
                ("high", "What is object identity?", ["Whether two references refer to the same object", "Whether two variables have the same name", "Whether two classes are in one package", "Whether two methods return the same type"], "Whether two references refer to the same object", "Object identity concerns whether references identify the same instance."),
                ("high", "Which operator tests whether two references identify the same object?", ["==", "equals assignment", "+", "%"], "==", "For references, == tests identity rather than logical equality."),
                ("high", "Why should a class override equals() when defining logical equality?", ["To compare objects according to the class's chosen value rules", "To create objects automatically", "To prevent method calls", "To allocate heap memory"], "To compare objects according to the class's chosen value rules", "Overriding equals allows a class to define value-based equality."),
                ("high", "What contract should be maintained when equals() is overridden?", ["Equal objects must have equal hash codes", "Unequal objects must always have equal hash codes", "equals() must always return false", "hashCode() must return a random value"], "Equal objects must have equal hash codes", "The equals and hashCode contract requires equal objects to share a hash code.")
            ]
        ],
        "Constructors": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is a constructor in Java?", ["A special member used to initialize objects", "A loop statement", "A package name", "A return type"], "A special member used to initialize objects", "Constructors initialize newly created objects."),
                ("low", "What is the name of a constructor?", ["The same as its class", "Always main", "Always create", "Any name"], "The same as its class", "A constructor has the same name as its class."),
                ("low", "Does a constructor have a return type?", ["No", "Yes, always void", "Yes, always int", "Yes, always the class type"], "No", "Constructors do not declare a return type."),
                ("low", "Which keyword calls another constructor in the same class?", ["this", "super", "static", "return"], "this", "this() invokes another constructor in the same class."),
                ("low", "Which keyword invokes a superclass constructor?", ["super", "this", "new", "extends"], "super", "super() invokes a constructor of the direct superclass."),
                ("medium", "When is a default constructor supplied by the compiler?", ["When no constructor is declared in the class", "Whenever a class has a private field", "Only when a class is abstract", "Whenever main() is missing"], "When no constructor is declared in the class", "The compiler provides a no-argument default constructor only if no constructor is declared."),
                ("medium", "What is a parameterized constructor?", ["A constructor that accepts parameters", "A constructor that returns an integer", "A method that cannot be called", "A static variable"], "A constructor that accepts parameters", "Parameterized constructors receive values to initialize object state."),
                ("medium", "Can a class have more than one constructor?", ["Yes, using different parameter lists", "No, only one is allowed", "Only if all are static", "Only if none has parameters"], "Yes, using different parameter lists", "Constructor overloading allows multiple constructors with different signatures."),
                ("medium", "Where must an explicit this() constructor invocation appear?", ["As the first statement in the constructor", "At the end of the class", "After every field", "Inside a static block"], "As the first statement in the constructor", "A this() constructor invocation must be first in the constructor body."),
                ("medium", "What happens if a constructor explicitly calls super()?", ["The superclass constructor is invoked", "The current object is destroyed", "A new package is created", "The method becomes static"], "The superclass constructor is invoked", "super() invokes the direct superclass constructor."),
                ("high", "Can constructors be overridden in Java?", ["No, constructors are not inherited and cannot be overridden", "Yes, like instance methods", "Only static constructors can", "Only abstract constructors can"], "No, constructors are not inherited and cannot be overridden", "Constructors are not inherited, so overriding does not apply."),
                ("high", "What is constructor chaining?", ["One constructor invoking another constructor", "A constructor calling a loop", "A method returning a constructor", "Creating unrelated packages"], "One constructor invoking another constructor", "Constructor chaining reuses initialization through this() or super()."),
                ("high", "If a subclass constructor has no explicit constructor invocation, what is normally inserted?", ["A no-argument super() invocation", "A this() call with random values", "A return statement", "A static method call"], "A no-argument super() invocation", "The compiler inserts an implicit super() when applicable."),
                ("high", "What happens if the superclass has no accessible no-argument constructor and the subclass omits an explicit super call?", ["Compilation fails", "The JVM creates one automatically", "The subclass becomes an interface", "The superclass is skipped"], "Compilation fails", "The implicit super() cannot be resolved if no accessible no-argument superclass constructor exists."),
                ("high", "Can a constructor be declared private?", ["Yes, to restrict object creation", "No, constructors must be public", "Only abstract classes allow it", "Only interfaces allow it"], "Yes, to restrict object creation", "Private constructors can control instantiation, such as in singleton patterns.")
            ]
        ],
        "Types of Inheritance": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is inheritance in Java?", ["A mechanism for deriving a class from another class", "A way to delete objects", "A type of loop", "A package import"], "A mechanism for deriving a class from another class", "Inheritance allows a subclass to reuse and extend superclass behavior."),
                ("low", "Which keyword is used for class inheritance?", ["extends", "implements", "inherits", "super"], "extends", "A class uses extends to inherit from another class."),
                ("low", "Which keyword is used when a class implements an interface?", ["implements", "extends", "inherits", "package"], "implements", "The implements keyword declares interface implementation."),
                ("low", "What is a superclass?", ["The parent class", "The child class", "A local variable", "A constructor parameter"], "The parent class", "A superclass is the class from which another class derives."),
                ("low", "What is a subclass?", ["A class derived from another class", "A package containing methods", "A JVM instruction", "A primitive data type"], "A class derived from another class", "A subclass extends another class."),
                ("medium", "What is single inheritance?", ["One subclass inherits from one superclass", "One class inherits from many classes", "Many classes inherit from no class", "One method calls itself"], "One subclass inherits from one superclass", "Single inheritance has one direct superclass for a class."),
                ("medium", "What is multilevel inheritance?", ["A class inherits from a class that itself inherits from another", "One class inherits from several classes", "Several unrelated classes share a name", "A class contains many methods"], "A class inherits from a class that itself inherits from another", "Multilevel inheritance forms a chain of classes."),
                ("medium", "What is hierarchical inheritance?", ["Multiple subclasses inherit from one superclass", "One class inherits from many classes", "A class inherits from itself", "A method inherits from a variable"], "Multiple subclasses inherit from one superclass", "Hierarchical inheritance has several child classes sharing a parent."),
                ("medium", "How can Java achieve multiple inheritance of type?", ["By implementing multiple interfaces", "By extending multiple classes", "By declaring multiple constructors", "By using multiple packages"], "By implementing multiple interfaces", "A Java class can implement multiple interfaces."),
                ("medium", "Which keyword allows a subclass to refer to superclass members?", ["super", "this", "static", "final"], "super", "The super keyword refers to superclass members and constructors."),
                ("high", "Why does Java disallow a class from extending multiple classes?", ["To avoid complexity and ambiguity in class inheritance", "Because Java has no inheritance", "Because classes cannot have methods", "Because interfaces are prohibited"], "To avoid complexity and ambiguity in class inheritance", "Java avoids multiple class inheritance ambiguity."),
                ("high", "What happens to private superclass fields in a subclass?", ["They are not directly accessible by the subclass", "They become public automatically", "They are deleted", "They become constructors"], "They are not directly accessible by the subclass", "Private fields are not directly accessible in subclasses."),
                ("high", "Which statement about constructors and inheritance is correct?", ["Constructors are not inherited", "All constructors are inherited", "Only private constructors are inherited", "Constructors are overridden automatically"], "Constructors are not inherited", "A subclass defines its own constructors and may invoke superclass constructors."),
                ("high", "What is the diamond problem commonly associated with?", ["Ambiguity from multiple inheritance paths to a common base", "Using arrays in Java", "Creating objects with new", "Compiling a single class"], "Ambiguity from multiple inheritance paths to a common base", "Multiple inheritance can create ambiguity when paths share a base type."),
                ("high", "Which relationship is commonly modeled using inheritance?", ["An is-a relationship", "A has-a relationship only", "A uses-a relationship only", "A part-of relationship only"], "An is-a relationship", "Inheritance models an is-a relationship between subtype and supertype.")
            ]
        ],
        "Method Overriding": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is method overriding?", ["Redefining an inherited instance method in a subclass", "Creating a variable", "Declaring a package", "Calling a constructor twice"], "Redefining an inherited instance method in a subclass", "Overriding supplies a subclass-specific implementation."),
                ("low", "Which annotation is commonly used to indicate overriding?", ["@Override", "@Overload", "@Method", "@Replace"], "@Override", "@Override asks the compiler to verify the intended override."),
                ("low", "Where is an overridden method usually defined?", ["In a subclass", "Only in the JVM", "Only in a package", "Only in an interface file"], "In a subclass", "A subclass provides the overriding implementation."),
                ("low", "Does method overriding support runtime polymorphism?", ["Yes", "No", "Only for constructors", "Only for variables"], "Yes", "Overridden instance methods are selected at runtime."),
                ("low", "Which method is selected when an overridden instance method is called?", ["The implementation for the actual object's class", "Always the superclass implementation", "Always the first method in the file", "A random implementation"], "The implementation for the actual object's class", "Dynamic dispatch uses the runtime class of the object."),
                ("medium", "Which method signature must an overriding method preserve?", ["The same name and compatible parameter types", "A completely unrelated name", "Only the same return variable name", "Any parameter list"], "The same name and compatible parameter types", "Overriding requires a matching method signature."),
                ("medium", "Can an overriding method use a more restrictive access level?", ["No", "Yes, always", "Only for public methods", "Only when static"], "No", "An overriding method cannot reduce accessibility."),
                ("medium", "Can an overriding method return a subtype of the original reference return type?", ["Yes, covariant return types are allowed", "No, return types must always be identical", "Only primitive types are allowed", "Only void is allowed"], "Yes, covariant return types are allowed", "Java permits covariant reference return types when overriding."),
                ("medium", "Can a final method be overridden?", ["No", "Yes, in every subclass", "Only by an abstract class", "Only by an interface"], "No", "The final modifier prevents a method from being overridden."),
                ("medium", "Can a private method be overridden in the usual Java sense?", ["No, private methods are not inherited", "Yes, automatically", "Only if public is added", "Only by static methods"], "No, private methods are not inherited", "A private method is not inherited and cannot be overridden."),
                ("high", "Can a static method be overridden?", ["No, static methods are hidden rather than overridden", "Yes, with runtime dispatch", "Only in interfaces", "Only when final"], "No, static methods are hidden rather than overridden", "Static method resolution is based on the reference type and method hiding."),
                ("high", "What does calling super.method() inside an override do?", ["Invokes the superclass version of the method", "Creates a new superclass object", "Calls the current method recursively", "Changes the method to static"], "Invokes the superclass version of the method", "super.method() explicitly calls the superclass implementation."),
                ("high", "What is the role of @Override?", ["It enables compile-time checking of the intended override", "It makes a method final", "It changes a method into a constructor", "It creates an object"], "It enables compile-time checking of the intended override", "The annotation helps detect mistakes in method signatures."),
                ("high", "Which exception rule applies to checked exceptions in an overriding method?", ["It cannot declare broader checked exceptions than the overridden method", "It can declare any checked exception", "It must declare every exception", "It cannot throw unchecked exceptions"], "It cannot declare broader checked exceptions than the overridden method", "An overriding method may narrow or omit checked exceptions, but not broaden them."),
                ("high", "Why is overriding important in object-oriented design?", ["It lets subclasses customize inherited behavior", "It removes all superclass methods", "It prevents polymorphism", "It replaces constructors"], "It lets subclasses customize inherited behavior", "Overriding supports specialization and runtime polymorphism.")
            ]
        ],
        "Polymorphism": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What does polymorphism mean in Java?", ["One interface or reference can represent different forms of objects", "A class can have only one method", "A variable cannot change value", "A program has no objects"], "One interface or reference can represent different forms of objects", "Polymorphism allows different object types to be used through a common type."),
                ("low", "Which is an example of compile-time polymorphism?", ["Method overloading", "Method overriding", "Garbage collection", "Exception propagation"], "Method overloading", "Overloaded methods are selected using compile-time argument information."),
                ("low", "Which is an example of runtime polymorphism?", ["Method overriding", "Variable declaration", "Package import", "Constructor naming"], "Method overriding", "Runtime polymorphism uses dynamic dispatch for overridden methods."),
                ("low", "Which keyword creates a new object?", ["new", "this", "super", "static"], "new", "The new operator creates an object."),
                ("low", "What can a superclass reference refer to?", ["An object of its subclass", "Only primitive values", "Only unrelated classes", "Only packages"], "An object of its subclass", "A superclass reference can hold a reference to a subclass instance."),
                ("medium", "What determines which overridden instance method executes?", ["The actual runtime object type", "The variable's name", "The source file extension", "The order of imports"], "The actual runtime object type", "Dynamic dispatch selects the method using the object's runtime class."),
                ("medium", "What is method overloading?", ["Same method name with different parameter lists", "Same method signature in unrelated classes", "Replacing a superclass method", "Declaring a class inside a method"], "Same method name with different parameter lists", "Overloading defines multiple methods with distinct parameter lists."),
                ("medium", "What is upcasting?", ["Treating a subclass object as a superclass type", "Converting an object to a string only", "Turning a class into a package", "Changing an int into a double"], "Treating a subclass object as a superclass type", "Upcasting assigns a subclass instance to a superclass reference."),
                ("medium", "What is downcasting?", ["Casting a superclass reference to a subclass type", "Casting an object to a package", "Converting a method to a field", "Removing inheritance"], "Casting a superclass reference to a subclass type", "Downcasting attempts to treat a superclass reference as a more specific subtype."),
                ("medium", "Which operator can check an object's runtime type before casting?", ["instanceof", "sizeof", "typeof", "new"], "instanceof", "instanceof tests whether an object is compatible with a type."),
                ("high", "What happens if an invalid downcast is attempted at runtime?", ["ClassCastException may occur", "The object is automatically converted", "The program always succeeds", "The JVM deletes the class"], "ClassCastException may occur", "An incompatible runtime cast throws ClassCastException."),
                ("high", "Why is programming to an interface useful?", ["It reduces dependence on concrete implementations", "It prevents all object creation", "It removes method overriding", "It requires one specific class"], "It reduces dependence on concrete implementations", "Interfaces allow code to work with multiple implementations."),
                ("high", "Which statement about overloading resolution is correct?", ["It is generally determined at compile time", "It is always selected by the runtime object type", "It depends on garbage collection", "It is chosen randomly"], "It is generally determined at compile time", "The compiler selects an overload using declared types and arguments."),
                ("high", "Can fields participate in runtime polymorphism like overridden instance methods?", ["No, field access is resolved using the reference type", "Yes, all fields are dynamically dispatched", "Only private fields are polymorphic", "Only static fields are dynamically dispatched"], "No, field access is resolved using the reference type", "Field hiding differs from dynamic method dispatch."),
                ("high", "Which design principle is supported by polymorphism?", ["Writing code that works with multiple implementations of a common type", "Avoiding all abstraction", "Using only global variables", "Preventing extension"], "Writing code that works with multiple implementations of a common type", "Polymorphism allows flexible code using shared abstractions.")
            ]
        ],
        "Types of Exceptions": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is an exception in Java?", ["An event that disrupts normal program flow", "A class declaration", "A package import", "A type of comment"], "An event that disrupts normal program flow", "An exception represents an abnormal condition during execution."),
                ("low", "Which is the root class for Java exceptions and errors?", ["Throwable", "Object", "String", "Thread"], "Throwable", "Throwable is the superclass of Exception and Error."),
                ("low", "Which category includes checked exceptions?", ["Exception", "Error", "Primitive", "Interface"], "Exception", "Checked exceptions are subclasses of Exception excluding RuntimeException subclasses."),
                ("low", "Which is an example of a checked exception?", ["IOException", "NullPointerException", "ArithmeticException", "ArrayIndexOutOfBoundsException"], "IOException", "IOException is a checked exception."),
                ("low", "Which is an example of an unchecked exception?", ["NullPointerException", "IOException", "SQLException", "ClassNotFoundException"], "NullPointerException", "NullPointerException is an unchecked runtime exception."),
                ("medium", "What are checked exceptions?", ["Exceptions checked by the compiler for handling or declaration", "Errors that cannot be caught", "Only syntax errors", "Exceptions that never occur"], "Exceptions checked by the compiler for handling or declaration", "Checked exceptions must be caught or declared, subject to language rules."),
                ("medium", "What are unchecked exceptions generally?", ["RuntimeException subclasses and their subclasses", "All IOException subclasses", "All Throwable subclasses", "Only syntax errors"], "RuntimeException subclasses and their subclasses", "Unchecked exceptions include RuntimeException and its subclasses."),
                ("medium", "Which category usually represents serious JVM or system problems?", ["Error", "Checked exception", "Local variable", "Interface"], "Error", "Error represents serious problems that applications generally should not try to handle."),
                ("medium", "Which exception can occur when dividing an integer by zero?", ["ArithmeticException", "IOException", "SQLException", "ClassNotFoundException"], "ArithmeticException", "Integer division by zero causes ArithmeticException."),
                ("medium", "Which exception may occur when accessing an array with an invalid index?", ["ArrayIndexOutOfBoundsException", "IOException", "InterruptedException", "FileNotFoundException"], "ArrayIndexOutOfBoundsException", "An invalid array index causes this runtime exception."),
                ("high", "Why are checked exceptions useful?", ["They encourage explicit handling of recoverable exceptional conditions", "They prevent all runtime errors", "They replace every error", "They remove the need for methods"], "They encourage explicit handling of recoverable exceptional conditions", "Checked exceptions make callers acknowledge certain failure conditions."),
                ("high", "Which statement about Error is generally correct?", ["It represents serious problems that applications usually do not handle", "It is always a checked exception", "It is the same as IOException", "It is a primitive type"], "It represents serious problems that applications usually do not handle", "Errors often indicate serious conditions beyond ordinary application recovery."),
                ("high", "What is the difference between a checked and unchecked exception?", ["Checked exceptions require catch or declaration; unchecked exceptions do not", "Unchecked exceptions must always be declared", "Checked exceptions are never throwable", "There is no difference"], "Checked exceptions require catch or declaration; unchecked exceptions do not", "The compiler enforces handling or declaration of checked exceptions."),
                ("high", "Which exception may occur when converting an invalid numeric string using Integer.parseInt()?", ["NumberFormatException", "IOException", "SQLException", "InterruptedException"], "NumberFormatException", "Invalid numeric text causes NumberFormatException."),
                ("high", "Which hierarchy relationship is correct?", ["RuntimeException extends Exception", "Exception extends RuntimeException", "Throwable extends Error", "Object extends Throwable"], "RuntimeException extends Exception", "RuntimeException is a subclass of Exception.")
            ]
        ],
        "Try-Catch Blocks": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "Which block contains code that may throw an exception?", ["try", "catch", "finally", "package"], "try", "The try block encloses code whose exceptions may be handled."),
                ("low", "Which block handles an exception?", ["catch", "try", "class", "import"], "catch", "A catch block handles a matching exception."),
                ("low", "Can a try block be followed by a catch block?", ["Yes", "No", "Only in interfaces", "Only in constructors"], "Yes", "A try statement can be followed by one or more catch clauses."),
                ("low", "Which keyword begins exception handling code?", ["try", "throw", "throws", "final"], "try", "The try keyword begins a try statement."),
                ("low", "What is the purpose of a catch block?", ["To handle a matching exception", "To declare a class", "To create a thread", "To import a package"], "To handle a matching exception", "The catch block provides handling for the specified exception type."),
                ("medium", "Can one try block have multiple catch blocks?", ["Yes", "No", "Only for loops", "Only for constructors"], "Yes", "Multiple catch clauses can handle different exception types."),
                ("medium", "In which order should related catch blocks be arranged?", ["More specific exceptions before broader exceptions", "Broader exceptions before specific ones", "Alphabetical order only", "Random order"], "More specific exceptions before broader exceptions", "A broader catch placed first can make later specific catches unreachable."),
                ("medium", "What happens if an exception is not caught in the current method?", ["It propagates to the caller", "It is always ignored", "It becomes a comment", "It automatically returns zero"], "It propagates to the caller", "An uncaught exception propagates up the call stack."),
                ("medium", "What is a multi-catch block used for?", ["Handling multiple exception types in one catch clause", "Handling multiple classes in one file", "Creating multiple objects", "Running multiple threads"], "Handling multiple exception types in one catch clause", "Multi-catch uses the vertical bar to list alternative exception types."),
                ("medium", "Which statement about a catch parameter is correct?", ["It identifies the exception object being handled", "It must be an integer", "It must be static", "It creates a new class"], "It identifies the exception object being handled", "The catch parameter refers to the thrown exception instance."),
                ("high", "What happens if a catch block handles an exception and does not rethrow it?", ["Execution continues after the try-catch statement", "The program must always terminate", "The JVM restarts", "The exception becomes a checked exception"], "Execution continues after the try-catch statement", "After handling, normal flow continues after the try-catch construct."),
                ("high", "Why should a broad catch(Exception e) usually come after specific catches?", ["Otherwise it may make specific catch blocks unreachable", "It improves compilation speed only", "It converts exceptions to errors", "It prevents all exceptions"], "Otherwise it may make specific catch blocks unreachable", "A broad catch matches exceptions that more specific catches would otherwise handle."),
                ("high", "What does try-with-resources do?", ["Automatically closes declared resources", "Automatically retries every exception", "Prevents all exceptions", "Creates a new JVM"], "Automatically closes declared resources", "Try-with-resources closes resources that implement AutoCloseable."),
                ("high", "Which interface is commonly implemented by resources used in try-with-resources?", ["AutoCloseable", "Serializable", "Runnable", "Comparable"], "AutoCloseable", "Resources implementing AutoCloseable can be closed automatically."),
                ("high", "What is exception propagation?", ["Passing an uncaught exception up the call stack", "Copying an object to another array", "Changing a method name", "Creating a package"], "Passing an uncaught exception up the call stack", "An exception moves to calling methods until handled or the thread terminates.")
            ]
        ],
        "Finally and Throw": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "Which keyword is used to explicitly throw an exception?", ["throw", "throws", "catch", "finally"], "throw", "The throw statement explicitly throws a throwable object."),
                ("low", "Which keyword declares exceptions a method may pass to its caller?", ["throws", "throw", "try", "final"], "throws", "The throws clause declares exception types in a method signature."),
                ("low", "Which block is commonly used for cleanup code?", ["finally", "catch", "package", "import"], "finally", "The finally block is commonly used for cleanup."),
                ("low", "Where is the finally block placed?", ["After try and catch clauses", "Before the class declaration", "Inside an import statement", "After the package name"], "After try and catch clauses", "A finally clause follows the try and any catch clauses."),
                ("low", "Can the throw keyword be used to throw an exception object?", ["Yes", "No", "Only with strings", "Only in interfaces"], "Yes", "throw is followed by a Throwable object."),
                ("medium", "When does a finally block normally execute?", ["When control leaves the try statement, including after an exception", "Only when no exception occurs", "Only when the JVM starts", "Only during compilation"], "When control leaves the try statement, including after an exception", "The finally block normally runs as the try statement completes."),
                ("medium", "What is the difference between throw and throws?", ["throw throws an object; throws declares possible exception types", "They are identical", "throws creates objects; throw declares methods", "throw is used only in class names"], "throw throws an object; throws declares possible exception types", "throw is a statement and throws is part of a method or constructor declaration."),
                ("medium", "Can a method declare more than one exception using throws?", ["Yes", "No", "Only one checked exception is allowed", "Only unchecked exceptions are allowed"], "Yes", "A throws clause can list multiple exception types separated by commas."),
                ("medium", "Which type of object can be used with throw?", ["An object of a Throwable subclass", "Any String object", "Any primitive value", "Only a Thread object"], "An object of a Throwable subclass", "Only Throwable instances or subclasses can be thrown."),
                ("medium", "Is a finally block guaranteed to run if the JVM process is forcibly terminated?", ["No", "Yes, always", "Only for checked exceptions", "Only when catch is empty"], "No", "Abrupt JVM termination can prevent finally from executing."),
                ("high", "What can happen if a return statement is executed inside finally?", ["It can override a return or exception from the try or catch block", "It is always ignored", "It creates a new thread", "It converts all errors into checked exceptions"], "It can override a return or exception from the try or catch block", "A return from finally can suppress earlier control flow, so it should generally be avoided."),
                ("high", "Why should returning from a finally block generally be avoided?", ["It can hide exceptions and override earlier return values", "It prevents compilation of every class", "It disables garbage collection", "It makes all methods static"], "It can hide exceptions and override earlier return values", "A return in finally can suppress an exception or replace a prior return."),
                ("high", "What is a custom exception?", ["An exception class created by the programmer", "An exception generated only by the JVM", "A primitive data type", "A package import"], "An exception class created by the programmer", "Programmers can define exception classes for application-specific failures."),
                ("high", "Which class is commonly extended to create a custom checked exception?", ["Exception", "RuntimeException", "Thread", "String"], "Exception", "A custom checked exception commonly extends Exception directly."),
                ("high", "What happens when a method declares throws IOException but does not catch it?", ["The caller must handle or declare the checked exception", "The exception is automatically ignored", "The method cannot compile under any circumstances", "The JVM converts it to an Error"], "The caller must handle or declare the checked exception", "The checked exception obligation passes to the calling code.")
            ]
        ]
    },
    
    "Machine Learning": {
        "ML Concepts": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is Machine Learning?", ["A field that enables computers to learn from data", "A computer hardware device", "A database language", "An operating system"], "A field that enables computers to learn from data", "Machine Learning enables systems to learn patterns from data."),
                ("low", "Which is a common application of Machine Learning?", ["Email spam detection", "Keyboard manufacturing", "Monitor cleaning", "Cable connection"], "Email spam detection", "Machine Learning can classify emails as spam or not spam."),
                ("low", "What is data in Machine Learning?", ["Information used to train or evaluate models", "Only computer hardware", "A programming language", "A network cable"], "Information used to train or evaluate models", "Data provides examples from which a model can learn."),
                ("low", "What is a model in Machine Learning?", ["A learned representation used to make predictions", "A computer monitor", "A database table only", "A file extension"], "A learned representation used to make predictions", "A trained model uses learned patterns to make predictions."),
                ("low", "What is prediction in Machine Learning?", ["Estimating an output using a trained model", "Deleting training data", "Installing an operating system", "Creating a network"], "Estimating an output using a trained model", "A model predicts outputs for new input data."),
                ("medium", "What is a feature in a dataset?", ["An input variable used by a model", "The final model name", "A programming error", "A computer processor"], "An input variable used by a model", "Features describe the input information used for learning."),
                ("medium", "What is a label in supervised learning?", ["The target output associated with an example", "A random file name", "A model's programming language", "A network address"], "The target output associated with an example", "Labels provide the expected outputs for training examples."),
                ("medium", "What is training in Machine Learning?", ["The process of learning model parameters from data", "Deleting the dataset", "Formatting a computer", "Installing a database"], "The process of learning model parameters from data", "Training adjusts model parameters to learn patterns."),
                ("medium", "Why is test data used?", ["To evaluate performance on unseen examples", "To train the model repeatedly", "To store source code", "To select a computer monitor"], "To evaluate performance on unseen examples", "Test data estimates how well a model generalizes to new data."),
                ("medium", "What is overfitting?", ["When a model learns training details too closely and performs poorly on new data", "When a model has no parameters", "When data is stored twice", "When a computer shuts down"], "When a model learns training details too closely and performs poorly on new data", "An overfitted model does not generalize well."),
                ("high", "What is underfitting?", ["When a model is too simple to capture important patterns", "When a model memorizes training examples", "When a dataset has too many labels", "When a model uses a test set"], "When a model is too simple to capture important patterns", "An underfitted model fails to learn the underlying relationships."),
                ("high", "What is generalization in Machine Learning?", ["The ability to perform well on unseen data", "The ability to memorize only training data", "The process of deleting features", "The process of compiling code"], "The ability to perform well on unseen data", "Generalization means the model performs well beyond its training examples."),
                ("high", "What is a hyperparameter?", ["A setting chosen before or during model training", "A value always learned as a model weight", "A test dataset label", "A type of computer memory"], "A setting chosen before or during model training", "Hyperparameters control the learning process and model configuration."),
                ("high", "Why should training and test data be separated?", ["To evaluate the model fairly on unseen examples", "To make all examples identical", "To remove the need for training", "To increase duplicate records"], "To evaluate the model fairly on unseen examples", "Separate test data helps measure performance without training-data leakage."),
                ("high", "What is data leakage?", ["When information unavailable at prediction time improperly influences training or evaluation", "When a file is deleted", "When a model uses a feature correctly", "When data is divided randomly"], "When information unavailable at prediction time improperly influences training or evaluation", "Data leakage can produce unrealistically optimistic evaluation results.")
            ]
        ],
        "Types of Machine Learning": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "Which type of Machine Learning uses labeled training data?", ["Supervised learning", "Unsupervised learning", "Reinforcement learning", "Random learning"], "Supervised learning", "Supervised learning trains using inputs with known target labels."),
                ("low", "Which type of learning works with unlabeled data?", ["Unsupervised learning", "Supervised learning", "Reinforcement learning", "Manual learning"], "Unsupervised learning", "Unsupervised learning discovers patterns in data without target labels."),
                ("low", "Which learning type uses rewards and penalties?", ["Reinforcement learning", "Supervised learning", "Unsupervised learning", "Batch learning"], "Reinforcement learning", "An agent learns through rewards and penalties from its environment."),
                ("low", "Which is an example of supervised learning?", ["Predicting house prices from labeled examples", "Grouping customers without labels", "Learning a game through rewards", "Compressing a file"], "Predicting house prices from labeled examples", "House prices provide known target values for training."),
                ("low", "Which is an example of unsupervised learning?", ["Grouping similar customers", "Predicting labeled exam scores", "Classifying labeled emails", "Learning a game by rewards"], "Grouping similar customers", "Clustering groups similar records without requiring class labels."),
                ("medium", "What is classification in supervised learning?", ["Predicting a category or class", "Predicting only a continuous number", "Grouping without labels", "Selecting random features"], "Predicting a category or class", "Classification predicts discrete categories such as spam or not spam."),
                ("medium", "What is regression in supervised learning?", ["Predicting a numerical value", "Predicting only categories", "Grouping unlabeled records", "Learning only through rewards"], "Predicting a numerical value", "Regression predicts continuous numerical outputs."),
                ("medium", "What is clustering?", ["Grouping similar data points", "Assigning known labels using a training target", "Predicting a continuous value", "Removing all features"], "Grouping similar data points", "Clustering organizes data points based on similarity."),
                ("medium", "What is the role of an agent in reinforcement learning?", ["It takes actions in an environment", "It stores only labels", "It replaces the dataset", "It compiles the program"], "It takes actions in an environment", "The agent interacts with an environment by selecting actions."),
                ("medium", "What is a reward in reinforcement learning?", ["Feedback indicating the value of an action or outcome", "A training file name", "A type of feature scaling", "A database key"], "Feedback indicating the value of an action or outcome", "Rewards guide the agent toward desirable behavior."),
                ("high", "Which learning type is appropriate when examples have known target outputs?", ["Supervised learning", "Unsupervised learning", "Reinforcement learning", "Clustering only"], "Supervised learning", "Known target outputs are used in supervised learning."),
                ("high", "What is semi-supervised learning?", ["Learning from a combination of labeled and unlabeled data", "Learning only from rewards", "Learning only from labeled data", "Learning without any data"], "Learning from a combination of labeled and unlabeled data", "Semi-supervised methods use both labeled and unlabeled examples."),
                ("high", "What is self-supervised learning?", ["Creating training targets from the data itself", "Using only human-provided labels", "Learning only from external rewards", "Training without input data"], "Creating training targets from the data itself", "Self-supervised learning generates supervisory signals from the input data."),
                ("high", "Which task is most suitable for reinforcement learning?", ["Learning a strategy through repeated actions and rewards", "Predicting house prices from labeled examples", "Grouping news articles without labels", "Calculating a dataset average"], "Learning a strategy through repeated actions and rewards", "Reinforcement learning is useful for sequential decisions and feedback."),
                ("high", "What is the main difference between classification and clustering?", ["Classification uses known class labels, while clustering discovers groups", "Both always require labeled data", "Clustering predicts only continuous values", "Classification never uses training data"], "Classification uses known class labels, while clustering discovers groups", "Classification is supervised, whereas clustering is generally unsupervised.")
            ]
        ],
        "ML Workflow": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is the first important step in a Machine Learning project?", ["Understanding the problem", "Deploying the model", "Deleting the dataset", "Choosing a random output"], "Understanding the problem", "A clear problem definition guides the entire workflow."),
                ("low", "What is data collection?", ["Gathering relevant information for the problem", "Deleting all records", "Writing only model predictions", "Installing a compiler"], "Gathering relevant information for the problem", "Data collection obtains the examples needed for analysis and training."),
                ("low", "What is data preprocessing?", ["Cleaning and preparing data for analysis", "Publishing the model", "Creating a website only", "Removing the target problem"], "Cleaning and preparing data for analysis", "Preprocessing improves data quality and suitability for learning."),
                ("low", "Why is data visualization used?", ["To understand patterns and relationships in data", "To compile Python code", "To install a model", "To encrypt every file"], "To understand patterns and relationships in data", "Visualizations help identify trends, distributions, and unusual values."),
                ("low", "What is model training?", ["Fitting a model using training data", "Deleting the model", "Creating a database password", "Displaying a chart only"], "Fitting a model using training data", "Training estimates model parameters from examples."),
                ("medium", "Why is missing-value handling important?", ["Many algorithms cannot directly use missing values", "Missing values always improve accuracy", "It converts all data into images", "It removes the need for testing"], "Many algorithms cannot directly use missing values", "Missing data may need imputation or removal before training."),
                ("medium", "What is feature scaling?", ["Adjusting numerical features to comparable scales", "Changing every label into text", "Deleting all numerical columns", "Increasing the dataset size"], "Adjusting numerical features to comparable scales", "Scaling prevents features with large numeric ranges from dominating some algorithms."),
                ("medium", "Why is a validation dataset used?", ["To tune model settings and compare candidate models", "To replace all training data", "To store source code", "To collect user passwords"], "To tune model settings and compare candidate models", "Validation data supports model selection and hyperparameter tuning."),
                ("medium", "What is cross-validation?", ["Evaluating a model using multiple data splits", "Training only on one example", "Deleting test data", "Converting features into labels"], "Evaluating a model using multiple data splits", "Cross-validation estimates performance across several train-validation partitions."),
                ("medium", "What is model deployment?", ["Making a trained model available for practical use", "Removing all model parameters", "Collecting only training labels", "Changing a computer's hardware"], "Making a trained model available for practical use", "Deployment integrates a trained model into an application or service."),
                ("high", "Why should preprocessing be fitted only on training data?", ["To prevent information from validation or test data leaking into training", "To increase duplicate records", "To avoid using features", "To make the test set identical to training"], "To prevent information from validation or test data leaking into training", "Fitting preprocessing on training data prevents evaluation leakage."),
                ("high", "What is the purpose of a baseline model?", ["To provide a simple reference for comparing more advanced models", "To guarantee perfect accuracy", "To replace data collection", "To remove the need for evaluation"], "To provide a simple reference for comparing more advanced models", "A baseline helps determine whether complex models add useful value."),
                ("high", "What should be monitored after deployment?", ["Model performance and changes in incoming data", "Only the source-code filename", "Only the computer wallpaper", "The number of comments"], "Model performance and changes in incoming data", "Monitoring can identify performance degradation and data drift."),
                ("high", "What is data drift?", ["A change in the distribution of incoming data over time", "A change in a class name", "A type of sorting algorithm", "A way to remove duplicate files"], "A change in the distribution of incoming data over time", "Data drift occurs when production input distributions change."),
                ("high", "Why is reproducibility important in an ML workflow?", ["It allows experiments and results to be repeated consistently", "It prevents all model errors", "It removes the need for documentation", "It guarantees the highest accuracy"], "It allows experiments and results to be repeated consistently", "Recording data versions, code, and settings supports reproducible experiments.")
            ]
        ],
        "Linear Regression": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is linear regression used for?", ["Predicting a numerical value", "Grouping unlabeled data", "Predicting only text categories", "Sorting records"], "Predicting a numerical value", "Linear regression models relationships to predict continuous values."),
                ("low", "What is the output variable in regression commonly called?", ["Target", "Feature", "Index", "Cluster"], "Target", "The target is the value the model aims to predict."),
                ("low", "Which symbol commonly represents the slope in y = mx + c?", ["m", "x", "c", "y"], "m", "The coefficient m represents the slope of the line."),
                ("low", "What does the intercept represent?", ["The predicted value when the input is zero", "The maximum input value", "The number of features", "The training dataset size"], "The predicted value when the input is zero", "The intercept is the model output when the input feature is zero."),
                ("low", "Which graph is commonly used to visualize simple linear regression?", ["Scatter plot with a fitted line", "Pie chart only", "Tree diagram", "Network topology"], "Scatter plot with a fitted line", "A scatter plot shows observations and the fitted regression line."),
                ("medium", "What does a positive slope indicate?", ["The predicted output increases as the input increases", "The output always decreases", "The output is always zero", "There is no relationship"], "The predicted output increases as the input increases", "A positive slope describes an increasing linear relationship."),
                ("medium", "What is a residual?", ["The difference between an observed and predicted value", "The number of input features", "The slope of the line", "The total number of records"], "The difference between an observed and predicted value", "A residual measures prediction error for an observation."),
                ("medium", "Which method is commonly used to fit ordinary linear regression?", ["Least squares", "Breadth-first search", "K-means clustering", "Apriori search"], "Least squares", "Least squares minimizes the sum of squared residuals."),
                ("medium", "What does a negative slope indicate?", ["The predicted output decreases as the input increases", "The output always increases", "The input is missing", "The model has no intercept"], "The predicted output decreases as the input increases", "A negative slope describes a decreasing linear relationship."),
                ("medium", "What is simple linear regression?", ["Regression using one input feature", "Regression using no target", "Clustering with one group", "Classification with two labels"], "Regression using one input feature", "Simple linear regression relates one predictor to a numerical target."),
                ("high", "Which assumption is commonly associated with ordinary linear regression?", ["A linear relationship between predictors and the expected target", "Every feature must be text", "The target must be a category", "All residuals must be exactly zero"], "A linear relationship between predictors and the expected target", "Linearity is a key modeling assumption for ordinary linear regression."),
                ("high", "What does multicollinearity mean?", ["Strong correlation among predictor variables", "No relationship between target and predictors", "A dataset with no rows", "A model with only one output"], "Strong correlation among predictor variables", "Multicollinearity makes individual coefficient estimates less stable."),
                ("high", "What is the effect of a large outlier on linear regression?", ["It can strongly influence the fitted line", "It is always ignored", "It automatically becomes a feature", "It guarantees lower error"], "It can strongly influence the fitted line", "Squared-error fitting can be sensitive to extreme observations."),
                ("high", "What does the coefficient of determination R-squared measure?", ["The proportion of target variance explained by the model", "The number of input features", "The total number of classes", "The model training time"], "The proportion of target variance explained by the model", "R-squared summarizes explained variation relative to a baseline."),
                ("high", "Why should residual plots be examined?", ["To identify patterns that may indicate model assumption problems", "To create new class labels", "To measure computer memory", "To choose a programming language"], "To identify patterns that may indicate model assumption problems", "Residual patterns can reveal nonlinearity, unequal variance, or other issues.")
            ]
        ],
        "Multiple Regression": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is multiple linear regression?", ["Regression using two or more input features", "Regression without a target", "Clustering using many groups", "Classification using one label"], "Regression using two or more input features", "Multiple regression predicts a numerical target using several predictors."),
                ("low", "Which is an example of multiple regression?", ["Predicting house price using area, rooms, and age", "Grouping customers by similarity", "Classifying emails as spam", "Sorting student names"], "Predicting house price using area, rooms, and age", "Several house characteristics can be used to predict price."),
                ("low", "What is a predictor in multiple regression?", ["An input variable used to estimate the target", "The final predicted value only", "A model error", "A database table"], "An input variable used to estimate the target", "Predictors are the explanatory input features."),
                ("low", "How many input variables does multiple regression use?", ["Two or more", "Exactly zero", "Exactly one", "Only categorical labels"], "Two or more", "Multiple regression uses more than one predictor."),
                ("low", "What is the target in a house-price model?", ["House price", "Number of features", "Model name", "Training algorithm"], "House price", "House price is the numerical value being predicted."),
                ("medium", "What does a regression coefficient represent?", ["The estimated change in target for a one-unit predictor change, holding other predictors fixed", "The number of rows in the dataset", "The model's file size", "The number of target classes"], "The estimated change in target for a one-unit predictor change, holding other predictors fixed", "A coefficient describes a predictor's partial linear association with the target."),
                ("medium", "Why is an intercept included in a regression model?", ["It represents the expected target when predictors are zero", "It counts the features", "It removes all residuals", "It selects the test data"], "It represents the expected target when predictors are zero", "The intercept is the model's baseline prediction when predictors equal zero."),
                ("medium", "What problem can multicollinearity cause?", ["Unstable coefficient estimates", "Automatic perfect prediction", "Removal of all input features", "Guaranteed high test accuracy"], "Unstable coefficient estimates", "Highly correlated predictors make individual effects difficult to estimate."),
                ("medium", "What is an indicator or dummy variable used for?", ["Representing a categorical predictor numerically", "Removing the target variable", "Measuring model speed", "Creating a residual plot"], "Representing a categorical predictor numerically", "Dummy variables encode categories for use in regression."),
                ("medium", "Why might predictors need scaling in some regression workflows?", ["To put features on comparable numerical ranges", "To make all labels identical", "To remove the intercept", "To convert regression into clustering"], "To put features on comparable numerical ranges", "Scaling can help optimization and regularized regression."),
                ("high", "What does a coefficient mean when other predictors are held constant?", ["The estimated partial change in the target for a one-unit increase in that predictor", "The total number of observations", "The model's classification threshold", "The target's standard deviation"], "The estimated partial change in the target for a one-unit increase in that predictor", "Multiple regression coefficients describe conditional linear effects."),
                ("high", "Why is feature selection sometimes applied to multiple regression?", ["To reduce irrelevant predictors and improve interpretability", "To guarantee zero prediction error", "To remove all training data", "To make every coefficient positive"], "To reduce irrelevant predictors and improve interpretability", "Feature selection can simplify models and reduce noise."),
                ("high", "What is an interaction term?", ["A term representing the combined effect of two predictors", "A duplicate target label", "A test-set identifier", "A missing-value marker"], "A term representing the combined effect of two predictors", "An interaction allows the effect of one predictor to depend on another."),
                ("high", "What can happen if too many irrelevant predictors are added?", ["The model may become unnecessarily complex and overfit", "The model always becomes perfect", "All coefficients become zero", "The target becomes categorical"], "The model may become unnecessarily complex and overfit", "Irrelevant predictors can increase variance and reduce generalization."),
                ("high", "Which method can shrink regression coefficients to reduce model complexity?", ["Ridge regression", "Breadth-first search", "K-means clustering", "Decision tree traversal"], "Ridge regression", "Ridge regression uses L2 regularization to shrink coefficients.")
            ]
        ],
        "Regression Evaluation": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "Which metric measures the average absolute prediction error?", ["MAE", "Accuracy", "Precision", "Recall"], "MAE", "Mean Absolute Error averages the absolute differences between predictions and actual values."),
                ("low", "Which metric uses squared prediction errors?", ["MSE", "Accuracy", "F1-score", "Specificity"], "MSE", "Mean Squared Error averages squared residuals."),
                ("low", "What does RMSE stand for?", ["Root Mean Squared Error", "Random Model Selection Estimate", "Regression Mean Sample Error", "Relative Model Score Evaluation"], "Root Mean Squared Error", "RMSE is the square root of mean squared error."),
                ("low", "Which metric is commonly used for regression rather than classification?", ["MAE", "Accuracy", "Recall", "Precision"], "MAE", "MAE measures numerical prediction errors."),
                ("low", "What is the ideal value of MAE for perfect predictions?", ["0", "1", "100", "-1"], "0", "A zero MAE means every prediction exactly matches its actual value."),
                ("medium", "Why is RMSE sensitive to large errors?", ["It squares residuals before averaging", "It ignores all large errors", "It uses only class labels", "It divides by the number of features"], "It squares residuals before averaging", "Squaring gives larger residuals more influence."),
                ("medium", "What does R-squared describe?", ["The proportion of target variance explained by the model", "The number of features", "The average absolute error", "The model's execution time"], "The proportion of target variance explained by the model", "R-squared compares explained variation with total variation."),
                ("medium", "Can R-squared be negative on test data?", ["Yes", "No, never", "Only for classification", "Only when there are no features"], "Yes", "A model can perform worse than the mean-prediction baseline on test data."),
                ("medium", "Which metric is expressed in the same units as the target?", ["MAE", "MSE", "R-squared", "Adjusted R-squared"], "MAE", "MAE is measured in the target's original units."),
                ("medium", "Why is a test dataset used for regression evaluation?", ["To estimate performance on unseen data", "To calculate source-code length", "To replace the target", "To create new features automatically"], "To estimate performance on unseen data", "Testing measures generalization on data not used for fitting."),
                ("high", "When is MAE often preferred over MSE?", ["When a less outlier-sensitive error measure is desired", "When errors should be squared", "When only class accuracy is needed", "When predictions are categories"], "When a less outlier-sensitive error measure is desired", "MAE is less sensitive to large residuals than squared-error metrics."),
                ("high", "What is adjusted R-squared designed to address?", ["The tendency of ordinary R-squared to increase when predictors are added", "The effect of missing target labels only", "The scale of the target variable", "The number of test examples"], "The tendency of ordinary R-squared to increase when predictors are added", "Adjusted R-squared accounts for the number of predictors and sample size."),
                ("high", "Why should regression metrics be interpreted in the context of the target scale?", ["An error value has meaning relative to the size and units of the target", "All datasets have identical target ranges", "Metrics do not depend on data", "The target is always between zero and one"], "An error value has meaning relative to the size and units of the target", "The practical significance of an error depends on the target's scale."),
                ("high", "What does a residual equal?", ["Actual value minus predicted value", "Predicted value plus actual value", "Number of features minus labels", "Training rows divided by test rows"], "Actual value minus predicted value", "A residual is commonly calculated as observed minus fitted value."),
                ("high", "Why should evaluation data not be repeatedly used for model tuning?", ["It can cause overfitting to the evaluation set", "It guarantees unbiased testing", "It removes all prediction errors", "It makes the model unsupervised"], "It can cause overfitting to the evaluation set", "Repeated tuning on test data compromises its role as an independent evaluation.")
            ]
        ],
        "Logistic Regression": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is logistic regression commonly used for?", ["Classification", "Clustering", "Sorting", "File compression"], "Classification", "Logistic regression estimates class probabilities for classification."),
                ("low", "Which function is commonly used in binary logistic regression?", ["Sigmoid function", "ReLU only", "Square root function", "Sorting function"], "Sigmoid function", "The sigmoid function maps scores to values between zero and one."),
                ("low", "What range does the sigmoid function produce?", ["Between 0 and 1", "Between -10 and 10", "Only negative values", "Any integer"], "Between 0 and 1", "Sigmoid outputs a probability-like value between zero and one."),
                ("low", "What is binary classification?", ["Classification into two classes", "Prediction of a continuous value", "Grouping without labels", "Sorting numerical values"], "Classification into two classes", "Binary classification distinguishes between two possible classes."),
                ("low", "Which is an example of logistic regression?", ["Predicting whether an email is spam", "Predicting house price as a number", "Grouping customers without labels", "Sorting an array"], "Predicting whether an email is spam", "Spam detection is a binary classification task."),
                ("medium", "What does a logistic regression model commonly estimate?", ["The probability of a class", "The exact number of clusters", "The length of a file", "The number of features only"], "The probability of a class", "The model estimates the probability of a target class."),
                ("medium", "What is a classification threshold?", ["A probability cutoff used to assign a predicted class", "A missing-value replacement", "A regression slope", "A training-file extension"], "A probability cutoff used to assign a predicted class", "The threshold converts estimated probabilities into class decisions."),
                ("medium", "What is the logit?", ["The logarithm of the odds", "The square of the probability", "The number of training examples", "The model's file name"], "The logarithm of the odds", "The logit transforms probability into log-odds."),
                ("medium", "What is multiclass logistic regression used for?", ["Predicting one class among more than two categories", "Predicting only continuous values", "Grouping without labels", "Sorting text alphabetically"], "Predicting one class among more than two categories", "Multiclass methods extend logistic regression to multiple categories."),
                ("medium", "Which loss is commonly used for logistic regression?", ["Log loss", "Mean absolute percentage error only", "Sorting loss", "K-means distance"], "Log loss", "Log loss penalizes incorrect probability estimates."),
                ("high", "Why is logistic regression called regression despite being used for classification?", ["It models a linear relationship with the log-odds of the outcome", "It always predicts a continuous target directly", "It uses no mathematical function", "It only groups unlabeled examples"], "It models a linear relationship with the log-odds of the outcome", "The model is linear in the log-odds, then probabilities are obtained through a link function."),
                ("high", "What happens when the classification threshold is increased?", ["Fewer observations are usually predicted as positive", "More observations are always predicted as positive", "The model becomes a clustering algorithm", "All probabilities become one"], "Fewer observations are usually predicted as positive", "A higher cutoff makes positive predictions harder to obtain."),
                ("high", "Which regularization methods are commonly used with logistic regression?", ["L1 and L2", "Breadth-first and depth-first", "Merge and quick", "Paging and segmentation"], "L1 and L2", "L1 and L2 penalties help control model complexity."),
                ("high", "What is a limitation of a basic logistic regression model?", ["It learns a linear decision boundary in its transformed feature space", "It cannot produce probabilities", "It requires no training data", "It is only an unsupervised algorithm"], "It learns a linear decision boundary in its transformed feature space", "Basic logistic regression has a linear boundary unless features are transformed."),
                ("high", "What does a coefficient sign indicate in logistic regression?", ["The direction of association with the log-odds, holding other features fixed", "The number of classes", "The dataset's row count", "The model's training duration"], "The direction of association with the log-odds, holding other features fixed", "Positive and negative coefficients indicate increasing or decreasing log-odds.")
            ]
        ],
        "Decision Trees": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is a decision tree?", ["A model that makes predictions using a sequence of feature-based decisions", "A database table", "A network cable", "A sorting file"], "A model that makes predictions using a sequence of feature-based decisions", "Decision trees split data using conditions on features."),
                ("low", "What is the top node of a decision tree called?", ["Root node", "Leaf node", "Terminal edge", "Final label"], "Root node", "The root node is the first decision node in the tree."),
                ("low", "What is a leaf node?", ["A terminal node that gives a prediction", "The first split", "A training dataset", "A feature column"], "A terminal node that gives a prediction", "Leaf nodes represent final predictions."),
                ("low", "What does a branch represent in a decision tree?", ["The outcome of a decision or test", "A database password", "A model's file size", "A missing dataset"], "The outcome of a decision or test", "Branches connect decisions to their possible outcomes."),
                ("low", "Can decision trees be used for classification?", ["Yes", "No", "Only for clustering", "Only for regression"], "Yes", "Decision trees can predict class labels."),
                ("medium", "Which measure can be used to select classification tree splits?", ["Gini impurity", "Mean absolute error only", "Cosine similarity only", "Network latency"], "Gini impurity", "Gini impurity measures class mixture within a node."),
                ("medium", "What is entropy in a decision tree?", ["A measure of class uncertainty or impurity", "The number of features", "A type of computer memory", "The model's file extension"], "A measure of class uncertainty or impurity", "Entropy measures uncertainty in the class distribution."),
                ("medium", "What is pruning?", ["Removing or limiting branches to reduce tree complexity", "Adding every possible branch", "Deleting training labels", "Converting a tree into a database"], "Removing or limiting branches to reduce tree complexity", "Pruning helps reduce overfitting by simplifying a tree."),
                ("medium", "What is a common advantage of decision trees?", ["They are relatively easy to interpret", "They always achieve perfect accuracy", "They never overfit", "They require no training data"], "They are relatively easy to interpret", "Tree paths can often be explained as a series of decisions."),
                ("medium", "What is tree depth?", ["The length of the longest path from root to leaf", "The number of datasets", "The number of target classes only", "The file size of the model"], "The length of the longest path from root to leaf", "Depth measures the maximum number of decision levels."),
                ("high", "Why can a very deep decision tree overfit?", ["It can learn noise and details specific to training data", "It ignores all training examples", "It always has too few splits", "It cannot represent complex patterns"], "It can learn noise and details specific to training data", "Deep trees can create highly specific rules that do not generalize."),
                ("high", "What does information gain measure?", ["The reduction in entropy after a split", "The number of rows removed", "The size of the test set", "The number of tree leaves only"], "The reduction in entropy after a split", "Information gain measures how much a split reduces uncertainty."),
                ("high", "What is a limitation of decision trees?", ["Small data changes can sometimes produce a different tree", "They cannot handle classification", "They cannot handle numerical features", "They never require tuning"], "Small data changes can sometimes produce a different tree", "Decision trees can be unstable with respect to changes in training data."),
                ("high", "What does max_depth control?", ["The maximum depth allowed for the tree", "The number of classes", "The size of each feature", "The training dataset filename"], "The maximum depth allowed for the tree", "max_depth limits how many decision levels the tree can grow."),
                ("high", "Why are ensemble methods such as random forests often used with decision trees?", ["Combining trees can improve stability and predictive performance", "They remove the need for data", "They guarantee no errors", "They convert trees into linear equations"], "Combining trees can improve stability and predictive performance", "Ensembles combine multiple trees to reduce variance and improve predictions.")
            ]
        ],
        "Classification Evaluation": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What does accuracy measure?", ["The proportion of correct predictions", "The number of model features", "The training time", "The number of clusters"], "The proportion of correct predictions", "Accuracy is the number of correct predictions divided by all predictions."),
                ("low", "What is precision?", ["The proportion of predicted positives that are actually positive", "The proportion of all examples correctly classified", "The proportion of actual positives found", "The number of false negatives"], "The proportion of predicted positives that are actually positive", "Precision measures how reliable positive predictions are."),
                ("low", "What is recall?", ["The proportion of actual positives correctly identified", "The proportion of predicted positives that are correct", "The total number of features", "The number of true negatives"], "The proportion of actual positives correctly identified", "Recall measures how many actual positive cases are found."),
                ("low", "What is a confusion matrix?", ["A table comparing actual and predicted class labels", "A list of model parameters", "A regression equation", "A data collection tool"], "A table comparing actual and predicted class labels", "A confusion matrix summarizes classification outcomes."),
                ("low", "What is a true positive?", ["A positive case correctly predicted as positive", "A negative case predicted as positive", "A positive case predicted as negative", "A negative case correctly predicted as negative"], "A positive case correctly predicted as positive", "A true positive is a correctly identified positive example."),
                ("medium", "What is a false positive?", ["A negative case incorrectly predicted as positive", "A positive case correctly predicted as positive", "A positive case predicted as negative", "A negative case correctly predicted as negative"], "A negative case incorrectly predicted as positive", "A false positive is an incorrect positive prediction."),
                ("medium", "What is a false negative?", ["A positive case incorrectly predicted as negative", "A negative case incorrectly predicted as positive", "A positive case correctly predicted as positive", "A negative case correctly predicted as negative"], "A positive case incorrectly predicted as negative", "A false negative is a missed positive example."),
                ("medium", "What is the F1-score?", ["The harmonic mean of precision and recall", "The average of accuracy and loss", "The square of recall", "The number of true negatives"], "The harmonic mean of precision and recall", "F1 combines precision and recall into one measure."),
                ("medium", "When is recall especially important?", ["When missing positive cases is costly", "When false positives are the only concern", "When there are no positive cases", "When measuring regression error"], "When missing positive cases is costly", "High recall is useful when false negatives are particularly harmful."),
                ("medium", "What does specificity measure?", ["The proportion of actual negatives correctly identified", "The proportion of predicted positives that are correct", "The number of training records", "The proportion of actual positives found"], "The proportion of actual negatives correctly identified", "Specificity measures the true negative rate."),
                ("high", "Why can accuracy be misleading on an imbalanced dataset?", ["A model can predict the majority class and still achieve high accuracy", "Accuracy never counts correct predictions", "Accuracy is a regression metric", "Accuracy ignores every class"], "A model can predict the majority class and still achieve high accuracy", "Class imbalance can make accuracy hide poor minority-class performance."),
                ("high", "What is the precision-recall trade-off?", ["Changing the decision threshold can affect precision and recall in opposite ways", "Precision and recall are always identical", "Both metrics measure regression error", "Neither metric depends on predictions"], "Changing the decision threshold can affect precision and recall in opposite ways", "Threshold changes often increase one measure while decreasing the other."),
                ("high", "What does ROC-AUC summarize?", ["The model's ability to rank positive cases above negative cases across thresholds", "The number of training rows", "The average squared regression error", "The model's file size"], "The model's ability to rank positive cases above negative cases across thresholds", "ROC-AUC summarizes discrimination across classification thresholds."),
                ("high", "Which metric is often more informative than ROC-AUC for a highly imbalanced positive class?", ["Precision-recall AUC", "Training accuracy only", "Mean squared error", "R-squared"], "Precision-recall AUC", "Precision-recall analysis focuses on positive-class retrieval and is useful under imbalance."),
                ("high", "Why should a classification threshold be selected based on the application?", ["Different error types have different practical costs", "Every application requires a threshold of zero", "Thresholds do not affect predictions", "The threshold changes the training labels"], "Different error types have different practical costs", "The threshold should reflect the consequences of false positives and false negatives.")
            ]
        ],
        "K-Means Clustering": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is K-means clustering?", ["An algorithm that divides data into K clusters", "A supervised regression method", "A sorting algorithm", "A database language"], "An algorithm that divides data into K clusters", "K-means groups data into a chosen number of clusters."),
                ("low", "What does K represent in K-means?", ["The number of clusters", "The number of features", "The number of labels", "The number of training epochs"], "The number of clusters", "K specifies how many clusters the algorithm should form."),
                ("low", "Is K-means supervised or unsupervised?", ["Unsupervised", "Supervised", "Reinforcement", "Rule-based only"], "Unsupervised", "K-means discovers groups without requiring target labels."),
                ("low", "What is a centroid?", ["The center representing a cluster", "A class label", "A missing value", "A test dataset"], "The center representing a cluster", "A centroid is the mean position of points assigned to a cluster."),
                ("low", "Which operation is central to K-means?", ["Assigning points to the nearest centroid", "Sorting all labels alphabetically", "Calculating class precision", "Building a decision tree"], "Assigning points to the nearest centroid", "K-means assigns each point to its closest cluster center."),
                ("medium", "What is the first step in a typical K-means iteration?", ["Assign each point to its nearest centroid", "Delete all centroids", "Calculate classification accuracy", "Sort the target labels"], "Assign each point to its nearest centroid", "The assignment step groups points according to their nearest center."),
                ("medium", "How are centroids updated in standard K-means?", ["By calculating the mean of points in each cluster", "By selecting the largest label", "By calculating the median class name", "By deleting the cluster"], "By calculating the mean of points in each cluster", "The update step computes each cluster's mean position."),
                ("medium", "When does K-means commonly stop?", ["When assignments or centroids stop changing significantly, or a limit is reached", "When all points are deleted", "When every cluster has one point", "When the dataset becomes labeled"], "When assignments or centroids stop changing significantly, or a limit is reached", "K-means stops after convergence or when a configured iteration limit is reached."),
                ("medium", "What is the elbow method used for?", ["Helping choose a suitable number of clusters", "Calculating classification recall", "Selecting a regression target", "Removing missing values"], "Helping choose a suitable number of clusters", "The elbow method examines within-cluster variation for different K values."),
                ("medium", "Why is feature scaling often important for K-means?", ["Distance calculations are affected by feature scales", "It converts clusters into labels", "It removes all centroids", "It guarantees the best K"], "Distance calculations are affected by feature scales", "Features with large ranges can dominate distance calculations."),
                ("high", "Which objective does standard K-means minimize?", ["Within-cluster sum of squared distances to centroids", "Classification false-positive rate", "Number of input columns", "Training dataset file size"], "Within-cluster sum of squared distances to centroids", "K-means minimizes the sum of squared distances from points to their assigned centroids."),
                ("high", "Why can K-means produce different results on different runs?", ["Its initial centroid choices can differ", "It always uses class labels", "It does not calculate distances", "It never updates centroids"], "Its initial centroid choices can differ", "Different initializations can lead to different local solutions."),
                ("high", "What is a limitation of K-means?", ["It can struggle with non-spherical clusters and outliers", "It requires labeled data", "It cannot use numerical features", "It always finds the global optimum"], "It can struggle with non-spherical clusters and outliers", "K-means works best for relatively compact clusters and is sensitive to outliers."),
                ("high", "What is K-means++ designed to improve?", ["Initial centroid selection", "Classification accuracy calculation", "Missing-value removal", "Decision-tree pruning"], "Initial centroid selection", "K-means++ spreads initial centers to improve initialization."),
                ("high", "What happens if K is set too high?", ["The data may be divided into too many small clusters", "All clusters must become identical", "The algorithm becomes supervised", "All features are removed"], "The data may be divided into too many small clusters", "An unnecessarily high K can over-segment the data.")
            ]
        ],
        "Hierarchical Clustering": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What is hierarchical clustering?", ["A method that builds a hierarchy of clusters", "A supervised regression method", "A sorting technique", "A database query"], "A method that builds a hierarchy of clusters", "Hierarchical clustering creates nested groups of data points."),
                ("low", "What is a dendrogram?", ["A tree diagram showing cluster merges or splits", "A classification accuracy table", "A regression equation", "A data-cleaning script"], "A tree diagram showing cluster merges or splits", "A dendrogram visualizes the hierarchy formed by clustering."),
                ("low", "What is agglomerative clustering?", ["A bottom-up method that merges clusters", "A top-down method that splits clusters", "A supervised classification method", "A feature-scaling method"], "A bottom-up method that merges clusters", "Agglomerative clustering starts with individual points and merges them."),
                ("low", "What is divisive clustering?", ["A top-down method that splits clusters", "A bottom-up method that merges clusters", "A regression method", "A sorting method"], "A top-down method that splits clusters", "Divisive clustering begins with one group and recursively divides it."),
                ("low", "Does hierarchical clustering require choosing K before building the hierarchy?", ["Not necessarily", "Yes, always", "It cannot form clusters", "Only when labels are provided"], "Not necessarily", "A hierarchy can be built first and cut later to choose a cluster count."),
                ("medium", "What is single linkage?", ["The minimum distance between points in two clusters", "The maximum distance between points in two clusters", "The average class label", "The distance between all dataset rows and zero"], "The minimum distance between points in two clusters", "Single linkage uses the closest pair of points across clusters."),
                ("medium", "What is complete linkage?", ["The maximum distance between points in two clusters", "The minimum distance between points in two clusters", "The mean of all target labels", "The number of clusters"], "The maximum distance between points in two clusters", "Complete linkage uses the farthest pair across two clusters."),
                ("medium", "What is average linkage?", ["The average pairwise distance between points in two clusters", "Only the shortest distance", "Only the longest distance", "The number of features divided by labels"], "The average pairwise distance between points in two clusters", "Average linkage uses the mean of pairwise distances across clusters."),
                ("medium", "What is a cluster cut in a dendrogram?", ["A selected height that determines the resulting groups", "A way to delete the dataset", "A regression coefficient", "A feature normalization value"], "A selected height that determines the resulting groups", "Cutting the dendrogram at a chosen height produces clusters."),
                ("medium", "Which type of clustering can be represented by a dendrogram?", ["Hierarchical clustering", "K-nearest neighbors classification", "Linear regression", "Logistic regression"], "Hierarchical clustering", "Dendrograms display the nested relationships produced by hierarchical clustering."),
                ("high", "What is a limitation of hierarchical clustering on large datasets?", ["It can require substantial time and memory", "It always needs target labels", "It cannot calculate distances", "It always creates only one cluster"], "It can require substantial time and memory", "Many hierarchical algorithms have high computational and storage costs."),
                ("high", "What is the chaining effect associated with single linkage?", ["Clusters can form long chains of nearby points", "Every cluster becomes a perfect circle", "All points become identical", "The algorithm always produces one point per cluster"], "Clusters can form long chains of nearby points", "Single linkage can connect clusters through sequences of close points."),
                ("high", "How does a dendrogram help select a cluster count?", ["A horizontal cut at a chosen height determines the number of groups", "It calculates the regression slope", "It removes outliers automatically", "It identifies supervised labels"], "A horizontal cut at a chosen height determines the number of groups", "The number of branches crossed by a horizontal cut gives the cluster count."),
                ("high", "What is the role of a distance metric in hierarchical clustering?", ["It measures dissimilarity between observations or clusters", "It assigns class labels from a training set", "It calculates model accuracy", "It determines the target variable"], "It measures dissimilarity between observations or clusters", "The distance metric influences which clusters are merged."),
                ("high", "What is a key difference between agglomerative and divisive clustering?", ["Agglomerative merges groups, while divisive splits groups", "Agglomerative uses labels, while divisive uses rewards", "Both always use regression", "Divisive only works with two features"], "Agglomerative merges groups, while divisive splits groups", "The two methods build the hierarchy in opposite directions.")
            ]
        ],
        "DBSCAN": [
            {"difficulty": d, "text": q, "options": o, "answer": a, "explanation": e}
            for d, q, o, a, e in [
                ("low", "What does DBSCAN stand for?", ["Density-Based Spatial Clustering of Applications with Noise", "Data-Based Sorting and Classification Network", "Dynamic Binary Search Clustering Algorithm", "Database Sequence Control and Analysis"], "Density-Based Spatial Clustering of Applications with Noise", "DBSCAN is a density-based clustering algorithm."),
                ("low", "Is DBSCAN supervised or unsupervised?", ["Unsupervised", "Supervised", "Reinforcement", "Rule-based only"], "Unsupervised", "DBSCAN discovers clusters without target labels."),
                ("low", "Which parameter defines the neighborhood radius in DBSCAN?", ["Epsilon", "MinPts", "K", "Learning rate"], "Epsilon", "Epsilon defines the radius used to find neighboring points."),
                ("low", "What does MinPts represent?", ["The minimum number of points required in a neighborhood", "The number of target classes", "The number of features", "The maximum number of clusters"], "The minimum number of points required in a neighborhood", "MinPts determines the minimum neighborhood density."),
                ("low", "Can DBSCAN identify noise points?", ["Yes", "No", "Only with labels", "Only after regression"], "Yes", "DBSCAN can mark points that do not belong to dense clusters as noise."),
                ("medium", "What is a core point?", ["A point with at least MinPts points in its epsilon neighborhood", "A point with no neighbors", "The center of every K-means cluster", "A point with a known class label"], "A point with at least MinPts points in its epsilon neighborhood", "Core points satisfy the required neighborhood density."),
                ("medium", "What is a border point?", ["A point near a core point that does not itself meet the core-point density requirement", "A point that must be noise", "The first point in a dataset", "A point with every possible neighbor"], "A point near a core point that does not itself meet the core-point density requirement", "Border points are density-reachable from a core point but are not core points."),
                ("medium", "What is a noise point in DBSCAN?", ["A point not assigned to any cluster", "A point that is always a centroid", "A point with a target label", "The first point in the dataset"], "A point not assigned to any cluster", "Noise points are not density-reachable from a core point."),
                ("medium", "Does DBSCAN require the number of clusters to be specified in advance?", ["No", "Yes, always", "Only for two clusters", "Only for labeled data"], "No", "DBSCAN discovers the number of clusters from the data density."),
                ("medium", "Which type of cluster shape can DBSCAN often identify?", ["Arbitrarily shaped dense clusters", "Only perfectly spherical clusters", "Only straight lines", "Only single-point clusters"], "Arbitrarily shaped dense clusters", "Density connectivity allows DBSCAN to identify non-spherical cluster shapes."),
                ("high", "What can happen if epsilon is too small?", ["Many points may be classified as noise", "All points must form one cluster", "Every point becomes a core point", "The algorithm becomes supervised"], "Many points may be classified as noise", "A small neighborhood radius may not contain enough nearby points."),
                ("high", "What can happen if epsilon is too large?", ["Separate clusters may be merged into one large cluster", "All points become noise", "The algorithm stops calculating distances", "The number of features becomes zero"], "Separate clusters may be merged into one large cluster", "A large neighborhood radius can connect otherwise separate groups."),
                ("high", "What is a limitation of DBSCAN when clusters have very different densities?", ["One global epsilon value may not work well for all clusters", "It cannot identify noise", "It requires every point to have a label", "It only supports regression"], "One global epsilon value may not work well for all clusters", "Different density levels can make parameter selection difficult."),
                ("high", "How does DBSCAN differ from K-means?", ["DBSCAN uses density and can identify noise, while K-means uses a chosen K", "DBSCAN always requires K, while K-means does not", "Both always require labeled data", "K-means identifies noise by default"], "DBSCAN uses density and can identify noise, while K-means uses a chosen K", "DBSCAN is density-based, whereas K-means partitions data around K centroids."),
                ("high", "Why is feature scaling important for DBSCAN when using Euclidean distance?", ["Feature scales affect neighborhood distances and density estimates", "It converts the algorithm into supervised learning", "It removes the need for epsilon", "It guarantees equal cluster sizes"], "Feature scales affect neighborhood distances and density estimates", "Scaling can prevent large-range features from dominating distance calculations.")
            ]
        ]
    },
        "Operating Systems": {
        "OS Functions": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What is the main purpose of an operating system?", ["Manage computer resources", "Create websites", "Design images", "Edit videos"], "Manage computer resources", "An operating system manages hardware and software resources."),
                ("low", "Which of these is an operating system?", ["Windows", "Python", "HTML", "MySQL"], "Windows", "Windows is an operating system."),
                ("low", "Which component manages files in an operating system?", ["File system", "Compiler", "Browser", "Text editor"], "File system", "The file system organizes and manages files."),
                ("low", "Which resource does an operating system manage?", ["CPU", "Keyboard layout only", "Website design", "Image size"], "CPU", "The OS manages CPU time and other system resources."),
                ("low", "What provides an interface between users and computer hardware?", ["Operating system", "Printer", "Scanner", "Monitor"], "Operating system", "The operating system acts as an interface between users and hardware."),
                ("medium", "Which OS function allocates memory to programs?", ["Memory management", "File compression", "Printing", "Networking only"], "Memory management", "Memory management allocates and releases memory."),
                ("medium", "Which function controls the execution of processes?", ["Process management", "File formatting", "Screen brightness", "Data encryption only"], "Process management", "Process management controls process creation and execution."),
                ("medium", "What is the purpose of device management?", ["Control input and output devices", "Create databases", "Compile programs", "Design interfaces"], "Control input and output devices", "Device management coordinates hardware devices."),
                ("medium", "Which OS function helps protect system resources?", ["Security management", "Text editing", "Image processing", "Web designing"], "Security management", "Security management protects data and system resources."),
                ("medium", "What does the OS do when multiple programs need the CPU?", ["Schedules CPU time", "Deletes all programs", "Stops the computer", "Formats the disk"], "Schedules CPU time", "CPU scheduling decides which process gets CPU time."),
                ("high", "Which operating system function prevents unauthorized access to resources?", ["Protection and security", "Process creation", "File naming", "Disk formatting"], "Protection and security", "Protection and security control access to system resources."),
                ("high", "What is the main benefit of resource allocation by an OS?", ["Efficient sharing of system resources", "Increasing monitor size", "Removing all applications", "Disabling memory"], "Efficient sharing of system resources", "Resource allocation helps programs use hardware efficiently."),
                ("high", "Which OS activity keeps track of free and allocated memory?", ["Memory tracking", "File printing", "Network browsing", "User registration"], "Memory tracking", "The OS tracks memory usage and availability."),
                ("high", "Why does an OS provide an interrupt handling mechanism?", ["To respond to hardware and software events", "To increase file names", "To create folders automatically", "To change programming languages"], "To respond to hardware and software events", "Interrupt handling allows the OS to respond to important events."),
                ("high", "Which OS function coordinates access to shared resources?", ["Resource management", "Image editing", "Web hosting only", "Code translation"], "Resource management", "Resource management coordinates access to shared system resources.")
            ]
        ],
        "Types of Operating Systems": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "Which operating system allows multiple users to use a computer system?", ["Multi-user OS", "Single-user OS", "Batch OS", "Embedded OS"], "Multi-user OS", "A multi-user OS supports multiple users."),
                ("low", "Which OS executes jobs in groups without direct user interaction?", ["Batch OS", "Real-time OS", "Mobile OS", "Distributed OS"], "Batch OS", "Batch systems process grouped jobs."),
                ("low", "Which OS is commonly used in smartphones?", ["Mobile OS", "Batch OS", "Mainframe OS", "Network OS"], "Mobile OS", "Mobile operating systems are designed for smartphones and tablets."),
                ("low", "Which OS is designed to respond within strict time limits?", ["Real-time OS", "Batch OS", "Single-user OS", "Desktop OS"], "Real-time OS", "Real-time systems must respond within specified deadlines."),
                ("low", "Which OS supports one user at a time?", ["Single-user OS", "Multi-user OS", "Distributed OS", "Network OS"], "Single-user OS", "A single-user OS is designed for one user at a time."),
                ("medium", "Which operating system allows several programs to run seemingly at the same time?", ["Multitasking OS", "Batch OS", "Single-tasking OS", "Embedded OS"], "Multitasking OS", "A multitasking OS shares CPU time among programs."),
                ("medium", "Which OS manages a group of connected computers as a system?", ["Distributed OS", "Single-user OS", "Batch OS", "Mobile OS"], "Distributed OS", "A distributed OS coordinates multiple connected computers."),
                ("medium", "Which operating system provides services to computers over a network?", ["Network OS", "Batch OS", "Single-tasking OS", "Real-time OS"], "Network OS", "A network OS manages network resources and services."),
                ("medium", "Which OS is commonly used in systems with strict timing requirements?", ["Real-time OS", "Desktop OS", "Batch OS", "Multi-user OS"], "Real-time OS", "Real-time OS is used where timely responses are important."),
                ("medium", "Which type of OS is commonly used in appliances and dedicated devices?", ["Embedded OS", "Desktop OS", "Batch OS", "Multi-user OS"], "Embedded OS", "Embedded operating systems are designed for specific devices."),
                ("high", "Which real-time OS type guarantees that critical deadlines are met?", ["Hard real-time OS", "Soft real-time OS", "Batch OS", "Time-sharing OS"], "Hard real-time OS", "Hard real-time systems must meet their deadlines."),
                ("high", "What is a key feature of a time-sharing operating system?", ["CPU time is divided among users or processes", "Only one job can ever run", "It does not use memory", "It works without a CPU"], "CPU time is divided among users or processes", "Time-sharing provides each process or user with CPU time."),
                ("high", "Which OS type is best suited for controlling an industrial robot with strict deadlines?", ["Real-time OS", "Batch OS", "Desktop OS", "Single-user OS"], "Real-time OS", "Industrial control often requires predictable response times."),
                ("high", "What distinguishes a distributed OS from a standalone OS?", ["It coordinates resources across multiple computers", "It runs only one application", "It cannot communicate over networks", "It has no file system"], "It coordinates resources across multiple computers", "A distributed OS manages resources across connected machines."),
                ("high", "Which system is most suitable for processing payroll jobs periodically in groups?", ["Batch operating system", "Real-time operating system", "Mobile operating system", "Embedded operating system"], "Batch operating system", "Batch processing is suitable for grouped jobs such as payroll.")
            ]
        ],
        "System Calls": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What is a system call?", ["A request for an OS service", "A type of monitor", "A hardware cable", "A database table"], "A request for an OS service", "A system call allows a program to request an operating system service."),
                ("low", "Which system call is used to create a process in Unix-like systems?", ["fork()", "printf()", "strlen()", "scanf()"], "fork()", "fork() creates a new process."),
                ("low", "Which system call is commonly used to open a file?", ["open()", "close()", "read()", "write()"], "open()", "open() requests access to a file."),
                ("low", "Which system call is used to terminate a process?", ["exit()", "open()", "read()", "malloc()"], "exit()", "exit() terminates the calling process."),
                ("low", "Which system call reads data from a file descriptor in Unix-like systems?", ["read()", "fork()", "exec()", "wait()"], "read()", "read() obtains data from a file descriptor."),
                ("medium", "Which system call family replaces a process image with a new program?", ["exec()", "fork()", "wait()", "close()"], "exec()", "The exec family loads and runs a new program in the process."),
                ("medium", "Which system call allows a parent process to wait for a child process?", ["wait()", "open()", "write()", "chmod()"], "wait()", "wait() allows a parent to wait for a child process."),
                ("medium", "Which system call is used to write data to a file descriptor?", ["write()", "read()", "fork()", "wait()"], "write()", "write() sends data to a file descriptor."),
                ("medium", "Which system call closes an opened file descriptor?", ["close()", "open()", "exec()", "fork()"], "close()", "close() releases the file descriptor."),
                ("medium", "System calls provide an interface between which two components?", ["User programs and the operating system", "Monitor and keyboard", "Printer and scanner", "Two programming languages"], "User programs and the operating system", "System calls connect application requests to OS services."),
                ("high", "What happens during a system call that requires kernel service?", ["Execution switches to kernel mode", "The CPU is permanently stopped", "The process becomes a file", "The monitor restarts"], "Execution switches to kernel mode", "The CPU enters kernel mode to perform privileged OS operations."),
                ("high", "Why are system calls important for protection?", ["They provide controlled access to kernel services", "They allow every program direct hardware control", "They remove memory protection", "They disable process scheduling"], "They provide controlled access to kernel services", "System calls provide a controlled interface to protected resources."),
                ("high", "Which combination is commonly used to create and execute a new program in Unix-like systems?", ["fork() and exec()", "read() and close()", "printf() and scanf()", "open() and strlen()"], "fork() and exec()", "fork() creates a child process and exec() loads a new program."),
                ("high", "What is the main difference between a library function and a system call?", ["A system call requests a kernel service", "A library function always controls hardware directly", "A system call is always a user interface", "There is no possible difference"], "A system call requests a kernel service", "A system call enters the OS to request a kernel service."),
                ("high", "Which system call is useful for obtaining information about a process identifier?", ["getpid()", "write()", "close()", "exec()"], "getpid()", "getpid() returns the process ID of the calling process.")
            ]
        ],
        "Process States": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What is a process?", ["A program in execution", "A saved document", "A computer cable", "A printer"], "A program in execution", "A process is an executing instance of a program."),
                ("low", "Which state means a process is currently executing?", ["Running", "Ready", "Waiting", "New"], "Running", "A running process is currently using the CPU."),
                ("low", "Which state means a process is waiting for CPU time?", ["Ready", "Running", "Terminated", "Blocked"], "Ready", "A ready process can run when the CPU is available."),
                ("low", "Which state means a process is waiting for an event?", ["Waiting", "Running", "Ready", "New"], "Waiting", "A waiting process is waiting for an event or resource."),
                ("low", "Which state represents a newly created process?", ["New", "Running", "Ready", "Terminated"], "New", "New represents the process creation stage."),
                ("medium", "What happens when a running process requests I/O?", ["It moves to the waiting state", "It moves directly to terminated", "It becomes a new process", "It deletes the operating system"], "It moves to the waiting state", "The process waits until the I/O operation completes."),
                ("medium", "What happens when an I/O operation completes for a waiting process?", ["It moves to the ready state", "It is always terminated", "It becomes a new process", "It remains permanently blocked"], "It moves to the ready state", "After the event completes, the process can become ready."),
                ("medium", "Which transition occurs when the CPU scheduler selects a ready process?", ["Ready to Running", "Running to New", "Waiting to Terminated", "New to Waiting"], "Ready to Running", "The scheduler dispatches a ready process to the CPU."),
                ("medium", "Which event commonly moves a running process back to ready?", ["Time slice expiration", "File deletion", "Computer shutdown only", "Process creation"], "Time slice expiration", "A process may return to ready when its time slice expires."),
                ("medium", "Which state indicates that a process has finished execution?", ["Terminated", "Ready", "Waiting", "New"], "Terminated", "A terminated process has completed or been stopped."),
                ("high", "Which transition is caused by an interrupt that preempts a running process?", ["Running to Ready", "Ready to New", "Waiting to New", "Terminated to Running"], "Running to Ready", "A preempted process can return to the ready queue."),
                ("high", "Why can a process not move directly from waiting to running in the usual five-state model?", ["It must first become ready", "It must be deleted", "It must become new", "It must terminate first"], "It must first become ready", "After the awaited event, the process becomes ready for CPU scheduling."),
                ("high", "What is the purpose of a process state transition?", ["To represent changes in process execution status", "To change the computer's physical size", "To rename the operating system", "To increase disk capacity"], "To represent changes in process execution status", "State transitions describe how a process moves through its lifecycle."),
                ("high", "A process is ready but cannot execute because another process is using the CPU. What is its state?", ["Ready", "Waiting", "Terminated", "New"], "Ready", "The process is prepared to run but is waiting for CPU allocation."),
                ("high", "Which event usually moves a process from new to ready?", ["Admission by the long-term scheduler", "Completion of its execution", "I/O failure", "Expiration of a time slice"], "Admission by the long-term scheduler", "The long-term scheduler admits a new process into the ready queue.")
            ]
        ],
        "Process Control Block": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What does PCB stand for in operating systems?", ["Process Control Block", "Program Code Base", "Primary Control Bus", "Process Computing Buffer"], "Process Control Block", "PCB stands for Process Control Block."),
                ("low", "What does a PCB store?", ["Information about a process", "Only images", "Only user passwords", "Printer settings"], "Information about a process", "The PCB stores information needed to manage a process."),
                ("low", "Which information is stored in a PCB?", ["Process ID", "Monitor size", "Keyboard color", "Screen resolution"], "Process ID", "The PCB contains the process identifier."),
                ("low", "Which PCB field stores the current process status?", ["Process state", "File extension", "Network name", "Display mode"], "Process state", "The PCB records whether the process is ready, running, or waiting."),
                ("low", "Which component stores the CPU register values of a process?", ["PCB", "Printer", "Compiler", "Browser"], "PCB", "The PCB stores saved CPU register information."),
                ("medium", "Why does a PCB store the program counter?", ["To know the next instruction to execute", "To store the user's name", "To count files on disk", "To measure screen size"], "To know the next instruction to execute", "The program counter identifies the next instruction for the process."),
                ("medium", "Which PCB information helps the OS schedule a process?", ["Scheduling information", "Image resolution", "File color", "Browser history"], "Scheduling information", "Scheduling information helps determine process priority and queue placement."),
                ("medium", "What is the role of memory management information in a PCB?", ["It records memory-related details of a process", "It controls monitor brightness", "It stores audio volume", "It changes file names"], "It records memory-related details of a process", "Memory information helps the OS manage the process address space."),
                ("medium", "When is PCB information especially important?", ["During context switching", "During screen cleaning", "During keyboard replacement", "During printing only"], "During context switching", "The OS saves and restores process information during context switching."),
                ("medium", "Which information may be included in a PCB for tracking resources?", ["I/O status information", "Wallpaper image", "Mouse color", "Font style"], "I/O status information", "The PCB can store information about I/O devices and open resources."),
                ("high", "What happens to a process's CPU context during a context switch?", ["It is saved in its PCB", "It is permanently deleted", "It is copied to the monitor", "It is converted into a file"], "It is saved in its PCB", "The OS saves the current execution context so it can be restored later."),
                ("high", "Why does each process need its own PCB?", ["Each process has separate execution and management information", "All processes must share one process ID", "A PCB stores only the operating system name", "It is used only for printing"], "Each process has separate execution and management information", "Separate PCBs allow the OS to track each process independently."),
                ("high", "Which data is required to resume a suspended process correctly?", ["Saved registers and program counter", "Monitor resolution only", "Printer model", "File color"], "Saved registers and program counter", "The saved CPU context allows execution to continue from the correct point."),
                ("high", "What may happen if a process's PCB is corrupted?", ["The OS may lose correct process management information", "The monitor becomes larger", "The keyboard changes language automatically", "All files become images"], "The OS may lose correct process management information", "Corrupted PCB data can prevent correct tracking or resumption of a process."),
                ("high", "Which OS structure is commonly used to maintain information about all active processes?", ["Process table containing PCBs", "Image library", "Browser cache", "Printer queue only"], "Process table containing PCBs", "The process table maintains process control information for the OS.")
            ]
        ],
        "Threads": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What is a thread?", ["A lightweight unit of execution", "A storage device", "A programming language", "A network cable"], "A lightweight unit of execution", "A thread is a basic unit of CPU execution within a process."),
                ("low", "Which resources are commonly shared by threads of the same process?", ["Code and data", "Separate computers", "Different operating systems", "Physical keyboards"], "Code and data", "Threads in one process commonly share code and data."),
                ("low", "Which item is private to each thread?", ["Stack", "Process code", "Global data", "Heap of the process"], "Stack", "Each thread generally has its own stack."),
                ("low", "What is multithreading?", ["Running multiple threads within a process", "Using multiple monitors", "Storing multiple files", "Installing multiple operating systems"], "Running multiple threads within a process", "Multithreading allows multiple execution paths within a process."),
                ("low", "Which unit is generally smaller: a process or a thread?", ["Thread", "Process", "Both are always identical", "Neither"], "Thread", "A thread is a smaller execution unit within a process."),
                ("medium", "What is one advantage of multithreading?", ["Improved responsiveness", "No need for memory", "Removal of the CPU", "Permanent elimination of errors"], "Improved responsiveness", "Multithreading can keep an application responsive while work continues."),
                ("medium", "What does a thread typically have its own copy of?", ["Program counter", "Process code", "Global variables", "Shared heap"], "Program counter", "Each thread has its own program counter."),
                ("medium", "Which type of thread is managed by a user-level thread library?", ["User-level thread", "Kernel-level thread", "Hardware thread only", "Distributed process"], "User-level thread", "User-level threads are managed by a thread library in user space."),
                ("medium", "Which threads are directly managed by the operating system kernel?", ["Kernel-level threads", "User-level threads", "Database threads only", "File system threads only"], "Kernel-level threads", "The OS kernel manages kernel-level threads."),
                ("medium", "Why can threads communicate efficiently within the same process?", ["They share the process address space", "They always use separate computers", "They cannot access common data", "They require a separate OS"], "They share the process address space", "Shared address space makes communication easier, though synchronization is needed."),
                ("high", "What is a common challenge when multiple threads access shared data?", ["Race condition", "File extension", "Screen resolution", "Disk formatting"], "Race condition", "Concurrent access can produce incorrect results without synchronization."),
                ("high", "Which mechanism helps protect shared data from simultaneous unsafe access?", ["Mutex lock", "Compiler warning only", "File extension", "Web browser"], "Mutex lock", "A mutex allows only one thread at a time into a protected critical section."),
                ("high", "What is a major difference between user-level and kernel-level threads?", ["Who manages the threads", "The color of the interface", "The size of the monitor", "The programming language used"], "Who manages the threads", "User-level threads are managed by a library, while kernel threads are managed by the OS."),
                ("high", "What is the benefit of running threads on multiple CPU cores?", ["Threads may execute in parallel", "All threads become files", "Memory is no longer needed", "The operating system is removed"], "Threads may execute in parallel", "Multiple cores can execute different threads simultaneously."),
                ("high", "Why is synchronization needed in multithreaded programs?", ["To coordinate access to shared resources", "To increase file names", "To disable CPU scheduling", "To remove all process states"], "To coordinate access to shared resources", "Synchronization helps prevent race conditions and inconsistent data.")
            ]
        ],
        "FCFS Scheduling": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What does FCFS stand for?", ["First Come First Served", "Fast CPU First System", "First Computer File Storage", "Fixed Core File Scheduling"], "First Come First Served", "FCFS means First Come First Served."),
                ("low", "Which process is selected first in FCFS scheduling?", ["The process that arrives first", "The process with the shortest name", "The process with the largest ID", "A random process"], "The process that arrives first", "FCFS follows arrival order."),
                ("low", "Which data structure is commonly used for FCFS scheduling?", ["Queue", "Stack", "Tree", "Graph"], "Queue", "A queue follows first-in, first-out order."),
                ("low", "Is FCFS scheduling preemptive by default?", ["No", "Yes", "Always both", "It does not schedule processes"], "No", "Basic FCFS is a non-preemptive scheduling algorithm."),
                ("low", "Which principle does FCFS follow?", ["FIFO", "LIFO", "Random selection", "Priority only"], "FIFO", "FCFS follows first-in, first-out order."),
                ("medium", "What is the convoy effect in FCFS scheduling?", ["Short processes wait behind a long process", "All processes run simultaneously", "Processes are deleted", "The CPU remains permanently idle"], "Short processes wait behind a long process", "A long process can make many short processes wait."),
                ("medium", "Which scheduling method is simple to implement?", ["FCFS", "Shortest Remaining Time First", "Multilevel Feedback Queue", "Priority with aging"], "FCFS", "FCFS is simple because it follows arrival order."),
                ("medium", "If all processes arrive at the same time, what determines FCFS order?", ["Their order in the ready queue", "Their memory size only", "Their process names alphabetically", "Their file extensions"], "Their order in the ready queue", "When arrival times are equal, the given queue order is used."),
                ("medium", "What is waiting time in CPU scheduling?", ["Time spent waiting in the ready queue", "Time spent creating a file", "Time spent shutting down the computer", "Total disk capacity"], "Time spent waiting in the ready queue", "Waiting time measures time spent ready but not executing."),
                ("medium", "What is turnaround time?", ["Completion time minus arrival time", "Arrival time minus burst time", "Waiting time minus arrival time", "CPU speed multiplied by memory"], "Completion time minus arrival time", "Turnaround time is the total time from arrival to completion."),
                ("high", "Three processes arrive together with burst times 4, 3, and 2 in that order. What is the waiting time of the third process under FCFS?", ["7", "4", "3", "9"], "7", "The third process waits for the first two: 4 + 3 = 7 time units."),
                ("high", "For processes with burst times 5, 2, and 3 arriving in that order at time zero, what is the average waiting time under FCFS?", ["4.33", "3.00", "5.00", "6.33"], "4.33", "Waiting times are 0, 5, and 7. Their average is 12 divided by 3, or 4."),
                ("high", "Which situation can make FCFS have a high average waiting time?", ["A long CPU burst arrives before short bursts", "All processes have zero burst time", "There is no ready queue", "The CPU has no instructions"], "A long CPU burst arrives before short bursts", "A long first process can delay all following processes."),
                ("high", "A process arrives at time 2 and completes at time 10. What is its turnaround time?", ["8", "12", "10", "2"], "8", "Turnaround time is completion time minus arrival time: 10 - 2 = 8."),
                ("high", "Why is FCFS considered fair in terms of arrival order?", ["Processes are served in the order they arrive", "Shortest processes always run first", "Priority is changed randomly", "Processes are selected by memory size"], "Processes are served in the order they arrive", "FCFS does not allow later arrivals to jump ahead of earlier ones.")
            ]
        ],
        "SJF Scheduling": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What does SJF stand for?", ["Shortest Job First", "System Job Format", "Simple Java Function", "Shortest Jump File"], "Shortest Job First", "SJF means Shortest Job First."),
                ("low", "Which process is selected first in SJF scheduling?", ["The process with the shortest CPU burst", "The process with the largest ID", "The process that uses most memory", "A random process"], "The process with the shortest CPU burst", "SJF selects the shortest available CPU burst."),
                ("low", "Which SJF version is non-preemptive?", ["Non-preemptive SJF", "Round Robin", "FCFS only", "Shortest Remaining Time First"], "Non-preemptive SJF", "Non-preemptive SJF does not interrupt a running process."),
                ("low", "What is the preemptive version of SJF commonly called?", ["Shortest Remaining Time First", "First Come First Served", "Priority Queue", "Batch Scheduling"], "Shortest Remaining Time First", "Shortest Remaining Time First is the preemptive form of SJF."),
                ("low", "Which scheduling algorithm can reduce average waiting time?", ["SJF", "Random scheduling", "Unordered scheduling", "No scheduling"], "SJF", "SJF can minimize average waiting time when burst times are known."),
                ("medium", "What information is needed to make an ideal SJF decision?", ["CPU burst time", "Monitor size", "File name", "Network address"], "CPU burst time", "SJF needs the expected CPU burst duration."),
                ("medium", "What is a limitation of SJF scheduling?", ["Exact future CPU burst times are difficult to know", "It cannot use a CPU", "It does not support processes", "It requires no scheduling information"], "Exact future CPU burst times are difficult to know", "The OS usually estimates rather than knows future CPU bursts."),
                ("medium", "What can happen to long processes under repeated SJF scheduling?", ["Starvation", "Guaranteed immediate execution", "Automatic termination", "No waiting"], "Starvation", "Long jobs may wait repeatedly while shorter jobs are selected."),
                ("medium", "Which method may help estimate the next CPU burst?", ["Exponential averaging", "Image compression", "File sorting", "Disk formatting"], "Exponential averaging", "Exponential averaging uses previous bursts to estimate the next one."),
                ("medium", "In non-preemptive SJF, when does the selected process give up the CPU?", ["When its CPU burst finishes or it blocks", "Whenever a shorter process arrives", "After one instruction always", "Only when the computer shuts down"], "When its CPU burst finishes or it blocks", "Non-preemptive SJF lets the selected process continue until it blocks or finishes its CPU burst."),
                ("high", "Three processes arrive at time zero with burst times 6, 2, and 4. What is the waiting time of the process with burst time 4 under non-preemptive SJF?", ["2", "4", "6", "8"], "2", "The process with burst 2 runs first, so the burst-4 process waits 2 time units."),
                ("high", "Three processes arrive together with burst times 6, 2, and 4. What is the average waiting time under non-preemptive SJF?", ["2.67", "4.00", "3.33", "6.00"], "2.67", "The order is 2, 4, 6. Waiting times are 0, 2, and 6, giving an average of 8/3 = 2.67."),
                ("high", "In preemptive SJF, a new process arrives with a shorter remaining time than the running process. What happens?", ["The running process may be preempted", "The new process is always terminated", "Both processes are deleted", "The CPU stops permanently"], "The running process may be preempted", "Shortest Remaining Time First can switch to the process with the smaller remaining burst."),
                ("high", "Why can SJF be optimal for average waiting time under suitable assumptions?", ["It runs shorter CPU bursts before longer ones", "It always selects the oldest process", "It ignores burst times", "It gives every process the same time slice"], "It runs shorter CPU bursts before longer ones", "Shorter jobs complete earlier, reducing total waiting under the standard assumptions."),
                ("high", "Which issue occurs when long processes wait indefinitely because short processes keep arriving?", ["Starvation", "Deadlock prevention", "Context saving", "Memory paging"], "Starvation", "Repeated preference for short jobs can cause long jobs to starve.")
            ]
        ],
        "Round Robin Scheduling": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "Which scheduling algorithm uses a time quantum?", ["Round Robin", "FCFS", "Non-preemptive SJF", "Batch scheduling"], "Round Robin", "Round Robin assigns each process a fixed time quantum."),
                ("low", "What is a time quantum?", ["A fixed CPU time slice", "A memory address", "A file size", "A process identifier"], "A fixed CPU time slice", "A time quantum is the maximum CPU time given in one turn."),
                ("low", "Is Round Robin preemptive?", ["Yes", "No", "It never uses a CPU", "Only for files"], "Yes", "A process can be preempted when its time quantum expires."),
                ("low", "Which data structure is commonly used in Round Robin scheduling?", ["Circular queue", "Binary tree", "Stack", "Hash table"], "Circular queue", "The ready queue is treated as a circular sequence."),
                ("low", "What happens when a process does not finish within its time quantum?", ["It returns to the ready queue", "It is always deleted", "It becomes a file", "The computer shuts down"], "It returns to the ready queue", "The process is preempted and placed at the end of the ready queue."),
                ("medium", "What happens if the time quantum is extremely large?", ["Round Robin behaves similarly to FCFS", "It becomes SJF", "All processes stop", "It removes context switching"], "Round Robin behaves similarly to FCFS", "A very large quantum may let each process finish before another gets CPU time."),
                ("medium", "What happens if the time quantum is too small?", ["Context-switching overhead increases", "All processes finish instantly", "Memory becomes unlimited", "The ready queue disappears"], "Context-switching overhead increases", "Very small time slices cause frequent context switches."),
                ("medium", "What is the main benefit of Round Robin for interactive systems?", ["Fair CPU sharing among ready processes", "Only long jobs can execute", "No process can be interrupted", "It removes the need for memory"], "Fair CPU sharing among ready processes", "Each ready process gets a turn to use the CPU."),
                ("medium", "When does a process leave the ready queue in Round Robin?", ["When it is selected to run", "When a file is created", "When the monitor is turned off", "When another user logs in"], "When it is selected to run", "The scheduler selects the next process from the ready queue."),
                ("medium", "Which factor strongly affects Round Robin performance?", ["Time quantum size", "Monitor resolution", "File extension", "Keyboard type"], "Time quantum size", "The time quantum affects response time and context-switching overhead."),
                ("high", "A process needs 5 time units and receives a quantum of 2. How many CPU turns does it need if it runs without interruption from other work?", ["3", "2", "4", "5"], "3", "It uses 2, 2, and 1 time units, requiring three turns."),
                ("high", "Two processes arrive together with burst times 4 and 3, and the quantum is 2. What is the completion time of the second process under Round Robin?", ["7", "5", "6", "4"], "7", "P1 runs from 0 to 2, P2 from 2 to 4, P1 from 4 to 6, and P2 finishes at 7."),
                ("high", "What is the effect of increasing the Round Robin time quantum?", ["Fewer context switches may occur", "Every process becomes shorter", "The CPU speed decreases automatically", "The ready queue becomes a stack"], "Fewer context switches may occur", "A larger quantum generally reduces the frequency of context switches."),
                ("high", "Why is Round Robin suitable for time-sharing systems?", ["It gives processes regular opportunities to use the CPU", "It always runs the longest process first", "It prevents all interrupts", "It executes only batch jobs"], "It gives processes regular opportunities to use the CPU", "Regular time slices support responsive sharing among processes."),
                ("high", "What happens when a process finishes before its time quantum expires?", ["The CPU is assigned to the next ready process", "It must wait for the full quantum", "It is restarted immediately", "The OS stops scheduling"], "The CPU is assigned to the next ready process", "The finished process leaves the system and the scheduler selects another ready process.")
            ]
        ],
        "Paging": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What is paging in memory management?", ["Dividing memory into fixed-size blocks", "Dividing files into paragraphs", "Increasing CPU speed", "Creating user accounts"], "Dividing memory into fixed-size blocks", "Paging divides virtual memory into pages and physical memory into frames."),
                ("low", "What is a page?", ["A fixed-size block of virtual memory", "A CPU register", "A disk cable", "A process ID"], "A fixed-size block of virtual memory", "A page is a fixed-size unit of virtual memory."),
                ("low", "What is a frame?", ["A fixed-size block of physical memory", "A program instruction", "A file extension", "A network packet"], "A fixed-size block of physical memory", "A frame is a fixed-size unit of physical memory."),
                ("low", "Which table maps pages to frames?", ["Page table", "File table", "Process queue", "Symbol table"], "Page table", "The page table stores page-to-frame mappings."),
                ("low", "Does paging require contiguous physical memory for a process?", ["No", "Yes, always", "Only for files", "Only for printers"], "No", "Pages can be placed in different available physical frames."),
                ("medium", "What is a page fault?", ["An access to a page that is not currently in physical memory", "A printer error", "A CPU overheating event", "A file naming error"], "An access to a page that is not currently in physical memory", "A page fault occurs when the required page is not present in RAM."),
                ("medium", "What is the purpose of a Translation Lookaside Buffer (TLB)?", ["Cache recent address translations", "Store all user files", "Schedule CPU processes", "Control monitor brightness"], "Cache recent address translations", "The TLB speeds up virtual-to-physical address translation."),
                ("medium", "What does the offset in a logical address identify?", ["The position within a page", "The process priority", "The file name", "The CPU scheduling order"], "The position within a page", "The offset identifies a byte or location within a page."),
                ("medium", "What is internal fragmentation in paging?", ["Unused space inside an allocated frame", "Free space between files", "A missing page table", "A CPU scheduling delay"], "Unused space inside an allocated frame", "The last page may not use all of its allocated frame."),
                ("medium", "Which information is commonly stored in a page table entry?", ["Frame number and status bits", "Monitor model", "User's full address", "Keyboard language"], "Frame number and status bits", "A page table entry can contain the frame number and protection or status bits."),
                ("high", "A system has a page size of 1 KB. How many pages are needed for a 4 KB process?", ["4", "2", "8", "16"], "4", "The process size divided by page size is 4 KB / 1 KB = 4 pages."),
                ("high", "A logical address has page number 3 and offset 100. What does the offset represent?", ["Location 100 within page 3", "Physical frame 100", "Process number 3", "Page size 100 KB"], "Location 100 within page 3", "The offset specifies the position within the selected page."),
                ("high", "What is the main purpose of demand paging?", ["Load pages into memory only when needed", "Load every possible page at startup", "Remove virtual memory", "Disable the page table"], "Load pages into memory only when needed", "Demand paging brings pages into RAM when they are referenced."),
                ("high", "Which problem may occur when a system spends most of its time handling page faults?", ["Thrashing", "Starvation in CPU scheduling only", "Compilation", "Dead code elimination"], "Thrashing", "Thrashing occurs when excessive paging reduces useful CPU work."),
                ("high", "If page size is 2 KB, how many pages are required for a 10 KB process?", ["5", "2", "10", "20"], "5", "The number of pages is 10 KB divided by 2 KB, which equals 5.")
            ]
        ],
        "Segmentation": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What is segmentation in memory management?", ["Dividing a program into logical units", "Dividing CPU time into slices", "Dividing a disk into tracks only", "Creating network connections"], "Dividing a program into logical units", "Segmentation divides a program into logical parts such as code and data."),
                ("low", "Which is an example of a segment?", ["Code segment", "CPU fan", "Keyboard key", "Network cable"], "Code segment", "A program may contain code, data, and stack segments."),
                ("low", "Are segments usually fixed in size?", ["No", "Yes, all are identical", "Only the code segment", "Only the stack"], "No", "Segments have different sizes based on their logical contents."),
                ("low", "Which table stores segment information?", ["Segment table", "Page queue", "File extension table", "CPU register table"], "Segment table", "The segment table stores details about each segment."),
                ("low", "What does a segment base address represent?", ["Starting physical address of a segment", "End of the CPU", "Process priority", "File size"], "Starting physical address of a segment", "The base identifies the starting address of a segment."),
                ("medium", "What does the limit field in a segment table represent?", ["Length of the segment", "CPU speed", "Number of processes", "Disk capacity"], "Length of the segment", "The limit indicates the valid size or length of the segment."),
                ("medium", "How is a logical address represented in segmentation?", ["Segment number and offset", "Page number and frame number", "Process ID and priority", "File name and extension"], "Segment number and offset", "A segmented logical address identifies a segment and a position within it."),
                ("medium", "What happens if an offset exceeds the segment limit?", ["A protection fault occurs", "The segment grows automatically", "The CPU changes speed", "The process becomes ready"], "A protection fault occurs", "An offset outside the segment limit is an invalid memory reference."),
                ("medium", "Which type of fragmentation can occur in segmentation?", ["External fragmentation", "Only internal fragmentation", "No fragmentation", "CPU fragmentation"], "External fragmentation", "Variable-sized segments can leave scattered free memory spaces."),
                ("medium", "What is one advantage of segmentation?", ["It matches the logical structure of a program", "All segments must have equal size", "It removes memory protection", "It eliminates all address translation"], "It matches the logical structure of a program", "Segmentation represents program components as separate logical units."),
                ("high", "A segment has base 1000 and limit 500. Is offset 200 valid?", ["Yes", "No", "Only if the CPU is idle", "Only for a page table"], "Yes", "Offset 200 is within the segment limit of 500."),
                ("high", "A segment has base 2000 and limit 300. What is the physical address for offset 50?", ["2050", "2000", "2300", "1950"], "2050", "Physical address equals base plus offset: 2000 + 50 = 2050."),
                ("high", "A segment has a limit of 400. Which offset is invalid?", ["450", "100", "200", "399"], "450", "Offset 450 exceeds the segment limit of 400."),
                ("high", "Why can segmentation support protection between program parts?", ["Different segments can have separate access permissions", "All segments must be writable", "It removes the need for addresses", "It stores all data in one register"], "Different segments can have separate access permissions", "The OS can assign different access permissions to individual segments."),
                ("high", "What is a key difference between paging and segmentation?", ["Paging uses fixed-size blocks, while segmentation uses variable-sized logical units", "Paging uses only files, while segmentation uses only processes", "Both always use identical block sizes", "Segmentation does not use memory addresses"], "Paging uses fixed-size blocks, while segmentation uses variable-sized logical units", "Paging divides memory into fixed-size pages, while segmentation follows logical program divisions.")
            ]
        ],
        "Virtual Memory": [
            {"difficulty": d, "text": t, "options": o, "answer": a, "explanation": e}
            for d, t, o, a, e in [
                ("low", "What is virtual memory?", ["A technique that provides an address space larger than physical memory", "A type of keyboard", "A CPU cooling method", "A programming language"], "A technique that provides an address space larger than physical memory", "Virtual memory allows programs to use a large logical address space."),
                ("low", "Which storage device is commonly used to support virtual memory?", ["Secondary storage", "Monitor", "Keyboard", "Printer"], "Secondary storage", "Secondary storage can hold pages that are not currently in RAM."),
                ("low", "Which memory is directly used by the CPU for currently active data?", ["RAM", "DVD", "Keyboard memory only", "Printer memory"], "RAM", "The CPU accesses active program data through main memory."),
                ("low", "What is the main benefit of virtual memory?", ["It allows large programs to run without loading everything into RAM", "It removes the need for storage", "It increases monitor resolution", "It replaces the CPU"], "It allows large programs to run without loading everything into RAM", "Virtual memory loads required parts of a program as needed."),
                ("low", "Which technique is commonly used to implement virtual memory?", ["Demand paging", "Screen sharing", "File printing", "Disk labeling"], "Demand paging", "Demand paging loads pages when they are needed."),
                ("medium", "What happens when a required page is not in RAM?", ["A page fault occurs", "The process always terminates", "The CPU is removed", "The file system is deleted"], "A page fault occurs", "The OS handles the missing page by bringing it into memory if possible."),
                ("medium", "What is page replacement?", ["Selecting a page to remove when a new page needs space", "Changing a file name", "Replacing a CPU", "Changing a process ID"], "Selecting a page to remove when a new page needs space", "Page replacement frees a frame for an incoming page."),
                ("medium", "Which algorithm replaces the page that has not been used for the longest time in the past?", ["LRU", "FCFS", "Round Robin", "SJF"], "LRU", "Least Recently Used selects the page with the oldest recent use."),
                ("medium", "What does FIFO page replacement select?", ["The page that entered memory first", "The newest page", "The most frequently used page", "A random process"], "The page that entered memory first", "FIFO replaces the page that has been in memory the longest."),
                ("medium", "What is thrashing?", ["Excessive paging that reduces system performance", "Fast execution of all processes", "A type of file compression", "A method of CPU cooling"], "Excessive paging that reduces system performance", "Thrashing occurs when page faults consume too much system time."),
                ("high", "What is the purpose of a working set in virtual memory?", ["To estimate the pages actively used by a process", "To store all files permanently", "To control keyboard input", "To determine CPU brand"], "To estimate the pages actively used by a process", "The working set represents the pages a process has recently used."),
                ("high", "Why can increasing the number of frames reduce page faults?", ["More required pages may remain in memory", "The CPU becomes slower", "All files are deleted", "The process stops using memory"], "More required pages may remain in memory", "More frames can keep a larger portion of the working pages in RAM."),
                ("high", "Which page replacement algorithm can suffer from Belady's anomaly?", ["FIFO", "LRU", "Optimal", "All algorithms"], "FIFO", "FIFO can sometimes produce more page faults when more frames are added."),
                ("high", "What is the main purpose of the optimal page replacement algorithm?", ["Replace the page whose next use is farthest in the future", "Replace the oldest process", "Replace the smallest file", "Replace the page used most recently"], "Replace the page whose next use is farthest in the future", "The optimal algorithm minimizes page faults using future reference knowledge."),
                ("high", "What is one consequence of excessive virtual memory paging?", ["Reduced CPU utilization and slower performance", "Unlimited physical memory", "No need for RAM", "Guaranteed faster execution"], "Reduced CPU utilization and slower performance", "Excessive paging spends more time moving pages than executing useful work.")
            ]
        ]
    },

    
}


class Command(BaseCommand):
    help = "Expand question banks for seven additional subjects."

    def handle(self, *args, **options):
        created_count = 0
        existing_count = 0

        with transaction.atomic():
            for subject, concepts in QUESTION_BANKS.items():
                for concept_name, questions in concepts.items():
                    full_name = f"{subject}: {concept_name}"

                    concept = KnowledgeBase.objects.filter(
                        subject=subject,
                        concept=full_name,
                    ).first()

                    if concept is None:
                        raise CommandError(
                            f"Missing concept: {full_name}"
                        )

                    for question in questions:
                        _, created = Question.objects.get_or_create(
                            concept=concept,
                            text=question["text"],
                            defaults={
                                "difficulty": question["difficulty"],
                                "question_type": Question.TYPE_MCQ,
                                "options": question["options"],
                                "correct_answer": question["answer"],
                                "explanation": question["explanation"],
                                "misconception_hints": {},
                            },
                        )

                        if created:
                            created_count += 1
                        else:
                            existing_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Created: {created_count} questions | "
                f"Already existing: {existing_count}"
            )
        )
