from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from knowledge.models import KnowledgeBase


SUBJECT = "C Programming"

CONTENT = {
    "History of C": {
        "objective": "Understand the origin, development, and importance of the C programming language.",
        "explanation": "C is a general-purpose programming language developed by Dennis Ritchie at Bell Laboratories in the early 1970s. It evolved from earlier languages such as BCPL and B. C is widely used for system programming, operating systems, embedded systems, and application development. It is known for its speed, portability, and structured programming features.",
        "example": "Example: The UNIX operating system was largely developed using the C programming language.",
        "remedial": "Write down three important features of C and identify two areas where C is commonly used.",
        "summary": "C was developed by Dennis Ritchie. It is a fast, portable, general-purpose language widely used in system programming.",
        "keywords": "C language, Dennis Ritchie, UNIX, programming history, portability",
    },
    "Structure of a C Program": {
        "objective": "Identify the main sections and understand the basic structure of a C program.",
        "explanation": "A C program generally contains header files, the main function, variable declarations, executable statements, and a return statement. Header files provide library functions. Program execution normally begins from main(). Statements inside the function perform the required operations.",
        "example": "#include <stdio.h>\nint main() {\n    printf(\"Hello World\");\n    return 0;\n}",
        "remedial": "Write a C program that displays your name. Identify the header file, main function, output statement, and return statement.",
        "summary": "A basic C program uses header files and a main function. Execution normally begins from main().",
        "keywords": "header files, main function, printf, return, program structure",
    },
    "Compilation Process": {
        "objective": "Explain the stages involved in converting C source code into an executable program.",
        "explanation": "The compilation process converts human-readable C source code into machine-executable instructions. The main stages are preprocessing, compilation, assembly, and linking. Preprocessing handles directives, compilation translates the source code, assembly produces object code, and linking combines object code with required libraries.",
        "example": "For a file named program.c, the command gcc program.c -o program compiles and links the program to create an executable named program.",
        "remedial": "Arrange these stages in order: linking, preprocessing, assembly, and compilation. Write one sentence explaining each stage.",
        "summary": "The four main compilation stages are preprocessing, compilation, assembly, and linking.",
        "keywords": "compiler, preprocessing, assembly, linking, executable, source code",
    },
    "Variables and Constants": {
        "objective": "Understand how variables and constants store data in a C program.",
        "explanation": "A variable is a named memory location whose value can change during program execution. A constant is a fixed value that should not be changed. Variables must be declared with a data type before use. The const keyword can be used to declare a constant.",
        "example": "int age = 20;\nconst float PI = 3.14;\nage = 21;",
        "remedial": "Declare an integer variable for your age and a constant for the value of PI. Try changing each value and observe the difference.",
        "summary": "Variables store changeable values, while constants represent fixed values. Both are used to store data.",
        "keywords": "variables, constants, declaration, initialization, const",
    },
    "Data Types": {
        "objective": "Identify common C data types and understand the kind of values they store.",
        "explanation": "Data types specify what kind of value a variable can store. Common basic C data types include int for integers, float for decimal numbers, double for more precise decimal values, and char for individual characters. The void type represents the absence of a value. The exact storage size can depend on the system and compiler.",
        "example": "int age = 20;\nfloat mark = 85.5f;\nchar grade = 'A';\ndouble price = 125.75;",
        "remedial": "Create four variables using int, float, char, and double. Assign suitable values to each.",
        "summary": "C provides different data types such as int, float, double, char, and void to represent different kinds of data.",
        "keywords": "int, float, double, char, void, data types",
    },
    "Operators and Expressions": {
        "objective": "Use arithmetic, relational, logical, and assignment operators in C expressions.",
        "explanation": "Operators are symbols used to perform operations on values and variables. Arithmetic operators perform calculations, relational operators compare values, logical operators combine conditions, and assignment operators assign values. An expression combines operands and operators to produce a result.",
        "example": "int a = 10, b = 5;\nint sum = a + b;\nint difference = a - b;\nint result = a * b;\nint check = (a > b);",
        "remedial": "Write a program using addition, subtraction, multiplication, division, and a relational operator.",
        "summary": "C operators perform calculations, comparisons, logical operations, and assignments.",
        "keywords": "arithmetic, relational, logical, assignment, operators, expressions",
    },
    "If-Else Statements": {
        "objective": "Use if, if-else, and else-if statements to make decisions in C programs.",
        "explanation": "Conditional statements allow a program to select different actions based on conditions. The if statement executes a block when a condition is true. The if-else statement selects between two blocks. The else-if ladder checks multiple conditions in sequence.",
        "example": "int mark = 75;\nif (mark >= 50) {\n    printf(\"Pass\");\n} else {\n    printf(\"Fail\");\n}",
        "remedial": "Write a program that checks whether a number is positive, negative, or zero using if-else statements.",
        "summary": "If-else statements help programs make decisions based on whether conditions are true or false.",
        "keywords": "if, else, else-if, conditional statements, decision making",
    },
    "Switch Statements": {
        "objective": "Apply switch statements to select one action from multiple possible cases.",
        "explanation": "The switch statement selects a block of code based on the value of an expression. Each case represents a possible value. The break statement prevents execution from continuing into the next case. The default block executes when no case matches.",
        "example": "int choice = 2;\nswitch (choice) {\n    case 1: printf(\"One\"); break;\n    case 2: printf(\"Two\"); break;\n    default: printf(\"Invalid choice\");\n}",
        "remedial": "Create a simple calculator menu using switch with cases for addition, subtraction, multiplication, and division.",
        "summary": "Switch statements are useful when selecting one option from several possible values.",
        "keywords": "switch, case, break, default, selection",
    },
    "Loops": {
        "objective": "Understand and use for, while, and do-while loops to repeat statements.",
        "explanation": "Loops execute a block of statements repeatedly while a condition allows it. A for loop is commonly used when the number of repetitions is known. A while loop checks its condition before execution. A do-while loop executes its body at least once before checking the condition.",
        "example": "for (int i = 1; i <= 5; i++) {\n    printf(\"%d \", i);\n}",
        "remedial": "Write three programs to print numbers from 1 to 10 using for, while, and do-while loops.",
        "summary": "C provides for, while, and do-while loops to repeat instructions.",
        "keywords": "for loop, while loop, do-while, iteration, repetition",
    },
    "Functions": {
        "objective": "Understand function declaration, definition, function calls, and return values in C.",
        "explanation": "A function is a reusable block of code that performs a specific task. Functions help divide a large program into smaller parts. A function can accept parameters and return a value. A function generally has a declaration, definition, and function call.",
        "example": "int add(int a, int b) {\n    return a + b;\n}\n\nint main() {\n    int result = add(5, 3);\n    printf(\"%d\", result);\n    return 0;\n}",
        "remedial": "Create a function that accepts two numbers and returns their product. Call the function from main().",
        "summary": "Functions improve code reuse, organization, readability, and maintainability.",
        "keywords": "functions, parameters, arguments, return value, function call",
    },
    "One-Dimensional Arrays": {
        "objective": "Declare, initialize, and access elements of a one-dimensional array.",
        "explanation": "An array stores multiple values of the same data type under a single name. A one-dimensional array stores elements in a sequence. Each element is accessed using an index starting from zero. The declared array size determines how many elements it can hold.",
        "example": "int marks[5] = {80, 75, 90, 85, 70};\nprintf(\"%d\", marks[0]);",
        "remedial": "Create an integer array containing five numbers. Print every element using a for loop.",
        "summary": "A one-dimensional array stores multiple values of the same type and uses zero-based indexing.",
        "keywords": "array, indexing, elements, declaration, initialization",
    },
    "Two-Dimensional Arrays": {
        "objective": "Understand and use two-dimensional arrays to store data in rows and columns.",
        "explanation": "A two-dimensional array stores values in a table-like structure with rows and columns. Each element is accessed using two indexes: one for the row and one for the column. Nested loops are commonly used to read and display all elements.",
        "example": "int matrix[2][2] = {{1, 2}, {3, 4}};\nprintf(\"%d\", matrix[1][0]);",
        "remedial": "Create a 2 by 2 integer matrix and print all its elements using nested for loops.",
        "summary": "Two-dimensional arrays organize same-type values into rows and columns.",
        "keywords": "two-dimensional array, matrix, rows, columns, nested loops",
    },
}


class Command(BaseCommand):
    help = "Update learning content for C Programming concepts."

    def handle(self, *args, **options):
        missing = []

        for name in CONTENT:
            full_name = f"{SUBJECT}: {name}"
            if not KnowledgeBase.objects.filter(
                subject=SUBJECT, concept=full_name
            ).exists():
                missing.append(full_name)

        if missing:
            raise CommandError(
                "These concepts were not found:\n" + "\n".join(missing)
            )

        with transaction.atomic():
            for name, data in CONTENT.items():
                concept = KnowledgeBase.objects.get(
                    subject=SUBJECT,
                    concept=f"{SUBJECT}: {name}",
                )
                concept.learning_objective = data["objective"]
                concept.base_explanation = data["explanation"]
                concept.worked_example = data["example"]
                concept.remedial_activity = data["remedial"]
                concept.summary = data["summary"]
                concept.keywords = data["keywords"]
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
                f"Successfully updated learning content for {len(CONTENT)} C Programming concepts."
            )
        )