
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from knowledge.models import KnowledgeBase


# Format: objective, explanation, worked example, remedial activity, summary, keywords

CONTENT = {
    "Artificial Intelligence": {
        "AI Concepts": (
            "Explain AI, its goals, components, and applications.",
            """Artificial Intelligence is a branch of computer science that develops systems capable of tasks normally associated with human intelligence. These tasks include learning, reasoning, problem-solving, language understanding, perception, and decision-making. AI systems receive input, process information using algorithms or stored knowledge, and produce useful outputs. Major AI areas include machine learning, natural language processing, computer vision, robotics, and knowledge representation. Some systems follow predefined rules, while others learn patterns from data.""",
            """Spam detection: (1) Receive an email. (2) Extract words, links, and sender features. (3) Compare the features with patterns learned from labelled emails. (4) Classify the message as spam or legitimate. An email containing suspicious links and known spam patterns may be classified as spam.""",
            "Identify five AI applications. For each, describe its input, processing method, output, and one limitation.",
            "AI enables machines to perform learning, reasoning, perception, language, and decision-making tasks. Its major areas include ML, NLP, computer vision, and robotics.",
            "AI, intelligent systems, reasoning, learning, NLP, computer vision",
        ),
        "Types of AI": (
            "Differentiate AI classifications based on capability and functionality.",
            """Based on capability, Narrow AI performs specific tasks, General AI describes a theoretical system with broad human-like intellectual abilities, and Super AI describes hypothetical intelligence beyond human capability. Based on functionality, Reactive Machines respond only to current situations; Limited Memory systems use past observations; Theory of Mind AI would understand beliefs and emotions; and Self-aware AI would possess self-awareness. Most AI systems available today are Narrow AI. General AI, Super AI, Theory of Mind, and Self-aware AI remain theoretical rather than established everyday technologies.""",
            """A face-recognition application is Narrow AI because it performs a particular task. A driving assistance system uses recent sensor observations and limited historical information. A hypothetical machine able to learn and reason across almost every intellectual domain would represent General AI.""",
            "Prepare a comparison table of Narrow AI, General AI, and Super AI. Add examples and identify which capabilities are currently available.",
            "AI can be classified by capability or functionality. Most existing applications are Narrow AI; broader human-level and superhuman AI remain hypothetical.",
            "Narrow AI, General AI, Super AI, reactive machines, limited memory",
        ),
        "Applications of AI": (
            "Explain how AI techniques are applied in different industries.",
            """AI supports healthcare image analysis, educational personalization, financial fraud detection, transportation planning, agricultural monitoring, and online recommendations. Machine learning identifies patterns in data, computer vision analyses images, and natural language processing handles human language. AI can automate repetitive tasks and assist decisions, but its output depends on data quality, model design, and appropriate human oversight. Privacy, fairness, explainability, and safety are important when deploying AI in real environments.""",
            """An online store recommendation system analyses permitted browsing and purchase information. It identifies frequently viewed categories, compares them with product information, and recommends related products. A customer viewing programming books may receive suggestions for data structures and software engineering books.""",
            "Choose three industries. For each, describe an AI application, its input data, the technique used, its benefit, and a possible risk.",
            "AI is used in healthcare, education, finance, agriculture, transportation, and commerce for prediction, classification, automation, and personalization.",
            "AI applications, healthcare, education, finance, agriculture, recommendations",
        ),
        "Breadth-First Search": (
            "Apply BFS to traverse a graph level by level using a queue.",
            """Breadth-First Search explores graph vertices in increasing distance from a starting vertex. It uses a First In, First Out queue. The starting vertex is marked visited and inserted into the queue. The algorithm removes the front vertex, visits its unvisited neighbours, marks them visited, and inserts them into the queue. A visited set prevents repeated processing in cyclic graphs. BFS finds shortest paths in unweighted graphs. With an adjacency list, its time complexity is O(V + E), where V is the number of vertices and E is the number of edges.""",
            """For edges A-B, A-C, B-D, and C-E, start at A. Visit A and enqueue B and C. Remove B and enqueue D. Remove C and enqueue E. Then process D and E. The traversal is A, B, C, D, E. The queue processes nearer vertices before more distant vertices.""",
            "Draw a six-vertex graph. Perform BFS from one vertex, showing the queue after every operation and the final traversal order.",
            "BFS uses a FIFO queue to explore a graph level by level. It finds shortest paths in unweighted graphs in O(V + E) time.",
            "BFS, graph traversal, queue, FIFO, shortest path",
        ),
        "Depth-First Search": (
            "Use DFS to explore graph paths through recursion or a stack.",
            """Depth-First Search explores one path as far as possible before backtracking. It can be implemented recursively or with an explicit stack. The algorithm marks a starting vertex as visited, explores an unvisited neighbour, and continues until no unvisited neighbour remains. It then backtracks. A visited set prevents infinite traversal in cyclic graphs. DFS is useful for connected-component detection, cycle detection, topological sorting, and maze exploration. Its adjacency-list time complexity is O(V + E). It does not generally guarantee the shortest path.""",
            """For edges A-B, A-C, B-D, and C-E, start at A and explore B first. Visit A, B, D; backtrack to A; then visit C and E. One possible order is A, B, D, C, E. The result depends on neighbour ordering.""",
            "Draw a graph with six vertices. Trace DFS using a stack and compare its order with BFS on the same graph.",
            "DFS explores deeply before backtracking. It uses recursion or a stack and supports several graph-analysis tasks.",
            "DFS, recursion, stack, backtracking, graph traversal",
        ),
        "A* Search": (
            "Calculate A* path estimates using actual and heuristic costs.",
            """A* is an informed search algorithm that selects promising paths using f(n) = g(n) + h(n). Here, g(n) is the actual cost from the start to node n, and h(n) estimates the remaining cost to the goal. The algorithm repeatedly selects the open node with the lowest f value and updates the costs of its neighbours. An admissible heuristic never overestimates the true remaining cost. Under standard conditions, this supports finding an optimal path. Memory use and performance depend on the graph and heuristic.""",
            """Candidate A has g=4 and h=6, so f(A)=10. Candidate B has g=7 and h=2, so f(B)=9. A* selects B first because its estimated total cost is lower. This does not mean B has the smaller cost already travelled.""",
            "Draw a weighted graph with a start and goal. Assign g and h values, calculate f for candidate nodes, and trace the search.",
            "A* combines actual path cost and estimated remaining cost using f(n)=g(n)+h(n).",
            "A star, heuristic, pathfinding, g cost, h cost",
        ),
        "Logic Representation": (
            "Represent facts and relationships using propositional and predicate logic.",
            """Logic representation expresses knowledge in a formal structure that supports reasoning. Propositional logic represents statements that are true or false and combines them using AND, OR, NOT, and implication. First-order predicate logic represents objects, properties, and relationships using predicates, variables, constants, and quantifiers. The universal quantifier means for all; the existential quantifier means there exists. Inference rules allow new conclusions to be derived from known facts.""",
            """Let Human(Ravi) mean Ravi is human. Let the rule be: for every x, Human(x) implies Mortal(x). Since Human(Ravi) is known, the system can infer Mortal(Ravi). This demonstrates applying a general rule to a specific fact.""",
            "Write five everyday statements in propositional logic. Then create two predicate-logic rules using universal or existential quantifiers.",
            "Propositional logic handles true-or-false statements. Predicate logic also represents objects, properties, relationships, and quantifiers.",
            "propositional logic, predicate logic, inference, quantifiers",
        ),
        "Semantic Networks": (
            "Construct semantic networks and explain inheritance between concepts.",
            """A semantic network represents knowledge as a graph. Nodes represent concepts or objects, while labelled links represent relationships such as IS-A, HAS-PROPERTY, or PART-OF. A concept can inherit properties from a broader category. For example, if a bird has wings and a sparrow is a bird, the network can infer that a sparrow has wings. Semantic networks are easy to visualize, although complex relationships may require more formal representations.""",
            """Create nodes Sparrow, Bird, and Animal. Connect Sparrow to Bird using IS-A and Bird to Animal using IS-A. Add Bird HAS-PROPERTY Wings. The system can infer that Sparrow is an Animal and has Wings through inheritance.""",
            "Draw a semantic network for a college containing Student, Teacher, Department, and Course. Label each relationship.",
            "Semantic networks use nodes and labelled links to represent knowledge and support inheritance.",
            "semantic networks, nodes, links, relationships, inheritance",
        ),
        "Frames": (
            "Represent structured knowledge using frames, slots, and values.",
            """A frame represents an object, concept, or situation through named attributes called slots. Each slot stores a value and may have a default value or constraint. Frames can be arranged hierarchically, allowing a specialized frame to inherit properties from a general frame and override selected values. This is useful for representing structured objects and familiar situations.""",
            """A Student frame may contain Name=Anu, RollNumber=101, Department=CSE, and Year=Second. A general Person frame may contain Name and Age. The Student frame can inherit these general slots and add student-specific details.""",
            "Create frames for Student and Course. Include at least five slots in each and identify properties that could be inherited.",
            "Frames organize knowledge into slots and values and can support defaults and hierarchical inheritance.",
            "frames, slots, values, defaults, inheritance",
        ),
        "Expert System Architecture": (
            "Identify expert-system components and explain how they cooperate.",
            """An expert system applies stored domain knowledge and reasoning rules to solve specialized problems. Its main components are a knowledge base, inference engine, user interface, and explanation facility. The knowledge base stores facts and rules. The inference engine applies rules to facts. The user interface accepts information and displays recommendations. The explanation facility describes how a conclusion was reached. A knowledge-acquisition component may help collect and update expert knowledge.""",
            """A troubleshooting system asks whether a computer's power indicator is on. It compares the answer with stored rules about power connections and batteries. The inference engine selects a matching rule and recommends checking the power cable. The explanation facility identifies the rule used.""",
            "Draw an expert-system architecture diagram and explain each component using a computer troubleshooting example.",
            "Expert systems combine a knowledge base, inference engine, and user interface to provide specialized recommendations.",
            "expert systems, architecture, knowledge base, inference engine",
        ),
        "Knowledge Base": (
            "Explain how a knowledge base stores domain facts and rules.",
            """A knowledge base stores domain-specific facts, rules, relationships, and other information used by an expert system. Knowledge may be represented as IF-THEN production rules, logical statements, frames, or semantic networks. Unlike a simple collection of records, it is organized to support reasoning. The inference engine applies relevant knowledge to facts supplied by the user. Knowledge acquisition collects information from experts and reliable sources, and the knowledge base must be reviewed when the domain changes.""",
            """Rule: IF a computer has no power AND its power cable is disconnected, THEN recommend connecting the cable. When the user reports a disconnected cable, the inference engine matches the facts with the rule and produces the recommendation.""",
            "Write five IF-THEN rules for a library recommendation system. Mark the conditions and conclusions in each rule.",
            "A knowledge base stores structured facts and rules that an inference engine uses to derive conclusions.",
            "knowledge base, facts, rules, production systems, knowledge acquisition",
        ),
        "Inference Engine": (
            "Describe inference engines and compare forward and backward chaining.",
            """An inference engine is the reasoning component of an expert system. It matches known facts against rules and derives new conclusions. Forward chaining is data-driven: it begins with available facts and applies matching rules until a goal is reached or no rule applies. Backward chaining is goal-driven: it starts with a proposed conclusion and checks whether the conditions needed to support it are true. Forward chaining suits situations where many facts are available; backward chaining suits testing a specific hypothesis.""",
            """Rule: IF fever AND cough THEN recommend further respiratory evaluation. Given facts fever=true and cough=true, forward chaining applies the rule to derive the recommendation. Backward chaining starts with the recommendation as a goal and checks whether both conditions are satisfied.""",
            "Create three rules for a library system. Demonstrate forward chaining from facts and backward chaining from a selected goal.",
            "Inference engines derive conclusions from rules. Forward chaining starts from facts; backward chaining starts from a goal.",
            "inference engine, forward chaining, backward chaining, reasoning",
        ),
    },

    "Computer Networks": {
        "Network Types": (
            "Compare network types according to coverage area and purpose.",
            """Computer networks connect devices to exchange data and share resources. A Personal Area Network (PAN) covers a very short range, such as devices connected around one person. A Local Area Network (LAN) connects devices within a room, building, or campus. A Metropolitan Area Network (MAN) spans a city or large urban area. A Wide Area Network (WAN) connects networks across large geographical distances. The Internet is the largest example of an interconnected global network. Network selection depends on distance, ownership, speed, cost, and security requirements.""",
            """A student connects a phone to wireless earbuds using Bluetooth (PAN), connects a laptop to the college Wi-Fi (LAN), accesses a city-wide provider network (MAN), and visits a cloud service hosted in another country through a WAN.""",
            "Draw examples of PAN, LAN, MAN, and WAN. Compare their coverage, ownership, and typical uses.",
            "PAN, LAN, MAN, and WAN classify networks mainly by geographical coverage and purpose.",
            "PAN, LAN, MAN, WAN, network coverage",
        ),
        "Network Topologies": (
            "Explain common physical and logical network topologies.",
            """Network topology describes how devices and communication links are arranged. In a bus topology, devices share a common backbone. In a star topology, devices connect to a central switch or hub. In a ring topology, devices form a closed loop. Mesh topology provides multiple interconnections, improving redundancy. Tree topology organizes star networks hierarchically. Hybrid topology combines different arrangements. Each topology has trade-offs involving cost, fault tolerance, cabling, installation, and maintenance.""",
            """In a star network, five computers connect to one central switch. If one computer's cable fails, the other computers can continue communicating. If the central switch fails, communication across the network may stop.""",
            "Draw bus, star, ring, mesh, and tree topologies. Compare their advantages, disadvantages, and likely failure points.",
            "Topology describes network arrangement. Star, bus, ring, mesh, and tree designs differ in reliability, cost, and structure.",
            "bus, star, ring, mesh, tree, topology",
        ),
        "Network Devices": (
            "Identify network devices and explain their roles.",
            """Network devices connect hosts and move data between network segments. A hub broadcasts incoming signals to all ports. A switch forwards Ethernet frames using MAC addresses. A router forwards packets between different IP networks. A modem converts signals for a communication service. A wireless access point connects wireless clients to a network. A repeater regenerates signals to extend transmission distance. A firewall filters traffic according to security rules. Choosing the correct device depends on the network layer and task.""",
            """A college LAN uses a switch to connect laboratory computers. A router connects that LAN to the Internet. A wireless access point allows phones and laptops to join the LAN over Wi-Fi. A firewall filters unwanted incoming traffic.""",
            "Draw a small office network and label the switch, router, modem, access point, and firewall. Explain the role of each.",
            "Switches connect devices within LANs, routers connect networks, and other devices support wireless access, signal extension, and security.",
            "router, switch, hub, modem, access point, firewall",
        ),
        "Seven Layers of OSI Model": (
            "Name the seven OSI layers and explain their order and purpose.",
            """The OSI reference model divides network communication into seven layers. From bottom to top: Physical transmits raw bits; Data Link handles frames and local delivery; Network handles logical addressing and routing; Transport provides end-to-end delivery; Session manages communication sessions; Presentation handles data representation, encoding, and encryption; Application provides network services to user applications. Each layer offers services to the layer above and uses services from the layer below. The model helps organize networking concepts and troubleshoot communication problems.""",
            """When a browser requests a webpage, application-level protocols create the request. Transport organizes end-to-end communication, the network layer routes packets, the data-link layer sends frames over a local link, and the physical layer transmits bits. The receiving system processes the data in reverse order.""",
            "Draw the seven OSI layers in order. Write one function and one example technology or protocol associated with each layer.",
            "The OSI model has seven layers: Physical, Data Link, Network, Transport, Session, Presentation, and Application.",
            "OSI, physical, data link, network, transport, session, presentation, application",
        ),
        "Functions of Each Layer": (
            "Explain the responsibilities of the seven OSI layers.",
            """Each OSI layer performs a distinct communication function. Physical transmits signals and bits. Data Link forms frames and supports local delivery and error detection. Network provides logical addressing and routing. Transport provides process-to-process delivery, segmentation, and, depending on protocol, reliability and flow control. Session manages dialog and sessions. Presentation handles representation, encoding, compression, and encryption. Application provides services such as web access, email, and file transfer. Separating responsibilities allows different technologies to work together through defined interfaces.""",
            """For a web request, the application layer handles HTTP, transport may use TCP, the network layer uses IP addressing, and the data-link and physical layers deliver the information over the local medium. Each layer adds or processes its own control information.""",
            "Choose one online activity and trace the role of every OSI layer. Explain what each layer contributes to successful delivery.",
            "OSI layers divide communication into specialized tasks, from signal transmission to application services.",
            "OSI functions, encapsulation, routing, transport, application services",
        ),
        "Data Encapsulation": (
            "Describe encapsulation and decapsulation during network communication.",
            """Encapsulation is the process of adding protocol-specific control information as data moves down the network layers before transmission. Application data is passed to the transport layer, which adds a transport header to create a segment or datagram. The network layer adds an IP header to create a packet. The data-link layer adds a frame header and trailer. The physical layer transmits bits. At the destination, decapsulation removes and processes these headers in the reverse order. This layered process enables different network technologies to communicate.""",
            """A computer sends application data. TCP adds source and destination port information. IP adds source and destination addresses. Ethernet adds local source and destination MAC addresses and a frame check sequence. The receiving computer processes the frame, packet, and transport data before delivering the application information.""",
            "Draw an encapsulation diagram showing application data, segment, packet, frame, and bits. Label the headers added at each stage.",
            "Encapsulation adds headers and trailers as data moves down the stack. Decapsulation processes and removes them at the receiver.",
            "encapsulation, decapsulation, headers, frames, packets, segments",
        ),
        "TCP": (
            "Explain TCP connection establishment, reliability, and data delivery.",
            """Transmission Control Protocol is a connection-oriented transport protocol. It provides reliable, ordered delivery of a byte stream between applications. TCP uses sequence numbers, acknowledgements, retransmissions, and flow control to manage data transfer. A connection is normally established using a three-way handshake: SYN, SYN-ACK, and ACK. TCP also uses congestion-control mechanisms to respond to network conditions. These features make TCP suitable for applications where complete and ordered data delivery is important, although reliability mechanisms introduce overhead.""",
            """A client wants to connect to a web server. It sends SYN, the server responds with SYN-ACK, and the client sends ACK. Data can then be transferred. If a segment is lost, TCP can detect the missing data and retransmit it.""",
            "Draw the TCP three-way handshake. Explain sequence numbers, acknowledgements, retransmission, and one application that benefits from TCP.",
            "TCP is connection-oriented and provides reliable, ordered delivery using acknowledgements, sequence numbers, and retransmissions.",
            "TCP, connection-oriented, handshake, acknowledgement, retransmission",
        ),
        "UDP": (
            "Describe UDP and compare its behavior with TCP.",
            """User Datagram Protocol is a connectionless transport protocol. It sends independent datagrams without establishing a connection or guaranteeing delivery, ordering, or retransmission. UDP has a small header and low protocol overhead, making it useful when speed and timely delivery are more important than recovering every lost packet. Applications may implement their own reliability mechanisms if needed. UDP is commonly used in real-time voice and video, online gaming, and DNS queries.""",
            """A live voice application sends small audio packets using UDP. If one packet is lost, retransmitting it later may be less useful than continuing with newer audio. This illustrates why some real-time applications prefer low delay over guaranteed delivery.""",
            "Compare TCP and UDP in terms of connection setup, reliability, ordering, overhead, and applications. Give two examples where UDP is useful.",
            "UDP is a connectionless, low-overhead transport protocol without built-in delivery or ordering guarantees.",
            "UDP, datagrams, connectionless, real-time communication, transport",
        ),
        "IP Addressing": (
            "Explain IPv4 and IPv6 addressing and distinguish public and private addresses.",
            """An IP address identifies a network interface for communication at the Internet Protocol layer. IPv4 uses 32-bit addresses, commonly written as four decimal octets, such as 192.168.1.10. IPv6 uses 128-bit addresses written in hexadecimal groups, providing a much larger address space. Addresses may be public or private. Private IPv4 ranges are used within local networks and normally require address translation or another gateway arrangement for Internet access. Subnet masks or prefixes identify the network portion of an address.""",
            """A home router may use 192.168.1.1 as its private address. A laptop may receive 192.168.1.20. Both belong to the same local subnet when configured with a suitable subnet mask. The router forwards traffic to external networks.""",
            "Convert between dotted IPv4 notation and binary octets. Identify example private ranges and explain why IPv6 was introduced.",
            "IP addresses identify network interfaces. IPv4 uses 32 bits, while IPv6 uses 128 bits and provides a much larger address space.",
            "IP address, IPv4, IPv6, subnet, public, private",
        ),
        "Routing Basics": (
            "Explain how routers select paths between IP networks.",
            """Routing is the process of selecting paths for packets to travel between networks. Routers examine destination IP addresses and consult routing tables. A routing-table entry may contain a destination prefix, next hop, outgoing interface, and metric. Routers use the most specific matching route, known as longest-prefix matching, to select a destination. A default route handles destinations without a more specific entry. Routing may be static, configured manually, or dynamic, learned through routing protocols.""",
            """A router has routes for 192.168.1.0/24 and 192.168.2.0/24. A packet addressed to 192.168.2.25 matches the second route, so the router forwards it through the associated interface or next hop.""",
            "Draw three connected networks and create a small routing table. Trace the route taken by packets to two different destination networks.",
            "Routers use destination IP addresses and routing tables to forward packets between networks.",
            "routing, router, routing table, next hop, default route",
        ),
        "Routing Algorithms": (
            "Compare distance-vector and link-state routing approaches.",
            """Routing algorithms help routers determine suitable paths through a network. Distance-vector protocols share route information with neighbours and calculate routes using metrics such as hop count or cost. Link-state protocols distribute information about network links so each router can build a topology map and calculate shortest paths. Bellman-Ford principles are associated with distance-vector routing, while Dijkstra's algorithm is commonly used in link-state routing. Routing protocols must adapt to failures and changing network conditions while limiting loops and unnecessary updates.""",
            """Suppose Router A can reach Network X through B in two hops or through C in four hops. A distance-vector calculation may prefer the two-hop route. A link-state router builds a topology map and calculates the least-cost path across the network.""",
            "Create a five-router diagram. Compare how a distance-vector and link-state protocol would discover a route after one link fails.",
            "Distance-vector protocols exchange route information with neighbours. Link-state protocols build a topology map and calculate paths.",
            "distance vector, link state, Dijkstra, Bellman-Ford, routing",
        ),
        "Switching Techniques": (
            "Explain circuit, message, and packet switching.",
            """Switching determines how information travels through a communication network. Circuit switching establishes a dedicated path for the duration of a communication session. Message switching stores and forwards complete messages between intermediate nodes. Packet switching divides information into smaller packets that can be forwarded independently. Packet switching uses network resources efficiently and is fundamental to the Internet. Each technique has different characteristics involving delay, resource reservation, storage, and reliability.""",
            """A traditional telephone call can use circuit switching, reserving a communication path. An Internet file transfer uses packet switching: the file is divided into packets, routed through the network, and reassembled at the destination.""",
            "Compare circuit, message, and packet switching using diagrams. Identify their resource usage, delay, and common applications.",
            "Circuit switching reserves a path, message switching forwards complete messages, and packet switching forwards smaller packets.",
            "circuit switching, message switching, packet switching, store and forward",
        ),
    },

    "Data Structures": {
        "Array Operations": (
            "Perform traversal, insertion, deletion, and updating in arrays.",
            """An array stores elements of the same data type in indexed positions. In a typical contiguous-memory implementation, an element can be accessed directly using its index in O(1) time. Traversal visits each element and takes O(n) time. Inserting or deleting an element in the middle may require shifting other elements, taking O(n) time. Arrays are useful when fast indexed access is important and the required size is manageable.""",
            """For array [10, 20, 30, 40], insert 25 at index 2. Shift 30 and 40 one position right, producing [10, 20, 25, 30, 40]. To delete 20, shift later elements left, producing [10, 25, 30, 40].""",
            "Write an algorithm to traverse an array, insert an element at a chosen index, update an element, and delete an element. Trace each operation.",
            "Arrays provide constant-time indexed access. Traversal, middle insertion, and deletion generally require linear time.",
            "array, traversal, insertion, deletion, indexing, updating",
        ),
        "Searching": (
            "Compare linear search and binary search and identify their requirements.",
            """Searching finds the position of a target value in a collection. Linear search checks elements one by one and works with unsorted data. Its worst-case time complexity is O(n). Binary search repeatedly compares the target with the middle element and discards half the remaining search range. It requires sorted data and supports O(log n) search time. The choice depends on whether data is sorted and how frequently searches are performed.""",
            """For sorted array [5, 10, 15, 20, 25, 30, 35], search for 25. Check middle value 20. Since 25 is larger, search the right half. Check 30, then search left within that half and find 25. Binary search reduces the search interval at each step.""",
            "Trace linear and binary search for the same target in an array. Count comparisons and explain why binary search requires sorted data.",
            "Linear search checks items sequentially in O(n). Binary search halves a sorted search range in O(log n).",
            "linear search, binary search, sorted array, complexity",
        ),
        "Sorting": (
            "Explain common sorting algorithms and compare their time complexities.",
            """Sorting arranges data in ascending or descending order. Bubble sort repeatedly swaps adjacent out-of-order elements. Selection sort repeatedly selects the smallest remaining element. Insertion sort inserts each new element into its correct position in the sorted portion. Merge sort divides data into smaller parts, sorts them, and merges the results. Quicksort partitions data around a pivot and recursively sorts the partitions. Simple quadratic algorithms are useful for small inputs; efficient divide-and-conquer methods are suitable for larger datasets.""",
            """Sort [5, 2, 4, 1] using insertion sort. Start with [5]. Insert 2 before 5 to get [2, 5]. Insert 4 between them to get [2, 4, 5]. Insert 1 at the beginning to obtain [1, 2, 4, 5].""",
            "Trace bubble sort, insertion sort, and selection sort on the same five-element array. Compare the number of comparisons and swaps.",
            "Sorting arranges elements in order. Common methods include bubble, selection, insertion, merge, and quicksort.",
            "sorting, bubble sort, selection sort, insertion sort, merge sort, quicksort",
        ),
        "Singly Linked Lists": (
            "Explain singly linked-list nodes and implement basic operations.",
            """A singly linked list consists of nodes. Each node stores data and a reference to the next node. The list is accessed through a head pointer. Traversal begins at the head and follows next references until NULL. Insertion at the beginning is O(1), while searching or accessing a position is generally O(n). Deleting a node requires locating it and updating the previous node's link. Linked lists can grow dynamically without requiring one contiguous block of memory.""",
            """Start with 10 -> 20 -> 30 -> NULL. Insert 5 at the beginning by creating a node containing 5, setting its next to the old head, and updating head to the new node. The result is 5 -> 10 -> 20 -> 30 -> NULL.""",
            "Draw a singly linked list and trace insertion at the beginning, insertion at the end, searching, and deletion of a selected node.",
            "A singly linked list stores data in nodes connected by next references. It supports dynamic insertion and deletion.",
            "singly linked list, node, head, pointer, traversal",
        ),
        "Doubly Linked Lists": (
            "Describe doubly linked-list structure and bidirectional traversal.",
            """A doubly linked list stores data and two references in each node: prev and next. The prev reference points to the previous node, and next points to the following node. This allows traversal in both directions. Insertion and deletion can be efficient when the target node is already known, but maintaining two links requires careful updates and additional memory. The head and tail identify the first and last nodes.""",
            """For 10 <-> 20 <-> 30, insert 25 between 20 and 30. Set 25.prev to 20 and 25.next to 30. Update 20.next to 25 and 30.prev to 25. The resulting list is 10 <-> 20 <-> 25 <-> 30.""",
            "Draw a doubly linked list and show forward and backward traversal. Trace insertion and deletion while updating both links.",
            "Doubly linked lists support forward and backward traversal through prev and next references.",
            "doubly linked list, prev, next, bidirectional traversal",
        ),
        "Circular Linked Lists": (
            "Explain circular linked lists and distinguish circular and linear structures.",
            """In a circular linked list, the last node points back to the first node rather than storing NULL as its next reference. A circular list may be singly or doubly linked. Traversal must stop when it returns to the starting node, otherwise it may continue indefinitely. Circular lists are useful for round-robin scheduling, cyclic playlists, and repeated turn-based processing. A tail pointer can make insertion at the end efficient in some implementations.""",
            """A circular list contains 10 -> 20 -> 30, with the next reference of 30 pointing back to 10. Starting from 10, traversal visits 10, 20, 30 and stops when it reaches 10 again.""",
            "Draw a circular singly linked list with four nodes. Write a traversal condition that stops after one complete cycle.",
            "Circular linked lists connect the last node back to the first and are useful for cyclic processing.",
            "circular linked list, tail, cycle, round robin",
        ),
        "Stack Operations": (
            "Explain stack operations and apply the LIFO principle.",
            """A stack is a linear data structure that follows Last In, First Out (LIFO). The main operations are push, which inserts an element; pop, which removes the top element; peek or top, which reads the top element; and isEmpty, which checks whether the stack has elements. An attempt to pop an empty stack causes underflow, while pushing into a full fixed-size stack may cause overflow. Stacks support function calls, expression evaluation, undo operations, and backtracking.""",
            """Start with an empty stack. Push 10, push 20, then push 30. The top is 30. Pop removes 30, leaving 20 at the top. The removal order is the reverse of insertion order.""",
            "Simulate five push and pop operations. Show the stack after each operation and identify any overflow or underflow condition.",
            "A stack follows LIFO and supports push, pop, and peek operations.",
            "stack, LIFO, push, pop, peek, overflow, underflow",
        ),
        "Queue Operations": (
            "Describe queue operations and apply the FIFO principle.",
            """A queue is a linear data structure that follows First In, First Out (FIFO). Enqueue inserts an element at the rear, while dequeue removes an element from the front. Front and rear identify the ends of the queue. A queue can be implemented using an array or linked list. Queues are used in task scheduling, print spooling, buffering, and breadth-first search. Implementations must handle empty and full conditions correctly.""",
            """Enqueue A, B, and C. The queue is A, B, C, with A at the front. Dequeue removes A. Enqueue D gives B, C, D. The next dequeue removes B.""",
            "Create a queue operation trace with at least six enqueue and dequeue operations. Show front and rear after each operation.",
            "A queue follows FIFO. Enqueue adds at the rear and dequeue removes from the front.",
            "queue, FIFO, enqueue, dequeue, front, rear",
        ),
        "Circular Queues": (
            "Explain circular queues and how modulo arithmetic reuses array positions.",
            """A circular queue treats the end of an array as connected to its beginning. When the rear reaches the last array index, it can wrap to index zero if space is available. Modulo arithmetic is commonly used to calculate the next index. This avoids the wasted-space problem of a simple linear array queue after repeated deletions. A circular queue must distinguish full and empty states, often by tracking the element count or reserving one unused position.""",
            """For an array of size 5, if rear is at index 4, the next position is (4 + 1) % 5 = 0. If index 0 is free, a new item can be inserted there. This reuses space at the beginning of the array.""",
            "Trace enqueue and dequeue operations in a circular queue of size five. Show front, rear, and array contents after each operation.",
            "Circular queues wrap around the array to reuse freed positions and avoid wasted space.",
            "circular queue, modulo, front, rear, wrap around",
        ),
        "Binary Trees": (
            "Describe binary-tree structure and common node relationships.",
            """A binary tree is a hierarchical data structure in which each node has at most two children, commonly called left and right. The top node is the root. Nodes without children are leaves. A node's parent is one level above it, while its children are one level below. A subtree is itself a tree rooted at a child. Binary trees are used in expression parsing, searching, hierarchical representation, and decision processes. Tree shape affects storage and operation efficiency.""",
            """Create a tree with root 10, left child 5, and right child 15. Add 3 and 7 as children of 5. The root is 10, leaves are 3, 7, and 15, and the subtree rooted at 5 contains 5, 3, and 7.""",
            "Draw a binary tree with at least seven nodes. Label the root, leaves, parents, children, depth, and height.",
            "A binary tree is a hierarchical structure where each node has at most two children.",
            "binary tree, root, leaf, parent, child, subtree",
        ),
        "Binary Search Trees": (
            "Explain the binary-search-tree ordering property and its operations.",
            """A Binary Search Tree (BST) is a binary tree organized so that values in the left subtree of a node are smaller than the node's value, and values in the right subtree are larger, assuming distinct keys. Search, insertion, and deletion follow this ordering. Their time complexity is O(h), where h is tree height. A balanced BST has logarithmic height, while a highly skewed tree can have linear height. In-order traversal of a BST produces values in sorted order.""",
            """Insert 50, 30, 70, 20, and 40. The root is 50; 30 is on the left and 70 on the right; 20 and 40 become children of 30. In-order traversal visits 20, 30, 40, 50, 70.""",
            "Construct a BST from six values. Trace search, insertion, and deletion, and perform in-order traversal.",
            "A BST stores smaller values on the left and larger values on the right. Its performance depends on tree height.",
            "BST, binary search tree, insertion, deletion, search, in-order",
        ),
        "Tree Traversals": (
            "Perform preorder, inorder, postorder, and level-order traversal.",
            """Tree traversal visits every node in a defined order. Preorder visits root, left subtree, then right subtree. Inorder visits left subtree, root, then right subtree. Postorder visits left subtree, right subtree, then root. These are depth-first traversals. Level-order traversal visits nodes level by level using a queue. Traversals are useful in expression processing, copying trees, searching, and displaying hierarchical data.""",
            """For root 10 with left child 5 and right child 15: preorder is 10, 5, 15; inorder is 5, 10, 15; postorder is 5, 15, 10; level-order is 10, 5, 15.""",
            "Draw a tree with seven nodes. Write all four traversal sequences and show the recursive or queue operations.",
            "Preorder, inorder, and postorder are depth-first traversals; level-order uses a queue.",
            "tree traversal, preorder, inorder, postorder, level order",
        ),
    },

    "Database Management Systems": {
        "Database Concepts": (
            "Explain databases, DBMS functions, and database advantages.",
            """A database is an organized collection of related data. A Database Management System (DBMS) is software used to define, store, retrieve, update, and manage that data. It provides controlled access, integrity constraints, security, backup, recovery, and concurrency management. A relational DBMS stores data in tables containing rows and columns. Separating data management from individual applications reduces unnecessary duplication and improves consistency. Database design identifies entities, attributes, relationships, and constraints.""",
            """A college database may contain Student, Course, and Enrollment tables. Student stores student details, Course stores course information, and Enrollment connects students to courses. A query can retrieve the courses registered by a particular student.""",
            "Design a small library database. Identify at least three entities, their attributes, primary keys, and relationships.",
            "A DBMS manages structured data and provides storage, retrieval, security, integrity, concurrency, and recovery features.",
            "database, DBMS, tables, records, integrity, security",
        ),
        "DBMS Architecture": (
            "Describe the three-schema architecture and data independence.",
            """The three-schema architecture separates a database into external, conceptual, and internal levels. The external level presents user-specific views. The conceptual level describes the overall logical structure, entities, relationships, and constraints. The internal level describes physical storage details such as files and indexes. Mapping between levels supports data independence. Logical data independence allows conceptual changes without requiring changes to every user view. Physical data independence allows storage changes without changing the logical schema.""",
            """A student sees only a view containing their name and marks. The conceptual schema includes all student, course, and result relationships. The internal schema describes how tables and indexes are stored. Changing an index is normally a physical-level change and need not alter the student's view.""",
            "Draw the external, conceptual, and internal levels. Give one example of logical and physical data independence.",
            "Three-schema architecture separates user views, logical database design, and physical storage.",
            "three-schema architecture, external, conceptual, internal, data independence",
        ),
        "Database Models": (
            "Compare relational, hierarchical, network, and object-oriented database models.",
            """A database model describes how data is organized and how relationships are represented. The relational model stores data in tables and uses keys to connect records. The hierarchical model organizes records in a tree-like parent-child structure. The network model allows records to have multiple links, supporting more complex relationships. Object-oriented models represent data as objects containing attributes and behavior. Relational databases are widely used because tables and SQL provide a structured way to manage and query data.""",
            """A relational college database uses Student and Course tables connected through Enrollment. A hierarchical model might represent a company as a tree of departments and employees. A network model can represent a student connected to many courses and a course connected to many students.""",
            "Draw the same college information using relational, hierarchical, and network models. Compare how each represents many-to-many relationships.",
            "Database models define data organization. Relational models use tables, hierarchical models use trees, and network models use linked records.",
            "relational model, hierarchical model, network model, object-oriented model",
        ),
        "SQL Commands": (
            "Classify SQL commands and write basic data-definition and data-manipulation statements.",
            """SQL is a language for defining, querying, and modifying relational databases. DDL commands such as CREATE, ALTER, and DROP define database structures. DML commands such as INSERT, UPDATE, and DELETE modify table data. DQL is commonly used to describe SELECT queries. DCL commands such as GRANT and REVOKE manage permissions. TCL commands such as COMMIT and ROLLBACK manage transactions. SQL statements operate on tables and can include conditions, joins, grouping, and ordering.""",
            """CREATE TABLE Student (id INT PRIMARY KEY, name VARCHAR(50)); inserts a table definition. INSERT INTO Student VALUES (1, 'Anu'); adds a row. SELECT * FROM Student; retrieves rows. UPDATE Student SET name='Anu R' WHERE id=1; modifies a selected row.""",
            "Create a Student table and write SQL statements to insert, retrieve, update, and delete records. Identify the command category for each statement.",
            "SQL includes commands for defining structures, manipulating data, querying records, managing permissions, and controlling transactions.",
            "SQL, DDL, DML, DQL, DCL, TCL, SELECT, INSERT",
        ),
        "Joins": (
            "Use SQL joins to retrieve related data from multiple tables.",
            """A join combines rows from two or more tables based on a related column. INNER JOIN returns rows with matching values in both tables. LEFT JOIN returns all rows from the left table and matching rows from the right, using NULL when no match exists. RIGHT JOIN performs the corresponding operation for the right table. FULL OUTER JOIN returns matched and unmatched rows from both sides where supported. Joins are essential for retrieving normalized relational data without storing repeated information.""",
            """Student(id, name) contains (1, Anu). Enrollment(student_id, course) contains (1, DBMS). SELECT Student.name, Enrollment.course FROM Student INNER JOIN Enrollment ON Student.id = Enrollment.student_id; returns Anu and DBMS.""",
            "Create Student and Enrollment tables with matching and unmatched rows. Write INNER JOIN and LEFT JOIN queries and compare their outputs.",
            "Joins combine related table rows. INNER JOIN returns matches; outer joins also preserve selected unmatched rows.",
            "SQL joins, inner join, left join, right join, foreign key",
        ),
        "Aggregate Functions": (
            "Apply SQL aggregate functions with grouping and filtering.",
            """Aggregate functions calculate a single result from multiple rows. COUNT counts rows or non-NULL values, SUM adds numeric values, AVG calculates an average, MIN returns the smallest value, and MAX returns the largest. GROUP BY forms groups before aggregation. HAVING filters groups after aggregation, whereas WHERE filters individual rows before grouping. Aggregate functions are useful for reports, summaries, and analysis.""",
            """For a Marks table, SELECT department, AVG(mark) FROM Marks GROUP BY department; calculates average marks for each department. Adding HAVING AVG(mark) >= 75 returns only departments whose average is at least 75.""",
            "Create a Marks table with several departments. Write queries using COUNT, SUM, AVG, MIN, MAX, GROUP BY, WHERE, and HAVING.",
            "Aggregate functions summarize rows. GROUP BY creates groups, and HAVING filters the calculated groups.",
            "COUNT, SUM, AVG, MIN, MAX, GROUP BY, HAVING",
        ),
        "Functional Dependencies": (
            "Identify functional dependencies and explain their role in normalization.",
            """A functional dependency X -> Y means that a value of attribute set X uniquely determines the value of attribute set Y in a relation. X is called the determinant and Y the dependent attribute set. Functional dependencies help identify candidate keys and detect redundancy. A trivial dependency has Y contained within X. A non-trivial dependency has at least one attribute in Y that is not in X. Understanding dependencies is essential when decomposing tables into normal forms.""",
            """In Student(StudentID, StudentName, Department), if each StudentID identifies exactly one student name and department, then StudentID -> StudentName, Department. The student ID determines those attributes, assuming the data rules enforce unique IDs.""",
            "Create a relation for student course registration. Identify candidate keys and write at least four functional dependencies.",
            "Functional dependencies describe how one attribute set determines another and guide relational schema design.",
            "functional dependency, determinant, candidate key, normalization",
        ),
        "First and Second Normal Forms": (
            "Explain 1NF and 2NF and identify partial dependencies.",
            """First Normal Form (1NF) requires each field to contain a single atomic value and avoids repeating groups. Second Normal Form (2NF) requires the relation to be in 1NF and every non-prime attribute to depend on the whole candidate key, not just part of a composite candidate key. Partial dependency is relevant when a candidate key contains multiple attributes. Decomposing a table can reduce duplication and update anomalies.""",
            """Consider Enrollment(StudentID, CourseID, StudentName, CourseName, Grade), with key (StudentID, CourseID). StudentName depends only on StudentID and CourseName only on CourseID. These are partial dependencies. Separate Student, Course, and Enrollment tables to remove them.""",
            "Create a table with a composite key and identify one partial dependency. Decompose it into relations satisfying 1NF and 2NF.",
            "1NF requires atomic values. 2NF additionally removes partial dependencies of non-key attributes on a composite candidate key.",
            "1NF, 2NF, atomic values, composite key, partial dependency",
        ),
        "Third Normal Form": (
            "Explain 3NF and remove transitive dependencies from relations.",
            """Third Normal Form requires a relation to be in 2NF and to avoid inappropriate transitive dependencies of non-prime attributes on candidate keys. A common practical explanation is that non-key attributes should depend on the key, the whole key, and nothing but the key. A transitive dependency occurs when a key determines one non-key attribute, which in turn determines another non-key attribute. Decomposition reduces redundant storage and modification anomalies while preserving meaningful relationships.""",
            """Consider Employee(EmployeeID, DepartmentID, DepartmentName). EmployeeID determines DepartmentID, and DepartmentID determines DepartmentName. DepartmentName is transitively dependent on EmployeeID. Move department details into Department(DepartmentID, DepartmentName) and keep DepartmentID in Employee.""",
            "Find a relation containing a transitive dependency. Decompose it into 3NF relations and explain how the change reduces update anomalies.",
            "3NF reduces transitive dependencies so non-key attributes depend appropriately on candidate keys.",
            "3NF, transitive dependency, normalization, decomposition",
        ),
        "ACID Properties": (
            "Explain atomicity, consistency, isolation, and durability in transactions.",
            """A database transaction is a logical unit of work. ACID properties help ensure reliable transaction processing. Atomicity means all operations succeed or none are applied. Consistency means a transaction preserves defined database rules. Isolation controls how concurrent transactions interact so intermediate states are not improperly exposed. Durability means committed changes survive failures according to the database's recovery guarantees. These properties support reliable banking, booking, and inventory applications.""",
            """A bank transfer moves 500 from Account A to Account B. The transaction debits A and credits B. Atomicity ensures both changes happen or neither does. Consistency preserves account rules, isolation manages simultaneous transfers, and durability preserves the committed result after a restart.""",
            "Explain each ACID property using a banking transaction. Describe what could go wrong if each property were missing.",
            "ACID properties support reliable transactions: Atomicity, Consistency, Isolation, and Durability.",
            "ACID, atomicity, consistency, isolation, durability, transactions",
        ),
        "Transaction States": (
            "Describe transaction states and their transitions.",
            """A transaction moves through states during execution. Active means it is currently executing. Partially committed means its final statement has executed but the commit is not yet fully secured. Committed means the transaction has completed successfully. Failed means it cannot proceed. Aborted means its effects have been rolled back. A transaction may be restarted or terminated after aborting. These states help database systems coordinate execution and recovery.""",
            """A transfer begins in Active. After its statements execute, it enters Partially Committed. Once the commit is safely recorded, it becomes Committed. If a failure occurs before successful completion, it enters Failed and then Aborted after rollback.""",
            "Draw a transaction-state diagram. Trace one successful transaction and one transaction that fails before commit.",
            "Transaction states describe execution, successful commit, failure, and rollback.",
            "transaction states, active, partially committed, committed, failed, aborted",
        ),
        "Concurrency Control": (
            "Explain why concurrency control is needed and describe common techniques.",
            """Concurrency control manages simultaneous transactions while preserving database correctness. Without it, operations can cause lost updates, dirty reads, non-repeatable reads, or inconsistent results. Lock-based methods use shared and exclusive locks to control access. Two-phase locking separates growing and shrinking lock phases. Timestamp ordering uses transaction timestamps to determine a valid order. Optimistic concurrency control allows work to proceed and checks for conflicts before commit. The appropriate method depends on workload and isolation requirements.""",
            """Two transactions read a bank balance of 100. Both attempt to subtract 10. Without suitable control, both may write 90, losing one update. A locking approach can make the second transaction wait until the first update is completed, resulting in 80.""",
            "Create a schedule with two transactions updating the same account. Identify a lost update and show how locking prevents it.",
            "Concurrency control coordinates simultaneous transactions to prevent anomalies and maintain consistency.",
            "concurrency control, locks, two-phase locking, timestamps, lost update",
        ),
    },

    "Java Programming": {
        "Features of Java": (
            "Explain major Java features and the role of the JVM.",
            """Java is a high-level, class-based programming language designed for portability and object-oriented development. Its important features include platform independence through bytecode and the Java Virtual Machine, automatic memory management through garbage collection, strong type checking, exception handling, multithreading support, and a large standard library. Java programs are compiled into bytecode that can run on compatible JVM implementations. Java also provides security mechanisms and tools for building desktop, web, enterprise, and mobile-related applications.""",
            """Compile Hello.java using javac Hello.java to produce Hello.class bytecode. Run it using java Hello. The JVM loads and executes the bytecode on the current platform, so the same compiled class can run on different compatible systems.""",
            "Explain five Java features with practical examples. Describe how bytecode and the JVM support platform independence.",
            "Java combines object-oriented programming, bytecode portability, garbage collection, exception handling, and extensive libraries.",
            "Java, JVM, bytecode, portability, object-oriented, garbage collection",
        ),
        "Java Program Structure": (
            "Identify Java source-file elements and explain program execution.",
            """A basic Java program commonly contains package declarations, import statements, a class declaration, fields, methods, and a main method. The main method is a common entry point for standalone applications and is declared public static void main(String[] args). Java source files are compiled into bytecode class files. The class name and source filename must match when the class is public. Statements inside methods define the program's behavior.""",
            """public class Hello { public static void main(String[] args) { System.out.println("Hello World"); } }. Save it as Hello.java. Compile with javac Hello.java and execute with java Hello. The output is Hello World.""",
            "Write a Java program that prints your name and department. Identify its class, main method, statement, and compilation steps.",
            "A Java program is organized into classes and methods. The main method commonly starts a standalone application.",
            "Java structure, class, main method, package, import, bytecode",
        ),
        "JVM and JDK": (
            "Differentiate JVM, JRE, and JDK and explain the Java execution process.",
            """The Java Virtual Machine (JVM) loads and executes Java bytecode and manages runtime services such as memory and garbage collection. The Java Runtime Environment (JRE) traditionally refers to the JVM plus libraries needed to run Java applications. The Java Development Kit (JDK) includes development tools such as the compiler, debugger, and runtime components. Modern Java distributions may package these components differently, but the conceptual distinction remains useful. The compiler converts source code into bytecode, and the JVM executes it.""",
            """A developer writes App.java. The JDK compiler javac creates App.class. The JVM loads App.class, verifies and executes bytecode, and manages runtime memory. A user needs a suitable Java runtime to execute the application.""",
            "Draw the Java source-to-execution flow. Compare JVM, JRE, and JDK by purpose and included tools.",
            "JDK supports development, JVM executes bytecode, and the runtime environment supplies execution libraries and services.",
            "JVM, JRE, JDK, compiler, bytecode, runtime",
        ),
        "Classes": (
            "Define Java classes and explain fields, methods, and access modifiers.",
            """A class is a blueprint for creating objects. It defines fields that store state and methods that describe behavior. Constructors initialize new objects. Access modifiers such as public, private, and protected control visibility. Encapsulation commonly keeps fields private and exposes controlled methods. A class can also define static members that belong to the class rather than individual objects. Classes help organize programs into reusable and maintainable components.""",
            """class Student { private String name; public void setName(String value) { name = value; } public String getName() { return name; } }. A Student object stores a name and provides methods to update and retrieve it while keeping the field private.""",
            "Create a Student class with three private fields and public getter and setter methods. Explain why fields are often kept private.",
            "Classes define object state and behavior through fields, constructors, and methods.",
            "class, fields, methods, access modifiers, encapsulation",
        ),
        "Objects": (
            "Create objects and explain object state, behavior, and identity.",
            """An object is an instance of a class. It has state represented by field values, behavior represented by methods, and identity that distinguishes it from other objects. The new operator commonly creates objects and invokes a constructor. Multiple objects can be created from the same class, each with its own instance fields. References allow a program to access objects and invoke their methods.""",
            """Student s1 = new Student(); Student s2 = new Student(); creates two Student objects. Assigning s1 a name of Anu does not automatically change s2's name because each object has its own instance state.""",
            "Create two objects from one class. Assign different field values and demonstrate that changing one object does not change the other.",
            "Objects are class instances with their own state, behavior, and identity.",
            "object, instance, state, behavior, reference, new",
        ),
        "Constructors": (
            "Explain Java constructors and compare default, no-argument, and parameterized constructors.",
            """A constructor initializes an object when it is created. It has the same name as its class and does not declare a return type. A no-argument constructor takes no parameters. A parameterized constructor receives values to initialize fields. If no constructor is declared, the compiler may provide a default constructor. Once a constructor is explicitly declared, the compiler does not automatically add that default constructor. Constructors can be overloaded with different parameter lists.""",
            """class Student { String name; Student() { name = "Unknown"; } Student(String n) { name = n; } }. new Student() creates an object with name Unknown, while new Student("Anu") initializes the name as Anu.""",
            "Write a class with a no-argument constructor and two overloaded parameterized constructors. Create objects using each constructor.",
            "Constructors initialize objects and can be overloaded to support different initialization choices.",
            "constructor, initialization, default constructor, parameterized, overloading",
        ),
        "Types of Inheritance": (
            "Explain inheritance forms supported by Java classes and interfaces.",
            """Inheritance allows a class to reuse and extend behavior from another class. Java classes support single inheritance, multilevel inheritance, and hierarchical inheritance through the extends keyword. Java does not support multiple inheritance of classes, avoiding ambiguity when two parent classes provide the same implementation. Similar multiple-type behavior can be achieved using interfaces. Inheritance supports code reuse and polymorphism, but class hierarchies should represent meaningful relationships.""",
            """class Animal { void eat() {} } class Dog extends Animal { void bark() {} }. Dog inherits eat and adds bark. A Puppy class can extend Dog, creating a multilevel hierarchy. Two different classes can implement the same interface to provide multiple capabilities.""",
            "Draw single, multilevel, and hierarchical inheritance diagrams. Write a Java example using extends and another using two interfaces.",
            "Java supports several class inheritance forms and multiple interface implementation, but not multiple inheritance of classes.",
            "inheritance, extends, single, multilevel, hierarchical, interfaces",
        ),
        "Method Overriding": (
            "Explain method overriding and its role in runtime polymorphism.",
            """Method overriding occurs when a subclass provides its own implementation of an inherited instance method with a compatible signature. The method selected at runtime depends on the actual object's class when the call is made through a superclass reference. This supports runtime polymorphism. The @Override annotation helps the compiler check the programmer's intention. Static methods are hidden rather than overridden, and private methods are not inherited in the usual overriding sense.""",
            """class Animal { void sound() { System.out.println("Sound"); } } class Dog extends Animal { @Override void sound() { System.out.println("Bark"); } }. Animal a = new Dog(); a.sound(); calls the Dog implementation at runtime.""",
            "Create a superclass Shape and subclasses Circle and Rectangle. Override an area-related method and call it through superclass references.",
            "Overriding replaces inherited instance-method behavior in a subclass and enables runtime polymorphism.",
            "method overriding, runtime polymorphism, superclass, subclass, Override",
        ),
        "Polymorphism": (
            "Differentiate compile-time and runtime polymorphism in Java.",
            """Polymorphism means one interface or method name can represent different behaviors. Compile-time polymorphism is commonly achieved through method overloading, where methods share a name but have different parameter lists. Runtime polymorphism is achieved through method overriding and dynamic method dispatch. A superclass reference can refer to a subclass object, and an overridden method is selected according to the actual object. Polymorphism improves extensibility and reduces dependence on specific classes.""",
            """Overloading: add(int a, int b) and add(double a, double b) provide different parameter signatures. Runtime example: Animal a = new Dog(); a.sound(); invokes the Dog version when sound is overridden.""",
            "Write one Java program demonstrating method overloading and another demonstrating overriding through a superclass reference.",
            "Overloading provides compile-time polymorphism; overriding with dynamic dispatch provides runtime polymorphism.",
            "polymorphism, overloading, overriding, dynamic dispatch",
        ),
        "Types of Exceptions": (
            "Classify Java exceptions and distinguish checked, unchecked, and errors.",
            """An exception is an event that interrupts normal program flow. Checked exceptions are checked by the compiler and generally must be caught or declared, such as IOException. Unchecked exceptions are runtime exceptions, often caused by programming mistakes, such as NullPointerException or ArithmeticException. Errors represent serious problems that applications generally should not attempt to handle routinely, such as certain resource or virtual-machine failures. The Throwable hierarchy contains both Exception and Error branches.""",
            """Reading a file may produce IOException, which is checked. Dividing an integer by zero produces ArithmeticException, an unchecked exception. A program should handle expected exceptional conditions appropriately rather than catching every Throwable indiscriminately.""",
            "List five checked exceptions, five unchecked exceptions, and two errors. Explain which are normally handled with try-catch.",
            "Java distinguishes checked exceptions, unchecked runtime exceptions, and serious errors in the Throwable hierarchy.",
            "checked exception, unchecked exception, RuntimeException, Error, Throwable",
        ),
        "Try-Catch Blocks": (
            "Use try-catch blocks to handle exceptional conditions.",
            """A try block encloses code that may throw an exception. A catch block handles a matching exception type. Multiple catch blocks can handle different exception classes, ordered from more specific to more general. A finally block can perform cleanup whether an exception occurs or not, subject to abnormal termination. Exception handling separates normal program logic from recovery logic and helps applications respond to expected failures without abruptly terminating.""",
            """try { int result = 10 / value; System.out.println(result); } catch (ArithmeticException e) { System.out.println("Cannot divide by zero"); }. If value is zero, the catch block handles the exception instead of allowing it to terminate the program unexpectedly.""",
            "Write a program that parses an integer and performs division. Handle invalid input and division by zero using suitable catch blocks.",
            "Try-catch blocks detect and handle exceptions so a program can respond to runtime problems.",
            "try, catch, exception handling, multiple catch, recovery",
        ),
        "Finally and Throw": (
            "Explain finally, throw, and throws in Java exception handling.",
            """The finally block contains cleanup code that normally executes after try and catch processing, whether an exception occurred or not. The throw keyword explicitly throws an exception object. The throws clause in a method declaration indicates exceptions that the method may pass to its caller. These mechanisms have different roles: finally supports cleanup, throw raises an exception, and throws declares possible exceptions. Resource-specific constructs such as try-with-resources are often preferred for automatically closing supported resources.""",
            """static void checkAge(int age) { if (age < 18) { throw new IllegalArgumentException("Age must be 18 or above"); } }. A method can declare throws IOException if it may pass that checked exception to its caller. A finally block can close or release resources.""",
            "Write a method that validates a value and throws an exception when it is invalid. Add a finally block and explain the difference between throw and throws.",
            "Finally supports cleanup, throw explicitly raises an exception, and throws declares exceptions a method may pass to its caller.",
            "finally, throw, throws, cleanup, exception declaration",
        ),
    },

    "Machine Learning": {
        "ML Concepts": (
            "Explain machine learning and the stages involved in learning from data.",
            """Machine Learning is a field of AI that develops algorithms that learn patterns from data and use them to make predictions or decisions. A typical workflow includes defining a problem, collecting data, cleaning and exploring it, selecting features, splitting data, choosing an algorithm, training, evaluating, and deploying a model. Model performance depends on data quality, suitable evaluation, and how well the training data represents future cases. ML is used for classification, regression, clustering, recommendation, and anomaly detection.""",
            """A house-price model receives historical examples containing area, location, and sale price. It learns relationships between features and prices during training. For a new house, it uses the learned model to predict an estimated price.""",
            "Choose an ML problem. Identify its input features, target, training data, suitable model type, evaluation metric, and possible sources of bias.",
            "ML learns patterns from data to make predictions or decisions through a structured training and evaluation workflow.",
            "machine learning, dataset, features, training, evaluation, prediction",
        ),
        "Types of Machine Learning": (
            "Compare supervised, unsupervised, semi-supervised, and reinforcement learning.",
            """Supervised learning uses labelled examples containing inputs and known targets. It includes classification and regression. Unsupervised learning finds structure in unlabelled data, such as clusters or lower-dimensional representations. Semi-supervised learning uses a small labelled set together with a larger unlabelled set. Reinforcement learning trains an agent to choose actions through interaction with an environment and feedback in the form of rewards. The learning type depends on the available data and the problem objective.""",
            """Email spam detection uses labelled spam and legitimate messages (supervised). Customer grouping without known categories uses clustering (unsupervised). Learning from a small labelled image set and many unlabelled images can be semi-supervised. A game-playing agent learning through rewards uses reinforcement learning.""",
            "Give two examples of each learning type. Identify what information is available to the model during training.",
            "Supervised learning uses labels; unsupervised learning finds patterns without labels; semi-supervised combines both; reinforcement learning uses rewards.",
            "supervised, unsupervised, semi-supervised, reinforcement learning",
        ),
        "ML Workflow": (
            "Describe the end-to-end workflow for developing a machine-learning model.",
            """An ML workflow begins by defining a measurable problem and collecting relevant data. Data preparation includes handling missing values, removing duplicates, correcting errors, and encoding categorical features. The data is divided into training, validation, and test sets to estimate generalization. A model is selected and trained using training data. Validation data helps tune settings, while the test set provides a final evaluation. Deployment makes the model available to users. Monitoring checks for performance degradation, data drift, and changing requirements.""",
            """For a student-performance predictor, collect permitted historical learning data, clean missing values, select meaningful features, split records into training and test sets, train a regression model, evaluate its error, deploy it, and monitor predictions over time.""",
            "Draw an ML workflow diagram for a spam classifier. Explain the purpose of every stage and why test data should not be used for model training.",
            "The ML workflow covers problem definition, data preparation, splitting, training, validation, testing, deployment, and monitoring.",
            "ML workflow, preprocessing, training, validation, testing, deployment, monitoring",
        ),
        "Linear Regression": (
            "Explain simple linear regression and interpret its coefficients.",
            """Linear regression predicts a continuous numerical value by modelling a linear relationship between input features and a target. Simple linear regression uses one feature and can be expressed as y = mx + c, where m is the slope and c is the intercept. Training estimates coefficients that minimize a loss such as the sum of squared errors. The slope describes the expected change in prediction for a one-unit increase in the input. Model assumptions and residual patterns should be examined before relying on predictions.""",
            """Suppose predicted marks are y = 5x + 40, where x is hours studied. For x=4, y=5(4)+40=60. The slope 5 means the prediction increases by five marks for each additional study hour within the model's useful range.""",
            "Use a small dataset of study hours and marks. Calculate predictions from a given slope and intercept and explain the meaning of both coefficients.",
            "Simple linear regression predicts a continuous target using a linear relationship between one feature and the target.",
            "linear regression, slope, intercept, continuous prediction, least squares",
        ),
        "Multiple Regression": (
            "Explain multiple linear regression with several input features.",
            """Multiple linear regression extends linear regression to two or more input features. A model may be written as y = b0 + b1x1 + b2x2 + ... + bkxk. Each coefficient represents the model's expected change in prediction for a one-unit change in its feature while holding the other included features constant. Feature scaling, multicollinearity, outliers, and model assumptions can affect interpretation and performance. The model is commonly fitted by minimizing squared prediction errors.""",
            """A house-price model may use area and number of bedrooms: Price = 500000 + 3000(Area) + 100000(Bedrooms). For area 100 and 2 bedrooms, the prediction is 500000 + 300000 + 200000 = 1000000, in the model's chosen currency units.""",
            "Create a two-feature regression example. Calculate a prediction and explain each coefficient while keeping other features constant.",
            "Multiple regression predicts a continuous value using several features and estimates a coefficient for each feature.",
            "multiple regression, features, coefficients, multicollinearity, prediction",
        ),
        "Regression Evaluation": (
            "Evaluate regression models using MAE, MSE, RMSE, and R-squared.",
            """Regression evaluation measures the difference between actual and predicted numerical values. Mean Absolute Error (MAE) averages absolute errors and is easy to interpret in target units. Mean Squared Error (MSE) averages squared errors and penalizes large errors more strongly. Root Mean Squared Error (RMSE) is the square root of MSE and returns to target units. R-squared describes the proportion of target variation explained by the model relative to a baseline. No single metric fully describes performance, so the metric should match the application.""",
            """Actual values are [3, 5, 7] and predictions are [2, 5, 9]. Absolute errors are [1, 0, 2], so MAE = 3/3 = 1. Squared errors are [1, 0, 4], so MSE = 5/3 and RMSE is approximately 1.29.""",
            "Calculate MAE, MSE, and RMSE for a set of five actual and predicted values. Explain why a large error affects MSE strongly.",
            "MAE, MSE, RMSE, and R-squared measure different aspects of regression prediction quality.",
            "MAE, MSE, RMSE, R-squared, regression metrics",
        ),
        "Logistic Regression": (
            "Explain logistic regression and how it produces classification probabilities.",
            """Logistic regression is a supervised learning algorithm commonly used for classification. It calculates a weighted combination of input features and applies the logistic sigmoid function to produce a value between zero and one. This value can be interpreted as an estimated probability for a binary class under the model. A decision threshold, often 0.5 but adjustable, converts the probability into a predicted class. Logistic regression can be extended to multiclass problems using suitable strategies.""",
            """A model predicts a spam probability of 0.82 for an email. With a threshold of 0.5, the email is classified as spam. If the threshold is raised to 0.9, the same email is classified as not spam. Changing the threshold affects precision and recall.""",
            "Calculate predicted classes from probabilities using thresholds 0.3, 0.5, and 0.8. Explain how threshold choice affects false positives and false negatives.",
            "Logistic regression estimates class probabilities using a sigmoid function and applies a threshold to classify examples.",
            "logistic regression, sigmoid, probability, classification, threshold",
        ),
        "Decision Trees": (
            "Explain decision-tree structure and how splits are selected.",
            """A decision tree makes predictions through a sequence of feature-based decisions. Internal nodes test conditions, branches represent outcomes, and leaf nodes provide predictions. Classification trees may use impurity measures such as Gini impurity or entropy to choose splits. Regression trees use criteria based on prediction error. Trees are easy to interpret but can overfit when they grow too deep. Maximum depth, minimum samples per leaf, and pruning can help control complexity.""",
            """A student-support tree may first test whether attendance is below a threshold. If yes, it checks assignment completion. Each path leads to a leaf recommendation. The tree predicts by following the conditions from root to leaf.""",
            "Create a decision tree for classifying whether a student needs revision using attendance and quiz score. Label each node, branch, and leaf.",
            "Decision trees predict by following feature tests from a root node to a leaf. Controlling depth helps reduce overfitting.",
            "decision tree, root, branches, leaves, entropy, Gini, pruning",
        ),
        "Classification Evaluation": (
            "Evaluate classifiers using confusion matrices, precision, recall, and F1-score.",
            """Classification evaluation compares predicted labels with actual labels. A confusion matrix counts true positives, true negatives, false positives, and false negatives. Accuracy is the proportion of all predictions that are correct. Precision measures how many predicted positives are truly positive. Recall measures how many actual positives are detected. F1-score is the harmonic mean of precision and recall. Accuracy alone can be misleading for imbalanced datasets, so metric selection should reflect the cost of different errors.""",
            """A classifier has 40 true positives, 10 false positives, and 20 false negatives. Precision = 40/(40+10)=0.80. Recall = 40/(40+20)=0.667. F1 is approximately 0.727. These values describe different aspects of positive-class detection.""",
            "Build a confusion matrix for a sample classifier. Calculate accuracy, precision, recall, and F1-score, then explain which metric matters most for spam or disease screening.",
            "Confusion matrices and precision, recall, and F1-score provide a fuller view of classification performance than accuracy alone.",
            "confusion matrix, accuracy, precision, recall, F1-score",
        ),
        "K-Means Clustering": (
            "Explain K-means clustering and trace centroid updates.",
            """K-means is an unsupervised clustering algorithm that partitions observations into K clusters. It begins with K initial centroids, assigns each point to its nearest centroid, and recalculates each centroid as the mean of its assigned points. Assignment and update steps repeat until the clusters stabilize or a stopping condition is reached. Results depend on feature scaling, initial centroid positions, and the chosen K. K-means works best for compact clusters and can be affected by outliers.""",
            """For points 1, 2, 8, and 9 with K=2, choose initial centroids 1 and 8. Assign 1 and 2 to the first cluster and 8 and 9 to the second. New centroids are 1.5 and 8.5. Reassignment may leave the same clusters, so the algorithm converges.""",
            "Perform two K-means iterations on six one-dimensional points with K=2. Show assignments and centroid calculations at each iteration.",
            "K-means repeatedly assigns points to the nearest centroid and updates centroids until the clusters stabilize.",
            "K-means, clustering, centroid, unsupervised learning, distance",
        ),
        "Hierarchical Clustering": (
            "Explain agglomerative and divisive hierarchical clustering.",
            """Hierarchical clustering builds a hierarchy of clusters represented by a dendrogram. Agglomerative clustering is bottom-up: it begins with each observation as its own cluster and repeatedly merges the closest clusters. Divisive clustering is top-down: it begins with all observations together and repeatedly splits them. Linkage methods such as single, complete, average, and Ward's method define how cluster distances are calculated. A dendrogram can be cut at a selected height to obtain a chosen grouping.""",
            """Suppose four points begin as separate clusters. Agglomerative clustering first merges the closest pair, then merges the next closest cluster or point, and continues until all points form one cluster. Cutting the dendrogram before the final merge may produce two clusters.""",
            "Draw a dendrogram for four observations. Explain how single and complete linkage can produce different merge orders.",
            "Hierarchical clustering builds nested groups by repeatedly merging or splitting clusters and visualizes them with a dendrogram.",
            "hierarchical clustering, agglomerative, divisive, dendrogram, linkage",
        ),
        "DBSCAN": (
            "Explain density-based clustering using epsilon and MinPts.",
            """DBSCAN groups points in dense regions and labels points in sparse regions as noise. Epsilon defines a neighbourhood radius, while MinPts specifies the minimum number of nearby points required for a core point. A core point has enough neighbours. A border point lies within the neighbourhood of a core point but does not itself have enough neighbours. A noise point is neither core nor density-reachable as a border point. DBSCAN can discover irregularly shaped clusters and does not require choosing K, but results depend on parameter selection and feature scale.""",
            """Suppose epsilon is 2 and MinPts is 3. A point with at least three points in its epsilon-neighbourhood is a core point. A nearby point with fewer neighbours may still be a border point if it lies within a core point's neighbourhood. An isolated point may be labelled noise.""",
            "Draw a point dataset and mark core, border, and noise points for chosen epsilon and MinPts values. Explain how changing epsilon affects clusters.",
            "DBSCAN forms clusters from dense regions using epsilon and MinPts and can identify noise and irregular cluster shapes.",
            "DBSCAN, epsilon, MinPts, core point, border point, noise",
        ),
    },

    "Operating Systems": {
        "OS Functions": (
            "Explain the major functions performed by an operating system.",
            """An operating system manages computer hardware and provides services to application programs. It manages processes and CPU time, allocates and protects memory, organizes files, controls input and output devices, and provides security and access control. It also handles networking, error detection, resource allocation, and user interaction. The OS acts as an intermediary between applications and hardware, allowing programs to use resources through controlled interfaces.""",
            """When a user opens a browser, the OS creates or schedules processes, allocates memory, reads program files from storage, manages network communication, and sends display output to the screen.""",
            "List the main functions of an operating system. For each function, describe one activity performed when using a computer.",
            "An OS manages processes, memory, files, devices, security, and system resources while providing services to applications.",
            "operating system, process management, memory, files, devices, security",
        ),
        "Types of Operating Systems": (
            "Compare batch, time-sharing, real-time, distributed, and network operating systems.",
            """Operating systems can be classified by how they manage work and users. Batch systems execute groups of jobs with limited direct interaction. Time-sharing systems share processor time among interactive users or processes. Real-time systems are designed to respond within specified timing constraints. Distributed systems coordinate multiple computers and present resources across them. Network operating systems provide services such as shared files and printers across connected machines. Embedded and mobile operating systems are designed for specialized devices and resource constraints.""",
            """A payroll system may process jobs in batches. A multi-user server may use time-sharing. An industrial controller may use a real-time OS where late responses can be dangerous. A distributed storage service coordinates data across multiple machines.""",
            "Create a comparison table for five OS types. Include their purpose, one advantage, and one real-world example.",
            "OS types differ in job processing, interaction, timing requirements, and management of connected computers.",
            "batch OS, time sharing, real time, distributed OS, network OS",
        ),
        "System Calls": (
            "Explain system calls and distinguish common system-call categories.",
            """A system call is a controlled interface through which a user program requests a service from the operating system kernel. Common categories include process control, file management, device management, information maintenance, communication, and protection. A system call causes a transition from user mode to kernel mode so the OS can perform a privileged operation. Library functions may provide convenient wrappers around system calls, but not every library function directly corresponds to a system call.""",
            """A program requests that a file be opened. It calls an operating-system interface such as open(), and the kernel checks permissions and returns a file descriptor or an error. The program then uses further operations to read or write the file.""",
            "Identify system calls used for process creation, file access, communication, and device operations. Explain why applications cannot directly perform every privileged operation.",
            "System calls allow applications to request protected operating-system services through a controlled interface.",
            "system calls, kernel, user mode, process control, file management",
        ),
        "Process States": (
            "Describe common process states and their transitions.",
            """A process is a program in execution. Common process states include New, Ready, Running, Waiting or Blocked, and Terminated. New means the process is being created. Ready means it can run but is waiting for CPU time. Running means the CPU is executing it. Waiting means it is paused for an event such as I/O completion. Terminated means execution has finished. The scheduler and events such as interrupts and I/O completion cause transitions between states.""",
            """A process is created in New, admitted to Ready, and selected by the scheduler to become Running. If it requests disk input, it enters Waiting. When the input completes, it returns to Ready. It later runs again and eventually becomes Terminated.""",
            "Draw a process-state transition diagram. Trace a process that performs CPU work, requests I/O, resumes, and exits.",
            "Processes move between New, Ready, Running, Waiting, and Terminated states as scheduling and events occur.",
            "process states, ready, running, waiting, blocked, scheduler",
        ),
        "Process Control Block": (
            "Identify the information stored in a Process Control Block.",
            """A Process Control Block (PCB) is an operating-system data structure that stores information needed to manage a process. It commonly contains process identification, process state, program counter, CPU registers, scheduling information, memory-management information, accounting details, and I/O status. During a context switch, the OS saves the running process's state in its PCB and restores another process's state. The PCB allows a process to be paused and later resumed correctly.""",
            """Process P1 is running when an interrupt occurs. The OS saves P1's program counter and registers in its PCB, selects P2, and restores P2's saved CPU state. Later, P1 can resume from its saved execution point.""",
            "Draw a PCB structure and label at least six fields. Explain how the PCB is used during a context switch.",
            "The PCB stores process state and management information needed for scheduling, context switching, and execution.",
            "PCB, process ID, registers, program counter, context switch",
        ),
        "Threads": (
            "Explain threads and compare process-level and thread-level resources.",
            """A thread is a unit of execution within a process. Threads in the same process share resources such as code, data, and open files, but each thread has its own execution state, including a stack and CPU registers. Multithreading allows a program to perform multiple activities concurrently. Threads can improve responsiveness and resource sharing, but shared data requires synchronization to avoid race conditions. On multicore systems, suitable threads may execute in parallel.""",
            """A browser may use one thread for the user interface, another for network activity, and others for background tasks. If a webpage is loading, the interface thread can still respond to user actions when the design is properly coordinated.""",
            "Draw a process containing three threads. Identify shared resources and thread-private resources. Give an example of a race condition.",
            "Threads are execution units within a process. They share process resources but maintain separate execution state.",
            "threads, multithreading, concurrency, parallelism, race condition",
        ),
        "FCFS Scheduling": (
            "Apply First-Come, First-Served CPU scheduling and calculate waiting times.",
            """First-Come, First-Served (FCFS) is a non-preemptive CPU scheduling algorithm. Processes are executed in the order they arrive in the ready queue. It is simple and fair by arrival order, but a long process at the front can make shorter processes wait. This is called the convoy effect. Waiting time is the time a process spends in the ready queue before execution. Turnaround time is completion time minus arrival time.""",
            """Three processes arrive together with burst times P1=5, P2=3, P3=2. FCFS order is P1, P2, P3. Waiting times are 0, 5, and 8. Average waiting time = (0+5+8)/3 = 4.33 time units.""",
            "Solve an FCFS scheduling problem with four processes and different arrival times. Draw a Gantt chart and calculate waiting and turnaround times.",
            "FCFS runs processes in arrival order. It is simple but can suffer from the convoy effect.",
            "FCFS, CPU scheduling, non-preemptive, waiting time, turnaround time",
        ),
        "SJF Scheduling": (
            "Explain Shortest Job First scheduling and calculate scheduling metrics.",
            """Shortest Job First (SJF) selects the available process with the smallest CPU burst time. Non-preemptive SJF runs the selected process until it finishes. Its preemptive version is commonly called Shortest Remaining Time First. SJF can minimize average waiting time under suitable assumptions when burst lengths are known, but long jobs may experience starvation if short jobs continue arriving. Practical systems often estimate CPU bursts rather than knowing future execution time exactly.""",
            """If three processes arrive together with bursts P1=6, P2=2, P3=4, non-preemptive SJF runs P2, P3, P1. Waiting times are 0, 2, and 6 for P2, P3, and P1 respectively. Average waiting time is 8/3 time units.""",
            "Solve an SJF problem with four processes. Draw a Gantt chart and compare average waiting time with FCFS.",
            "SJF selects the shortest available CPU burst. It can reduce average waiting but may starve long processes.",
            "SJF, shortest job first, burst time, starvation, scheduling",
        ),
        "Round Robin Scheduling": (
            "Apply Round Robin scheduling using a fixed time quantum.",
            """Round Robin is a preemptive scheduling algorithm designed for time-sharing systems. Each ready process receives CPU time for a fixed interval called the time quantum. If the process does not finish within the quantum, it is preempted and placed at the end of the ready queue. A very large quantum makes Round Robin behave more like FCFS. A very small quantum increases context-switch overhead. Choosing a suitable quantum balances responsiveness and overhead.""",
            """Let P1=5 and P2=3 with quantum 2, both arriving at time 0. P1 runs for 2, P2 for 2, P1 for 2, P2 for 1, and P1 for 1. The sequence is P1, P2, P1, P2, P1, with each unfinished process returned to the queue.""",
            "Solve a Round Robin problem for four processes with quantum 3. Draw the Gantt chart and calculate completion, waiting, and turnaround times.",
            "Round Robin shares CPU time using a fixed quantum and rotates unfinished processes through the ready queue.",
            "Round Robin, time quantum, preemption, ready queue, context switch",
        ),
        "Paging": (
            "Explain paging and translate logical addresses into physical addresses.",
            """Paging divides a process's logical address space into fixed-size pages and physical memory into equal-sized frames. A page table maps page numbers to frame numbers. A logical address contains a page number and offset. The memory-management unit uses the page table to find the frame and combines the frame number with the offset to form a physical address. Paging avoids external fragmentation, although it may create internal fragmentation in the final page. Translation lookaside buffers can cache recent mappings.""",
            """Suppose page size is 1024 bytes and a logical address is 2500. Page number = 2500 // 1024 = 2, offset = 452. If page 2 maps to frame 5, physical address = 5 × 1024 + 452 = 5572.""",
            "Solve five paging address-translation problems using different page sizes and page-table mappings.",
            "Paging maps fixed-size logical pages to physical frames using a page table and address offsets.",
            "paging, pages, frames, page table, logical address, physical address",
        ),
        "Segmentation": (
            "Explain segmentation and translate logical addresses using segment tables.",
            """Segmentation divides a program into variable-sized logical units such as code, data, and stack. A logical address contains a segment number and an offset. A segment table stores each segment's base address and limit. The system checks whether the offset is within the segment limit. If valid, the physical address is calculated by adding the offset to the base. Segmentation matches logical program structure but can suffer from external fragmentation because segments have variable sizes.""",
            """A segment has base address 4000 and limit 1000. An offset of 250 is valid and maps to physical address 4250. An offset of 1200 exceeds the limit and causes an invalid-address condition.""",
            "Solve segment-table address translation exercises. For each, determine whether the offset is valid and calculate the physical address if valid.",
            "Segmentation divides programs into variable-sized logical units and uses base and limit values for address translation.",
            "segmentation, segment table, base, limit, fragmentation",
        ),
        "Virtual Memory": (
            "Explain virtual memory, demand paging, and page faults.",
            """Virtual memory gives processes the appearance of a large logical address space even when physical memory is limited. Demand paging loads a page into RAM only when it is needed. If a process accesses a page that is not currently present, a page fault occurs. The OS checks whether the access is valid, finds a free frame or selects a victim page, loads the required page from storage, updates the page table, and restarts the instruction. Excessive page faults can cause thrashing and reduce performance.""",
            """A process accesses page 4, which is not in RAM. A page fault occurs. The OS locates page 4 in backing storage, loads it into a free frame, updates the page table, and resumes the process. The instruction can then complete.""",
            "Draw the steps of demand paging after a page fault. Explain what happens when no free frame is available.",
            "Virtual memory separates logical address spaces from physical RAM. Demand paging loads pages when needed.",
            "virtual memory, demand paging, page fault, page replacement, thrashing",
        ),
    },
}


class Command(BaseCommand):
    help = "Improve learning content for 84 concepts across seven subjects."

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Validate all concepts without changing the database.",
        )

    def handle(self, *args, **options):
        expected_subjects = {
            "Artificial Intelligence",
            "Computer Networks",
            "Data Structures",
            "Database Management Systems",
            "Java Programming",
            "Machine Learning",
            "Operating Systems",
        }

        if set(CONTENT) != expected_subjects:
            raise CommandError("Subject list does not match the expected seven subjects.")

        entries = [
            (subject, concept_name, data)
            for subject, concepts in CONTENT.items()
            for concept_name, data in concepts.items()
        ]

        if len(entries) != 84:
            raise CommandError(f"Expected 84 concepts, found {len(entries)}.")

        missing = []
        invalid = []

        for subject, name, data in entries:
            full_name = f"{subject}: {name}"

            if not KnowledgeBase.objects.filter(
                subject=subject,
                concept=full_name,
            ).exists():
                missing.append(full_name)

            if len(data) != 6 or any(not str(value).strip() for value in data):
                invalid.append(full_name)

        if missing:
            raise CommandError(
                "These concepts were not found:\n" + "\n".join(missing)
            )

        if invalid:
            raise CommandError(
                "These concepts have incomplete content:\n" + "\n".join(invalid)
            )

        if options["dry_run"]:
            self.stdout.write(
                self.style.SUCCESS(
                    "Validation successful. All 84 concepts exist and have complete content. No database changes made."
                )
            )
            return

        with transaction.atomic():
            for subject, name, data in entries:
                objective, explanation, example, remedial, summary, keywords = data

                concept = KnowledgeBase.objects.get(
                    subject=subject,
                    concept=f"{subject}: {name}",
                )

                concept.learning_objective = objective
                concept.base_explanation = explanation
                concept.worked_example = example
                concept.remedial_activity = remedial
                concept.summary = summary
                concept.keywords = keywords

                concept.save(update_fields=[
                    "learning_objective",
                    "base_explanation",
                    "worked_example",
                    "remedial_activity",
                    "summary",
                    "keywords",
                ])

        self.stdout.write(
            self.style.SUCCESS(
                "Successfully improved educational content for all 84 concepts across seven subjects."
            )
        )
