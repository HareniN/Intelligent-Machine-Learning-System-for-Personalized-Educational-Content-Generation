# AdaptiveEdu ML
### Intelligent Machine Learning System for Personalized Educational Content Generation

### Live Website

Website: https://adaptiveedu-ml.onrender.com

## 1. About the Project

AdaptiveEdu ML is a web-based personalized educational platform developed using Django and Machine Learning techniques.

The system analyzes learners' assessment responses, estimates their knowledge levels, identifies learning gaps, and generates personalized educational content according to their learning needs.

It uses Bayesian Knowledge Tracing (BKT) to estimate concept mastery and adaptive assessment techniques to adjust question difficulty based on learner performance.

The platform provides separate dashboards for Learners, Teachers, and Administrators to support personalized learning, academic monitoring, and system management.

## 2. Objectives

- Develop a personalized educational learning platform.
- Identify individual learner knowledge gaps.
- Estimate learner knowledge using Bayesian Knowledge Tracing.
- Adjust assessment difficulty dynamically.
- Generate educational content based on learner performance.
- Support teachers in monitoring learner progress.
- Provide administrators with system management facilities.

## 3. Key Features

### Learner Module
- Learner registration and login.
- Subject and topic selection.
- Personalized educational content.
- Adaptive assessments.
- Automatic evaluation of answers.
- Concept explanations and remedial learning.
- Individual learning progress reports.

### Teacher Module
- View learner performance.
- Monitor knowledge gaps.
- Analyze learner progress.
- Review generated educational content.
- Approve or reject generated content.
- Provide learner feedback.

### Administrator Module
- Manage user accounts.
- Manage subjects, topics, and concepts.
- Maintain the knowledge base.
- Monitor system performance.
- Manage educational content.

### Machine Learning Features
- Bayesian Knowledge Tracing for knowledge estimation.
- Adaptive question difficulty selection.
- Learner performance analysis.
- Misconception identification.
- Personalized educational content generation.

## 4. Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Backend Framework | Django 5 |
| API Framework | Django REST Framework |
| Frontend | HTML5, CSS3, JavaScript |
| CSS Framework | Bootstrap 5.3.3 |
| Machine Learning | Scikit-learn |
| Natural Language Processing | NLTK |
| Data Processing | NumPy, Pandas |
| Model Utilities | Joblib |
| Data Visualization | Matplotlib |
| Database | SQLite, PostgreSQL support |
| Web Server | Gunicorn |
| Static File Management | WhiteNoise |
| Environment Configuration | Python-dotenv |

## 5. System Architecture

```text
              USER INTERFACE
          HTML / CSS / JavaScript
             Bootstrap 5
                   |
                   v
             DJANGO BACKEND
                   |
        +----------+----------+
        |          |          |
        v          v          v
     Learner    Teacher    Admin
     Module     Module     Module
        |          |          |
        +----------+----------+
                   |
                   v
          MACHINE LEARNING
                   |
        +----------+----------+
        |          |          |
        v          v          v
       BKT      Adaptive    NLP-Based
     Knowledge  Assessment  Analysis
     Tracking
        |          |          |
        +----------+----------+
                   |
                   v
       PERSONALIZED CONTENT
             GENERATION
                   |
                   v
                DATABASE
```

## 6. Working Process

1. User Registration: Learners register and log in to the platform.
2. Subject Selection: Learners select their preferred subject and topic.
3. Knowledge Assessment: The system provides assessment questions.
4. Response Evaluation: Learner responses are evaluated automatically.
5. Knowledge Estimation: BKT estimates the learner's concept mastery.
6. Adaptive Learning: The system adjusts question difficulty according to performance.
7. Knowledge Gap Identification: The system identifies concepts requiring improvement.
8. Content Generation: Personalized explanations and remedial activities are generated.
9. Teacher Review: Teachers can review and manage generated educational content.
10. Progress Monitoring: Learners and teachers can monitor learning progress.

## 7. Hardware Requirements

- Processor: Intel i3 or above.
- RAM: Minimum 4 GB.
- Storage: Minimum 5 GB available space.
- Internet connection.

## 8. Software Requirements

- Operating System: Windows / Linux.
- Python 3.11.
- Visual Studio Code.
- Django Framework.
- SQLite / PostgreSQL.
- Modern web browser.

## 9. Project Structure

```text
personalized-learning-ml/
│
├── accounts/
├── assessment/
├── content_engine/
├── dashboard/
├── iml_system/
├── knowledge/
├── learner_model/
│
├── ml_artifacts/
├── static/
├── templates/
│
├── evaluate.py
├── manage.py
├── requirements.txt
├── Procfile
├── .env.example
├── .gitignore
└── README.md
```

## 10. Results and Outputs

The system provides the following outputs:

- Personalized learner dashboards.
- Adaptive assessment questions.
- Learner knowledge estimation.
- Knowledge gap identification.
- Personalized educational explanations.
- Teacher content review and feedback.
- Learner progress reports.
- Administrator system performance dashboard.

## 11. Future Enhancements

- Integration of advanced AI-based recommendation techniques.
- Improved learner performance prediction.
- Additional interactive learning resources.
- Enhanced analytics and visualization.
- Mobile-friendly learning experience.
- Integration with additional educational resources.

## 12. References

1. Corbett, A. T., and Anderson, J. R. (1994). Knowledge Tracing: Modeling the Acquisition of Procedural Knowledge.
2. Django Documentation: https://docs.djangoproject.com/
3. Scikit-learn Documentation: https://scikit-learn.org/stable/
4. NLTK Documentation: https://www.nltk.org/
5. Bootstrap Documentation: https://getbootstrap.com/docs/

## 13. Conclusion

AdaptiveEdu ML demonstrates how Machine Learning and web technologies can be combined to create a personalized educational platform.

By estimating learner knowledge, adapting assessments, identifying misconceptions, and generating personalized educational content, the system aims to make learning more effective and responsive to individual learner needs.
