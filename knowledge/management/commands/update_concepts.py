
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from knowledge.models import KnowledgeBase


CONCEPTS = {
    "C Programming": {
        "Introduction to C": [
            "History of C",
            "Structure of a C Program",
            "Compilation Process",
        ],
        "Data Types and Operators": [
            "Variables and Constants",
            "Data Types",
            "Operators and Expressions",
        ],
        "Control Statements": [
            "If-Else Statements",
            "Switch Statements",
            "Loops",
        ],
        "Functions and Arrays": [
            "Functions",
            "One-Dimensional Arrays",
            "Two-Dimensional Arrays",
        ],
    },
    "Java Programming": {
        "Introduction to Java": [
            "Features of Java",
            "Java Program Structure",
            "JVM and JDK",
        ],
        "Classes and Objects": [
            "Classes",
            "Objects",
            "Constructors",
        ],
        "Inheritance": [
            "Types of Inheritance",
            "Method Overriding",
            "Polymorphism",
        ],
        "Exception Handling": [
            "Types of Exceptions",
            "Try-Catch Blocks",
            "Finally and Throw",
        ],
    },
    "Data Structures": {
        "Arrays": [
            "Array Operations",
            "Searching",
            "Sorting",
        ],
        "Linked Lists": [
            "Singly Linked Lists",
            "Doubly Linked Lists",
            "Circular Linked Lists",
        ],
        "Stacks and Queues": [
            "Stack Operations",
            "Queue Operations",
            "Circular Queues",
        ],
        "Trees": [
            "Binary Trees",
            "Binary Search Trees",
            "Tree Traversals",
        ],
    },
    "Database Management Systems": {
        "Introduction to DBMS": [
            "Database Concepts",
            "DBMS Architecture",
            "Database Models",
        ],
        "SQL": [
            "SQL Commands",
            "Joins",
            "Aggregate Functions",
        ],
        "Normalization": [
            "Functional Dependencies",
            "First and Second Normal Forms",
            "Third Normal Form",
        ],
        "Transactions": [
            "ACID Properties",
            "Transaction States",
            "Concurrency Control",
        ],
    },
    "Operating Systems": {
        "Introduction to OS": [
            "OS Functions",
            "Types of Operating Systems",
            "System Calls",
        ],
        "Processes and Threads": [
            "Process States",
            "Process Control Block",
            "Threads",
        ],
        "CPU Scheduling": [
            "FCFS Scheduling",
            "SJF Scheduling",
            "Round Robin Scheduling",
        ],
        "Memory Management": [
            "Paging",
            "Segmentation",
            "Virtual Memory",
        ],
    },
    "Computer Networks": {
        "Introduction to Networks": [
            "Network Types",
            "Network Topologies",
            "Network Devices",
        ],
        "OSI Model": [
            "Seven Layers of OSI Model",
            "Functions of Each Layer",
            "Data Encapsulation",
        ],
        "TCP/IP": [
            "TCP",
            "UDP",
            "IP Addressing",
        ],
        "Routing and Switching": [
            "Routing Basics",
            "Routing Algorithms",
            "Switching Techniques",
        ],
    },
    "Artificial Intelligence": {
        "Introduction to AI": [
            "AI Concepts",
            "Types of AI",
            "Applications of AI",
        ],
        "Search Algorithms": [
            "Breadth-First Search",
            "Depth-First Search",
            "A* Search",
        ],
        "Knowledge Representation": [
            "Logic Representation",
            "Semantic Networks",
            "Frames",
        ],
        "Expert Systems": [
            "Expert System Architecture",
            "Knowledge Base",
            "Inference Engine",
        ],
    },
    "Machine Learning": {
        "Introduction to ML": [
            "ML Concepts",
            "Types of Machine Learning",
            "ML Workflow",
        ],
        "Regression": [
            "Linear Regression",
            "Multiple Regression",
            "Regression Evaluation",
        ],
        "Classification": [
            "Logistic Regression",
            "Decision Trees",
            "Classification Evaluation",
        ],
        "Clustering": [
            "K-Means Clustering",
            "Hierarchical Clustering",
            "DBSCAN",
        ],
    },
}


class Command(BaseCommand):
    help = "Replace placeholder concepts with meaningful concept names"

    def handle(self, *args, **options):
        updates = []

        for subject, topics in CONCEPTS.items():
            for topic, new_names in topics.items():
                for number, new_name in enumerate(new_names, start=1):
                    old_name = f"{topic} - Concept {number}"
                    new_name = f"{subject}: {new_name}"

                    concept = KnowledgeBase.objects.filter(
                        subject=subject,
                        topic=topic,
                        concept=old_name,
                    ).first()

                    if not concept:
                        raise CommandError(
                            f"Missing placeholder: {subject} / {old_name}"
                        )

                    conflict = KnowledgeBase.objects.filter(
                        concept=new_name
                    ).exclude(pk=concept.pk).exists()

                    if conflict:
                        raise CommandError(
                            f"Concept name already exists: {new_name}"
                        )

                    updates.append((concept, new_name))

        with transaction.atomic():
            for concept, new_name in updates:
                concept.concept = new_name
                concept.save(update_fields=["concept"])

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully updated {len(updates)} concepts."
            )
        )
