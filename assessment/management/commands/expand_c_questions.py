from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from knowledge.models import KnowledgeBase
from assessment.models import Question


SUBJECT = "C Programming"

QUESTIONS = {
    "History of C": [
        ("C was mainly designed for which purpose?", ["System programming", "Web designing", "Image editing", "Database administration"], "System programming", "low", "C was designed as a general-purpose language suitable for system programming."),
        ("Which language came before C in its development history?", ["B", "Java", "Python", "Swift"], "B", "low", "The B language influenced the development of C."),
        ("Who developed the B language?", ["Dennis Ritchie", "Ken Thompson", "James Gosling", "Bill Gates"], "Ken Thompson", "medium", "Ken Thompson developed B, which influenced C."),
        ("C is commonly described as which type of language?", ["General-purpose", "Markup", "Query-only", "Styling"], "General-purpose", "low", "C is a general-purpose programming language."),
        ("Which feature makes C programs usable on different computer systems with suitable recompilation?", ["Portability", "Animation", "Database storage", "Automatic translation to every language"], "Portability", "medium", "C is portable because programs can be adapted and compiled on different platforms."),
        ("Which organization developed the UNIX operating system?", ["Bell Laboratories", "Apple", "Microsoft", "Google"], "Bell Laboratories", "medium", "UNIX was developed at Bell Laboratories."),
        ("Which of these is a common use of C?", ["Operating system development", "Writing HTML styles only", "Creating presentation slides", "Editing photographs only"], "Operating system development", "low", "C is widely used in operating systems and other system software."),
        ("Why is C often called a middle-level language?", ["It combines high-level constructs with low-level capabilities", "It only works with numbers", "It cannot use functions", "It is used only for hardware design"], "It combines high-level constructs with low-level capabilities", "high", "C offers structured programming features as well as low-level memory and hardware access."),
        ("Which standard helped establish a widely recognized version of C in 1989?", ["ANSI C", "HTML5", "Java SE", "SQL-92"], "ANSI C", "high", "The ANSI C standard was approved in 1989 and later adopted as ISO C."),
        ("Which statement about C is correct?", ["C supports functions and pointers", "C does not support variables", "C is only an operating system", "C cannot perform calculations"], "C supports functions and pointers", "high", "C supports functions, pointers, arrays, structures, and many other programming features."),
    ],

    "Structure of a C Program": [
        ("Which symbol is used to begin a block of statements?", ["{", "(", "[", "<"], "{", "low", "An opening curly brace begins a block in C."),
        ("Which symbol is used to end a block of statements?", ["}", ")", "]", ">"], "}", "low", "A closing curly brace ends a block in C."),
        ("Which function displays formatted output?", ["printf()", "scanf()", "main()", "strlen()"], "printf()", "low", "printf() displays formatted output."),
        ("Which function is commonly used to read formatted input?", ["printf()", "scanf()", "puts()", "strlen()"], "scanf()", "medium", "scanf() reads formatted input from standard input."),
        ("What does #include do?", ["Includes a header file", "Declares a loop", "Ends the program", "Creates an array"], "Includes a header file", "medium", "The preprocessor include directive makes header declarations available."),
        ("Which of the following is a valid C comment?", ["// This is a comment", "<!-- comment -->", "** comment **", "## comment"], "// This is a comment", "medium", "C supports // for single-line comments."),
        ("Which statement correctly declares the main function?", ["int main(void)", "main int()", "function main()", "void = main()"], "int main(void)", "medium", "int main(void) is a valid standard form of the main function."),
        ("What is the purpose of return 0 in main()?", ["Indicates successful termination", "Starts a loop", "Declares a variable", "Reads user input"], "Indicates successful termination", "high", "Returning zero from main indicates successful program termination."),
        ("Which directive is processed before normal compilation?", ["#include", "return", "printf", "break"], "#include", "high", "Preprocessor directives such as #include are handled before compilation."),
        ("Which statement about semicolons in C is correct?", ["Most statements end with a semicolon", "Every block must end with two semicolons", "Only comments use semicolons", "Semicolons replace curly braces"], "Most statements end with a semicolon", "high", "Most C statements require a semicolon terminator."),
    ],

    "Compilation Process": [
        ("Which file commonly contains C source code?", [".c", ".jpg", ".mp3", ".html"], ".c", "low", "C source files commonly use the .c extension."),
        ("Which tool translates source code into another lower-level form?", ["Compiler", "Text editor only", "Web browser", "Media player"], "Compiler", "low", "A compiler translates source code into a lower-level representation."),
        ("Which stage expands macros?", ["Preprocessing", "Linking", "Loading", "Execution"], "Preprocessing", "low", "Macro expansion is performed by the preprocessor."),
        ("What is a common file extension for a C header file?", [".h", ".exe", ".png", ".mp4"], ".h", "medium", "C header files commonly use the .h extension."),
        ("What does the linker resolve?", ["References between object files and libraries", "Keyboard brightness", "Screen resolution", "Variable names in comments"], "References between object files and libraries", "medium", "The linker resolves external references and combines object files and libraries."),
        ("Which stage converts assembly language into machine-level object code?", ["Assembly", "Preprocessing", "Editing", "Debugging"], "Assembly", "medium", "The assembler translates assembly instructions into object code."),
        ("What is a compilation error?", ["An error detected while translating the program", "A successful program output", "A keyboard issue", "A network connection"], "An error detected while translating the program", "medium", "Compilation errors occur when the compiler cannot translate the source code."),
        ("What does gcc program.c -o app generally do?", ["Compiles and links program.c into app", "Deletes program.c", "Opens a web page", "Creates a header file"], "Compiles and links program.c into app", "high", "The command compiles and links the source file and names the output app."),
        ("Which stage normally combines compiled object code with library code?", ["Linking", "Preprocessing", "Editing", "Typing"], "Linking", "high", "Linking combines object files and required libraries."),
        ("What is the main purpose of an executable file?", ["To run the translated program", "To store only comments", "To edit source code", "To define header files"], "To run the translated program", "high", "An executable contains code prepared for execution by the operating system."),
    ],

    "Variables and Constants": [
        ("Which declaration creates a character variable?", ["char grade;", "int grade;", "float grade;", "void grade;"], "char grade;", "low", "The char type is used for character variables."),
        ("Which assignment stores 25 in variable count?", ["count = 25;", "25 = count;", "count == 25;", "int = count 25;"], "count = 25;", "low", "The assignment operator stores the right-hand value in the left-hand variable."),
        ("Which keyword can be used to declare a constant integer?", ["const", "fixed", "constant", "unchange"], "const", "low", "The const qualifier makes an object non-modifiable through that identifier."),
        ("Which is a valid identifier?", ["student_age", "student age", "3student", "while"], "student_age", "medium", "An identifier may contain letters and underscores and cannot begin with a digit."),
        ("What does int number = 10; perform?", ["Declaration and initialization", "Only printing", "Only comparison", "Function definition"], "Declaration and initialization", "medium", "The statement declares an integer and initializes it to 10."),
        ("Which operator assigns a value to a variable?", ["=", "==", "!=", ">"], "=", "medium", "The assignment operator = assigns a value."),
        ("Which of these is a valid constant declaration?", ["const int DAYS = 7;", "constant int DAYS = 7;", "int const DAYS == 7;", "fixed DAYS = 7;"], "const int DAYS = 7;", "medium", "const int declares an integer object that cannot be modified through DAYS."),
        ("What is the scope of a variable declared inside a function block?", ["Block scope", "File scope only", "Global scope", "No scope"], "Block scope", "high", "A variable declared inside a block has block scope."),
        ("What happens if a program attempts to modify an object declared const?", ["A constraint violation requiring a diagnostic", "The value always changes", "The program automatically ignores const", "The compiler converts it to a pointer"], "A constraint violation requiring a diagnostic", "high", "Modifying a const-qualified object violates a C constraint and requires a diagnostic."),
        ("Which declaration creates a variable that can store a decimal value?", ["float price;", "char price;", "void price;", "int price;"], "float price;", "high", "float is a floating-point type used for decimal values."),
    ],

    "Data Types": [
        ("Which data type is suitable for storing 100?", ["int", "char", "void", "float only"], "int", "low", "int is suitable for storing integer values."),
        ("Which type is used for a single character such as 'A'?", ["char", "int", "double", "void"], "char", "low", "char stores character values."),
        ("Which type is commonly used for decimal values with greater precision than float?", ["double", "char", "void", "short"], "double", "low", "double generally offers more precision than float."),
        ("Which type does sizeof return?", ["size_t", "float", "char", "void"], "size_t", "medium", "The sizeof operator produces a value of type size_t."),
        ("Which header defines many integer type limits?", ["limits.h", "stdio.h", "string.h", "time.h"], "limits.h", "medium", "limits.h defines limits for standard integer types."),
        ("Which type is used to represent a Boolean value in traditional C using integer values?", ["int", "void", "double", "FILE"], "int", "medium", "Before C99 _Bool, integer values were commonly used to represent true and false."),
        ("What does the expression sizeof(char) always evaluate to?", ["1", "2", "4", "8"], "1", "medium", "The size of char is defined to be one byte."),
        ("Which type is used to store a value with no return data from a function?", ["void", "int", "float", "char"], "void", "high", "A function declared with void return type does not return a value."),
        ("Which type is designed to represent an unsigned integer?", ["unsigned int", "float", "double", "void"], "unsigned int", "high", "unsigned int represents nonnegative integer values."),
        ("Which statement about the size of int is correct?", ["It can vary by implementation", "It is always exactly 2 bytes", "It is always exactly 8 bytes", "It is always the same as char"], "It can vary by implementation", "high", "The exact size of int is implementation-dependent, subject to C standard requirements."),
    ],

    "Operators and Expressions": [
        ("Which operator is used for multiplication?", ["*", "/", "%", "+"], "*", "low", "The * operator performs multiplication."),
        ("What is the result of 8 / 2 when both operands are integers?", ["4", "4.0", "2", "16"], "4", "low", "Integer division of 8 by 2 produces 4."),
        ("Which operator means logical OR?", ["||", "&&", "!", "=="], "||", "low", "The || operator performs logical OR."),
        ("Which operator gives the remainder of integer division?", ["%", "/", "*", "+"], "%", "medium", "The modulo operator % gives the remainder for integer operands."),
        ("What is the result of 7 > 4?", ["1", "0", "7", "4"], "1", "medium", "A true relational expression evaluates to 1 in C."),
        ("What does ++ do to a variable?", ["Increments it by one", "Decrements it by one", "Multiplies it by two", "Sets it to zero"], "Increments it by one", "medium", "The increment operator increases a variable by one."),
        ("What is the value of x after int x=4; x++; ?", ["4", "5", "6", "3"], "5", "medium", "The post-increment operator increases x by one."),
        ("Which operator has higher precedence?", ["*", "+", "=", "||"], "*", "high", "Multiplication has higher precedence than addition, assignment, and logical OR."),
        ("What is the result of !(5 == 5)?", ["0", "1", "5", "10"], "0", "high", "5 == 5 is true, and logical NOT converts true to false."),
        ("What is the value of 2 + 3 * 4?", ["20", "14", "24", "9"], "14", "high", "Multiplication is evaluated before addition, so 2 + 12 equals 14."),
    ],

    "If-Else Statements": [
        ("Which keyword provides an alternative branch after if?", ["else", "case", "for", "do"], "else", "low", "The else keyword provides an alternative branch."),
        ("What is printed by if(0) printf(\"A\"); else printf(\"B\"); ?", ["A", "B", "0", "Nothing"], "B", "low", "Zero is false in a C condition, so the else branch executes."),
        ("Which operator checks whether two values are not equal?", ["!=", "==", "=", "<="], "!=", "low", "The != operator checks inequality."),
        ("Which condition checks whether n is between 1 and 10 inclusive?", ["n >= 1 && n <= 10", "n < 1 && n > 10", "n == 1 || n == 10 only", "n >= 10 && n <= 1"], "n >= 1 && n <= 10", "medium", "Both boundary conditions must be true, so logical AND is used."),
        ("Which structure is best suited to classify a mark into several ranges?", ["else-if ladder", "single assignment", "array declaration", "include directive"], "else-if ladder", "medium", "An else-if ladder checks ranges or conditions in sequence."),
        ("What is printed? int x=8; if(x%2==0) printf(\"Even\"); else printf(\"Odd\");", ["Even", "Odd", "8", "Error"], "Even", "medium", "8 divided by 2 has remainder zero, so the even branch executes."),
        ("Which operator represents logical AND?", ["&&", "||", "!", "&="], "&&", "medium", "The && operator performs logical AND."),
        ("What is printed? int x=5; if(x>2) if(x<4) printf(\"A\"); else printf(\"B\");", ["A", "B", "Nothing", "Error"], "B", "high", "The else associates with the nearest unmatched if; x is not less than 4."),
        ("Which condition checks that x is not equal to zero?", ["x != 0", "x = 0", "x == 0", "x < 0 && x > 0"], "x != 0", "high", "The != operator checks that two values are different."),
        ("What is printed? int x=10; if(x>5 && x<15) printf(\"Yes\"); else printf(\"No\");", ["Yes", "No", "10", "Nothing"], "Yes", "high", "Both conditions are true for x equal to 10."),
    ],

    "Switch Statements": [
        ("Which keyword begins a switch statement?", ["switch", "case", "select", "choose"], "switch", "low", "The switch keyword begins a switch selection statement."),
        ("Which keyword labels a possible value in a switch?", ["case", "if", "else", "loop"], "case", "low", "The case keyword labels a possible matching value."),
        ("Can a switch statement have a default label?", ["Yes", "No", "Only with float", "Only with arrays"], "Yes", "low", "A switch may contain a default label for unmatched values."),
        ("Which statement can terminate a switch statement early?", ["break", "continue", "case", "default"], "break", "medium", "break exits the switch statement."),
        ("Which type is suitable for a switch controlling expression?", ["int", "float", "double", "char pointer"], "int", "medium", "Integer types such as int can be used as switch controlling expressions."),
        ("What happens if no case and no default label match?", ["No case body is executed", "The first case always runs", "The program restarts", "The compiler adds a default"], "No case body is executed", "medium", "If no label matches and there is no default, no switch body is selected."),
        ("Which label can appear at most once in a switch statement?", ["default", "case 1", "case 2", "case 3"], "default", "medium", "A switch statement can have at most one default label."),
        ("What is fall-through in a switch?", ["Execution continues into following case statements", "The program stops", "The switch is skipped", "The variable is deleted"], "Execution continues into following case statements", "high", "Fall-through occurs when execution continues into later case code without a break."),
        ("Which expression is not valid as a standard switch controlling expression?", ["3.5", "'A'", "10", "enum value"], "3.5", "high", "A floating-point expression is not a permitted switch controlling expression."),
        ("Can two case labels in the same switch have the same constant value?", ["No", "Yes, always", "Only for float", "Only with default"], "No", "high", "Case values within one switch must be unique after conversion to the promoted controlling type."),
    ],

    "Loops": [
        ("Which keyword immediately exits the nearest enclosing loop?", ["break", "continue", "case", "sizeof"], "break", "low", "break terminates the nearest enclosing loop."),
        ("Which loop checks its condition after executing the body?", ["do-while", "while", "for", "switch"], "do-while", "low", "A do-while loop checks the condition after its body."),
        ("How many times does while(0) execute its body?", ["0", "1", "2", "Infinite"], "0", "low", "The condition is false before the first iteration."),
        ("Which part of a for loop is usually used to update the loop variable?", ["Iteration expression", "Header file", "Function return", "Case label"], "Iteration expression", "medium", "The third expression in a for loop commonly updates the loop variable."),
        ("What does continue do inside a loop?", ["Skips to the next iteration", "Terminates the entire program", "Exits every loop", "Declares a variable"], "Skips to the next iteration", "medium", "continue skips the remaining body statements and proceeds to the next iteration."),
        ("How many times does for(int i=0; i<4; i++) execute?", ["3", "4", "5", "0"], "4", "medium", "The loop runs with i equal to 0, 1, 2, and 3."),
        ("What type of loop is suitable when the body must execute at least once?", ["do-while", "while", "for with false condition", "switch"], "do-while", "medium", "A do-while loop executes its body before checking the condition."),
        ("What causes an infinite loop?", ["A condition that never becomes false", "A condition that is false initially", "A single printf statement", "A return statement"], "A condition that never becomes false", "high", "A loop can continue indefinitely if its condition remains true and no exit occurs."),
        ("How many times does for(int i=1; i<=5; i+=2) execute?", ["2", "3", "4", "5"], "3", "high", "The values are 1, 3, and 5, so the loop executes three times."),
        ("What is printed by int i=1; while(i<4){printf(\"%d\",i); i++;} ?", ["123", "0123", "234", "111"], "123", "high", "The loop prints 1, then 2, then 3 before i reaches 4."),
    ],

    "Functions": [
        ("Which part of a function call contains the supplied values?", ["Arguments", "Return type", "Header guard", "Comment"], "Arguments", "low", "Arguments are supplied when a function is called."),
        ("Which keyword sends a value back from a function?", ["return", "break", "continue", "case"], "return", "low", "return ends a function and may send a value to its caller."),
        ("What is the return type of a function that returns an integer?", ["int", "void", "char pointer only", "float only"], "int", "low", "The int return type indicates that the function returns an integer value."),
        ("Where is a function prototype commonly placed?", ["Before the function is called", "Inside a string", "After the program ends", "Inside a comment"], "Before the function is called", "medium", "A declaration should be visible before a function call when its definition appears later."),
        ("What is the purpose of function parameters?", ["Receive values for use inside the function", "End the program", "Include a library", "Create comments"], "Receive values for use inside the function", "medium", "Parameters receive the values supplied through a function call."),
        ("What is a local variable?", ["A variable declared within a function or block", "A variable declared in every file automatically", "A header file", "A compiler option"], "A variable declared within a function or block", "medium", "A local variable is declared within a block and has block scope."),
        ("What is the base case in recursion used for?", ["To stop recursive calls", "To start compilation", "To declare a pointer", "To include a library"], "To stop recursive calls", "medium", "A base case prevents recursion from continuing indefinitely."),
        ("In C, how are ordinary function arguments passed?", ["By value", "Always by reference", "By name", "By file"], "By value", "high", "C passes function arguments by value; pointers can be used to modify caller objects indirectly."),
        ("What does a function declared as int calculate(void) indicate?", ["It takes no parameters and returns int", "It takes an int parameter and returns nothing", "It is a variable", "It is a loop"], "It takes no parameters and returns int", "high", "The void parameter list specifies no parameters, and int is the return type."),
        ("What happens when a non-void function reaches its closing brace without returning a value and its result is used?", ["The behavior is undefined", "It always returns zero", "It always returns one", "It automatically becomes void"], "The behavior is undefined", "high", "Reaching the end of a value-returning function without returning a value is undefined behavior if the caller uses the result."),
    ],

    "One-Dimensional Arrays": [
        ("Which declaration creates an array of 10 integers?", ["int a[10];", "int a;", "array int a(10);", "int[10] a;"], "int a[10];", "low", "The declaration int a[10] creates an array with ten integer elements."),
        ("What is the last valid index of int a[5]?", ["4", "5", "6", "1"], "4", "low", "For five elements, valid indexes are 0 through 4."),
        ("Which loop is commonly used to visit every array element?", ["for", "switch", "if only", "return"], "for", "low", "A for loop is commonly used to traverse an array."),
        ("What is the value of a[1] in int a[3]={10,20,30};?", ["10", "20", "30", "3"], "20", "medium", "The second element is at index 1 and contains 20."),
        ("Which expression accesses the final element of an array with 8 elements?", ["a[7]", "a[8]", "a[6]", "a[1]"], "a[7]", "medium", "The final index is one less than the number of elements."),
        ("What happens when an array is accessed outside its valid bounds?", ["The behavior is undefined", "It always returns zero", "It automatically expands", "The compiler always fixes it"], "The behavior is undefined", "medium", "C does not perform automatic bounds checking; an out-of-bounds access has undefined behavior."),
        ("Which operator gives the number of bytes occupied by an array object?", ["sizeof", "length", "count", "size"], "sizeof", "medium", "sizeof gives the size in bytes of an array object when applied to the array itself."),
        ("What is the value of a[2] in int a[]={3,6,9,12};?", ["3", "6", "9", "12"], "9", "high", "The element at index 2 is the third element, which is 9."),
        ("How many elements are in int a[4]={1,2};?", ["2", "3", "4", "6"], "4", "high", "The array has four elements; the remaining elements are initialized to zero."),
        ("What is the result of accessing a[0] in int a[3]={7,8,9};?", ["7", "8", "9", "0"], "7", "high", "Array indexing begins at zero, so a[0] is the first element."),
    ],

    "Two-Dimensional Arrays": [
        ("Which declaration creates a matrix with 3 rows and 2 columns?", ["int a[3][2];", "int a[2][3];", "int a[3];", "int a[2];"], "int a[3][2];", "low", "The first dimension specifies rows and the second specifies columns."),
        ("How many elements are in int a[4][2]?", ["6", "8", "4", "2"], "8", "low", "Four rows multiplied by two columns gives eight elements."),
        ("Which loop is commonly used inside another loop to traverse a matrix?", ["for", "switch", "return", "break"], "for", "low", "Nested for loops are commonly used to traverse rows and columns."),
        ("What is the value of a[0][1] in int a[2][2]={{1,2},{3,4}};?", ["1", "2", "3", "4"], "2", "medium", "Row 0, column 1 contains the value 2."),
        ("Which index represents the column in a[i][j]?", ["j", "i", "Both always represent rows", "Neither"], "j", "medium", "The first index i identifies the row and the second index j identifies the column."),
        ("How many rows are in int matrix[5][3]?", ["5", "3", "8", "15"], "5", "medium", "The first dimension specifies five rows."),
        ("In C, how are elements of a two-dimensional array stored?", ["Row-major order", "Column-major order", "Random order", "Alphabetical order"], "Row-major order", "medium", "C stores multidimensional array elements in row-major order."),
        ("What is the value of a[1][0] in int a[2][2]={{5,6},{7,8}};?", ["5", "6", "7", "8"], "7", "high", "The element in the second row and first column is 7."),
        ("How many elements are in int a[3][3]?", ["6", "8", "9", "12"], "9", "high", "Three rows multiplied by three columns gives nine elements."),
        ("Which expression accesses the element in the third row and second column of int a[3][4]?", ["a[2][1]", "a[3][2]", "a[1][2]", "a[2][2]"], "a[2][1]", "high", "C uses zero-based indexes, so the third row and second column are indexes 2 and 1."),
    ],
}


class Command(BaseCommand):
    help = "Expand the C Programming question bank to 15 questions per concept."

    def handle(self, *args, **options):
        missing = []

        for name in QUESTIONS:
            full_name = f"{SUBJECT}: {name}"
            if not KnowledgeBase.objects.filter(
                subject=SUBJECT,
                concept=full_name,
            ).exists():
                missing.append(full_name)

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
                    _, created = Question.objects.get_or_create(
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
                f"Expansion completed. Created: {created_count}, "
                f"Already existing: {existing_count}, "
                f"Total processed: {created_count + existing_count}"
            )
        )