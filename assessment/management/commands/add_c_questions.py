from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from knowledge.models import KnowledgeBase
from assessment.models import Question


SUBJECT = "C Programming"

QUESTIONS = {
    "History of C": [
        ("Who developed the C programming language?", ["James Gosling", "Dennis Ritchie", "Bjarne Stroustrup", "Guido van Rossum"], "Dennis Ritchie", "low", "C was developed by Dennis Ritchie at Bell Laboratories."),
        ("C was developed at which organization?", ["Microsoft", "IBM", "Bell Laboratories", "Google"], "Bell Laboratories", "low", "Dennis Ritchie developed C at Bell Laboratories."),
        ("In which decade was C developed?", ["1950s", "1960s", "1970s", "1990s"], "1970s", "medium", "C was developed in the early 1970s."),
        ("Which operating system was largely rewritten in C?", ["Windows", "UNIX", "Android", "DOS"], "UNIX", "medium", "The UNIX operating system was largely rewritten in C."),
        ("Which language influenced the development of C?", ["B", "Java", "Python", "Ruby"], "B", "high", "C evolved from earlier languages including B and BCPL."),
    ],
    "Structure of a C Program": [
        ("Which function is the usual starting point of a C program?", ["start()", "main()", "begin()", "run()"], "main()", "low", "Execution of a hosted C program begins in main()."),
        ("Which header file is required for printf()?", ["stdlib.h", "string.h", "stdio.h", "math.h"], "stdio.h", "low", "stdio.h declares standard input and output functions such as printf()."),
        ("Which symbol ends most C statements?", [".", ":", ";", ","], ";", "medium", "A semicolon terminates most C statements."),
        ("Which statement returns control from main()?", ["stop;", "return 0;", "exit main;", "break;"], "return 0;", "medium", "return 0 indicates successful program termination."),
        ("What is the purpose of #include <stdio.h>?", ["Declare variables", "Include standard input/output declarations", "Start a loop", "Create a function"], "Include standard input/output declarations", "high", "The include directive makes declarations from the standard I/O header available."),
    ],
    "Compilation Process": [
        ("Which stage processes #include and #define directives?", ["Linking", "Preprocessing", "Assembly", "Execution"], "Preprocessing", "low", "The preprocessor handles directives before compilation."),
        ("Which stage translates C source code into assembly code?", ["Compilation", "Linking", "Loading", "Execution"], "Compilation", "low", "The compiler translates source code into a lower-level representation, commonly assembly."),
        ("Which stage combines object files and libraries?", ["Preprocessing", "Compilation", "Linking", "Editing"], "Linking", "medium", "The linker combines object files and required libraries."),
        ("What is commonly produced by the assembler?", ["Object code", "Source code", "Header file", "Flowchart"], "Object code", "medium", "The assembler converts assembly instructions into object code."),
        ("What is the correct general order of the compilation stages?", ["Linking, assembly, compilation, preprocessing", "Preprocessing, compilation, assembly, linking", "Compilation, linking, preprocessing, assembly", "Assembly, preprocessing, linking, compilation"], "Preprocessing, compilation, assembly, linking", "high", "The usual order is preprocessing, compilation, assembly, and linking."),
    ],
    "Variables and Constants": [
        ("Which is a valid integer variable declaration?", ["int age;", "age int;", "integer age;", "num age;"], "int age;", "low", "The data type is written before the variable name."),
        ("Which keyword is used to declare a read-only object?", ["fixed", "constant", "const", "static"], "const", "low", "The const qualifier prevents modification through that identifier."),
        ("Which is a valid variable name?", ["2marks", "total_marks", "float", "my marks"], "total_marks", "medium", "A variable name can contain letters and underscores and cannot begin with a digit."),
        ("What is initialization?", ["Deleting a variable", "Giving a variable its initial value", "Printing a variable", "Changing its data type"], "Giving a variable its initial value", "medium", "Initialization assigns a starting value when a variable is declared."),
        ("What happens when an uninitialized local automatic int variable is read?", ["It is always zero", "It is always one", "Its value is indeterminate", "It causes automatic initialization"], "Its value is indeterminate", "high", "An uninitialized local automatic variable has an indeterminate value."),
    ],
    "Data Types": [
        ("Which data type is commonly used to store whole numbers?", ["int", "char", "float", "void"], "int", "low", "int is commonly used for integer values."),
        ("Which data type stores a single character?", ["float", "char", "double", "void"], "char", "low", "char is used to store character values."),
        ("Which type generally provides more precision than float?", ["int", "char", "double", "void"], "double", "medium", "double generally provides greater floating-point precision than float."),
        ("Which format specifier is commonly used to print an int with printf()?", ["%c", "%d", "%s", "%f"], "%d", "medium", "%d is commonly used for decimal integer output."),
        ("Which type represents the absence of a value?", ["int", "float", "char", "void"], "void", "high", "void represents no value or no specified type."),
    ],
    "Operators and Expressions": [
        ("Which operator performs addition?", ["-", "*", "+", "/"], "+", "low", "The plus operator performs addition."),
        ("What is the result of 10 % 3 in C?", ["1", "2", "3", "0"], "1", "low", "The remainder after dividing 10 by 3 is 1."),
        ("Which operator checks equality?", ["=", "==", "!=", ">"], "==", "medium", "The equality operator == compares two values."),
        ("What is the result of (5 > 3) && (2 < 4)?", ["0", "1", "5", "4"], "1", "medium", "Both conditions are true, so the logical AND expression evaluates to 1."),
        ("What is the value of x after int x = 5; x += 3; ?", ["5", "3", "8", "15"], "8", "high", "The compound assignment x += 3 adds 3 to the original value."),
    ],
    "If-Else Statements": [
        ("Which keyword checks a condition?", ["if", "loop", "case", "repeat"], "if", "low", "The if keyword checks a condition."),
        ("Which block executes when an if condition is false?", ["for", "else", "switch", "continue"], "else", "low", "The else block executes when the associated if condition is false."),
        ("What is the output? int x=5; if(x>3) printf(\"Yes\"); else printf(\"No\");", ["Yes", "No", "5", "Error"], "Yes", "medium", "Since 5 is greater than 3, the if block executes."),
        ("Which statement is suitable for checking multiple conditions in sequence?", ["else-if ladder", "goto only", "break only", "return only"], "else-if ladder", "medium", "An else-if ladder checks multiple conditions in order."),
        ("What happens if an if condition evaluates to zero?", ["The condition is true", "The condition is false", "The program always stops", "The condition is ignored"], "The condition is false", "high", "In C, zero represents false and nonzero values represent true in conditions."),
    ],
    "Switch Statements": [
        ("Which keyword selects a matching option in a switch statement?", ["if", "case", "loop", "select"], "case", "low", "Each case represents a possible matching value."),
        ("Which keyword is commonly used to exit a switch case?", ["stop", "continue", "break", "returncase"], "break", "low", "break exits the switch statement."),
        ("Which block executes when no case matches?", ["else", "default", "main", "finally"], "default", "medium", "The default block handles values that do not match any case."),
        ("Which data type is not permitted as the controlling expression of a standard C switch statement?", ["int", "char", "enum", "float"], "float", "medium", "A standard C switch controlling expression must have an integer type."),
        ("What may happen when break is omitted from a matching case?", ["The program always ends", "Execution may continue into following cases", "The switch is skipped", "The compiler inserts break automatically"], "Execution may continue into following cases", "high", "Without break, execution can fall through to subsequent case labels."),
    ],
    "Loops": [
        ("Which loop is commonly used when the number of repetitions is known?", ["for", "switch", "if", "case"], "for", "low", "A for loop is commonly used when the iteration count is known."),
        ("Which loop checks its condition before executing its body?", ["do-while only", "while", "switch", "case"], "while", "low", "A while loop checks its condition before each iteration."),
        ("Which loop executes its body at least once?", ["for", "while", "do-while", "none"], "do-while", "medium", "A do-while loop checks its condition after executing the body."),
        ("How many times does for(int i=1; i<=3; i++) execute?", ["2", "3", "4", "5"], "3", "medium", "The loop executes for i values 1, 2, and 3."),
        ("Which statement skips the remaining statements in the current loop iteration?", ["break", "continue", "return", "switch"], "continue", "high", "continue moves to the next loop iteration."),
    ],
    "Functions": [
        ("What is a function in C?", ["A reusable block of code", "A data type", "A loop", "A header file"], "A reusable block of code", "low", "A function performs a specific task and can be called when needed."),
        ("Which keyword specifies that a function returns no value?", ["null", "empty", "void", "zero"], "void", "low", "void indicates that a function does not return a value."),
        ("What is a function prototype?", ["A function call", "A declaration describing a function", "A loop condition", "An array"], "A declaration describing a function", "medium", "A prototype declares the function name, return type, and parameter types."),
        ("What is passed to a function during a call?", ["Arguments", "Header files", "Comments", "Operators"], "Arguments", "medium", "Arguments are the values or expressions supplied to a function call."),
        ("What is recursion?", ["Calling a function from another file only", "A function calling itself", "Declaring an array", "Ending a program"], "A function calling itself", "high", "A recursive function calls itself and needs a suitable base condition."),
    ],
    "One-Dimensional Arrays": [
        ("What does an array store?", ["Values of the same data type", "Only functions", "Different programs", "Only characters"], "Values of the same data type", "low", "An array stores multiple elements of the same type."),
        ("What is the index of the first element in a C array?", ["0", "1", "-1", "2"], "0", "low", "C arrays use zero-based indexing."),
        ("How many elements can int a[5] store?", ["4", "5", "6", "10"], "5", "medium", "The declaration specifies space for five integer elements."),
        ("Which expression accesses the third element of int a[5]?", ["a[3]", "a[2]", "a[1]", "a[5]"], "a[2]", "medium", "The third element has index 2 because indexing begins at zero."),
        ("What is the final value of sum? int a[3]={2,4,6}; int sum=a[0]+a[1]+a[2];", ["6", "10", "12", "14"], "12", "high", "The sum is 2 + 4 + 6, which equals 12."),
    ],
    "Two-Dimensional Arrays": [
        ("A two-dimensional array is commonly organized as what?", ["A row only", "Rows and columns", "A single variable", "A function"], "Rows and columns", "low", "A two-dimensional array organizes elements in rows and columns."),
        ("How many elements are in int a[2][3]?", ["5", "6", "2", "3"], "6", "low", "Two rows multiplied by three columns gives six elements."),
        ("Which expression accesses row 1, column 2?", ["a[1][2]", "a[2][1]", "a[1]", "a[2][2]"], "a[1][2]", "medium", "The first index identifies the row and the second identifies the column."),
        ("Which programming structure is commonly used to traverse a matrix?", ["Nested loops", "Only switch", "Only if", "Single return"], "Nested loops", "medium", "Nested loops can visit each row and column."),
        ("How many elements are in int matrix[3][4]?", ["7", "12", "9", "16"], "12", "high", "Three rows multiplied by four columns gives twelve elements."),
    ],
}


class Command(BaseCommand):
    help = "Add MCQ questions for C Programming concepts."

    def handle(self, *args, **options):
        missing = []

        for name in QUESTIONS:
            concept_name = f"{SUBJECT}: {name}"
            if not KnowledgeBase.objects.filter(
                subject=SUBJECT,
                concept=concept_name,
            ).exists():
                missing.append(concept_name)

        if missing:
            raise CommandError(
                "Missing concepts:\n" + "\n".join(missing)
            )

        created_count = 0
        existing_count = 0

        with transaction.atomic():
            for name, question_list in QUESTIONS.items():
                concept = KnowledgeBase.objects.get(
                    subject=SUBJECT,
                    concept=f"{SUBJECT}: {name}",
                )

                for question_text, options_list, answer, difficulty, explanation in question_list:
                    question, created = Question.objects.get_or_create(
                        concept=concept,
                        text=question_text,
                        defaults={
                            "difficulty": difficulty,
                            "question_type": Question.TYPE_MCQ,
                            "options": options_list,
                            "correct_answer": answer,
                            "explanation": explanation,
                            "misconception_hints": {},
                        },
                    )

                    if created:
                        created_count += 1
                    else:
                        existing_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Question bank completed. Created: {created_count}, "
                f"Already existing: {existing_count}, "
                f"Total processed: {created_count + existing_count}"
            )
        )